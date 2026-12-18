#!/usr/bin/env python3
"""T-5 (17/12/2026) — aplica a padronização em 100 % APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md)
nos arquivos de cena oficiais do D2, sem ISO.

Alterações (só a linha PT: das unidades listadas em AG/T5_ESCALA_100_17DEZ/UNIDADES_PT.tsv, 368 falas em 135 cenas):
  - remove os comandos de escala ｛N：…｝ (mantém o texto de dentro, intacto);
  - remove as quebras manuais ＿ a mais que o JP onde, a 100 %, a linha cabe (≤ 480):
      _FAYA_0006G@73 "Angel＿Ayase" → "Angel Ayase" (359 u)   _GSEN_0027E@80 "entrar＿na" → "entrar na" (478 u)
    A 3ª (_KIFK_0015A@108, ＿ do AG19 dentro de "Drooooooooooooooga～…") FICA: sem ela a linha teria 486 u (> 480).
  - NT acrescida (rastreabilidade); ST inalterado (não é aprovação editorial da fala).
Passos: (1) OBJ das 135 cenas montados EM MEMÓRIA com o construtor oficial (base JP do D2) ANTES; (2) backup dos arquivos de cena em
PF/_HISTORICO/T5_ESCALA_100_D2_17DEZ/ (recusa sobrescrever); (3) edição linha a linha; (4) OBJ DEPOIS e validação:
  mesmo nº de blocos e mesmos tipos por cena; blocos não textuais byte a byte iguais; nenhum ｛N：｝ nos textos dos OBJ; mesmas caixas
  extras; layout de cada fala: mesmo nº de caixas, ≤ 3 linhas por caixa, ≤ 480 por linha. Falha → restaura todos os backups.
Saídas: AG/T5_ESCALA_100_17DEZ/aplicacao/{RESULTADO_T5_APLICACAO.json, UNIDADES_APLICADAS.tsv}; linhas T-5 em
traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv (elo EDIT do testes/teste_estado_d2_pos_A6.py)."""
import csv, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir, tradfile  # noqa: E402

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
CEN = ROOT / "traducao/disco2/cenas"
BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T5_ESCALA_100_D2_17DEZ"
OUT = AG / "T5_ESCALA_100_17DEZ/aplicacao"
APROV = ROOT / "traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv"
PROMPT = "traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md"
ESC = re.compile(r"｛(\d+)：([^｝]*)｝")
QUEBRAS = {("_FAYA_0006G", 73): ("Angel＿Ayase", "Angel Ayase"), ("_GSEN_0027E", 80): ("entrar＿na", "entrar na")}
NT_T5 = "T-5 17/12: escala padronizada em 100 % (aprovado pelo Mike, PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md)"

CODE = r"""
import sys, json, hashlib
sys.path.insert(0, 'ferramentas')
import construir, tradfile, oreimo_script as osc
from pathlib import Path
construir.SEM_INGLES = True
rd = osc.ResDat.load('build/extraido/disco2_jp/RES.DAT')
names = construir.load_names(disco='2')
res = {}
for c in sys.argv[1:]:
    p = Path('traducao/disco2/cenas') / (c + '.txt')
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    ob = construir.build_scene(rd.obj(c), tradfile.parse(p)[1], names, rep)
    o = osc.parse_obj(ob)
    res[c] = dict(sha=hashlib.sha256(ob).hexdigest(), caixas_extras=rep['caixas_extras'], fallback_jp=rep['fallback_jp'],
                  blocos=[[b.type, b.raw.hex(), getattr(b, 'text', None)] for b in o.blocks])
print(json.dumps(res))
"""


