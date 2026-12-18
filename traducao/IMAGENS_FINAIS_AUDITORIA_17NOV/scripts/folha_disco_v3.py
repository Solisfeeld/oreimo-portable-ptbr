#!/usr/bin/env python3
"""FOLHA (22/11) — selos Disc → Disco a partir do EN original (V3). Sem interpolação (vizinho mais próximo). Só leitura.
1) EN original · candidata atual (V1, fonte 10,6) · V3 corrigida, D1 e D2, 1×, 4×, 12×, 24× (fundo escuro neutro, alfa respeitado)
2) prova glifo a glifo: D, i, s, c e número — EN × V3 (recortados nas posições de cada um) + diferença (0 px)
3) mapa dos pixels alterados por classe: o novo · glifo transladado · fundo restaurado
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import disco_en_o as DV  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_DISCO"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def sobre(a, fundo=(40, 40, 40)):
    im = Image.fromarray(np.asarray(a).astype(np.uint8), "RGBA"); bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def z(img, e, box=None):
    c = img.crop(box) if box else img; return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def grade(img, e):
    if e < 12:
        return img
    a = np.array(img).copy(); a[::e, :] = (a[::e, :] * 0.8 + 128 * 0.2).astype(np.uint8); a[:, ::e] = (a[:, ::e] * 0.8 + 128 * 0.2).astype(np.uint8); return Image.fromarray(a)


def main():
    R = json.load(open(SAI / "V3_Disc_original_mais_o.json"))
    P = [rot("SELOS 'Disc 1/2' → 'Disco 1/2' a partir da textura INGLESA original (V3, 22/11; candidata, nada aprovado) · vizinho mais próximo · fundo escuro neutro", 3000, FL.FB, 24),
         rot("V3: D, i, s, c e número = PIXELS ORIGINAIS do EN, só transladados (palavra ←4 ↓3, número ↓2); 'o' = metade esquerda do bojo do 'c' do mesmo disco + espelho (nenhum 'o' da mesma fonte existe no jogo); "
             "0 cores novas; alfa idêntico; círculo, rabicho e bordas intactos.", 3000, FL.FT, 18),
         rot("LIMITE GEOMÉTRICO: 'Disco' no corpo original = 37 colunas; o círculo nas linhas do texto deixa 29–35 → só translação horizontal NÃO cabe. Sem reduzir 'Disc', a única saída é descer o texto: "
             "a tinta encosta no último pixel opaco do círculo (margem 0) e o vão palavra–número cai de 2 linhas para 1.", 3000, FL.FB, 18)]
    ims = {}
    for d in "12":
        a, h = DV.textura(d)
        ims[d] = [("EN original 'Disc " + d + "'", sobre(a)), ("candidata ATUAL (V1, fonte 10,6)", sobre(np.array(Image.open(SAI / f"D{d}_sg_title_disc_V1_fonte_corpo10.6.png").convert("RGBA")))),
                  ("CORRIGIDA (V3, EN + o)", sobre(np.array(Image.open(SAI / f"D{d}_sg_title_disc_V3_Disc_original_mais_o_22nov.png").convert("RGBA"))))]
    for e in (1, 4, 12, 24):
        P.append(rot(f"{e}×", 200, FL.FB, 22))
        for d in "12":
            P.append(lado([pilha([rot(f"D{d} — {n}", max(380, 64 * e)), grade(z(im, e), e)], 2) for n, im in ims[d]], 30))
    # prova glifo a glifo (24×)
    P.append(rot("PROVA GLIFO A GLIFO (24×): EN original × V3 no lugar novo × diferença (preto = igual; vermelho = pixel diferente)", 3000, FL.FB, 22))
    for d in "12":
        a, _ = DV.textura(d); v = np.array(Image.open(SAI / f"D{d}_sg_title_disc_V3_Disc_original_mais_o_22nov.png").convert("RGBA")).astype(int)
        lin = []
        for g, (x0, x1) in list(DV.GLIFOS.items()) + [("número", (20, 40))]:
            if g == "número":
                ys, dy, dx = (17, 37), DV.DYN, 0
            else:
                ys, dy, dx = (6, 17), DV.DYW, DV.DX
            s = a[ys[0]:ys[1], x0:x1]; t = v[ys[0] + dy:ys[1] + dy, x0 + dx:x1 + dx]
            m = (s[..., :3] != DV.COR[d]).any(-1) & (s[..., 3] == 255)
            dif = np.zeros(s.shape[:2] + (3,), np.uint8); dif[m & (s != t).any(-1)] = (255, 0, 0)
            e = 24 if g != "número" else 12
            lin.append(pilha([rot(f"D{d} '{g}' EN · V3 · dif ({int((m & (s != t).any(-1)).sum())} px)", max(300, 3 * (x1 - x0) * e + 20)),
                              lado([grade(z(sobre(s), e), e), grade(z(sobre(t), e), e), grade(z(Image.fromarray(dif), e), e)], 6)], 2))
        P.append(lado(lin, 30))
    # mapa de classes
    P.append(rot("PIXELS ALTERADOS POR CLASSE (12×): azul = 'o' novo · amarelo = glifo original transladado · magenta = fundo liso restaurado (onde estava o texto) · cinza = inalterado", 3000, FL.FB, 22))
    mp = []
    for d in "12":
        a, _ = DV.textura(d); v = np.array(Image.open(SAI / f"D{d}_sg_title_disc_V3_Disc_original_mais_o_22nov.png").convert("RGBA")).astype(int)
        org = np.load(SAI / f"D{d}_V3_origem_pixels.npy"); dif = (a != v).any(-1)
        m = np.array(sobre(v)).astype(float) * 0.35 + 80; cl = np.zeros(dif.shape, int)
        for y, x, k in org:
            if dif[y, x]:
                cl[y, x] = 1 if k == 0 else 2
        cl[dif & (cl == 0)] = 3
        for k, c in ((1, (40, 120, 255)), (2, (255, 210, 0)), (3, (230, 0, 200))):
            m[cl == k] = c
        c = R[f"D{d}"]["por_classe"]
        mp.append(pilha([rot(f"D{d}: o {c['o_novo']} · transladados {c['glifo_transladado']} · fundo {c['fundo_restaurado']} · outros {c['outros']}", 768), grade(z(Image.fromarray(m.astype(np.uint8)), 12), 12)], 2))
    P.append(lado(mp, 40))
    o = FO / "DISCO_V3_EN_original_mais_o_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
