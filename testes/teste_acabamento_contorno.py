#!/usr/bin/env python3
"""Regressão (01/12): acabamento do contorno dos balões do D2 (etapa 8 da cadeia final).
 A. cadeia corrigida: nas 9 saídas, contorno original intacto = RGBA do JP, nenhuma ilha, furo, fio de 1 px ou degrau pontual, ≤ 256 cores;
 B. sensibilidade: na cadeia legada o contorno intacto difere do JP (requantização P8);
 C. (informativo) versão mais recente dos 91 balões do D2 (BALOES_91.tsv): contorno ≠ JP, ilhas, furos, fios, degraus.
Uso: build/venv/bin/python testes/teste_acabamento_contorno.py"""
import os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[1]; IFS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"; sys.path.insert(0, str(IFS))
import acabamento_contorno_01dez as AC  # noqa: E402
import acabamento_ilhas_frestas_01dez as AI  # noqa: E402
import auditar_acabamento_01dez as AA  # noqa: E402
import faixa_branca_baloes_01dez as K  # noqa: E402
import degraus_pontuais_01dez as DP  # noqa: E402
import csv  # noqa: E402
FINAL = IFS / "baloes_reservados_d2_final_29nov.py"


def rodar(saida, legada):
    env = dict(os.environ, OREIMO_SAIDA_FINAL=str(saida)); env.pop("OREIMO_FAIXA_LEGADA", None)
    if legada:
        env["OREIMO_FAIXA_LEGADA"] = "1"
    r = subprocess.run([sys.executable, str(FINAL)], capture_output=True, text=True, env=env); assert r.returncode == 0, r.stderr[-1500:]


def medir(n, p):
    o = np.array(Image.open(p).convert("RGBA")).astype(int); jp = np.array(Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA"))
    inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int); b = AC.banda(n, jp.astype(int), inter)
    return dict(contorno=int((b & (o != jp).any(-1)).sum()), ilhas=len(AA.ilhas(o, jp)), furos=int(AI.furos(o, jp).sum()), fios=len(AI.fios_abertos(n, o)),
                degraus=int(DP.degraus(n, o).sum()), cores=len(np.unique(o.reshape(-1, 4), axis=0)))


def main():
    falhas = 0; nomes = sorted(p.name[:-7] for p in (K.RES / "final").glob("*_v1.png"))
    with tempfile.TemporaryDirectory() as td:
        leg, novo = Path(td) / "leg", Path(td) / "novo"; leg.mkdir(); novo.mkdir(); rodar(leg, True); rodar(novo, False)
        ms = {n: medir(n, novo / f"{n}.png") for n in nomes}
        ok = all(m["contorno"] == m["ilhas"] == m["furos"] == m["fios"] == m["degraus"] == 0 and m["cores"] <= 256 for m in ms.values()); falhas += not ok
        print("OK   " if ok else "FALHA", "A_cadeia_corrigida —", {k: v for k, v in ms.items() if v["contorno"] or v["ilhas"] or v["furos"] or v["fios"] or v["degraus"] or v["cores"] > 256} or "contorno = JP, 0 ilhas/furos/fios/degraus")
        dl = sum(medir(n, leg / f"{n}_v1.png")["contorno"] for n in nomes); ok = dl > 0; falhas += not ok
        print("OK   " if ok else "FALHA", f"B_legado_contorno_difere_do_JP — {dl} px")
    import conferir_91_01dez as C91
    nomes91 = [r["imagem"] for r in csv.DictReader((K.F14 / "BALOES_91.tsv").open(encoding="utf-8"), delimiter="\t")]; ruins = []
    for n in nomes91:                                                       # os 91 do D2 (inclui KIFK_0028TD), versão mais recente
        m = medir(n, C91.recente(n))
        if m["contorno"] or m["ilhas"] or m["furos"] or m["fios"] or m["degraus"] or m["cores"] > 256:
            ruins.append(f"{n}:{m}")
    print("INFO ", f"C_candidatas_91: {len(ruins)} com defeito", " ".join(ruins))
    print("resultado:", "OK" if not falhas else f"{falhas} FALHA(S)"); sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
