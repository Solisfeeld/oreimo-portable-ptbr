#!/usr/bin/env python3
"""Diagnóstico (07/12/2026) das falhas de testes/teste_auditoria_d2.py — NÃO altera o teste nem a linha de base.
Monta uma raiz temporária com: ferramentas/ (cópia), testes/teste_auditoria_d2.py + testes/auditoria_d2/ (cópia), traducao/ (link para
a pasta oficial OU para a de uma raiz de fase) e "AS 232 FALAS" (link para a cópia da raiz da F14, a única existente). Roda a auditoria
como o teste faz e compara com a linha de base (testes/auditoria_d2/base_original) campo a campo, por categoria.
Uso: diag_teste_auditoria_d2_07dez.py SAIDA_DIR TRADUCAO_DIR rotulo"""
import collections, importlib.util, json, shutil, sys, tempfile
from pathlib import Path
REAL = Path(__file__).resolve().parents[3]
saida, trad, rot = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), sys.argv[3]
saida.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(dir=REAL / "build") as tmp:
    R = Path(tmp)
    shutil.copytree(REAL / "ferramentas", R / "ferramentas", ignore=shutil.ignore_patterns("__pycache__", "ppsspp", "fontes", "tradutor_contextual"), symlinks=True)
    (R / "testes").mkdir(); shutil.copy(REAL / "testes/teste_auditoria_d2.py", R / "testes/")
    shutil.copytree(REAL / "testes/auditoria_d2", R / "testes/auditoria_d2")
    (R / "traducao").symlink_to(trad); (R / "AS 232 FALAS").symlink_to(REAL / "build/fase14/raiz/AS 232 FALAS")
    sys.path.insert(0, str(R / "ferramentas")); sys.path.insert(0, str(R / "testes"))
    spec = importlib.util.spec_from_file_location("tad", R / "testes/teste_auditoria_d2.py"); T = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(T); A = T.A
    base = R / "testes/auditoria_d2/base_original"
    st = T.rodar(R / "f")
    oco, cob, c438 = T.tsv(R / "f/OCORRENCIAS.tsv"), T.tsv(R / "f/COBERTURA_AUDITORIA.tsv"), T.tsv(R / "f/CONFERENCIA_438.tsv")
    res = {"rotulo": rot, "traducao": str(trad)}
    tec = lambda rows: collections.Counter((o["conjunto"], o["cena"], o["idx"], o["categoria"], o["gravidade"], o["descricao"])  # noqa
                                           for o in rows if o["categoria"] not in A.LINGUISTICAS)
    ob = T.tsv(base / "OCORRENCIAS.tsv"); a, b = tec(ob), tec(oco)
    so_atual, so_base = b - a, a - b
    res["F1_ocorrencias"] = {"base": sum(a.values()), "atual": sum(b.values()),
                             "so_atual_por_descricao": collections.Counter(k[5][:90] for k in so_atual.elements()).most_common(12),
                             "so_base_por_descricao": collections.Counter(k[5][:90] for k in so_base.elements()).most_common(12)}
    cb = {(x["cena"], x["idx"]): x for x in T.tsv(base / "COBERTURA_AUDITORIA.tsv")}
    dif = collections.Counter(); ex = {}
    for x in cob:
        for c in ("validacao_estrutural", "apresentacao", "forma_no_consolidado", "origem"):
            y = cb[(x["cena"], x["idx"])][c]
            if y != x[c]:
                k = (c, y[:50], x[c][:50]); dif[k] += 1; ex.setdefault(k, f'{x["cena"]}@{x["idx"]}')
    res["F2_cobertura"] = [[*k, n, ex[k]] for k, n in dif.most_common(15)]
    b4 = {(x["cena"], x["idx"]): x for x in T.tsv(base / "CONFERENCIA_438.tsv")}
    d4 = collections.Counter(); e4 = {}
    for x in c438:
        for c in ("estrutural", "apresentacao"):
            y = b4[(x["cena"], x["idx"])][c]
            if y != x[c]:
                k = (c, y[:60], x[c][:60]); d4[k] += 1; e4.setdefault(k, f'{x["cena"]}@{x["idx"]}')
    res["F3_438"] = [[*k, n, e4[k]] for k, n in d4.most_common(15)]
    est = {(x["cena"], x["idx"]): x for x in cob}
    T.rodar(R / "c", "--consolidado", "revisao_final")
    cob2 = {(x["cena"], x["idx"]): x for x in T.tsv(R / "c/COBERTURA_AUDITORIA.tsv")}
    k = ("_GSEN_0009T", "184")
    res["F4_GSEN_0009T_184"] = {"esperado": "validacao_estrutural=OK (cópia) e estado=CORRECAO_PENDENTE",
                                "atual_validacao_copia": cob2[k]["validacao_estrutural"], "atual_estado": est[k]["estado_linguistico"]}
    if A.TRAB.exists():
        T.rodar(R / "t", "--consolidado", "trabalho")
        oco3 = [o for o in T.tsv(R / "t/OCORRENCIAS.tsv") if o["conjunto"] == "2610" and o["categoria"] not in A.LINGUISTICAS
                and o["gravidade"] in ("BLOQUEANTE", "ALTA")]
        res["F5_trabalho_bloqueante_alta"] = {"n": len(oco3), "por_descricao": collections.Counter(o["descricao"][:90] for o in oco3).most_common(8),
                                              "exemplos": [f'{o["cena"]}@{o["idx"]}' for o in oco3[:8]]}
    (saida / f"DIAG_{rot}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(res, ensure_ascii=False, indent=1)[:6000])
