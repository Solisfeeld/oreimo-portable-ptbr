#!/usr/bin/env python3
"""FOLHAS da candidata D1 CG201A (22/11): JP · EN · fundo limpo do D1 · CG302A PT aprovada (referência tipográfica) · CG201A candidata,
em 1×, 4×, 8×, 12× e 24×; mapa dos pixels modificados; glifos, sombras e bordas diagonais. Só leitura das imagens.
  build/venv/bin/python folha_cg201a_d1.py
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg201a_d1_pt as M  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
S = M.SAI; FOL = M.FOL; L = 2600


def xadrez(im):
    w, h = im.size; a = np.full((h, w, 3), 205, np.uint8); yy, xx = np.mgrid[0:h, 0:w]; a[((yy // 4 + xx // 4) % 2) == 0] = 170
    return Image.alpha_composite(Image.fromarray(a).convert("RGBA"), im.convert("RGBA")).convert("RGB")


def z(im, box, e):
    c = im.crop(box); return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def main():
    R = json.load(open(S / "candidata.json"))
    I = {"JP (D1)": xadrez(Image.open(M.JP1)), "EN (D1)": xadrez(Image.open(M.EN1)), "fundo limpo D1": xadrez(Image.open(S / "CG201A_D1_fundo_limpo.png")),
         "CG302A PT APROVADA (ref.)": xadrez(Image.open(M.APROV)), "CG201A PT CANDIDATA": xadrez(Image.open(S / "CG201A_D1_pt_candidata_22nov.png"))}
    c5 = R["5_conferencias"]; k = R["3_sombra"]["K_D1_medido"]
    cab = rot(f"D1 CG201A — CANDIDATA ÚNICA (22/11; não aprovada, não promovida) · tipografia = CG302A V1 aprovada (glifos e posições) · fundo, cor e paleta = D1 · "
              f"K D1 {k['superior']:.3f}/{k['inferior']:.3f} · {c5['px_alterados']} px em x {c5['regiao_alterada'][0]}–{c5['regiao_alterada'][2]}, y {c5['regiao_alterada'][1]}–{c5['regiao_alterada'][3]} · "
              f"alfa = JP · 0 cores fora da paleta JP · ciclo GIM {c5['ciclo_png_gim_png_px']} px · md5 {c5['md5'][:12]}", L, FL.FB, 17)
    # 1: geral 1× e 4×
    P = [cab, rot("1×", L, FL.FB, 20), lado([pilha([rot(t, 512), im], 0) for t, im in I.items()], 10)]
    for t, box in (("4× — faixa SUPERIOR (x 60–292, y 205–238)", (60, 205, 292, 238)), ("4× — faixa INFERIOR (x 284–512, y 225–257)", (284, 225, 512, 257))):
        P.append(rot(t, L, FL.FB, 20))
        P.append(pilha([lado([rot(n, 280), z(im, box, 4)], 6) for n, im in I.items()], 4))
    FL.pilha(P, 8).save(FOL / "CG201A_D1_candidata_1_geral_1x_4x.png")
    # 2: 8× e 12× (candidata × aprovada × JP)
    tri = ["JP (D1)", "CG302A PT APROVADA (ref.)", "CG201A PT CANDIDATA"]
    P = [cab]
    for e, cortes in ((8, (("superior 'Mudança de'", (84, 212, 172, 236)), ("superior 'Perspectiva'", (170, 212, 262, 236)),
                           ("inferior 'História'", (316, 229, 376, 253)), ("inferior 'Alternativa'", (372, 229, 452, 253)))),
                      (12, (("superior 'Mudança'", (84, 212, 140, 236)), ("inferior 'Alternativa' início", (372, 229, 420, 253))))):
        P.append(rot(f"{e}× — JP · CG302A aprovada · CG201A candidata", L, FL.FB, 20))
        for t, box in cortes:
            P.append(rot(t, L, FL.FB, 15)); P.append(lado([pilha([rot(n, 300), z(I[n], box, e)], 0) for n in tri], 12))
    FL.pilha(P, 8).save(FOL / "CG201A_D1_candidata_2_8x_12x.png")
    # 3: 24× — glifos e sombras (aprovada × candidata)
    P = [cab, rot("24× — glifos reaproveitados e sombra (+1,+1): CG302A aprovada × CG201A candidata (mesmo desenho; cor e tom da sombra do D1)", L, FL.FB, 20)]
    for t, box in (("ç de 'Mudança' (x 133)", (129, 214, 151, 236)), ("P-e de 'Perspectiva' (P x 175, e x 185)", (171, 214, 195, 234)), ("ó de 'História' (x 347)", (343, 228, 361, 251)),
                   ("A-l de 'Alternativa' (A x 378, l x 389)", (374, 231, 396, 251)), ("fim 'iva' (x 249)", (236, 214, 262, 234)), ("início 'H' (x 321)", (316, 231, 336, 251))):
        P.append(rot(t, L, FL.FB, 15)); P.append(lado([pilha([rot(n, 300), z(I[n], box, 24)], 0) for n in tri[1:]], 16))
    FL.pilha(P, 8).save(FOL / "CG201A_D1_candidata_3_glifos_24x.png")
    # 4: mapa dos modificados + bordas diagonais
    alt = np.load(S / "regiao_modificada.npy"); j = np.array(Image.open(M.JP1).convert("RGBA")); c = np.array(Image.open(S / "CG201A_D1_pt_candidata_22nov.png").convert("RGBA"))
    mp = np.full(alt.shape + (3,), 255, np.uint8); mp[j[..., 3] == 0] = (225, 225, 225); mp[j[..., :3].sum(-1) < 700] = (190, 190, 190); mp[alt] = (220, 0, 0)
    mapa = Image.fromarray(mp)
    P = [cab, rot(f"MAPA DOS PIXELS MODIFICADOS (vermelho) JP → candidata: {int(alt.sum())} px; fora da caixa do texto: 0 · 1× e 4× (faixas)", L, FL.FB, 20),
         lado([mapa, z(mapa, (60, 205, 512, 257), 4)], 16)]
    bordas = (("ponta diagonal da faixa SUPERIOR (x 252–292, y 205–238)", (252, 205, 292, 238)), ("início diagonal da faixa INFERIOR (x 286–326, y 225–257)", (286, 225, 326, 257)))
    for t, box in bordas:
        x0, y0, x1, y1 = box; d = (j[y0:y1, x0:x1] != c[y0:y1, x0:x1]).any(-1); nd = int(d.sum())
        borda = (j[y0:y1, x0:x1, :3].max(-1) - j[y0:y1, x0:x1, :3].min(-1) > 8) & (j[y0:y1, x0:x1, :3].min(-1) > 150)   # franja clara da diagonal
        nb = int((d & borda).sum())
        P.append(rot(f"12× — {t}: JP · fundo limpo · candidata — px diferentes do JP na janela: {nd} (todos de letra); na franja clara da borda: {nb}", L, FL.FB, 15))
        P.append(lado([pilha([rot(n, 300), z(I[n], box, 12)], 0) for n in ("JP (D1)", "fundo limpo D1", "CG201A PT CANDIDATA")], 12))
    FL.pilha(P, 8).save(FOL / "CG201A_D1_candidata_4_mapa_e_bordas.png")
    for n in range(1, 5):
        print(sorted(FOL.glob(f"CG201A_D1_candidata_{n}_*.png"))[0], Image.open(sorted(FOL.glob(f"CG201A_D1_candidata_{n}_*.png"))[0]).size)


if __name__ == "__main__":
    main()
