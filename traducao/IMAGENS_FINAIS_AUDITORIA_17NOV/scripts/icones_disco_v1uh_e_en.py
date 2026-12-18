#!/usr/bin/env python3
"""Última tentativa (22/11, 4ª rodada) — círculos pequenos dos 6 ícones 144×80.
(1) V1UH = V1U + retoque mínimo no extremo esquerdo do D: o pixel do canto superior esquerdo do D (matriz [0,0], cobertura 0,90) vira cor
    do círculo — o mesmo retoque nos 6 (matriz única). Posição, linhas, separação do número = V1U. Objetivo: 1 px livre HORIZONTAL entre o
    D e a borda esquerda em todas as linhas do D.
(2) EN = alternativa "Disc" original: o círculo do original (JP, que tem "Disc 1/2" em inglês) restaurado pixel a pixel (máscara do
    círculo dilatada 1 px, dentro da janela do círculo) sobre o ícone PT aprovado (legendas PT e resto intactos).
Saídas: candidatas/_ICONES_DISCO_V1UH/, candidatas/_ICONES_DISC_EN_ORIGINAL/ (candidatas; nada aprovado)."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
sys.path.insert(0, str(Path(__file__).parent))
import icones_disco_v1_unificado as U  # noqa: E402

S_H = U.OUT / "candidatas/_ICONES_DISCO_V1UH"; S_E = U.OUT / "candidatas/_ICONES_DISC_EN_ORIGINAL"


def salvar(p, o):
    if p.exists():
        assert np.array_equal(np.array(Image.open(p).convert("RGB")), o), p
    else:
        Image.fromarray(o, "RGB").save(p)
    return dict(arquivo=str(p.relative_to(U.OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest())


def main():
    S_H.mkdir(exist_ok=True); S_E.mkdir(exist_ok=True); occ = U.ocorrencias(); R, M, _ = U.matriz(False)
    v1u = json.load(open(U.SAI / "v1u.json"))["icones"]; res = dict(V1UH={}, EN={})
    MH = M.copy(); MH[0, 0] = 0.0
    for k in occ:
        info = R[k]; cc = np.array(info["cor_circulo"], float); disco, inter, cx, cy = U.geom(k, occ)
        base = np.array(Image.open(U.OUT / v1u[k]["arquivo"]).convert("RGB")); x0, y0 = v1u[k]["palavra"]["x"][0], v1u[k]["palavra"]["y"][0]
        o = base.copy(); o[y0, x0] = np.round(cc).astype(np.uint8)
        wb = U.cob(o.astype(float), cc); W = np.zeros(wb.shape); W[y0:y0 + 3, x0:x0 + 10] = MH; t = W > 0.1
        # distância horizontal: por linha, pixels de interior sem tinta entre a 1ª tinta do D e o 1º pixel fora do interior à esquerda
        hor = {}
        for r in range(3):
            xs = np.where(t[y0 + r, x0:x0 + 2])[0]
            if len(xs):
                xi = x0 + xs[0]; xb = max(x for x in range(xi) if not inter[y0 + r, x]); hor[int(y0 + r)] = int(xi - xb - 1)
        dir_ = {}
        for r in range(3):
            xs = np.where(t[y0 + r])[0]; xf = xs.max(); xb = min(x for x in range(xf + 1, 144) if not inter[y0 + r, x]) if (~inter[y0 + r, xf + 1:]).any() else 99
            dir_[int(y0 + r)] = int(xb - xf - 1)
        ntop = v1u[k]["topo_numero"]; dif = (o.astype(int) != base.astype(int)).any(-1)
        res["V1UH"][k] = dict(salvar(S_H / f"{k}_Disco_V1UH_22nov.png", o), palavra=v1u[k]["palavra"], px_livres_D_a_borda_esq_por_linha=hor,
                              px_livres_o_a_borda_dir_por_linha=dir_, linhas_livres_ate_numero=ntop - (y0 + 3), px_alterados_vs_V1U=int(dif.sum()))
        # EN original
        d, rec, bp, jp_p, jan, de = occ[k]; jp = np.array(Image.open(jp_p).convert("RGB")); v1 = np.array(Image.open(U.FIN / f"{k}_FINAL_APROVADO_22nov.png").convert("RGB"))
        m = binary_dilation(disco, iterations=1); jw = np.zeros_like(m); jw[jan[1]:jan[3], jan[0]:jan[2]] = True; m &= jw
        e = v1.copy(); e[m] = jp[m]; de_ = (e.astype(int) != v1.astype(int)).any(-1)
        res["EN"][k] = dict(salvar(S_E / f"{k}_Disc_EN_original_22nov.png", e), px_restaurados=int(de_.sum()), mascara_px=int(m.sum()),
                            circulo_igual_ao_original=bool(np.array_equal(e[m], jp[m])), fora_do_circulo_igual_V1=bool(np.array_equal(e[~m], v1[~m])))
        print(k, "H", hor, "dir", dir_, "num", ntop - (y0 + 3), "| EN", res["EN"][k]["px_restaurados"], res["EN"][k]["circulo_igual_ao_original"], res["EN"][k]["fora_do_circulo_igual_V1"])
    json.dump(res, open(S_H / "v1uh_e_en.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
