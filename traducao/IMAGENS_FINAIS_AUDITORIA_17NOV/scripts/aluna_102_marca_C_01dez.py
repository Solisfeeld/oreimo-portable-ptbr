#!/usr/bin/env python3
"""ORN102 — CANDIDATA C (01/12, pedido do Mike): marca d'água "FUNDAMENTAL" numa linha, corrigindo as limitações da B (letra pequena,
17,1 px) com o "MIDDLE" do EN como referência de acabamento. Só a marca muda.
  * fonte: Saira (a MESMA família do modelo do EN: MIDDLE = Saira wdth 110, peso 836, esticada 1,297×) no eixo de largura MÍNIMO (wdth 50 =
    ExtraCondensed, desenho quadrado igual ao do EN); peso 900 (o máximo: o traço do EN é proporcionalmente mais grosso);
  * espaçamento = regra do EN (espaço 2,03 px no corpo 33,93 → proporcional ao corpo);
  * compressão horizontal moderada SX = 0,90 (sem compressão a palavra só chega a 20,7 px; 0,85 → 24,3; 0,80 → 25,9);
  * tamanho = o MAIOR em que a palavra cabe com 2 px de margem de cada lado (margem aprovada), nada cortado;
  * centrada em x = 64 e no centro vertical da marca do EN 102 (topo 49,97 + versal/2);
  * opacidade (alfa constante do EN), cor, texto principal, spray e brilho = as camadas aprovadas; P8 PARCIAL como na B (só os px em que a
    composição muda; o resto = a aprovada, conferida byte a byte). Pequeno 64×48 = algoritmo registrado (records_pequenos, base EN).
Saída: candidatas/d2/records/aluna_en/linha_unica_C_01dez/ (+ medidas comparativas EN × A × B × C)
  build/venv/bin/python aluna_102_marca_C_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_espacamento as A  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; OUT = N / "linha_unica_C_01dez"; PAL = "FUNDAMENTAL"
WD, WG, SX = 50.0, 900.0, 0.90
EN = dict(cap=33.93, x=1.0, topo=49.97, track=2.03, wd=110.0, sx=1.297, wg=836.0)
LIM = 128 - 2 * A.MARGEM - 0.25
K = 8


def track(cap):
    return EN["track"] * cap / EN["cap"]


def largura(cap, wd=WD, wg=WG, sx=SX):
    _, l, r, _ = M.tinta(PAL, wd, wg, cap, track(cap), k=K); return (r - l) / K * sx


def vaos(txt, wd, wg, cap, tr, sx):
    """vão real entre a tinta de letras vizinhas (cada letra rasterizada à parte na posição de M.tinta), px da textura"""
    f = M.fonte(wd, wg, cap, K); x = cap * K; ink = []
    for ch in txt:
        bb = f.getbbox(ch, anchor="ls"); ink.append((x + bb[0], x + bb[2])); x += f.getlength(ch) + tr * K
    return [round((ink[i + 1][0] - ink[i][1]) / K * sx, 2) for i in range(len(ink) - 1)]


def esp(wd, wg, cap, sx):
    """haste vertical (largura do I) × sx e barra horizontal (barra de cima do E), px da textura, no corpo dado"""
    a, l, r, _ = M.tinta("I", wd, wg, cap, 0); h = (r - l) / K * sx
    a, l, r, _ = M.tinta("E", wd, wg, cap, 0); ys = np.where(a[:, l + (r - l) * 3 // 4] > 127)[0]; run = 1
    while run < len(ys) and ys[run] == ys[0] + run:
        run += 1
    return round(h, 2), round(run / K, 2)


def marca_larga(txt, cap, x_esq, ytop, tr, wd, wg, sx):
    """= M.marca, mas rasteriza numa tela LARGA antes da compressão horizontal (M.marca recorta em 128 px antes de comprimir: a palavra
    sem compressão tem ~137 px e o fim do L era cortado — rascunho _RASCUNHO_..._C_L_cortado)"""
    import cv2
    T = np.zeros((128 * K, 256 * K), np.float32); T, _, _ = M.cobre(txt, wd, wg, cap, tr, ytop, x_esq=0.0, k=K, tela=T)
    T = cv2.resize(T, (int(round(T.shape[1] * sx)), T.shape[0]), interpolation=cv2.INTER_AREA)
    Mk = np.zeros((128 * K, 128 * K), np.float32); dx = int(round(x_esq * K)); w = min(T.shape[1], 128 * K - dx)
    assert (T[:, w:] < 1e-6).all(), "a marca não cabe na textura"
    Mk[:, dx:dx + w] = T[:, :w]
    return M.reduz(Mk, K)


def camada_info(mw):
    xs = np.where((mw > 0.004).any(0))[0]; ys = np.where((mw > 0.5).any(1))[0]
    return dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())], area_tinta_px=round(float(mw.sum()), 1))


def main():
    OUT.mkdir(exist_ok=False)
    lo, hi = 8.0, 40.0
    for _ in range(40):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if largura(c) <= LIM else (lo, c)
    cap = round(lo, 3); w = largura(cap); centro = EN["topo"] + EN["cap"] / 2; y = centro - cap / 2
    mw = marca_larga(PAL, cap, 64.0 - w / 2, y, track(cap), WD, WG, SX)
    val = json.load(open(N / "validacao_EN.json")); d = M.decompor(102); F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy")
    fa = val["102"]["marca_EN"]["alfa_constante_letras"] / 255
    out = M.compor(d, F, fa, mw, tc, val["102"]["brilho"], vazada=True); out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    ma = np.load(N / "entrelinha/camada_marca_102_A.npy")
    outA = M.compor(d, F, fa, ma, tc, val["102"]["brilho"], vazada=True); outA[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    apr = np.array(Image.open(M.OUT / "candidatas/d2/records/ORN102_ornament.png").convert("RGBA"))
    assert (M.p8(outA) == apr).all(), "recomposição da aprovada não confere"
    mud = (out != outA).any(-1)
    fixas = np.unique(apr[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[mud], 256 - len(fixas))
    orn = apr.copy(); orn[mud] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / "ORN102_ornament_C_linha_unica.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    np.save(OUT / "camada_marca_102_C_linha_unica.npy", mw)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN102.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN102.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN102_main_C_linha_unica.png"; pq.save(p2); p2.chmod(0o444)
    # ---- comparação objetiva EN × A × B × C
    mEN = M.marca("MIDDLE", [EN["cap"], EN["x"], EN["topo"], EN["track"], EN["wd"], EN["sx"], EN["wg"]], k=K)
    mB = np.load(N / "linha_unica_01dez/camada_marca_102_B_linha_unica.npy")
    _, lEN, rEN, _ = M.tinta("MIDDLE", EN["wd"], EN["wg"], EN["cap"], EN["track"], k=K)
    hB = esp(A.WD, A.WG, 17.121, 1.0); hA = esp(A.WD, A.WG, 32.3, 1.0); hE = esp(EN["wd"], EN["wg"], EN["cap"], EN["sx"]); hC = esp(WD, WG, cap, SX)
    comp = {
        "EN MIDDLE": dict(fonte="Saira wdth 110 / peso 836, esticada 1,297×", versal_px=EN["cap"], largura_desenhada_px=round((rEN - lEN) / K * EN["sx"], 1),
                          largura_visivel_px="1–127 (passa da textura)", haste_px=hE[0], barra_px=hE[1], haste_sobre_versal=round(hE[0] / EN["cap"], 3),
                          barra_sobre_versal=round(hE[1] / EN["cap"], 3), vaos_px=vaos("MIDDLE", EN["wd"], EN["wg"], EN["cap"], EN["track"], EN["sx"]),
                          compressao_h="nenhuma (esticada 1,297×)", **camada_info(mEN)),
        "A FUNDA/MENTAL (aprovada)": dict(fonte="Saira wdth 74 / peso 701", versal_px=32.3, largura_desenhada_px="FUNDA 98,9 / MENTAL 123,5",
                          haste_px=hA[0], barra_px=hA[1], haste_sobre_versal=round(hA[0] / 32.3, 3), barra_sobre_versal=round(hA[1] / 32.3, 3),
                          vaos_px="1,0 (todos)", compressao_h="nenhuma", **camada_info(ma)),
        "B FUNDAMENTAL": dict(fonte="Saira wdth 74 / peso 701", versal_px=17.121, largura_desenhada_px=124.0, haste_px=hB[0], barra_px=hB[1],
                          haste_sobre_versal=round(hB[0] / 17.121, 3), barra_sobre_versal=round(hB[1] / 17.121, 3), vaos_px="1,0 (todos)",
                          compressao_h="nenhuma", **camada_info(mB)),
        "C FUNDAMENTAL": dict(fonte=f"Saira wdth {WD:g} (ExtraCondensed) / peso {WG:g}", versal_px=cap, largura_desenhada_px=round(w, 2),
                          haste_px=hC[0], barra_px=hC[1], haste_sobre_versal=round(hC[0] / cap, 3), barra_sobre_versal=round(hC[1] / cap, 3),
                          vaos_px=vaos(PAL, WD, WG, cap, track(cap), SX), compressao_h=f"{SX:g} (−{round((1 - SX) * 100)}%)", **camada_info(mw)),
    }
    res = dict(versal_C_sobre_EN=round(cap / EN["cap"], 3), versal_C_sobre_B=round(cap / 17.121, 3), topo=round(y, 2), espaco_track=round(track(cap), 2),
               margens=[int(np.where((mw > 0.004).any(0))[0].min()), int(127 - np.where((mw > 0.004).any(0))[0].max())],
               alternativas_SX={str(s): round(lo2, 2) for s, lo2 in ((1.0, 20.66), (0.95, 21.74), (0.9, 22.98), (0.85, 24.28), (0.8, 25.83))},
               px_alterados=int(mud.sum()), erro_quant_pre_mult=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               fora_da_marca_identico=bool((orn[~mud] == apr[~mud]).all()), cores_ornamento=int(len(np.unique(orn.reshape(-1, 4), axis=0))),
               cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))), comparacao=comp)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
