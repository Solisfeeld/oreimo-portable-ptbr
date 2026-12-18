#!/usr/bin/env python3
"""Candidata MAIS RECENTE de cada um dos 90 balões do D2 (01/12): linha image_tukkomi do manifesto vigente, substituída pela candidata mais nova
quando houver (resíduo verde > retoque > fundo > faixa > anel > contorno), + reservados não formalizados. Só leitura.
Uso: from ultimas_d2_01dez import ultimas  → {NOME: (Path, origem)}"""
from pathlib import Path

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/d2"
MAN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_aj.tsv"


import csv  # noqa: E402
B91 = {r["imagem"] for r in csv.DictReader((R / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/BALOES_91.tsv").open(encoding="utf-8"), delimiter="\t")}


def ultimas():
    u = {}
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and ("image_tukkomi/" in c[3] or c[1][:-4] in B91):           # 01/12: pelos nomes do BALOES_91 (KIFK_0028TD não tinha image_tukkomi/)
            n = c[1][:-4]; p = C / f"residuo_verde_01dez/{n}_verde_01dez.png"
            u[n] = (p, "candidata resíduo verde") if p.exists() else (Path(c[5]), "manifesto 22NOV_aj")
    for n, ps in {"GSEN_0005TA": [C / "retoque_01dez/GSEN_0005TA_v4.png"], "KIFK_0030TA": [C / "fundo_bordas_01dez/KIFK_0030TA_v3.png"]}.items():
        u[n] = (ps[0], "reservado (candidata)")
    return u
