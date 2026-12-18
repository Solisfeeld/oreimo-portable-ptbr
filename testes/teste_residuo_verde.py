#!/usr/bin/env python3
"""Regressão (01/12): resíduo verde da conversão verde → laranja nos balões do D2 (auditar_residuo_verde_01dez.residuos).
 A. cadeia final corrigida (etapas 5–7): nenhuma das 9 saídas com resíduo verde;
 B. sensibilidade: a cadeia legada (OREIMO_FAIXA_LEGADA=1) acusa resíduo no GSEN_0005TA;
 C. (informativo) balões do D2 no manifesto vigente da A3 com resíduo verde (documentados; aprovados não são alterados sem decisão do Mike).
Uso: build/venv/bin/python testes/teste_residuo_verde.py"""
import os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[1]; IFS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"
sys.path.insert(0, str(IFS)); sys.path.insert(0, str(R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import auditar_residuo_verde_01dez as V  # noqa: E402
FINAL = IFS / "baloes_reservados_d2_final_29nov.py"; RES = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/baloes_reservados_29nov"


def rodar(saida, legada):
    env = dict(os.environ, OREIMO_SAIDA_FINAL=str(saida)); env.pop("OREIMO_FAIXA_LEGADA", None)
    if legada:
        env["OREIMO_FAIXA_LEGADA"] = "1"
    r = subprocess.run([sys.executable, str(FINAL)], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr[-1500:]


def residuo(nome, p):
    a = np.array(Image.open(p).convert("RGBA")); j = np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"))
    return int(V.residuos(a, j)[0].sum())


def main():
    falhas = 0; nomes = sorted(p.name[:-7] for p in (RES / "final").glob("*_v1.png"))
    with tempfile.TemporaryDirectory() as td:
        leg, novo = Path(td) / "leg", Path(td) / "novo"; leg.mkdir(); novo.mkdir(); rodar(leg, True); rodar(novo, False)
        dn = {n: residuo(n, novo / f"{n}.png") for n in nomes}; ok = all(v == 0 for v in dn.values()); falhas += not ok
        print("OK   " if ok else "FALHA", "A_cadeia_corrigida_sem_residuo_verde —", {k: v for k, v in dn.items() if v} or "0 px")
        dl = residuo("GSEN_0005TA", leg / "GSEN_0005TA_v1.png"); ok = dl > 0; falhas += not ok
        print("OK   " if ok else "FALHA", f"B_legado_acusa_GSEN_0005TA — {dl} px")
    import sobrepor_manifesto as S
    resto = []
    for l in S.MANIFESTOS[S.PADRAO][0].read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3] and residuo(c[1][:-4], Path(c[5])):
            resto.append(c[1][:-4])
    print("INFO ", f"C_manifesto_{S.PADRAO}: {len(resto)} balões D2 com resíduo verde (documentados; sem alteração)")
    print("resultado:", "OK" if not falhas else f"{falhas} FALHA(S)"); sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
