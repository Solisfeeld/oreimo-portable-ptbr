#!/usr/bin/env python3
"""FOLHA — ícones e fundos do SISTEMA do PSP (21/11): ICON0 da raiz, ICON0 do INSDIR, PIC1 (raiz e INSDIR) e os ícones dos
DADOS SALVOS dentro do first.dat (save/ICON0, save/ICON1, save/PIC1), JP × EN × PT (entrega/candidata), nos 2 discos.
Só leitura das ISOs. Transparência sobre xadrez. Sem interpolação.
  build/venv/bin/python traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/scripts/folha_sistema.py
"""
import gzip, hashlib, io, sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); A = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts"))
import isofs  # noqa: E402
import enumerar as E  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402

CAND = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas"
PT_ISO = {"1": ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "2": ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"}
PT_ROT = {"1": "entrega D1 (01/11)", "2": "F14 (D2)"}


def xadrez(w, h, t=4):
    a = np.full((h, w, 3), 200, np.uint8); yy, xx = np.mgrid[0:h, 0:w]; a[((yy // t + xx // t) % 2) == 0] = 160; return Image.fromarray(a)


def comp(b, e=1):
    im = Image.open(io.BytesIO(b)).convert("RGBA"); bg = xadrez(*im.size).convert("RGBA")
    o = Image.alpha_composite(bg, im).convert("RGB"); return o.resize((o.size[0] * e, o.size[1] * e), Image.NEAREST)


def save_pngs(iso):
    f = isofs.read_file(str(iso), "/PSP_GAME/USRDIR/first.dat"); out = {}

    def walk(b, cam):
        for do, ds, nm in E.ents(b):
            x = b[do:do + ds]; p = f"{cam}/{nm}"; raw = gzip.decompress(x) if x[:2] == b"\x1f\x8b" else x
            if raw[:4] == b"GPDA":
                walk(raw, p)
            elif raw[:4] == b"\x89PNG":
                out[p.upper()] = raw
    walk(f, ""); return out


def main():
    for d in "12":
        fontes = {"JP": E.ISO[(d, "jp")], "EN": E.ISO[(d, "en")], PT_ROT[d]: PT_ISO[d]}
        saves = {k: save_pngs(v) for k, v in fontes.items()}
        itens = [("ISO /PSP_GAME/ICON0.PNG (ícone do jogo no menu do PSP)", lambda iso, k: isofs.read_file(str(iso), "/PSP_GAME/ICON0.PNG"), 3),
                 ("ISO /PSP_GAME/INSDIR/ICON0.PNG (ícone dos DADOS DE INSTALAÇÃO)", lambda iso, k: isofs.read_file(str(iso), "/PSP_GAME/INSDIR/ICON0.PNG"), 3),
                 ("first.dat save/ICON0.PNG (ícone dos DADOS SALVOS)", lambda iso, k: saves[k]["/SAVE/ICON0.PNG"], 3),
                 ("first.dat save/ICON1.PNG (2º ícone dos dados salvos/sistema)", lambda iso, k: saves[k]["/SAVE/ICON1.PNG"], 3),
                 ("ISO /PSP_GAME/PIC1.PNG = /PSP_GAME/INSDIR/PIC1.PNG = first.dat save/PIC1.PNG (fundo)", lambda iso, k: isofs.read_file(str(iso), "/PSP_GAME/PIC1.PNG"), 1)]
        P = [FL.rot(f"DISCO {d} — ícones/fundos do sistema do PSP: JP · EN · PT ({PT_ROT[d]}) · candidata do manifesto quando houver", 2000, FL.FB, 26)]
        for titulo, ler, e in itens:
            cols = []
            for k, iso in fontes.items():
                b = ler(iso, k); cols.append(FL.pilha([FL.rot(f"{k}  md5 {hashlib.md5(b).hexdigest()[:8]}", max(300, 144 * e if e > 1 else 480), FL.FT), comp(b, e)], 2))
            if "INSDIR/ICON0" in titulo and d == "1":
                b = (CAND / "d1/ICON0.PNG").read_bytes(); cols.append(FL.pilha([FL.rot(f"candidata APROVADA (18/11) md5 {hashlib.md5(b).hexdigest()[:8]}", 432), comp(b, e)], 2))
            if "PIC1" in titulo:
                b = (CAND / f"d{d}/PIC1.PNG").read_bytes(); cols.append(FL.pilha([FL.rot(f"candidata PIC1 (aguarda) md5 {hashlib.md5(b).hexdigest()[:8]}", 480), comp(b, e)], 2))
            P.append(FL.rot(titulo, 2000, FL.FB, 18)); P.append(FL.lado(cols, 24))
        o = A / "folhas" / f"SISTEMA_D{d}_ICON0_PIC1_save.png"; o.parent.mkdir(exist_ok=True); FL.pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
