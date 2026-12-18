#!/usr/bin/env python3
"""Patch isolado de restauração das 7 falas truncadas do Disco 2 (09/11/2026).

SÓ LEITURA do projeto. Escreve apenas em traducao/disco2/auditoria_pre_integracao/PATCH_RESTAURACAO_7_09NOV[_N]/.
Não toca nas cenas oficiais, consolidados, construtor, ISOs nem pastas de outra sessão.
O OBJ das 6 cenas é reconstruído EM MEMÓRIA (construir.build_scene) só para conferir caixas e unidades; nada é gravado.
Uso: python3 gerar_patch7.py <scratchpad>
"""
import collections
import contextlib
import csv
import difflib
import hashlib
import io
import json
import re
import shutil
import sys
from pathlib import Path

SCR = Path(sys.argv[1])
sys.path.insert(0, str(SCR / "rec"))
import mapa_exato as mx  # noqa: E402  (cópia só leitura do script da Fase 7)
from mapa_exato import osc, construir, tradfile  # noqa: E402

csv.field_size_limit(10 ** 9)
ROOT = Path("/home/mike/Documentos/Oreimo")
D2 = ROOT / "traducao/disco2"
A = D2 / "auditoria_pre_integracao"
REC = A / "RECUPERACAO_INTEGRIDADE_09NOV"
CENAS_OF = D2 / "cenas"
OUT = A / "PATCH_RESTAURACAO_7_09NOV"
i = 2
while OUT.exists():
    OUT = A / f"PATCH_RESTAURACAO_7_09NOV_{i}"
    i += 1
(OUT / "cenas_restauradas").mkdir(parents=True)


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else Path(b).read_bytes()).hexdigest()


def load(p, kc=("cena", "idx")):
    with open(p, encoding="utf-8", newline="") as f:
        return {(r[kc[0]], int(r[kc[1]])): r for r in csv.DictReader(f, delimiter="\t")}


TR = load(REC / "TRUNCAMENTOS_CONFIRMADOS.tsv")
V4F = A / "VALIDACAO_CLAUDE46_303/v4/TRADUCOES_2610_COPIA_REVISADA_V4.tsv"
V4 = load(V4F)
CAND = load(A / "APROVACAO_EDITORIAL_V4/VALIDACAO_CANDIDATA/TRADUCOES_2610_CANDIDATA_PROPOSTA_FINAL.tsv")
DIFV4 = load(A / "VALIDACAO_CLAUDE46_303/v4/DIFERENCAS_V4_VS_TRABALHO.tsv")
T37 = load(A / "VALIDACAO_CLAUDE46_303/pre_aprovacao/TABELA_37_DIFERENCAS.tsv")
TAB43 = load(A / "APROVACAO_EDITORIAL_V4/TABELA_APROVACAO_43.tsv")
TRAB = load(D2 / "humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv")
COPIA = load(REC / "COPIA_RESTAURADA_2610.tsv")
TES = load(A / "TESTES_INSPECAO_V4/RESULTADOS_43_ENTRADAS.tsv", ("cena", "idx_jp"))
assert len(TR) == 7

# ---------------------------------------------------------------- texto-alvo: V4 completa, conferida em 3 fontes
alvo = {}
for k, r in TR.items():
    v4 = V4[k]["pt-br"]
    assert r["texto_recuperado"] == v4 == COPIA[k]["pt-br"], k
    assert not TAB43[k]["pt_v4"] == v4  # a tabela de aprovação tem o resumo, não o texto
    alvo[k] = v4

# ---------------------------------------------------------------- aplicação nas cópias (linha PT do bloco @idx)
por_cena = collections.defaultdict(list)
for k in alvo:
    por_cena[k[0]].append(k)
