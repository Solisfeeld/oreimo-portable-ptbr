#!/usr/bin/env python3
"""Valida a ISO experimental do D2 (07/12/2026) contra a ISO 22NOV_ap (referência protegida; = F14 + A3). Só leitura.
1) arquivos da ISO: sha256 de cada um; 2) RES.DAT e first.dat folha a folha (gz descomprimido): toda folha diferente é classificada —
OBJ de cena (só _AKYO_0000A pode mudar), GIM do lote E5 (alfa e RGB visível idênticos; só texels alfa 0 mudam; o RGB dos alfa 0 no
GIM final = o do PNG da candidata), ou INESPERADA; 3) envpsp.dat idêntico. Grava VALIDACAO_ISO_EXP.json e .tsv."""
import csv, hashlib, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import isofs  # noqa
import sobrepor_manifesto as A3  # noqa
from oreimo_core.vendor_gim.gim import gim2png  # noqa
from types import SimpleNamespace
NOVA, REF, OUT, MAN = map(Path, sys.argv[1:5])


def rgba(g):
    with gim2png(g, SimpleNamespace(verbose=False)) as im:
        return np.array(im.convert("RGBA"))


def lista(iso):
    return {p: s for p, s in isofs.listar(str(iso))} if hasattr(isofs, "listar") else None


res = {"nova": str(NOVA), "ref": str(REF)}
# 1) arquivos
arqs = ["/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat", "/PSP_GAME/USRDIR/envpsp.dat", "/PSP_GAME/SYSDIR/EBOOT.BIN",
        "/PSP_GAME/PARAM.SFO", "/PSP_GAME/INSDIR/FONTE.PGF", "/PSP_GAME/ICON0.PNG", "/PSP_GAME/PIC1.PNG", "/UMD_DATA.BIN"]
dados = {}
res["arquivos"] = {}
for a in arqs:
    try:
        n, r = isofs.read_file(str(NOVA), a), isofs.read_file(str(REF), a)
    except Exception as e:  # noqa
        res["arquivos"][a] = f"ERRO {e!r}"; continue
    dados[a] = (n, r)
    res["arquivos"][a] = "IGUAL" if n == r else f"DIFERENTE ({len(r)} → {len(n)} bytes)"
# candidatas do lote E5 (chave = nome do arquivo) a partir do manifesto experimental
cand = {}
for r in csv.DictReader(open(MAN, encoding="utf-8"), delimiter="\t"):
    if "EXPERIMENTAL E5" in r["aprovacao_visual"] and r["disco"] == "2":
        for k in [c.strip() for c in __import__("re").split(r"\s+[/+]\s+", r["recurso"])]:
            cand[k.split("/")[-1]] = (k, np.array(Image.open(r["caminho_completo"]).convert("RGBA")))
linhas = []
cont = {}
for a in ("/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat"):
    n, r = dados[a]
    fn, fr = A3.folhas(n), A3.folhas(r)
    so_n, so_r = sorted(set(fn) - set(fr)), sorted(set(fr) - set(fn))
    for p in so_n + so_r:
        linhas.append([a, p, "SÓ EM UMA DAS ISOs", ""])
    for p in sorted(set(fn) & set(fr)):
        bn, br = A3.bruto(fn[p]), A3.bruto(fr[p])
        if bn == br:
            continue
        nome = p.split("/")[-1]
        if nome.lower().endswith(".obj") or "/script/" in p and nome.endswith("OBJ"):
            cl = "OBJ_AKYO_0000A" if "_AKYO_0000A" in p else "OBJ_INESPERADO"
            linhas.append([a, p, cl, ""]); cont[cl] = cont.get(cl, 0) + 1; continue
        base = nome[:-3] if nome.endswith(".gz") else nome
        if bn[:4] in (b"MIG.", b".GIM") or br[:4] in (b"MIG.", b".GIM"):
            N, R = rgba(bn), rgba(br)
            if base in cand or nome in cand:
                C = (cand.get(nome) or cand.get(base))[1]
                vis = R[..., 3] > 0
                ok_a = bool(np.array_equal(N[..., 3], R[..., 3])); ok_v = bool(np.array_equal(N[vis][:, :3], R[vis][:, :3]))
                ok_c = bool(np.array_equal(N, C)) if N.shape == C.shape else False
                mud = int(((N[..., :3] != R[..., :3]).any(-1) & ~vis).sum())
                cl = "GIM_E5_OK" if ok_a and ok_v and ok_c else "GIM_E5_FALHA"
                linhas.append([a, p, cl, f"alfa_igual={ok_a} visiveis_iguais={ok_v} igual_candidata(inclui RGB alfa0)={ok_c} texels_alfa0_mudados={mud}"])
            else:
                linhas.append([a, p, "GIM_INESPERADO", f"{R.shape}"])
                cl = "GIM_INESPERADO"
            cont[cl] = cont.get(cl, 0) + 1; continue
        linhas.append([a, p, "OUTRA_INESPERADA", f"{len(br)}→{len(bn)}"]); cont["OUTRA_INESPERADA"] = cont.get("OUTRA_INESPERADA", 0) + 1
res["folhas_diferentes"] = cont
OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "VALIDACAO_ISO_EXP.tsv", "w", encoding="utf-8") as s:
    s.write("arquivo\tfolha\tclasse\tdetalhe\n")
    for l in linhas:
        s.write("\t".join(map(str, l)) + "\n")
res["md5_nova"] = hashlib.md5(NOVA.read_bytes()).hexdigest()
(OUT / "VALIDACAO_ISO_EXP.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
print(json.dumps(res, ensure_ascii=False, indent=1))
