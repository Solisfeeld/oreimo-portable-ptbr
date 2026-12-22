#!/usr/bin/env python3
"""Aplicador das alterações linguísticas APROVADAS pelo Mike (auditoria linguística, 17/12/2026 —
traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_DECISOES_ETAPA2_LINGUISTICA.md). Uso:

    python3 ling_aplicar_17dez.py ENTRADA.tsv ITEM [--simular] [--sem-obj]

ENTRADA.tsv (tab): disco, cena, idx, PT_antes, PT_depois, ST_depois (vazio = mantém), NT_marca, rotulo
Para cada aplicação (um ITEM por execução):
  1. confere que o PT atual = PT_antes (recusa tudo se algum diverge);
  2. layout de cada fala com o construtor oficial: o MESMO nº de caixas, ≤ 3 linhas por caixa, ≤ 480 u por linha
     (falas que não passam são RECUSADAS e listadas; o resto segue);
  3. OBJ de cada cena montados em memória (D1 base JP + reserva EN; D2 --base-jp) ANTES e DEPOIS: mesmo nº e tipo de blocos,
     blocos não textuais byte a byte, caixas extras iguais, só blocos de texto mudam (falha → restaura os backups);
  4. backup dos arquivos de cena em PF/_HISTORICO/LING_<ITEM>_22DEZ/discoN/ (recusa sobrescrever);
  5. registro: D2 → traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv (elo EDIT do testes/teste_estado_d2_pos_A6.py);
     D1 → traducao/disco1/APROVACOES_EDITORIAIS_D1_CENAS.tsv (mesmas colunas).
--sem-obj (22/12/2026, modo nuvem): sem RES.DAT, pula SÓ o passo 3 e grava "obj_em_memoria": "PENDENTE" no RESULTADO.json; a edição
unidade a unidade e as linhas não editáveis (@, JP, EN, HB, ES) continuam conferidas. O passo 3 fica para a etapa local.
--caixas CENA@IDX=ANTES>DEPOIS (22/12/2026): única forma de aceitar mudança no nº de caixas, fala a fala e com aprovação do Mike; exige o
passo 3 (não roda com --sem-obj). No OBJ, só o nº de blocos 100 muda, pela diferença autorizada; nos blocos com índice (702, 1301, 1400) os
valores mudam de posição e são conferidos pelo teste_estado_d2_indice_22dez.py e pelo teste_roundtrip.
Saída: AG/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/<ITEM>/{RESULTADO.json, APLICADAS.tsv, RECUSADAS.tsv}."""
import csv, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir, tradfile  # noqa: E402

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
H = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO"
REG = {"1": ROOT / "traducao/disco1/APROVACOES_EDITORIAIS_D1_CENAS.tsv", "2": ROOT / "traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv"}
CAMPOS = ["item", "cena", "idx", "sha256_antes", "sha256_depois", "backup", "PT_antes", "PT_depois", "ST_antes", "ST_depois",
          "NT_antes", "NT_depois", "aprovacao", "data"]
PROMPT = "PROMPT_MIKE_17DEZ_DECISOES_ETAPA2_LINGUISTICA.md; aplicação: PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md"
DATA, SUF = "2026-12-22", "22DEZ"

CODE = r"""
import sys, json, hashlib, contextlib, io
sys.path.insert(0, 'ferramentas')
import construir, tradfile, oreimo_script as osc
from pathlib import Path
d = sys.argv[1]
construir.SEM_INGLES = d == '2'
rd = osc.ResDat.load(f'build/extraido/disco{d}_jp/RES.DAT')
names = construir.load_names(disco=d)
res = {}
for c in sys.argv[2:]:
    p = Path(f'traducao/disco{d}/cenas') / (c + '.txt')
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    with contextlib.redirect_stdout(io.StringIO()):
        ob = construir.build_scene(rd.obj(c), tradfile.parse(p)[1], names, rep)
    o = osc.parse_obj(ob)
    res[c] = dict(caixas_extras=rep['caixas_extras'], fallback=[rep['fallback_en'], rep['fallback_jp']],
                  blocos=[[b.type, b.raw.hex(), getattr(b, 'text', None)] for b in o.blocks])
print(json.dumps(res))
"""


