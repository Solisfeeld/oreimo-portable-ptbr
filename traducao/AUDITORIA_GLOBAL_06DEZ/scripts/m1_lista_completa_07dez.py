#!/usr/bin/env python3
"""Lista COMPLETA das diferenças do M1 (o verificador histórico mostra só as 3 primeiras).

Não altera o verificador nem o manifesto. Mesma lógica do M1 de testes/verificar_recursos_finais.py
(conjunto 'mudou' = internos diferentes do EN + EBOOT/envpsp/OIP_GEB*), comparando com
traducao/disco1/sistema/manifesto_aprovado.tsv. Com --base-jp aplica as mesmas isenções do histórico.
Uso: python3 m1_lista_completa_07dez.py ISO [--base-jp]
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "testes"))
sys.path.insert(0, str(ROOT / "ferramentas"))
import verificar_recursos_finais as v  # noqa: E402
import isofs  # noqa: E402

iso = sys.argv[1]
base_jp = "--base-jp" in sys.argv
pt = v.folhas(isofs.read_file(iso, v.RES))
en = v.folhas(isofs.read_file(str(v.EN), v.RES))
mudou = {c for c in pt if pt[c] != en.get(c)}
linhas = {c: hashlib.sha256(pt[c]).hexdigest() for c in mudou}
for nome in ("/PSP_GAME/SYSDIR/EBOOT.BIN", v.USR + "envpsp.dat", v.USR + "OIP_GEB01.pmf", v.USR + "OIP_GEB02.pmf"):
    linhas[nome] = hashlib.sha256(isofs.read_file(iso, nome)).hexdigest()
esperado = dict(ln.split("\t") for ln in v.MANIFESTO.read_text(encoding="utf-8").splitlines()[1:])
dif = sorted(c for c in set(esperado) | set(linhas) if esperado.get(c) != linhas.get(c))
isento = lambda c: c.endswith(("voicepack.gz", "EBOOT.BIN")) or "TKD0080E" in c or c in v.AJUSTES_POSTERIORES
print("arquivo\tsituacao\tisento_base_jp\tsha_manifesto\tsha_iso")
for c in dif:
    sit = "so_no_manifesto" if c not in linhas else ("so_na_iso" if c not in esperado else "conteudo_diferente")
    print(f"{c}\t{sit}\t{'sim' if base_jp and isento(c) else 'nao'}\t{esperado.get(c, '-')[:16]}\t{linhas.get(c, '-')[:16]}")
print(f"# total {len(dif)}; não isentos: {sum(1 for c in dif if not (base_jp and isento(c)))}", file=sys.stderr)
