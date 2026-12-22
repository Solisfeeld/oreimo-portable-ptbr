#!/usr/bin/env python3
"""Execução PARCIAL dos testes oficiais do D1/D2 no modo nuvem (22/12/2026), sem RES.DAT nem ISO. Só leitura.

Importa `testes/teste_dialogos_escala_100.py` e `testes/teste_estado_d2_pos_A6.py` SEM alterá-los e roda as verificações que não
leem arquivo do jogo. NÃO substitui os testes completos: JP × OBJ original (v_jp), OBJ montados (v_obj) e os negativos
correspondentes ficam para a etapa local (`python3 testes/teste_estado_d2_pos_A6.py` e `python3 testes/teste_dialogos_escala_100.py`).
Uso: timeout 60 python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/testes_parciais_nuvem_22dez.py"""
import collections, copy, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "testes"))
import teste_dialogos_escala_100 as D  # noqa: E402
import teste_estado_d2_pos_A6 as T  # noqa: E402

falhas = 0


def ok(c, m):
    global falhas
    print(("OK    " if c else "FALHA ") + m); falhas += not c


class SemJogo:
    def scene_names(self):
        return []


T.osc.ResDat.load = classmethod(lambda c, p: SemJogo())
for d in "12":
    pr = D.v_pt(D.ler_cenas(d)); ok(not pr, f"T-5, D{d}: nenhum ｛N：｝ no PT {pr[:3] or ''}")
R = T.carregar(); A, hs = T.atual(); E, reg, nt = T.esperado(R)
for n, pr in [("cadeia de hashes até o estado atual", T.v_cadeia_hash(R, hs)), ("A6", T.v_a6(R)),
              ("estado atual = esperado, unidade a unidade", T.v_estado(R, A, E, nt)),
              ("relações com 07/11", T.v_relacoes_0711(R, reg)), ("escala, ST e aprovações", T.v_codigos_estados(R, A))]:
    ok(not pr, f"D2: {n} {pr[:3] or ''}")
# negativos: cada alteração registrada, se revertida, e cada 'ok' sem registro têm de ser acusados
ult = R["EDIT"]
ruins = 0
for (c, i), r in ult.items():
    if r["PT_antes"] == r["PT_depois"]:
        continue
    v = A[c][i].pt; A[c][i].pt = r["PT_antes"]
    ruins += not T.v_estado({}, {c: A[c]}, {c: E[c]}, nt); A[c][i].pt = v
ok(not ruins, f"negativo: {len(ult)} unidades registradas, reversão do PT sempre detectada")
A2 = copy.deepcopy(A); k = next((c, i) for c in A2 for i, e in A2[c].items() if e.st == "rev1"); A2[k[0]][k[1]].st = "ok"
ok(bool(T.v_codigos_estados(R, A2)), f"negativo: ST ok sem registro detectado em {k}")
print("      ST no D2:", dict(collections.Counter(e.st or "(vazio)" for c in A.values() for e in c.values())),
      "| registros:", dict(collections.Counter(r["item"] for r in R["EDIT_rows"])))
R["_tmp"].cleanup()
print(f"RESUMO PARCIAL (sem RES.DAT): {'OK' if not falhas else str(falhas) + ' FALHA(S)'}")
sys.exit(1 if falhas else 0)
