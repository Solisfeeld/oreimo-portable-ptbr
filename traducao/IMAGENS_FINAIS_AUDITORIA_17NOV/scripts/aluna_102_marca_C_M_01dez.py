#!/usr/bin/env python3
"""ORN102 — CANDIDATA C com o "M" corrigido (01/12, pedido do Mike): na C, o "M" da Saira ExtraCondensed (wdth 50) tem o "V" interno em fenda
estreita e funda (~3/4 da altura) e os vãos laterais em frestas; no "M" de MIDDLE do EN o "V" desce até ~metade da altura e os vãos laterais
abrem em ~43%. Correção SÓ do "M": o "M" do modelo do EN (Saira wdth 110 / peso 836) redimensionado para a MESMA caixa de tinta do "M" atual
(mesmo x inicial e final, mesma versal, mesma linha de base) — demais letras, comprimento da palavra, altura, posição, cor e opacidade
idênticos à C; composição como na C; P8: a C é a base — só os px em que a composição muda (o M) são requantizados na paleta da C
(rascunho _RASCUNHO_..._C_M_caixa_avanco: usava a caixa de AVANÇO do glifo (getbbox), 1,7 px mais larga que a tinta → M mais largo e vãos
A–M/M–E menores; e requantizava a partir da aprovada, mexendo em px de outras letras).
Saída: candidatas/d2/records/aluna_en/linha_unica_C_M_01dez/
  build/venv/bin/python aluna_102_marca_C_M_01dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_102_marca_C_01dez as C0  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; OUT = N / "linha_unica_C_M_01dez"; K = C0.K; PAL = C0.PAL


def parametros_C():
    md = json.load(open(N / "linha_unica_C_01dez/medidas.json")); c = md["comparacao"]["C FUNDAMENTAL"]
    cap = c["versal_px"]; w = C0.largura(cap); return cap, 64.0 - w / 2, md["topo"], C0.track(cap)


def glifo_EN_M(larg_k, cap_k):
    """M do modelo do EN, só a tinta, redimensionado para (larg_k × cap_k) px de alta-res"""
    a, l, r, base = M.tinta("M", C0.EN["wd"], C0.EN["wg"], 60.0, 0, k=K)
    g = a[base - int(round(60.0 * K)):base, l:r].astype(np.float32) / 255
    return cv2.resize(g, (larg_k, cap_k), interpolation=cv2.INTER_AREA)


def linha_alta(cap, tr, corrigir):
    """linha FUNDAMENTAL em alta-res (antes da compressão SX) + caixa de tinta do M (x0, x1, y0, y1) na tela"""
    f = M.fonte(C0.WD, C0.WG, cap, K); W = 256 * K; H = int(cap * 2.0 * K); base = int(round(cap * 1.4 * K))
    from PIL import ImageDraw
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im); x = cap * K; caixa = None
    for ch in PAL:
        if ch == "M":
            so = Image.new("L", (W, H), 0); ImageDraw.Draw(so).text((x, base), ch, font=f, anchor="ls", fill=255)   # tinta REAL do M
            cs = np.where(np.array(so).max(0) > 0)[0]; caixa = (int(cs.min()), int(cs.max()) + 1, base - int(round(cap * K)), base)
            if not corrigir:
                d.text((x, base), ch, font=f, anchor="ls", fill=255)
        else:
            d.text((x, base), ch, font=f, anchor="ls", fill=255)
        x += f.getlength(ch) + tr * K
    a = np.array(im).astype(np.float32) / 255
    if corrigir:
        x0, x1, y0, y1 = caixa; a[y0:y1, x0:x1] = np.maximum(a[y0:y1, x0:x1], glifo_EN_M(x1 - x0, y1 - y0))
    return a, caixa, base


def camada(cap, x_esq, ytop, tr, corrigir):
    a, caixa, base = linha_alta(cap, tr, corrigir)
    cols = np.where(a.max(0) > 0)[0]; l = cols.min()
    T = np.zeros((128 * K, 256 * K), np.float32); dy = int(round(ytop * K)) - (base - int(round(cap * K)))
    T[dy:dy + a.shape[0], :a.shape[1] - l] = a[:, l:]                    # = tela de C0.marca_larga (tinta em x = 0, largura 256·K)
    T = cv2.resize(T, (int(round(T.shape[1] * C0.SX)), T.shape[0]), interpolation=cv2.INTER_AREA)
    Mk = np.zeros((128 * K, 128 * K), np.float32); dx = int(round(x_esq * K)); w = min(T.shape[1], 128 * K - dx)
    assert (T[:, w:] < 1e-6).all(); Mk[:, dx:dx + w] = T[:, :w]
    cx = ((caixa[0] - l) * C0.SX + dx) / K, ((caixa[1] - l) * C0.SX + dx) / K
    return M.reduz(Mk, K), Mk, (cx[0], cx[1], dy / K + (caixa[2]) / K, dy / K + caixa[3] / K)


def medir_M(b, cap_px, escala):
    """b = máscara binária alta-res só do M (versal inteira); escala = px de textura por px de b (horizontal, vertical)"""
    sx, sy = escala; Hh, Ww = b.shape; r = lambda y: b[int(y * Hh)]
    def runs(row):
        xs = np.flatnonzero(np.diff(np.r_[0, row.astype(int), 0])); return list(zip(xs[::2], xs[1::2]))
    topo = runs(r(0.03)); notch = (topo[0][1], topo[1][0]) if len(topo) >= 2 else None
    cen = Ww // 2; col = b[:, cen - 1:cen + 2].any(1); prof = (np.argmax(col) if notch else 0) / Hh
    lado = next((y / Hh for y in range(Hh) if len(runs(b[y])) >= 3), None)
    pe = runs(r(0.97)); haste = (pe[0][1] - pe[0][0]) * sx
    ymid = (lado + prof) / 2 if lado else 0.6; rm = runs(r(ymid)); diag_h = (rm[1][1] - rm[1][0]) * sx if len(rm) >= 3 else None
    xa = notch[0]; yv = int(prof * Hh); xv = np.flatnonzero(~b[max(yv - 2, 0), :cen + 1])
    xv = xv.max() if len(xv) else cen
    ang = np.degrees(np.arctan2((xv - xa) * sx, yv * sy)) if notch else None
    return dict(largura_px=round(Ww * sx, 2), abertura_V_topo_px=round((notch[1] - notch[0]) * sx, 2) if notch else 0,
                abertura_V_sobre_largura=round((notch[1] - notch[0]) / Ww, 3) if notch else 0, profundidade_V_sobre_versal=round(prof, 3),
                vaos_laterais_comecam_em=round(lado, 3) if lado else None, inclinacao_diagonal_graus=round(float(ang), 1) if ang is not None else None,
                haste_vertical_px=round(haste, 2), diagonal_horizontal_px=round(diag_h, 2) if diag_h else None,
                diagonal_perpendicular_px=round(diag_h * np.cos(np.radians(ang)), 2) if diag_h and ang is not None else None)


def vaos_reais(cap, tr, corrigir):
    a, _, _ = linha_alta(cap, tr, corrigir); c = (a > 0).any(0); xs = np.where(c)[0]; c = c[xs.min():xs.max() + 1]; g = []; i = 0
    while i < len(c):
        if not c[i]:
            j = i
            while j < len(c) and not c[j]:
                j += 1
            g.append(round((j - i) / K * C0.SX, 2)); i = j
        else:
            i += 1
    return g


def main():
    OUT.mkdir(exist_ok=False)
    cap, x_esq, ytop, tr = parametros_C()
    mw_C = np.load(N / "linha_unica_C_01dez/camada_marca_102_C_linha_unica.npy")
    mw0, _, _ = camada(cap, x_esq, ytop, tr, False)
    assert np.abs(mw0 - mw_C).max() < 1e-5, "a reconstrução da C atual não confere"
    mw, alta, cx = camada(cap, x_esq, ytop, tr, True)
    fora = np.ones((128, 128), bool); fora[:, int(np.floor(cx[0])) - 1:int(np.ceil(cx[1])) + 1] = False
    assert np.abs(mw - mw_C)[fora].max() < 1e-6, "mudou fora do M"
    val = json.load(open(N / "validacao_EN.json")); d = M.decompor(102); F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy")
    fa = val["102"]["marca_EN"]["alfa_constante_letras"] / 255
    comp = lambda m: (lambda o: (o.__setitem__(d["a"][..., 3] == 0, (255, 255, 255, 0)), o)[1])(M.compor(d, F, fa, m, tc, val["102"]["brilho"], vazada=True))
    out = comp(mw); outA = comp(np.load(N / "entrelinha/camada_marca_102_A.npy"))
    apr = np.array(Image.open(M.OUT / "candidatas/d2/records/ORN102_ornament.png").convert("RGBA")); assert (M.p8(outA) == apr).all()
    orn_C = np.array(Image.open(N / "linha_unica_C_01dez/ORN102_ornament_C_linha_unica.png").convert("RGBA"))
    out_C = comp(mw_C); mud = (out != out_C).any(-1); mudA = (out != outA).any(-1)
    fixas = np.unique(orn_C[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[mud], 256 - len(fixas))
    orn = orn_C.copy(); orn[mud] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / "ORN102_ornament_C_M.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444); np.save(OUT / "camada_marca_102_C_M.npy", mw)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN102.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN102.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN102_main_C_M.png"; pq.save(p2); p2.chmod(0o444)
    dif = (orn != orn_C).any(-1); ys, xs = np.where(dif)
    # medidas do M (alta-res, binário 0,5)
    def m_de(ch_wd, ch_wg, cap_, sx_, k=16):
        a, l, r, base = M.tinta("M", ch_wd, ch_wg, cap_, 0, k=k); g = a[base - int(round(cap_ * k)):base, l:r] > 127
        return medir_M(g, cap_, (sx_ / k, 1 / k))
    gM = glifo_EN_M(int(round((cx[1] - cx[0]) / C0.SX * 16)), int(round(cap * 16))) > 0.5
    res = dict(caixa_M_px=[round(v, 2) for v in cx], comprimento_palavra_e_demais_letras="idênticos à C (conferido na camada)",
               px_alterados_vs_C=int(dif.sum()), colunas_alteradas=[int(xs.min()), int(xs.max())] if len(xs) else None,
               fora_da_marca_identico_aprovada=bool((orn[~mudA] == apr[~mudA]).all()), cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))),
               erro_quant_max=round(float(err.max()), 1),
               M=dict(EN=m_de(C0.EN["wd"], C0.EN["wg"], C0.EN["cap"], C0.EN["sx"]), C_atual=m_de(C0.WD, C0.WG, cap, C0.SX),
                      C_corrigida=medir_M(gM, cap, (C0.SX / 16, 1 / 16))),
               vaos_reais_px=dict(C_atual=vaos_reais(cap, tr, False), C_corrigida=vaos_reais(cap, tr, True),
                                  ordem="F-U U-N N-D D-A A-M M-E E-N N-T T-A A-L",
                                  nota="medidos nas colunas vazias da linha rasterizada; os 1,2–1,3 px do medidas.json da C usavam a caixa de avanço (getbbox) — subestimados"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
