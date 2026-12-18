#!/usr/bin/env python3
"""Regressão (01/12): fio/mancha branca no miolo translúcido dos balões do D2, FORA do lettering (quantização P8 antes do ajuste do degradê).
 A. cadeia final corrigida (etapas 5 e 6): nenhuma saída com fio (fundo_bordas_baloes_01dez.fios = 0);
 B. sensibilidade: a cadeia legada (OREIMO_FAIXA_LEGADA=1) acusa o fio no CKUR_0020TB (linha 71);
 C. (informativo) balões do D2 no manifesto vigente da A3 ainda com o fio (correções = candidatas até a avaliação).
Saídas temporárias em diretório temporário. Uso: build/venv/bin/python testes/teste_fundo_bordas.py"""
import os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[1]; IFS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"
sys.path.insert(0, str(IFS)); sys.path.insert(0, str(R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import fundo_bordas_baloes_01dez as F  # noqa: E402
FINAL = IFS / "baloes_reservados_d2_final_29nov.py"


def rodar(saida, legada):
    env = dict(os.environ, OREIMO_SAIDA_FINAL=str(saida)); env.pop("OREIMO_FAIXA_LEGADA", None)
    if legada:
        env["OREIMO_FAIXA_LEGADA"] = "1"
    r = subprocess.run([sys.executable, str(FINAL)], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr[-1500:]


def fio(nome, p):
    a = np.array(Image.open(p).convert("RGBA")).astype(int); return int(F.fios(a, None, F.area_texto(nome))[0].sum())


def main():
    falhas = 0; nomes = sorted(p.name[:-7] for p in (F.K.RES / "final").glob("*_v1.png"))
    with tempfile.TemporaryDirectory() as td:
        leg, novo = Path(td) / "leg", Path(td) / "novo"; leg.mkdir(); novo.mkdir(); rodar(leg, True); rodar(novo, False)
        dn = {n: fio(n, novo / f"{n}.png") for n in nomes}; ok = all(v == 0 for v in dn.values()); falhas += not ok
        print("OK   " if ok else "FALHA", "A_cadeia_corrigida_sem_fio —", {k: v for k, v in dn.items() if v} or "0 px")
        dl = fio("CKUR_0020TB", leg / "CKUR_0020TB_v1.png"); ok = dl > 0; falhas += not ok
        print("OK   " if ok else "FALHA", f"B_legado_acusa_CKUR_0020TB — {dl} px")
    import sobrepor_manifesto as S
    resto = []
    for l in S.MANIFESTOS[S.PADRAO][0].read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and "image_tukkomi/" in c[3]:
            try:
                if fio(c[1][:-4], Path(c[5])) >= 3:
                    resto.append(c[1][:-4])
            except (ValueError, OSError):
                pass
    print("INFO ", f"C_manifesto_{S.PADRAO}: {len(resto)} balões D2 com fio no miolo (correções = candidatas até a avaliação)")
    print("resultado:", "OK" if not falhas else f"{falhas} FALHA(S)"); sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