def objs(d, cenas):
    p = subprocess.run([str(ROOT / "build/venv/bin/python"), "-c", CODE, d, *cenas], cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def editar(txt, alvos):
    """alvos: {idx: (pt_velho, pt_novo, st_novo, marca)} — troca PT, (ST) e acrescenta a marca à última NT (ou cria NT)."""
    L = txt.split("\n"); bloco = None; feitos = set(); k = 0
    while k < len(L):
        l = L[k]
        if l.startswith("@"):
            bloco = int(l.split()[0][1:])
        elif bloco in alvos and l.startswith("PT: ") and bloco not in feitos:
            velho, novo, st, marca = alvos[bloco]
            assert l == "PT: " + velho, (bloco, l)
            L[k] = "PT: " + novo
            j = k + 1; ult_nt = None; st_l = None
            while j < len(L) and not L[j].startswith("@") and L[j] != "":
                if L[j].startswith("NT: "):
                    ult_nt = j
                if L[j].startswith("ST: "):
                    st_l = j
                j += 1
            if st:
                assert st_l is not None, bloco
                L[st_l] = "ST: " + st
            if ult_nt is not None:
                L[ult_nt] += " | " + marca
            else:
                L.insert(k + 1, "NT: " + marca)
            feitos.add(bloco)
        k += 1
    assert feitos == set(alvos), set(alvos) - feitos
    return "\n".join(L)


def caixas(pt, fala):
    L = construir.layout(pt, fala)
    return L, all(len(b) <= 3 for b in L), max(construir.width(x, fala) for b in L for x in b)


def main():
    entrada, item = Path(sys.argv[1]), sys.argv[2]
    simular = "--simular" in sys.argv; sem_obj = "--sem-obj" in sys.argv
    aut = {}
    if "--caixas" in sys.argv:
        for x in sys.argv[sys.argv.index("--caixas") + 1].split(","):
            c_, i_, a_, b_ = re.fullmatch(r"(\w+)@(\d+)=(\d+)>(\d+)", x).groups(); aut[(c_, int(i_))] = (int(a_), int(b_))
        if sem_obj and not simular:
            raise SystemExit("--caixas exige a conferência dos OBJ (sem --sem-obj)")
    rows = list(csv.DictReader(open(entrada, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    out = AG / "AUDITORIA_LINGUISTICA_17DEZ/aplicacao" / item
    out.mkdir(parents=True, exist_ok=True)
    por = {}
    for r in rows:
        por.setdefault((r["disco"], r["cena"]), {})
        assert int(r["idx"]) not in por[(r["disco"], r["cena"])], ("duplicada", r["cena"], r["idx"])
        por[(r["disco"], r["cena"])][int(r["idx"])] = r
    ents, alvos, recus, aplic = {}, {}, [], []
    for (d, c), us in sorted(por.items()):
        es = {e.idx: e for e in tradfile.parse(ROOT / f"traducao/disco{d}/cenas/{c}.txt")[1]}
        ents[(d, c)] = es
        for i, r in us.items():
            e = es[i]
            if e.pt != r["PT_antes"]:
                raise SystemExit(f"PT atual ≠ PT_antes: D{d} {c}@{i}\n  atual: {e.pt}\n  antes: {r['PT_antes']}")
            if r["PT_depois"] == e.pt and not r["ST_depois"]:
                recus.append([d, c, i, "sem mudança", e.pt, r["PT_depois"]]); continue
            fala = e.kind != "narracao"
            L0, _, _ = caixas(e.pt, fala); L1, ok3, w = caixas(r["PT_depois"], fala)
            if (len(L1) != len(L0) and aut.get((c, i)) != (len(L0), len(L1))) or not ok3 or w > construir.MAX_WIDTH:
                recus.append([d, c, i, f"layout: caixas {len(L0)}→{len(L1)}, 3 linhas {ok3}, largura {w}", e.pt, r["PT_depois"]]); continue
            alvos.setdefault((d, c), {})[i] = (e.pt, r["PT_depois"], r["ST_depois"], r["NT_marca"])
            aplic.append([d, c, i, r["rotulo"], e.pt, r["PT_depois"], f"caixas {len(L1)}; larg. máx. {w}"])
    with open(out / "RECUSADAS.tsv", "w", encoding="utf-8", newline="") as f:
        w_ = csv.writer(f, delimiter="\t"); w_.writerow(["disco", "cena", "idx", "motivo", "PT_atual", "PT_proposto"]); w_.writerows(recus)
    print(f"{item}: {len(aplic)} a aplicar, {len(recus)} recusadas")
    if simular or not aplic:
        return
    bkdir = H / f"LING_{item}_{SUF}"
    for d in ("1", "2"):
        cenas = sorted(c for (dd, c) in alvos if dd == d)
        if not cenas:
            continue
        A = None if sem_obj else objs(d, cenas)
        bk = bkdir / f"disco{d}"; bk.mkdir(parents=True, exist_ok=True)
        assert not any((bk / f"{c}.txt").exists() for c in cenas), "backup já existe"
        sha_a = {}
        for c in cenas:
            src = ROOT / f"traducao/disco{d}/cenas/{c}.txt"
            sha_a[c] = hashlib.sha256(src.read_bytes()).hexdigest(); shutil.copy2(src, bk / f"{c}.txt")
        try:
            for c in cenas:
                p = ROOT / f"traducao/disco{d}/cenas/{c}.txt"
                p.write_text(editar(p.read_text(encoding="utf-8"), alvos[(d, c)]), encoding="utf-8")
            D = None if sem_obj else objs(d, cenas)
            prob = []
            for c in cenas:
                if not sem_obj:
                    a, b = A[c], D[c]
                    dif = sum(y - x for (cc, i), (x, y) in aut.items() if cc == c and i in alvos[(d, c)])
                    if dif:
                        fora = [[x[0] for x in q["blocos"] if x[0] != 100] for q in (a, b)]
                        fixos = [[x[1] for x in q["blocos"] if x[2] is None and x[0] not in (702, 1301, 1400)] for q in (a, b)]
                        if fora[0] != fora[1] or fixos[0] != fixos[1] or len(b["blocos"]) - len(a["blocos"]) != dif \
                                or b["caixas_extras"] - a["caixas_extras"] != dif or a["fallback"] != b["fallback"]:
                            prob.append(f"D{d} {c}: diferença além das caixas autorizadas ({dif:+d})")
                    elif [x[0] for x in a["blocos"]] != [y[0] for y in b["blocos"]]:
                        prob.append(f"D{d} {c}: blocos/tipos mudaram"); continue
                    if not dif and (a["caixas_extras"], a["fallback"]) != (b["caixas_extras"], b["fallback"]):
                        prob.append(f"D{d} {c}: caixas extras/reserva mudaram")
                    for x, y in zip(a["blocos"], b["blocos"]) if not dif else ():
                        if x[1] != y[1] and (x[2] is None or y[2] is None):
                            prob.append(f"D{d} {c}: bloco não textual mudou")
                fixas = [[l for l in q.read_text(encoding="utf-8").split("\n") if not l.startswith(("PT: ", "NT: ", "ST: "))]
                         for q in (bk / f"{c}.txt", ROOT / f"traducao/disco{d}/cenas/{c}.txt")]
                if fixas[0] != fixas[1]:
                    prob.append(f"D{d} {c}: linha fora de PT/NT/ST mudou")
                es = {e.idx: e for e in tradfile.parse(ROOT / f"traducao/disco{d}/cenas/{c}.txt")[1]}
                for i, (v, n, st, _) in alvos[(d, c)].items():
                    if es[i].pt != n or (st and es[i].st != st):
                        prob.append(f"D{d} {c}@{i}: edição não confere")
                for i, e in es.items():
                    if i not in alvos[(d, c)] and (e.pt, e.st, e.nt) != (ents[(d, c)][i].pt, ents[(d, c)][i].st, ents[(d, c)][i].nt):
                        prob.append(f"D{d} {c}@{i}: alterada sem estar na lista")
            if prob:
                raise RuntimeError("; ".join(prob[:10]))
        except BaseException:
            for c in cenas:
                shutil.copy2(bk / f"{c}.txt", ROOT / f"traducao/disco{d}/cenas/{c}.txt")
            raise
        reg = REG[d]; novo = not reg.exists()
        with open(reg, "a", encoding="utf-8") as f:
            if novo:
                f.write("\t".join(CAMPOS) + "\n")
            for c in cenas:
                sha_d = hashlib.sha256((ROOT / f"traducao/disco{d}/cenas/{c}.txt").read_bytes()).hexdigest()
                es = {e.idx: e for e in tradfile.parse(ROOT / f"traducao/disco{d}/cenas/{c}.txt")[1]}
                for i in sorted(alvos[(d, c)]):
                    e0, e1 = ents[(d, c)][i], es[i]
                    f.write("\t".join([item, c, str(i), sha_a[c], sha_d, str((bk / f"{c}.txt").relative_to(ROOT)), e0.pt, e1.pt,
                                       e0.st, e1.st, e0.nt, e1.nt, f"aprovado pelo Mike ({PROMPT})", DATA]) + "\n")
        print(f"D{d}: {len(cenas)} cenas, {sum(len(alvos[(d, c)]) for c in cenas)} falas aplicadas")
    with open(out / "APLICADAS.tsv", "w", encoding="utf-8", newline="") as f:
        w_ = csv.writer(f, delimiter="\t"); w_.writerow(["disco", "cena", "idx", "rotulo", "PT_antes", "PT_depois", "layout"]); w_.writerows(aplic)
    (out / "RESULTADO.json").write_text(json.dumps(dict(item=item, aplicadas=len(aplic), recusadas=len(recus),
                                                         obj_em_memoria="PENDENTE (etapa local)" if sem_obj else "OK",
                                                         backup=str(bkdir.relative_to(ROOT))), ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
