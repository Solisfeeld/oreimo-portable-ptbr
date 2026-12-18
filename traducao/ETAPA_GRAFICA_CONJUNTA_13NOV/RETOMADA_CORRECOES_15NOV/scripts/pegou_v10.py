#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v10: a v9 com SÓ o "o" refeito a partir da nova referência do Mike
(_trabalho/pegou_v5/ref5_pegou_mike.png, 210×74, "Pegou!" ajustado por ele).

P, e, g, u e ! continuam exatamente os da v9 (contornos do desenho do Figma). O "o" novo:
  1. preenchimento verde do "o" da ref5 (alfa suave da borda), ampliado ×16 (cúbico);
  2. simetria esquerda/direita em torno do centro do contorno externo (tira o "torto" de 1 px da ref de baixa resolução);
  3. contornos externo e interno vetorizados e suavizados (série de Fourier, 10 harmônicos) — desenho em alta resolução;
  4. rasterizado na escala do desenho do Figma (a mesma dos outros glifos: razão medida pelo "u" e pelo "P" das duas refs),
     com a base e o topo alinhados ao "u", e entra no mesmo gerador (encaixe, contorno, sombra, degradê do jogo).

  pegou_v10.py SAIDA [--ks D1:5,D1:10,D2:113] [--alarga 7,7] [--altura 0.95] [--png-o ARQ]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_v9 as v9  # noqa: E402
rp = v9.rp

REF5 = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/pegou_v5/ref5_pegou_mike.png")
UP = 16          # ampliação para o desenho vetorial
HARM = 10        # harmônicos mantidos na suavização dos contornos
SS = 8           # superamostragem na rasterização final
ESPACO_V9 = 0    # espaçamento escolhido pelo gerador na v9 (D1 e D2)


def _comps_ref5():
    a = np.array(Image.open(REF5).convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    nuc = ((g - r > 25) & (g - b > 35)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(nuc, 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 300], key=lambda i: st[i, 0])   # P, e+g, o, u, !
    alfa = np.clip((235 - b) / 190, 0, 1)
    def rec(i):
        m = (lab == i).astype(np.uint8)
        z = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0
        al = np.where(z, alfa, 0)
        ys, xs = np.where(al > 0.02)
        return al[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    nomes = ["P", "eg", "o", "u", "!"]
    return {k: rec(c) for k, c in zip(nomes, comps)}


def _altura(al):
    ys = np.where(al.max(1) > 0.5)[0]
    return ys.max() - ys.min() + 1


def _suaviza(cont, n=1024):
    p = cont[:, 0, :].astype(np.float64)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(np.vstack([p, p[:1]]), axis=0).T))]
    t = np.linspace(0, seg[-1], n, endpoint=False)
    pc = np.vstack([p, p[:1]])
    x = np.interp(t, seg, pc[:, 0]); y = np.interp(t, seg, pc[:, 1])
    z = np.fft.fft(x + 1j * y)
    z[HARM + 1:-HARM] = 0
    zz = np.fft.ifft(z)
    return np.stack([zz.real, zz.imag], 1)


