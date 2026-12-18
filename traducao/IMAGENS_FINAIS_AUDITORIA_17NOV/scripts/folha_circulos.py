#!/usr/bin/env python3
"""FOLHAS (22/11) — círculos 'Disc' → 'Disco' (regra do Mike: MENOR e DENTRO da área do 'Disc' original, mesma base e eixo). Só leitura.
A) por ocorrência: original · variante 1 · variante 2, círculo isolado a 1×, 4×, 12×, 24× + sobreposição das áreas (12×) + medidas
B) ícones completos (1× e 4×) e PIC1 original × candidato (1×); selos EN × V4 (referência, aprovados)
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import disco_en_o as DV  # noqa: E402
import circulos_disco as CD  # noqa: E402
from folha_disco_v3 import sobre  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; S = OUT / "candidatas/_DISCO_CIRCULOS"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def sobrepor(img, bx, e, bb_o, bb_n):
    im = grade(z(img, bx, e), e); d = ImageDraw.Draw(im)
    for (x0, x1, y0, y1), c, w in ((bb_o, (230, 0, 0), 3), (bb_n, (0, 90, 255), 2)):
        d.rectangle([(x0 - bx[0]) * e, (y0 - bx[1]) * e, (x1 + 1 - bx[0]) * e - 1, (y1 + 1 - bx[1]) * e - 1], outline=c, width=w)
    return im


def main():
    R = json.load(open(S / "circulos.json"))
    base = {f"{d}_{rec}": Image.open(bp).convert("RGB") for d, rec, bp, jp, jan, dest in CD.OCORR}
    def caixa(k):
        c = R[k]["circulo"]; r = c["raio"] + 1.0; W, H = base[k].size
        return (max(0, int(c["cx"] - r) - 1), max(0, int(c["cy"] - r) - 1), min(W, int(np.ceil(c["cx"] + r)) + 1), min(H, int(np.ceil(c["cy"] + r)) + 1))
    P = [rot("CÍRCULOS 'Disc' → 'Disco' — regra: 'Disco' MENOR e DENTRO da área ocupada por 'Disc' no original (mesma base, mesmo eixo, número intacto) · candidatas, nada aprovado", 4600, FL.FB, 24),
         rot("o 'Disc' pequeno é o 'Disc' do selo EN reduzido (ajuste por correlação); 'Disco' = o mesmo contorno + o 'o' da V4, reduzido até caber na caixa da tinta do 'Disc' "
             "(vermelho = área do 'Disc' original · azul = área do 'Disco'). Variante 1 = maior escala que cabe · variante 2 = 1 px de folga na largura. Margens = px até a borda interna do círculo.", 4600, FL.FT, 18)]
    for k, info in R.items():
        bimg = base[k]; bx = caixa(k); vs = info["variantes"]; o = info["tinta_Disc_original"]; bb_o = (o["x"][0], o["x"][1], o["y"][0], o["y"][1])
        P.append(rot(f"{k} — {info['destinos']} · ajuste: correlação {info['ajuste_Disc_EN']['correlacao']}, escala {info['ajuste_Disc_EN']['escala']} · "
                     f"'Disc' original: x {o['x']} y {o['y']} (largura {o['largura']}), margens esq/dir {info['margens_Disc_original']['esq']}/{info['margens_Disc_original']['dir']}", 4600, FL.FB, 17))
        P.append(rot("   " + " · ".join(f"variante {v}: escala {x['escala']} (−{x['reducao_vs_Disc_pct']} % do 'Disc'), tinta x {x['tinta']['x']} y {x['tinta']['y']} (largura {x['tinta']['largura']}), "
                                         f"margens {x['margens']['esq']}/{x['margens']['dir']}, DENTRO da área do 'Disc': {'SIM' if x['dentro_da_area_do_Disc'] else 'NÃO'}, "
                                         f"{x['px_alterados']} px alterados, fora do círculo {x['fora_do_circulo']}" for v, x in vs.items()), 4600, FL.FT, 16))
        ims = [("original 'Disc'", bimg, bb_o)] + [(f"'Disco' {v}", Image.open(S / x["arquivo"]).convert("RGB"), (x["tinta"]["x"][0], x["tinta"]["x"][1], x["tinta"]["y"][0], x["tinta"]["y"][1])) for v, x in vs.items()]
        linha = []
        for e in (1, 4, 12, 24):
            linha.append(lado([pilha([rot(f"{n} {e}×", max(120, (bx[2] - bx[0]) * e)), grade(z(im, bx, e), e)], 2) for n, im, _ in ims], 8))
        ov = lado([pilha([rot(f"{n}: áreas (12×)", max(160, (bx[2] - bx[0]) * 12)), sobrepor(im, bx, 12, bb_o, bb)], 2) for n, im, bb in ims], 8)
        P.append(lado(linha[:3] + [ov], 40)); P.append(linha[3])
    FA = FO / "CIRCULOS_DISCO_A_circulos_22nov.png"; pilha(P, 10).save(FA)
    # B
    P = [rot("ÍCONES COMPLETOS em resolução nativa (1×) e 4× com o círculo 'Disco' (variante 1) · PIC1 original × candidato (1×) · selos EN × V4 (aprovados, referência)", 4000, FL.FB, 22)]
    for e in (1, 4):
        P.append(rot(f"{e}×", 200, FL.FB, 20))
        for d in ("D1", "D2"):
            q = []
            for rec in ("raiz_ICON0", "INSDIR_ICON0", "save_ICON0"):
                k = f"{d}_{rec}"; q.append(pilha([rot(f"{k} original", max(260, 144 * e)), z(base[k], (0, 0, 144, 80), e)], 2))
                v = "1" if "1" in R[k]["variantes"] else list(R[k]["variantes"])[0]
                q.append(pilha([rot(f"{k} 'Disco' {v}", max(260, 144 * e)), z(Image.open(S / R[k]["variantes"][v]["arquivo"]).convert("RGB"), (0, 0, 144, 80), e)], 2))
            P.append(lado(q, 16))
    for d in ("D1", "D2"):
        k = f"{d}_PIC1"; v = "1" if "1" in R[k]["variantes"] else list(R[k]["variantes"])[0]
        P.append(rot(f"{k}: candidato PT atual (créditos) × com 'Disco' {v} (1×)", 1200, FL.FB, 18))
        P.append(lado([base[k], Image.open(S / R[k]["variantes"][v]["arquivo"]).convert("RGB")], 20))
    q = []
    for d in "12":
        a, _ = DV.textura(d); v = np.array(Image.open(OUT / f"candidatas/_DISCO/D{d}_sg_title_disc_PT_APROVADA_22nov.png").convert("RGBA"))
        q += [pilha([rot(f"selo D{d} EN 4×", 260), z(sobre(a), (0, 0, 64, 48), 4)], 2), pilha([rot(f"selo D{d} V4 4× (aprovada)", 260), z(sobre(v), (0, 0, 64, 48), 4)], 2)]
    P.append(lado(q, 20))
    FB = FO / "CIRCULOS_DISCO_B_icones_PIC1_22nov.png"; pilha(P, 10).save(FB)
    print(FA, Image.open(FA).size); print(FB, Image.open(FB).size)


if __name__ == "__main__":
    main()