linhas_tsv, diffs, sha_tab = [], [], []
MK = re.compile(r"｛\d+：|｝|＿|¶|[①-⑳]|♪|「|」|『|』|《|》|——|—")
for cena, ks in sorted(por_cena.items()):
    src = CENAS_OF / f"{cena}.txt"
    antes_b = src.read_bytes()
    linhas = antes_b.decode("utf-8").split("\n")
    for k in ks:
        hdr = [j for j, l in enumerate(linhas) if re.match(rf"^@{k[1]}\s", l)]
        assert len(hdr) == 1, k
        j = hdr[0] + 1
        while not linhas[j].startswith("PT:"):
            assert linhas[j] and not linhas[j].startswith("@"), k
            j += 1
        velho = linhas[j][4:]
        assert velho == TR[k]["texto_na_cena_oficial"], k
        linhas[j] = "PT: " + alvo[k]
        e_jp = TR[k]["jp"]
        mk_jp = collections.Counter(re.findall(r"｛\d+：|｝|[①-⑳]", e_jp))
        mk_novo = collections.Counter(re.findall(r"｛\d+：|｝|[①-⑳]", alvo[k]))
        fala = TR[k]["locutor"] != "narração"
        cx_a = construir.layout(velho, fala)
        cx_d = construir.layout(alvo[k], fala)
        larg = max(construir._LAYOUT.width_fn(l, fala) for b in cx_d for l in b)
        fontes = [n for n, t in (("V4", V4[k]["pt-br"]), ("CANDIDATA_PROPOSTA_FINAL", CAND[k]["pt-br"]),
                                 ("DIFERENCAS_V4_VS_TRABALHO", DIFV4.get(k, {}).get("pt_v4")),
                                 ("TABELA_37_DIFERENCAS", T37.get(k, {}).get("pt_novo"))) if t == alvo[k]]
        linhas_tsv.append([TR[k]["n"], cena, k[1], j + 1, TR[k]["locutor"], e_jp, velho, alvo[k],
                           " = ".join(fontes) + f" (V4 sha256 {sha(V4F)[:16]}…)",
                           "SIM" if velho.lstrip(".") in alvo[k] or velho.strip(".")[:-1] in alvo[k] else "NÃO",
                           TR[k]["texto_perdido_no_inicio"], TR[k]["texto_perdido_no_fim"],
                           "OK (｛N：｝ e ①–⑳ iguais ao JP: nenhum)" if mk_jp == mk_novo else f"DIFERE {dict(mk_jp)} × {dict(mk_novo)}",
                           f"{dict(collections.Counter(MK.findall(velho)))} → {dict(collections.Counter(MK.findall(alvo[k])))}",
                           f"{len(cx_a)} → {len(cx_d)} caixa(s)" + (" (volta a caixa de continuação)" if len(cx_d) > len(cx_a) else ""),
                           f"{larg:.0f}u (limite 480)", "SIM" if larg <= 480 else "NÃO"])
    depois_txt = "\n".join(linhas)
    depois_b = depois_txt.encode("utf-8")
    (OUT / "cenas_restauradas" / f"{cena}.txt").write_bytes(depois_b)
    a_l, d_l = antes_b.decode("utf-8").split("\n"), linhas
    assert len(a_l) == len(d_l) and sum(x != y for x, y in zip(a_l, d_l)) == len(ks), cena
    diffs += difflib.unified_diff(a_l, d_l, f"a/traducao/disco2/cenas/{cena}.txt", f"b/traducao/disco2/cenas/{cena}.txt", lineterm="", n=2)
    sha_tab.append([cena, sha(antes_b), sha(depois_b), len(ks), ", ".join(f"@{k[1]}" for k in ks)])
(OUT / "PATCH_RESTAURACAO_7.diff").write_text("\n".join(diffs) + "\n", encoding="utf-8")
with open(OUT / "PATCH_RESTAURACAO_7.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["n", "cena", "idx", "linha_no_arquivo", "locutor", "jp", "pt_antes (cena oficial / ISO V4)", "pt_depois (restaurado)",
                "origem_do_texto_completo", "antes_e_trecho_do_depois", "texto_devolvido_no_inicio", "texto_devolvido_no_fim",
                "marcadores_vs_JP", "marcadores_antes→depois", "caixas", "maior_linha", "cabe"])
    w.writerows(sorted(linhas_tsv, key=lambda x: int(x[0])))