def o_novo():
    R = _comps_ref5()
    o = R["o"]
    G = v9._extrai()
    # escala ref5 → desenho do Figma (média das razões de altura do "u" e do "P")
    esc = (_altura(G["u"][0]) / _altura(R["u"]) + _altura(G["P"][0]) / _altura(R["P"])) / 2
    pad = 3
    o = np.pad(o, pad)
    big = cv2.resize(o, (o.shape[1] * UP, o.shape[0] * UP), interpolation=cv2.INTER_CUBIC)
    big = np.clip(big, 0, 1)
    # simetria em torno do centro do contorno externo
    xs = np.where(big.max(0) > 0.5)[0]
    cx = (xs.min() + xs.max()) / 2
    M = np.float32([[-1, 0, 2 * cx], [0, 1, 0]])
    esp = cv2.warpAffine(big, M, (big.shape[1], big.shape[0]), flags=cv2.INTER_LINEAR)
    big = (big + esp) / 2
    m = (big > 0.5).astype(np.uint8)
    conts, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    conts = sorted(conts, key=cv2.contourArea, reverse=True)[:2]          # externo, miolo
    ext, mio = (_suaviza(c) for c in conts)
    # rasterização na escala do Figma, com superamostragem
    f = esc / UP * SS
    ys = np.where(m.max(1))[0]; xs = np.where(m.max(0))[0]
    x0, y0 = xs.min() - 2 * UP, ys.min() - 2 * UP
    W = int((xs.max() - x0 + 2 * UP) * f) + 1; H = int((ys.max() - y0 + 2 * UP) * f) + 1
    can = np.zeros((H, W), np.uint8)
    pe = np.round((ext - [x0, y0]) * f * 16).astype(np.int32)
    pm = np.round((mio - [x0, y0]) * f * 16).astype(np.int32)
    cv2.fillPoly(can, [pe], 255, lineType=cv2.LINE_AA, shift=4)
    cv2.fillPoly(can, [pm], 0, lineType=cv2.LINE_AA, shift=4)
    al = cv2.resize(can.astype(np.float32) / 255, (max(1, W // SS), max(1, H // SS)), interpolation=cv2.INTER_AREA)
    yy, xx = np.where(al > 0.02)
    al = al[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    # posição vertical: mesma base do "u" (como na ref5: o e u ocupam as mesmas linhas)
    u, ux0, uy0 = G["u"]
    return al, ux0, uy0 + u.shape[0] - al.shape[0], esc


def palavra_v10(espaco, corte_haste, gancho, texto="Pegou!"):
    """igual a v9.palavra_figma, mas o "o" novo ocupa o MESMO espaço do "o" da v9, centrado nele: P, e, g, u e ! ficam
    nas mesmas posições (mesma largura de palavra → mesma compressão); os vãos g–o e o–u passam de 5 para ≈4 px do
    desenho, como na ref5 (4,7 medidos)"""
    PT = rp.PT
    s = 0.70 * PT / 88.0
    base = PT * 3 // 2
    gaps_src = {("P", "e"): 2, ("e", "g"): 4, ("g", "o"): 5, ("o", "u"): 5, ("u", "!"): 7}
    x = PT // 4
    H = PT * 2
    W = int(PT * 4 + espaco * 8)
    big = np.zeros((H, W), np.float32)
    ant = None
    larg = lambda g: max(1, int(round(g.shape[1] * s)))
    for ch in texto:
        g, gx0, gy0 = v9.GLIFOS[ch]
        if ant is not None:
            x += gaps_src.get((ant, ch), 4) * s + espaco
        if ch == "o":
            g, gx0, gy0 = O_NOVO
            slot = larg(O_V9[0])                      # largura do "o" da v9
            xo = x + (slot - larg(g)) / 2
        gs = cv2.resize(g, (larg(g), max(1, int(round(g.shape[0] * s)))), interpolation=cv2.INTER_CUBIC)
        gs = np.clip(cv2.GaussianBlur(gs, (0, 0), s * 0.35), 0, 1)
        y = int(round(base - (v9.BASE_SRC - gy0) * s))
        xi = int(round(xo if ch == "o" else x))
        big[y:y + gs.shape[0], xi:xi + gs.shape[1]] = np.maximum(big[y:y + gs.shape[0], xi:xi + gs.shape[1]], gs)
        x += slot if ch == "o" else gs.shape[1]
        ant = ch
    return big, base, {}


O_NOVO = None
O_V9 = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alarga", default="7,7"); ap.add_argument("--altura", default="0.95")
    ap.add_argument("--png-o", default=None)
    a = ap.parse_args()
    v9.GLIFOS.update(v9._extrai())
    al, ox, oy, esc = o_novo()
    print(f"o novo: {al.shape[1]}×{al.shape[0]} px na escala do Figma (antigo {v9.GLIFOS['o'][0].shape[1]}×"
          f"{v9.GLIFOS['o'][0].shape[0]}); escala ref5→Figma {esc:.3f}")
    global O_NOVO, O_V9
    O_V9, O_NOVO = v9.GLIFOS["o"], (al, ox, oy)
    if a.png_o:
        Image.fromarray((al * 255).astype(np.uint8)).save(a.png_o)
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    # espaçamento fixo = o da v9 (0): o gerador procura o mais apertado que separe as letras e, com o "o" mais
    # redondo, desceria para −4 e mudaria a palavra inteira — aqui só o "o" muda
    rp.palavra = lambda espaco, corte_haste, gancho: palavra_v10(ESPACO_V9, corte_haste, gancho)
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", "nunito", "--alarga", a.alarga, "--altura", a.altura]
        rp.main()


if __name__ == "__main__":
    main()
