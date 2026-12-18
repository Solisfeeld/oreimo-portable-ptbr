#!/usr/bin/env python3
"""CONFERÊNCIA FINAL (22/11) do PIC1 PT atual (créditos 'Tradução brasileira de fã / por Solisfeeld' + círculo 'Disco' variante 1), D1 e D2.
Só leitura: nenhum arquivo é alterado. JP · EN · PT atual em 1×, 2× (4× em arquivo à parte); ampliações dos créditos e do círculo;
comparação com a tela de informações (first.dat logo/tt_cesa.gim: JP · EN · PT candidata); medidas (posição, margens, cor, corte).
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; FO = OUT / "folhas"; CI = OUT / "candidatas/_DISCO_CIRCULOS"
PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
JP = {"D1": "079e57953937bd55b90571fe9fd52107", "D2": "8c6c132db2fddb162245fc8ecb998590"}
EN = {"D1": "9c79d505758f54d78e94e39819bf871e", "D2": "87971fa96efdbca3fa9ac5c0c01b3ec3"}
CESA = {"JP": "10423b7ea86ac542bbf40df9644fbc5b", "EN_D1": "10423b7ea86ac542bbf40df9644fbc5b", "EN_D2": "f544616f898330170ae5fe677b9098f6"}


def creditos(img, jp):
    """tinta dos créditos = pixels ≠ JP no canto superior esquerdo (x < 240, y < 60)"""
    a = np.array(img).astype(int); j = np.array(jp).astype(int); d = (a != j).any(-1); d[60:] = False; d[:, 240:] = False
    ys, xs = np.where(d)
    if not len(xs):
        return None
    forte = d & (np.abs(a - j).max(-1) > 60)
    cor = tuple(int(v) for v in np.median(a[forte], 0)) if forte.any() else None
    linhas = [int(y) for y in range(ys.min(), ys.max() + 1) if d[y].any()]
    return dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())], margem_esq=int(xs.min()), margem_topo=int(ys.min()),
                cor_mediana_tinta_forte=cor, px=int(d.sum()), toca_borda=bool(xs.min() == 0 or ys.min() == 0), linhas_com_tinta=len(linhas))


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (0, 0, 0, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    R = json.load(open(CI / "circulos.json")); med = {}; saidas = []
    cesa = [("aviso JP", sobre(PX / f"{CESA['JP']}.png")), None, ("aviso PT (candidata)", sobre(OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"))]
    for d in ("D1", "D2"):
        jp = Image.open(PX / f"{JP[d]}.png").convert("RGB"); en = Image.open(PX / f"{EN[d]}.png").convert("RGB")
        pt_arq = CI / R[f"{d}_PIC1"]["variantes"]["1"]["arquivo"]; pt = Image.open(pt_arq).convert("RGB")
        ims = [("JP original", jp), ("EN original", en), ("PT atual (créditos + círculo 'Disco' v1)", pt)]
        m_en, m_pt = creditos(en, jp), creditos(pt, jp)
        dif = (np.array(pt).astype(int) != np.array(jp).astype(int)).any(-1); c = R[f"{d}_PIC1"]["circulo"]
        Y, X = np.mgrid[0:272, 0:480]; circ = ((X + 0.5 - c["cx"]) ** 2 + (Y + 0.5 - c["cy"]) ** 2) <= (c["raio"] + 0.5) ** 2
        cred = np.zeros_like(dif); cred[:60, :240] = True
        med[d] = dict(arquivo=str(pt_arq.relative_to(OUT)), creditos_EN=m_en, creditos_PT=m_pt, px_diferentes_do_JP=int(dif.sum()),
                      px_fora_de_creditos_e_circulo=int((dif & ~cred & ~circ).sum()))
        P = [rot(f"{d} — PIC1: CONFERÊNCIA FINAL (nada alterado) · PT atual = créditos 'Tradução brasileira de fã / por Solisfeeld' + círculo 'Disco {d[1]}' (variante 1, aprovada)", 3000, FL.FB, 24)]
        P.append(rot("1×", 200, FL.FB, 22)); P.append(lado([pilha([rot(n, 480), im], 2) for n, im in ims], 20))
        P.append(rot("2×", 200, FL.FB, 22)); P.append(lado([pilha([rot(n, 960), z(im, (0, 0, 480, 272), 2)], 2) for n, im in ims], 20))
        P.append(rot("CRÉDITOS (x 0–180, y 0–48), 8× — EN × PT", 3000, FL.FB, 22))
        P.append(lado([pilha([rot(n, 1440), z(im, (0, 0, 180, 48), 8)], 2) for n, im in ims[1:]], 20))
        r = c["raio"] + 1; bc = (int(c["cx"] - r) - 1, int(c["cy"] - r) - 1, int(np.ceil(c["cx"] + r)) + 1, min(272, int(np.ceil(c["cy"] + r)) + 1))
        P.append(rot("CÍRCULO 8× — JP × EN × PT", 1500, FL.FB, 22)); P.append(lado([pilha([rot(n, 300), z(im, bc, 8)], 2) for n, im in ims], 20))
        cs = [cesa[0], ("aviso EN" + (" (= JP no D1)" if d == "D1" else ""), sobre(PX / f"{CESA['EN_' + d]}.png")), cesa[2]]
        P.append(rot("TELA DE INFORMAÇÕES (first.dat logo/tt_cesa.gim) — JP · EN · PT, 1× · a PT credita 'tradução de fã … realizada pela equipe Solisfeeld' + site", 3000, FL.FB, 22))
        P.append(lado([pilha([rot(n, 512), im], 2) for n, im in cs], 20))
        P.append(rot("aviso PT — trecho dos créditos e do site, 3×", 1600, FL.FB, 18)); P.append(z(cs[2][1], (40, 50, 470, 140), 3))
        P.append(rot(f"medidas — créditos EN: x {m_en['x']} y {m_en['y']} (margens {m_en['margem_esq']}/{m_en['margem_topo']}, cor {m_en['cor_mediana_tinta_forte']}) · "
                     f"PT: x {m_pt['x']} y {m_pt['y']} (margens {m_pt['margem_esq']}/{m_pt['margem_topo']}, cor {m_pt['cor_mediana_tinta_forte']}), toca a borda: {m_pt['toca_borda']} · "
                     f"px ≠ JP {med[d]['px_diferentes_do_JP']} (fora dos créditos e do círculo: {med[d]['px_fora_de_creditos_e_circulo']})", 3000, FL.FT, 18))
        o = FO / f"PIC1_{d}_conferencia_final_22nov.png"; pilha(P, 12).save(o); saidas.append(o)
        o4 = FO / f"PIC1_{d}_conferencia_final_4x_22nov.png"; pilha([pilha([rot(n, 1920, FL.FB, 30), z(im, (0, 0, 480, 272), 4)], 2) for n, im in ims], 24).save(o4); saidas.append(o4)
    json.dump(med, open(FO / "PIC1_conferencia_final_medidas_22nov.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(med, ensure_ascii=False, indent=1))
    for o in saidas:
        print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
