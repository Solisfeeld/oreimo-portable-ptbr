#!/usr/bin/env python3
"""Ganho restante de roteiros cob3_d1_* contra as lacunas ATUAIS do D1 (lacunas_D1.tsv), por reexecução exata do Novo jogo (13/12/2026,
noite). Só leitura. Uso: rotas_ganho_restante_13dez.py NN [NN ...]  (na ordem da fila; "ganho_na_ordem" desconta as anteriores)."""
import sys, csv, glob
from pathlib import Path
sys.path.insert(0, "traducao/AUDITORIA_GLOBAL_06DEZ/scripts")
import rotas_cobertura_max_12dez as M
E = M.E
C = Path("traducao/AUDITORIA_GLOBAL_06DEZ/ROTAS_08DEZ/COBERTURA_FALAS_12DEZ")
cenas, _ = M.decod_jp(1)
amb_vars = E.lidas_sem_atribuir(cenas)
amb = {v: 1 for e, v in amb_vars if e == 1}
amb.update({("prev", 0): (0,), ("prev", 1): (0,)})
g, _ = M.progresso(1, cenas, amb)
rs = [(r['cena'], int(r['de']), int(r['ate'])) for r in csv.DictReader(open(C/"lacunas_D1.tsv"), delimiter='\t')]
gap = {(c, i) for c, a, b in rs for i in range(a, b+1) if c in cenas and i < len(cenas[c]) and cenas[c][i][0] == 100}
print("lacunas D1 (falas):", len(gap))
ja = set()
for n in sys.argv[1:]:
    f = glob.glob(str(C/"roteiros"/f"cob3_d1_{n}_*.tsv"))[0]
    ls = Path(f).read_text().splitlines(); r = dict(zip(ls[0].split("\t"), ls[1].split("\t")))
    cam = [x.strip() for x in r["decisoes_com_acao"].split("|") if x.strip()]
    fim, us, cen, cob = M.reexec_cob(cenas, amb, g, frozenset(), cam)
    gan = (cob & gap) - ja; ja |= gan
    print(f"cob3_d1_{n} {Path(f).stem.split('_',3)[3]} fim {fim} dec {len(us)}/{len(cam)} ganho_isolado {len(cob & gap)} ganho_na_ordem {len(gan)} acumulado {len(ja)}", flush=True)
