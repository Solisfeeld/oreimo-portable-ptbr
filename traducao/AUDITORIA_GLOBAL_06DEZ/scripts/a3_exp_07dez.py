#!/usr/bin/env python3
"""Executa a A3 OFICIAL (traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py, sem alteração) com um manifesto
EXPERIMENTAL registrado só em memória (07/12/2026). O arquivo da A3, o 22NOV_ap e o PADRAO não mudam. Todas as verificações da A3 valem
(sha256 do manifesto, md5/sha256 de cada PNG, dimensões, ciclo PNG→GIM→PNG sem quantização, saída só em build/iso_teste/, nunca
sobrescrever).
Uso: a3_exp_07dez.py NOME=MANIFESTO.tsv [argumentos da A3 ...]   (o argumento --manifesto NOME é acrescentado automaticamente)"""
import hashlib
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import sobrepor_manifesto as A3  # noqa: E402

nome, arq = sys.argv[1].split("=", 1)
arq = Path(arq).resolve()
assert nome not in A3.MANIFESTOS and nome.startswith("EXP_"), "nome experimental tem de começar com EXP_ e não pode existir"
A3.MANIFESTOS[nome] = (arq, hashlib.sha256(arq.read_bytes()).hexdigest())
print(f"[a3_exp] manifesto experimental {nome} = {arq} sha256 {A3.MANIFESTOS[nome][1][:16]}…", flush=True)
sys.argv = [A3.__file__] + sys.argv[2:] + ["--manifesto", nome]
sys.exit(A3.main())
