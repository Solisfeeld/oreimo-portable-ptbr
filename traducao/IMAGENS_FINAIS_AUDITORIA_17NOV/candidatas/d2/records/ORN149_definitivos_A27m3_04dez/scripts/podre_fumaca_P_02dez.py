#!/usr/bin/env python3
"""ORN149 PODRE — refino: brilho vermelho do vórtice recolhido ao círculo azul + perna do P (02/12, pedido do Mike).
Base = PT corrigida (podre_refino_vortice_02dez): mesmas camadas e letras; mudam só:
  1. "Fumaça" de diâmetro maior = brilho vermelho DIFUSO do centro do vórtice na arte (subia até atrás de P/O/D). Anexo 11
     (referencias_mike/ORN149_ref_fumaca_circulo_anexo11_02dez.webp = a arte definitiva 1:1, recortada a partir de (12, 58), com o limite em azul):
     círculo no ícone com centro (63,7; 66,3) e raio 26 px. O fundo é separado em brilho g (nível mínimo local entre as faixas, disco de 4 px,
     suavizado σ 2) e faixas s (a = 1 − (1 − s)(1 − g)); fora do círculo o brilho é retirado (peso 1 até 4 px antes da borda, 0 na borda azul)
     e as faixas ficam; onde a arte é vermelho saturado sem vãos (cunha entre a cabeça e o topo do círculo, atrás de P/O/D) as faixas continuam
     pela direção dos braços da espiral, de fora para dentro (linha de fluxo da orientação local até a primeira faixa nítida; copia-se o PERFIL da faixa — vão → 0, faixa → pico —,
     interpolado, para os vãos ficarem fundos como nas faixas vizinhas); a aura fina colada
     à silhueta da personagem (até 4 px) é mantida, como no JP. Só px vermelhos do vórtice mudam.
     A fumaça das letras (plumas do ROTTEN) não muda.
  2. P: acréscimos do retoque do anexo 12 (referencias_mike/ORN149_ref_P_perna_anexo12_02dez.png, recorte suavizado ×3 do ícone; origem
     (118, 15) na grade 3×): branco por limiar na grade 3× reduzido para 1×, comparado com a PT atual reamostrada do mesmo jeito; só os
     ACRÉSCIMOS (lado esquerdo da perna, linhas 23–29; fim da perna, linhas 38–39) entram, suavizados (σ 0,5).
Tudo o mais (O, D, R, E, cabelo, letras, borda/fumaça das letras, vórtice dentro do círculo) igual à PT corrigida.
Saída: candidatas/d2/records/podre_fumaca_P_02dez/ (ORN149_ornament_fumaca_P.png, fundo_limpo.png, lettering_isolado.png,
       contorno_fumaca_visivel.png, medidas.json)
  build/venv/bin/python podre_fumaca_P_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_refino_vortice_02dez as RV  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; REF = IF / "referencias_mike"; ANEXO12 = REF / "ORN149_ref_P_perna_anexo12_02dez.png"; ORIG12 = (118, 15)
OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_fumaca_P_02dez")); ATUAL = M.C / "podre_refino_vortice_02dez/ORN149_ornament_refino.png"
CIRCULO = (63.67, 66.3, 26.0); YY, XX = np.mgrid[0:128, 0:128]


def contem_brilho(bg, pers):
    cx, cy, R = CIRCULO; r = np.hypot(XX - cx, YY - cy)
    a = bg[..., 3] / 255; verm = (bg[..., 0] - np.maximum(bg[..., 1], bg[..., 2])) > 100
    disco = (lambda yy, xx: (xx ** 2 + yy ** 2) <= 16)(*np.mgrid[-4:5, -4:5])
    g = np.clip(ndi.gaussian_filter(ndi.grey_erosion(np.where(verm, a, 1.0), footprint=disco), 2.0), 0, 0.9)
    s = np.clip(1 - (1 - a) / np.maximum(1 - g, 0.1), 0, 1)
    # zona SATURADA fora do círculo (vermelho sem vãos): as faixas continuam pela direção dos braços da espiral, de fora para dentro
    con = ndi.maximum_filter(a, 5) - ndi.minimum_filter(a, 5); longe_pers = ~ndi.binary_dilation(pers, iterations=2)
    sat = verm & (a > 0.8) & (con < 0.25) & (r > R - 4) & longe_pers
    sat = ndi.binary_dilation(sat, iterations=1) & verm & longe_pers & (r > R - 4)
    conhecido = verm & ~sat & longe_pers & (con >= 0.25)
    gx = ndi.sobel(a, 1); gy = ndi.sobel(a, 0); kw = conhecido.astype(float)
    Jxx = ndi.gaussian_filter(gx * gx * kw, 1.5); Jyy = ndi.gaussian_filter(gy * gy * kw, 1.5); Jxy = ndi.gaussian_filter(gx * gy * kw, 1.5)
    for _ in range(6):                                                                      # estende a orientação para dentro da zona
        n = ndi.gaussian_filter(kw, 3.0) + 1e-6
        Jxx = np.where(sat, ndi.gaussian_filter(Jxx, 3.0) / n, Jxx); Jyy = np.where(sat, ndi.gaussian_filter(Jyy, 3.0) / n, Jyy); Jxy = np.where(sat, ndi.gaussian_filter(Jxy, 3.0) / n, Jxy)
    th = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy) + np.pi / 2                                    # direção das faixas
    vx, vy = np.cos(th), np.sin(th); sg = np.sign(vx * (XX - cx) + vy * (YY - cy)); sg[sg == 0] = 1; vx, vy = vx * sg, vy * sg
    forte = conhecido & (con >= 0.4)
    mn, mx = ndi.minimum_filter(a, 5), ndi.maximum_filter(a, 5)
    perfil = np.clip((a - mn) / np.maximum(mx - mn, 0.05), 0, 1) * mx                          # perfil da faixa: vão → 0, faixa → pico
    ss = s.copy()
    for (y, x) in zip(*np.where(sat)):
        px, py = float(x), float(y)
        for _ in range(80):
            xi, yi = int(round(px)), int(round(py))
            if not (0 <= xi < 128 and 0 <= yi < 128):
                break
            if forte[yi, xi]:
                ss[y, x] = ndi.map_coordinates(perfil, [[py], [px]], order=1)[0]; break
            px += 0.5 * vx[yi, xi]; py += 0.5 * vy[yi, xi]
    ss = np.where(sat, ndi.gaussian_filter(np.where(sat, ss, s), 0.6), ss)                 # tira o pontilhado da amostragem
    s = np.where(sat, ss, s)
    w = np.clip((R - r) / 4.0, 0, 1)                                                        # 1 até 4 px antes da borda azul, 0 na borda
    w_aura = np.clip((4.0 - ndi.distance_transform_edt(~pers)) / 2.0, 0, 1)
    an = 1 - (1 - s) * (1 - g * np.maximum(w, w_aura))
    an = np.where(verm, np.minimum(an, a), a)                                               # nunca acrescenta
    B = bg.astype(float).copy(); B[..., 3] = an * 255
    return B, dict(g=g, mudou=verm & (an < a - 1e-3), saturada=sat)


def acrescimo_P(cP):
    B = FD.ler_rgb(ANEXO12); at = np.array(Image.open(ATUAL).convert("RGBA")).astype(np.float32)
    ov = at[..., :3] * at[..., 3:] / 255 + 40 * (1 - at[..., 3:] / 255)
    x0, y0 = ORIG12; big = cv2.resize(ov, None, fx=3, fy=3, interpolation=cv2.INTER_LINEAR)[y0:y0 + B.shape[0], x0:x0 + B.shape[1]]
    def cob(img3):
        m = (img3.min(-1) > 175).astype(float); out = np.zeros((128, 128))
        for i in range(128):
            for j in range(128):
                yy, xx = 3 * i - y0, 3 * j - x0
                if 0 <= yy and yy + 3 <= m.shape[0] and 0 <= xx and xx + 3 <= m.shape[1]:
                    out[i, j] = m[yy:yy + 3, xx:xx + 3].mean()
        return out
    d = np.clip(cob(B) - cob(big), 0, 1); jan = (XX >= 50) & (XX <= 58) & (YY >= 20) & (YY <= 41)
    d = ndi.gaussian_filter(np.where(jan, d, 0), 0.5)
    return np.clip(cP + d, 0, 1).astype(np.float32), d


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    C = FD.fundo_128(); bg, fi = RV.fundo_rgba(C, jp, en, info)
    bg, ponta, faixa, cab_orig = PO.cabelo(bg, jp, en)
    pers = (fi["personagem"] & ~ponta & ~faixa) | (faixa & cab_orig)
    bg0 = bg.copy(); bg, cb = contem_brilho(bg, pers)
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas["P"] = RV.topo_P(PO.haste_P(pecas["P"])); pecas["O"] = PO.desloca(pecas["O"], *PO.DESLOC_O)
    pecas["P"], dP = acrescimo_P(pecas["P"])
    D, qs, tab, rt = FD.quantis_en(en, info); h = FD.camada_vermelha(pecas, D, qs, tab, concavidades=False); h = RV.espacos_confinados(h, pecas)
    livre = ~(pers | ndi.binary_dilation(fi["cranio"], iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pm(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    q, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = q
    hv = h * (1 - cl)
    camadas = {"ORN149_ornament_fumaca_P.png": o, "fundo_limpo.png": RC.de_pm(pm(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    cx, cy, R = CIRCULO; rr = np.hypot(XX - cx, YY - cy)
    verm0 = (bg0[..., 0] - np.maximum(bg0[..., 1], bg0[..., 2])) > 100
    fora = (rr > R) & verm0 & ~ndi.binary_dilation(pers, iterations=4)
    at = np.array(Image.open(ATUAL).convert("RGBA")).astype(float)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a, b: round(float(ndi.distance_transform_edt(~mk[a])[mk[b]].min()), 2)
    res = dict(base=str(ATUAL.relative_to(IF)), anexo11=str((REF / "ORN149_ref_fumaca_circulo_anexo11_02dez.webp").relative_to(IF)), anexo12=str(ANEXO12.relative_to(IF)),
               circulo_icone=CIRCULO, letras=len(ids), folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               brilho_fora_do_circulo=dict(alfa_medio_antes=round(float(bg0[..., 3][fora].mean()), 1), alfa_medio_depois=round(float(bg[..., 3][fora].mean()), 1),
                                            brilho_g_medio=round(float(cb["g"][fora].mean()), 2), px=int(fora.sum())),
               brilho_dentro_do_circulo_alfa_max_dif=round(float(np.abs(bg[..., 3] - bg0[..., 3])[rr <= R - 4].max()), 1),
               P_acrescimo=dict(px=int((dP > 0.02).sum()), max=round(float(dP.max()), 2)),
               transparentes=dict(nova=int((o[..., 3] == 0).sum()), atual=int((at[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_fumaca_P.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