def objs(cenas):
    p = subprocess.run([str(ROOT / "build/venv/bin/python"), "-c", CODE, *cenas], cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def novo_pt(c, i, pt):
    n = ESC.sub(lambda m: m.group(2), pt)
    if (c, i) in QUEBRAS:
        a, b = QUEBRAS[(c, i)]
        assert n.count(a) == 1, (c, i, n)
        n = n.replace(a, b)
    return n


def editar(txt, alvos):
    """alvos: {idx: (pt_velho, pt_novo)}; troca a linha PT e acrescenta a NT (na última NT do bloco, ou nova linha após o PT)."""
    L = txt.split("\n"); bloco = None; feitos = {}
    k = 0
    while k < len(L):
        l = L[k]
        if l.startswith("@"):
            bloco = int(l.split()[0][1:])
        elif bloco in alvos and l.startswith("PT: "):
            velho, novo = alvos[bloco]
            assert l == "PT: " + velho, (bloco, l)
            L[k] = "PT: " + novo
            j = k + 1
            ult_nt = None
            while j < len(L) and not L[j].startswith("@") and L[j] != "":
                if L[j].startswith("NT: "):
                    ult_nt = j
                j += 1
            if ult_nt is not None:
                L[ult_nt] = L[ult_nt] + " | " + NT_T5
            else:
                L.insert(k + 1, "NT: " + NT_T5)
            feitos[bloco] = True
        k += 1
    assert set(feitos) == set(alvos), (set(alvos) - set(feitos))
    return "\n".join(L)


def layout_ok(pt, fala):
    L = construir.layout(pt, fala)
    return L, all(len(b) <= 3 for b in L), max(construir.width(x, fala) for b in L for x in b)


def main():
    rows = list(csv.DictReader(open(AG / "T5_ESCALA_100_17DEZ/UNIDADES_PT.tsv", encoding="utf-8"), delimiter="\t"))
    assert len(rows) == 368
    por_cena = {}
    for r in rows:
        por_cena.setdefault(r["cena"], {})[int(r["idx"])] = r
    cenas = sorted(por_cena)
    OUT.mkdir(parents=True, exist_ok=True); BK.mkdir(parents=True, exist_ok=True)
    assert not any((BK / f"{c}.txt").exists() for c in cenas), "backup já existe"
    # estado antes (parse) e alvos
    antes_ent, alvos = {}, {}
    for c in cenas:
        ents = {e.idx: e for e in tradfile.parse(CEN / f"{c}.txt")[1]}
        antes_ent[c] = ents
        alvos[c] = {}
        for i, r in por_cena[c].items():
            e = ents[i]
            assert e.pt == r["PT_vigente"], (c, i)
            alvos[c][i] = (e.pt, novo_pt(c, i, e.pt))
    print("OBJ antes…", flush=True)
    A = objs(cenas)
    sha_antes = {c: hashlib.sha256((CEN / f"{c}.txt").read_bytes()).hexdigest() for c in cenas}
    for c in cenas:
        shutil.copy2(CEN / f"{c}.txt", BK / f"{c}.txt")
    try:
        for c in cenas:
            p = CEN / f"{c}.txt"
            p.write_text(editar(p.read_text(encoding="utf-8"), alvos[c]), encoding="utf-8")
        print("OBJ depois…", flush=True)
        D = objs(cenas)
        prob, lin = [], []
        n_mud = 0
        for c in cenas:
            a, d = A[c]["blocos"], D[c]["blocos"]
            if len(a) != len(d) or [x[0] for x in a] != [y[0] for y in d]:
                prob.append(f"{c}: blocos/tipos mudaram"); continue
            for x, y in zip(a, d):
                if x[1] != y[1]:
                    n_mud += 1
                    if x[2] is None or y[2] is None:
                        prob.append(f"{c}: bloco não textual mudou")
                    elif not ESC.search(x[2]) and "＿" not in x[2] and "\n" not in x[2]:
                        pass
                if y[2] and ESC.search(y[2]):
                    prob.append(f"{c}: escala restante no OBJ")
            if (A[c]["caixas_extras"], A[c]["fallback_jp"]) != (D[c]["caixas_extras"], D[c]["fallback_jp"]):
                prob.append(f"{c}: caixas extras/fallback mudaram")
            ents = {e.idx: e for e in tradfile.parse(CEN / f"{c}.txt")[1]}
            # unidades fora do alvo intactas
            for i, e0 in antes_ent[c].items():
                e1 = ents[i]
                if i not in alvos[c]:
                    if (e0.pt, e0.nt, e0.st, e0.jp, e0.type) != (e1.pt, e1.nt, e1.st, e1.jp, e1.type):
                        prob.append(f"{c}@{i}: unidade fora do alvo mudou")
                    continue
                fala = e1.kind != "narracao"
                L0, ok0, w0 = layout_ok(e0.pt, fala)
                L1, ok1, w1 = layout_ok(e1.pt, fala)
                if e1.pt != alvos[c][i][1] or e1.st != e0.st or ESC.search(e1.pt):
                    prob.append(f"{c}@{i}: PT/ST inesperado")
                if ESC.sub(lambda m: m.group(2), e0.pt).replace("＿", " ") != e1.pt.replace("＿", " "):
                    prob.append(f"{c}@{i}: texto mudou além da escala/quebra")
                if len(L1) != len(L0) or not ok1 or w1 > construir.MAX_WIDTH:
                    prob.append(f"{c}@{i}: layout (caixas {len(L0)}→{len(L1)}, ≤3 linhas {ok1}, largura {w1})")
                lin.append(dict(cena=c, idx=i, tipo=e1.kind, caixas_antes=len(L0), caixas_depois=len(L1),
                                linhas_antes="/".join(str(len(b)) for b in L0), linhas_depois="/".join(str(len(b)) for b in L1),
                                largura_max_depois=w1, PT_antes=e0.pt, PT_depois=e1.pt,
                                linhas_texto_depois=" ‖ ".join(" | ".join(b) for b in L1),
                                sha256_antes=sha_antes[c], NT_antes=e0.nt, NT_depois=e1.nt, ST=e1.st))
        sha_depois = {c: hashlib.sha256((CEN / f"{c}.txt").read_bytes()).hexdigest() for c in cenas}
        ok = not prob and len(lin) == 368
    except Exception as ex:  # noqa: BLE001
        prob, ok, lin, n_mud, sha_depois = [f"exceção: {ex!r}"], False, [], 0, {}
    if not ok:
        for c in cenas:
            shutil.copy2(BK / f"{c}.txt", CEN / f"{c}.txt")
    rel = dict(resultado="OK" if ok else "FALHA — restaurado dos backups", cenas=len(cenas), unidades=len(lin),
               blocos_textuais_mudados_nos_OBJ=n_mud, problemas=prob[:50], backup=str(BK.relative_to(ROOT)),
               quebras_removidas=[f"{c}@{i}" for c, i in QUEBRAS], quebra_mantida="_KIFK_0015A@108 (sem ela: 486 u > 480)",
               obj_sha={c: [A[c]["sha"], D[c]["sha"] if ok else None] for c in cenas} if ok else {},
               sha256_cena={c: [sha_antes[c], sha_depois.get(c)] for c in cenas})
    (OUT / "RESULTADO_T5_APLICACAO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    if not ok:
        print(json.dumps(rel, ensure_ascii=False, indent=1)[:3000]); raise SystemExit(1)
    campos = list(lin[0].keys())
    with open(OUT / "UNIDADES_APLICADAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter="\t"); w.writeheader(); w.writerows(lin)
    # registro EDIT (mesmas colunas do T-1)
    hdr = open(APROV, encoding="utf-8").readline().rstrip("\n").split("\t")
    with open(APROV, "a", encoding="utf-8", newline="") as f:
        for x in lin:
            row = (dict(item="T-5", cena=x["cena"], idx=x["idx"], sha256_antes=x["sha256_antes"], sha256_depois=sha_depois[x["cena"]],
                            backup=str((BK / f"{x['cena']}.txt").relative_to(ROOT)), PT_antes=x["PT_antes"], PT_depois=x["PT_depois"],
                            ST_antes=x["ST"], ST_depois=x["ST"], NT_antes=x["NT_antes"], NT_depois=x["NT_depois"],
                            aprovacao=PROMPT, data="2026-12-17"))
            vals = [str(row[h]) for h in hdr]
            assert not any(("\t" in v or "\n" in v) for v in vals)
            f.write("\t".join(vals) + "\n")
    print(json.dumps({k: v for k, v in rel.items() if k not in ("obj_sha", "sha256_cena")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