with open(OUT / "SHA256_CENAS_ANTES_DEPOIS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["cena", "sha256_oficial_esperado_antes", "sha256_depois_do_patch", "chaves", "indices"])
    w.writerows(sha_tab)

# ---------------------------------------------------------------- validação 1: unidades (tradfile) — só 7 mudam em 18.986
dif_unid, total = [], 0
for p in sorted(CENAS_OF.glob("*.txt")):
    a = tradfile.parse(p)[1]
    q = OUT / "cenas_restauradas" / p.name
    b = tradfile.parse(q)[1] if q.exists() else a
    assert [x.idx for x in a] == [x.idx for x in b]
    for x, y in zip(a, b):
        total += 1
        for campo in ("jp", "en", "hb", "es", "pt", "nt", "st", "type", "msg_id", "speaker_jp", "method"):
            if getattr(x, campo) != getattr(y, campo):
                dif_unid.append((p.stem, x.idx, campo))
assert sorted((c, i) for c, i, _ in dif_unid) == sorted(alvo) and all(f == "pt" for *_, f in dif_unid)

# ---------------------------------------------------------------- validação 2: visão das 2.610 (TRABALHO + cenas)
def visao(cdir):
    out = {}
    cache = {}
    for k in TRAB:
        if k[0] not in cache:
            p = cdir / f"{k[0]}.txt"
            cache[k[0]] = {e.idx: e for e in tradfile.parse(p if p.exists() else CENAS_OF / f"{k[0]}.txt")[1]}
        e = cache[k[0]][k[1]]
        out[k] = e.pt or TRAB[k]["pt-br"]
    return out


antes2610, depois2610 = visao(CENAS_OF), visao(OUT / "cenas_restauradas")
mud = [k for k in TRAB if antes2610[k] != depois2610[k]]
assert sorted(mud) == sorted(alvo)
igual_copia = sum(depois2610[k] == COPIA[k]["pt-br"] for k in TRAB)

# ---------------------------------------------------------------- validação 3: OBJ em memória × OBJ da ISO V4
jp_res = osc.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
v4_res = osc.ResDat.load(SCR / "iso_v4/RES.DAT")
names = construir.load_names(disco=2)


def emitir(cena, ents):
    oj = jp_res.obj(cena)
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    construir.SEM_INGLES = True
    osc.build_obj = mx._captura
    construir.osc.build_obj = mx._captura
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            out = construir.build_scene(oj, ents, names, rep)
    finally:
        osc.build_obj = mx._orig_build
        construir.osc.build_obj = mx._orig_build
    blocos = mx._capt["blocos"]
    mapa = {b.orig_index: kk for kk, b in enumerate(blocos) if b.orig_index is not None}
    extras = {kk for kk, b in enumerate(blocos) if b.orig_index is None}
    o = osc.parse_obj(out)
    txt = {}
    for idx in {e.idx for e in ents}:
        b = mapa[idx]
        partes = [o.blocks[b].text]
        bb = b + 1
        while bb in extras:
            partes.append(o.blocks[bb].text)
            bb += 1
        txt[idx] = partes
    return out, txt


obj_rows = []
for cena, ks in sorted(por_cena.items()):
    ents_of = tradfile.parse(CENAS_OF / f"{cena}.txt")[1]
    out_of, t_of = emitir(cena, ents_of)
    assert out_of == v4_res.obj(cena), f"{cena}: o construtor em memória não reproduz a ISO V4"
    out_pt, t_pt = emitir(cena, tradfile.parse(OUT / "cenas_restauradas" / f"{cena}.txt")[1])
    mudaram = sorted(i for i in t_of if t_of[i] != t_pt[i])
    assert mudaram == sorted(k[1] for k in ks), (cena, mudaram)
    n_of, n_pt = len(osc.parse_obj(out_of).blocks), len(osc.parse_obj(out_pt).blocks)
    for k in ks:
        corpo = " ".join(osc.split_speaker(p)[1] for p in t_pt[k[1]]).replace("＿", " ")
        obj_rows.append([TR[k]["n"], cena, k[1], len(t_of[k[1]]), len(t_pt[k[1]]), " ¶ ".join(t_pt[k[1]]),
                         "SIM" if re.sub(r"\s+", " ", corpo).strip() == alvo[k] else "NÃO"])
    obj_rows.append(["—", cena, "cena inteira", n_of, n_pt, f"blocos no OBJ: {n_of} → {n_pt}; outras unidades com texto idêntico ao da ISO V4: SIM", ""])
with open(OUT / "VALIDACAO_OBJ_EM_MEMORIA.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["n", "cena", "idx", "caixas_ISO_V4", "caixas_com_patch", "texto_emitido_com_patch", "texto_completo_emitido"])
    w.writerows(obj_rows)

# ---------------------------------------------------------------- inspeções visuais a refazer
NAV = {
    "25": "precisa do Record 47 (obtido em _GSEN_0000A@85); em jogo novo a janela do 1301@62 não abre — gameplay real da rota Sena",
    "29": "réplica □ no 1400@115 (ramo 118–130); a inspeção de pasta inteira já alcançou",
    "31": "caminho padrão (inspeção só-OBJ já alcançou)",
    "32": "caminho padrão sem escolher o Record 52 no 1301@68 (inspeção de pasta inteira já alcançou)",
    "33": "precisa do Record 54, obtido em _GSEN_0024A@83 — a cena do defeito de Records em teste na outra sessão; testar junto com a correção",
    "34": "var15 (bloco @11): no jogo novo aparece; conferir também na rota real",
    "35": "exclusiva com a #34 (var15@11; o 702@12 precisa ser executado): jogar a rota com escolhas diferentes",
}
insp = []
for k in sorted(alvo, key=lambda k: int(TR[k]["n"])):
    t = TES[k]
    if t["status_visual"] == "APROVADO_VISUALMENTE":
        motivo = "REFAZER — a aprovação da Fase 7 confirmou o texto TRUNCADO; aprovação invalidada"
    else:
        motivo = "FAZER — nunca vista no jogo (Fase 7: não testada)"
    cx = next(r for r in linhas_tsv if (r[1], r[2]) == k)[14]
    insp.append([TR[k]["n"], k[0], k[1], t["status_visual"], t["captura"], motivo, cx, NAV[TR[k]["n"]],
                 "o texto completo inteiro aparece (início e fim), sem '...' inicial; segunda caixa presente quando indicada"])
with open(OUT / "INSPECOES_VISUAIS_A_REFAZER.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["n", "cena", "idx", "status_fase7", "captura_fase7", "acao", "caixas", "como_chegar", "o_que_conferir"])
    w.writerows(insp)

# ---------------------------------------------------------------- aplicador (não executado contra as cenas oficiais)
shutil.copy(Path(__file__).with_name("aplicar_patch7.py"), OUT / "aplicar_patch7.py")

res = {"pasta": str(OUT), "chaves": len(alvo), "arquivos_de_cena": len(por_cena),
       "unidades_de_cena_comparadas": total, "unidades_alteradas": len(dif_unid), "campo_alterado": "pt (só)",
       "2610_alteradas": len(mud), "2610_inalteradas": len(TRAB) - len(mud), "2610_iguais_a_COPIA_RESTAURADA": igual_copia,
       "obj_em_memoria_reproduz_ISO_V4": True, "sha_V4": sha(V4F), "sha_COPIA_RESTAURADA": sha(REC / "COPIA_RESTAURADA_2610.tsv")}
json.dump(res, open(OUT / "VALIDACAO.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
for r in sorted(linhas_tsv, key=lambda x: int(x[0])):
    print(r[0], r[1], r[2], r[12], "|", r[14], r[15], r[16])
for r in obj_rows:
    print(r)
