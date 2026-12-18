#!/usr/bin/env python3
"""ORN149 PODRE — pé tipográfico do P inspirado no pé do R de ROTTEN (EN) (03/12). Só o ícone principal; nada formalizado.
Base = podre_fumaca_pe_P_anexo22_03dez/ORN149_ornament_anexo22.png (sha256 bdb751b0…), a candidata mais recente.

Referência (R do ROTTEN, isolinha G = 128 do EN): a haste afina até ≈57,4 (y 37) e abre num pé à direita, 57,75 (y 38) → 58,0 (y 39),
com a base subindo para a direita (40,25 em x 56 → 39,0 em x 58): uma projeção lateral em cunha, curta, com o canto de baixo vivo.
Adaptação ao P (haste ≈3,6 px, mais larga que a do R): mesma lógica — a cintura de y 35,7–36,2 (≈57,2) fica; dali para baixo a borda
direita abre numa curva côncava contínua até a ponta em (58,42; 39,02), e a base sobe levemente até a ponta (39,36 → 39,2).
Sem gota, bulbo, escorrido ou filete: a ponta fica dentro da altura da base.

Técnica = a do anexo 22 (polígono 8×, gaussiana σ 1/8 px, limiar 0,5). Só muda a máscara do P em y ≥ 36,4 e x ≥ 55,5 (borda direita da
base da haste); a emenda em y 36,4 coincide com a curva anterior. Topo, bojo, contraforma, haste acima de y 36,4, borda esquerda e
base à esquerda de x 55,5 ficam idênticos. Contorno vermelho recalculado pelo mesmo compositor e aplicado só nos px em que a letra
mudou + 1 px; nesses px o vermelho nunca perde alfa. Paleta: só os px alterados, nas cores da base fora deles.
Saída: candidatas/d2/records/podre_pe_P_R_rotten_03dez/
  build/venv/bin/python podre_pe_P_R_rotten_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fumaca_pe_P_anexo22_03dez as A22  # noqa: E402

LE, DD = A22.LE, A22.DD
EP = LE.EP; LC, PP, FDR, X, MA, RC = EP.LC, EP.PP, EP.FDR, EP.X, EP.MA, EP.RC
REC, IF, K = A22.REC, A22.IF, A22.K
BASE = REC / "podre_fumaca_pe_P_anexo22_03dez/ORN149_ornament_anexo22.png"
SHA_BASE = "bdb751b0f1b87abcd9fc25d1d340403873af56b59fa70cf0732ddae8b52e6b35"
EN = Path("/home/mike/Documentos/Oreimo/build/imagens/disco2/en/image_ornament__ORN149.gim.png")
OUT = REC / "podre_pe_P_R_rotten_03dez"
ZONA = dict(y_min=36.4, x_min=55.5, x_max=59.8)
PE_R = [(53.5, 29.6), (53.5, 38.8), (53.55, 39.1), (53.7, 39.3), (54.0, 39.36),                          # haste esq. e base (= anexo 22)
        (57.6, 39.37), (58.05, 39.32), (58.34, 39.2), (58.42, 39.02),                                   # base subindo até a ponta
        (58.32, 38.8), (58.15, 38.5), (57.95, 38.15), (57.75, 37.7), (57.6, 37.2),                      # curva côncava do pé
        (57.45, 36.6), (57.24, 36.2), (57.22, 35.7), (57.36, 35.0), (57.52, 34.0), (57.66, 33.1),         # cintura (= anexo 22)
        (57.8, 32.0), (57.95, 31.1), (58.1, 30.6), (58.12, 29.6)]
TC = A22.TC


def pe_R(P8):
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    zona = (cy >= ZONA["y_min"]) & (cx >= ZONA["x_min"]) & (cx <= ZONA["x_max"])
    pts = np.array([[(x + 0.5) * K - 0.5, (y + 0.5) * K - 0.5] for x, y in PE_R], np.float32)
    pol = np.zeros(P8.shape, np.uint8); cv2.fillPoly(pol, [np.round(pts * 16).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5
    return np.where(zona, pol, P8), zona


def composicoes():
    """= A22.composicoes (variante B, pluma do R no P), com o P do anexo 22 ('antes') e com o pé novo"""
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    nR, compor, bgD, _, _ = EP.letras_e_compor()
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
    P_ant, _ = A22.pe_novo(nE["P"]); P_novo, zona8 = pe_R(P_ant)
    proibido = ndi.binary_dilation(pers | cranH, iterations=1); g = lambda c: 1 - (1 - c) ** X.GAMA_FUMACA
    res = {}
    for nome, Pm in (("antes", P_ant), ("novo", P_novo)):
        mx = dict(nE); mx["P"] = Pm; pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, _ = MA.suaviza_traços(bgD, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = g(PP.cabinhos_rampa(h_en, letras_en, pecas)); cabT = g(FDR.cabinho_T(h_en, letras_en, pecas))
        alvo0, cab0 = FDR.ALVO, dict(LC.CABINHOS)
        try:
            FDR.ALVO = ("D", "R", "P")
            LC.CABINHOS.clear(); LC.CABINHOS.update({"P": "R"}); plumaR = g(PP.cabinhos_rampa(h_en, letras_en, pecas))
            LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
            h, _, _ = FDR.h_composta(pecas, en, info, cab, np.maximum(cabT, plumaR))
        finally:
            FDR.ALVO = alvo0; LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
        x, hv, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        res[nome] = dict(x=x, h=hv, cl=cl, P8=Pm)
    return res, zona8, pers, cranH


def isolinha(img, x0, x1, ys):
    a = img.astype(float); w = a[..., 1] * a[..., 3] / 255; xs = np.arange(x0, x1, 0.125); r = {}
    for y in ys:
        v = ndi.map_coordinates(w, [np.full_like(xs, y), xs], order=1); m = v > 128
        r[str(y)] = [float(xs[m][0]), float(xs[m][-1])] if m.any() else None
    col = np.arange(30, 44, 0.125)
    for xc in (55.0, 56.0, 57.0, 57.5, 58.0, 58.5):
        v = ndi.map_coordinates(w, [col, np.full_like(col, xc)], order=1); m = v > 128
        r[f"base_x{xc}"] = float(col[m][-1]) if m.any() else None
    return r


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = A22.ld(BASE); mL = np.load(A22.MASC); Cc, J = mL["C"], mL["juncao"]
    comps, zona8, pers, cranH = LE.com_vermelho(composicoes)
    A, N = comps["antes"], comps["novo"]
    Y, Xg = np.mgrid[:128, :128]
    velho = RC.de_pm(A["x"]); novo = RC.de_pm(N["x"])
    mudouP = (A["P8"] != N["P8"]).reshape(128, K, 128, K).any((1, 3))
    reg = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ndi.binary_dilation(mudouP, np.ones((3, 3))) & ~(pers | cranH)
    assert not (reg & Cc).any() and not (reg & J).any()
    pN = A22.pmf(novo); aN = pN[..., 3] / 255; aF = np.maximum(aN, base[..., 3] / 255)
    rgbF = (pN[..., :3] + (aF - aN)[..., None] * np.array([239.0, 0, 0])) / np.maximum(aF, 1e-6)[..., None]
    alvo = base.copy(); alvo[reg] = np.dstack([rgbF, aF * 255]).round().clip(0, 255).astype(np.uint8)[reg]
    fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[reg], 256 - len(fixas))
    o = base.copy(); o[reg] = q
    # a quantização não pode baixar o alfa do contorno (ex.: 255 → 254): troca pela cor mais próxima da paleta com alfa suficiente
    pal0 = np.unique(o.reshape(-1, 4), axis=0); ppm = A22.pmf(pal0)
    for yy, xx in zip(*np.nonzero(reg & (o[..., 3] < alvo[..., 3]))):
        ok = pal0[:, 3] >= alvo[yy, xx, 3]; d = np.abs(ppm - A22.pmf(alvo[yy, xx][None])[0]).max(-1); d[~ok] = 1e9
        o[yy, xx] = pal0[int(np.argmin(d))]
    o[o[..., 3] == 0] = TC
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_pe_P_R.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    alt = (o != base).any(-1)

    def mapa(mk, c):
        im = np.zeros((128, 128, 4), np.uint8); im[..., 3] = 255; im[mk] = c + (255,); return im
    camadas = {"px_alterados_pe_P.png": mapa(alt, (60, 160, 255)), "mascara_regiao_pe_P.png": mapa(reg, (255, 255, 255)),
               "lettering_P_novo.png": RC.de_pm(np.concatenate([np.full(3, 255.) * N["cl"][..., None], N["cl"][..., None] * 255], -1))}
    for arq, im in camadas.items():
        q_ = OUT / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
    P8v = np.dstack([N["P8"] * 255] * 3).astype(np.uint8); P8v[A["P8"] & ~N["P8"]] = (255, 60, 60); P8v[N["P8"] & ~A["P8"]] = (60, 160, 255)
    q_ = OUT / "P_8x_pe.png"; Image.fromarray(P8v[24 * K:44 * K, 48 * K:64 * K]).save(q_); q_.chmod(0o444)
    np.savez_compressed(OUT / "mascaras.npz", regiao_pe=reg, P8_antes=A["P8"], P8_novo=N["P8"]); (OUT / "mascaras.npz").chmod(0o444)
    eP = np.abs(A22.pmf(o) - A22.pmf(alvo)).max(-1)[reg]
    letras_fora = (A["cl"] > 0) & ~reg
    pal = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
    ys = [35.0, 36.0, 37.0, 37.5, 38.0, 38.5, 39.0, 39.25]
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, referencia="EN ORN149, R de ROTTEN (haste x 54–59, y 30–40)",
               parametros=dict(ZONA=ZONA, PE_R=PE_R),
               pe_P=dict(px_alterados=int(alt.sum()), px_regiao=int(reg.sum()),
                         caixa=[int(Y[reg].min()), int(Y[reg].max()), int(Xg[reg].min()), int(Xg[reg].max())],
                         mascara_P_fora_da_zona_identica=bool(np.array_equal(N["P8"][~zona8], A["P8"][~zona8])),
                         area_8x=[int(A["P8"].sum()), int(N["P8"].sum())],
                         quantizacao=dict(medio=round(float(eP.mean()), 2), max=round(float(eP.max()), 1)),
                         alfa_nunca_cai=bool((o[..., 3][reg] >= base[..., 3][reg]).all())),
               isolinha_G128=dict(R_EN=isolinha(A22.ld(EN), 54, 61, [y + 1 for y in ys]), P_antes=isolinha(base, 53, 60, ys), P_novo=isolinha(o, 53, 60, ys)),
               paleta=dict(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), cores=int(len(pal)), paleta_ate_256=bool(len(pal) <= 256)),
               fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()), letras_fora_do_pe_identicas=bool((o[letras_fora] == base[letras_fora]).all()),
               copia_EN_intacta=bool((o[Cc] == base[Cc]).all()), juncao_intacta=bool((o[J] == base[J]).all()),
               personagem_e_caveira_intactas=bool((o[pers | cranH] == base[pers | cranH]).all()),
               dimensoes=list(o.shape[:2]), transparentes=int((o[..., 3] == 0).sum()),
               cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
               ciclo_gim=EP.BE.ciclo_gim(p),
               hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
