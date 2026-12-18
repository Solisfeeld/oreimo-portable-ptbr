#!/usr/bin/env python3
"""ORN100 'SIM' / ORN101 'NÃO' (D2) — candidata harmonizada com o lettering do EN (pedido do Mike, 30/11).

Base de desenho = amostra do Figma do Mike (captura 322×124: caixa-alta, S/I/M e N/Ã/O, M de pernas abertas com o V até o meio, A pontudo
com til); acabamento = o do EN medido pixel a pixel no ícone 128×128:
* traço monolinear de 3,72 px, pontas e junções redondas, antisserrilhado por cobertura (superamostragem 8×) — modelo VALIDADO redesenhando
  as letras do próprio EN: esqueletos de Y, E, S, N, O ajustados por otimização sobre a cobertura do EN (diferença > 0,25 em 11–38 px
  por letra; largura ajustada 3,65–3,79);
* cor = mistura LINEAR entre o verde da faixa (143,197,86) e o branco do EN (253,254,252) (erro do modelo no EN < 0,5);
* itálico do EN (hastes do N 0,124 e 0,174 px/px; topo −0,075, base −0,037 px/px);
* ritmo decrescente do EN: alturas dos papéis = Y 28,7 → E 24,6 → S 21,4 (esqueleto); pés na linha das bases do EN (pé do Y, do E, do S),
  que sobe mais depressa que a dos topos → letras cada vez menores; a 1ª letra faz o papel do Y (mais alta, estreita).
* SIM: S = o S do EN ampliado para a altura do Y (mesmo traço); I = a haste do E do EN (topo 1,5 px abaixo: o entalhe escuro da faixa, x 57
  y 40–42, ficava colado e parecia um pingo); M = construído com o itálico do N do EN, na altura do S final.
* NÃO: N = o N do EN (0,92) no papel do Y; Ã no papel do E (A com o itálico do N; til ondulado de traço 3,3); O = o círculo do EN (0,95)
  no papel do S. Os N/O do EN em tamanho integral não deixam lugar para a 3ª letra (margem de 1 px na faixa) → levemente reduzidos.
Fundo: a faixa verde do EN com as letras EN removidas (verde chapado: a faixa do EN é uniforme 143,197,86 sob as letras); nada fora da faixa
muda (alfa = EN). Paleta ≤ 256 cores. Pequeno 64×48 = mesmo algoritmo dos Records (records_pequenos.pequeno, base EN, paleta do pequeno EN).
NÃO é aprovação; não entra no manifesto nem nos cut-ins.
Uso: build/venv/bin/python simnao_en_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"
sys.path.insert(0, str(IF / "scripts"))
import records_pequenos as RP  # noqa: E402

VERDE = np.array([143, 197, 86], float); BRANCO = np.array([253, 254, 252], float)
SS = 8


def cobertura_en(a):
    """cobertura das LETRAS do EN (componentes grandes do branco; pixels claros soltos fora das letras não contam)"""
    from scipy import ndimage as ndi
    c = np.clip((a[..., 2].astype(float) - 86) / (253 - 86), 0, 1) * (a[..., 3] == 255)
    lab, n = ndi.label(c > 0.3); tam = ndi.sum(np.ones_like(c), lab, range(1, n + 1))
    letras = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t >= 20])
    return c * ndi.binary_dilation(letras, iterations=2)


def bez(p0, p1, p2, p3, n=48):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    return list(map(tuple, (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3))


def desenhar(tracos, larg=None):
    """tracos = polilinhas em coordenadas da textura (float); → cobertura 128×128 (largura padrão = W do EN)"""
    larg = W if larg is None else larg
    im = Image.new("L", (128 * SS, 128 * SS), 0); d = ImageDraw.Draw(im); r = larg * SS / 2
    for pl in tracos:
        p = [(x * SS + SS / 2, y * SS + SS / 2) for x, y in pl]
        d.line(p, fill=255, width=int(round(larg * SS)), joint="curve")
        for x, y in (p[0], p[-1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    a = np.array(im, float).reshape(128, SS, 128, SS).mean((1, 3)) / 255
    return a


# ---- modelo do EN (esqueletos ajustados por otimização sobre a cobertura do EN 128×128; diferença > 0,25 em 11–38 px por letra)
EN = {"Y": [23.7, 53.16, 30.58, 66.61, 28.81, 79.16, 40.8, 50.47],
      "E": [64.58, 45.32, 52.74, 46.93, 50.46, 71.53, 62.67, 65.85, 51.76, 57.61, 63.57, 55.6],
      "O": [78.27, 53.48, 11.06, 10.76, 0.33],
      "S": [92.33, 45.14, 86.81, 43.42, 79.81, 42.37, 80.67, 46.02, 82.14, 53.57, 92.36, 51.42, 92.19, 58.62, 90.25, 63.75, 80.11, 62.45, 77.95, 59.78],
      "N": [37.62, 74.78, 40.91, 48.15, 54.16, 74.17, 58.92, 46.8]}
W = 3.72                                                     # média das larguras ajustadas (3,65–3,79)
# envelope do EN (linhas que convergem → letras cada vez menores): pés e topos medidos nos esqueletos do YES
BASES = [(28.81, 79.16), (56.57, 68.69), (86.0, 63.75)]     # pé do Y; meio do braço inferior do E; pé do S
TOPOS = [(32.25, 51.82), (58.66, 46.13), (86.07, 43.42)]    # meio dos braços do Y; meio do braço superior do E; topo do S
ALT = {"Y": 79.16 - 50.47, "E": 71.53 - 46.93, "S": 63.75 - 42.37}   # alturas dos papéis 1, 2, 3 (esqueleto do EN)


def interp(pts, x):
    xs, ys = zip(*pts)
    if x <= xs[0]: return ys[0] + (ys[1] - ys[0]) / (xs[1] - xs[0]) * (x - xs[0])
    if x >= xs[-1]: return ys[-1] + (ys[-1] - ys[-2]) / (xs[-1] - xs[-2]) * (x - xs[-1])
    return float(np.interp(x, xs, ys))


def S_en():
    p = EN["S"]; P = [(p[2 * i], p[2 * i + 1]) for i in range(10)]
    return [bez(P[0], P[1], P[2], P[3]) + bez(P[3], P[4], P[5], P[6])[1:] + bez(P[6], P[7], P[8], P[9])[1:]]


def N_en():
    p = EN["N"]; return [[(p[0], p[1]), (p[2], p[3]), (p[4], p[5]), (p[6], p[7])]]


def O_en(n=96):
    cx, cy, a, b, ang = EN["O"]; t = np.linspace(0, 2 * np.pi, n); ca, sa = np.cos(ang), np.sin(ang)
    return [[(cx + a * np.cos(q) * ca - b * np.sin(q) * sa, cy + a * np.cos(q) * sa + b * np.sin(q) * ca) for q in t]]


def caixa(pls):
    a = np.array([q for pl in pls for q in pl]); return a[:, 0].min(), a[:, 1].min(), a[:, 0].max(), a[:, 1].max()


def escala(pls, k, ancora, destino):
    (ax, ay), (dx, dy) = ancora, destino
    return [[(dx + k * (x - ax), dy + k * (y - ay)) for x, y in pl] for pl in pls]


# inclinação (itálico) e caimento medidos no N do EN: haste esq. 0,124 px/px, dir. 0,174; topo −0,075 px/px; base −0,037 px/px
def M_novo(w, h, v=0.62):
    bl = (0.0, 0.0); tl = (0.124 * h, -h); br = (w, -0.037 * w); tr = (w + 0.150 * h, -h - 0.075 * w)
    vv = ((tl[0] + tr[0]) / 2 - 0.02 * h, -h + v * h)
    return [[bl, tl, vv, tr, br]]


def A_novo(w, h, barra=0.40, pe=-0.037):
    """A pontudo com o itálico do N do EN; pe = caimento da base (o pé direito sobe, como o braço inferior do E do EN, −0,46)"""
    bl = (0.0, 0.0); br = (w, pe * w); ap = (w / 2 + 0.150 * h, -h + pe * w / 2)
    def em(t, a, b): return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    e = em(barra, bl, ap); d = em(barra, br, ap)
    return [[bl, ap, br], [e, (d[0], d[1] - 0.10 * (d[0] - e[0]))]], ap


def til(cx, cy, w, amp):
    """til manuscrito: onda em S (sobe à esquerda, desce à direita), amplitude ±amp em torno de cy"""
    return [bez((cx - w / 2, cy + amp), (cx - w / 6, cy - 2.6 * amp), (cx + w / 6, cy + 2.6 * amp), (cx + w / 2, cy - amp), 48)]


def mover(pls, dx, dy):
    return [[(x + dx, y + dy) for x, y in pl] for pl in pls]


_al = np.array(Image.open(B / "en/image_ornament__ORN100.gim.png").convert("RGBA"))[..., 3] >= 128   # faixa (igual em ORN100/101)
FX_TOPO = np.array([np.where(_al[:, x])[0].min() if _al[:, x].any() else 999 for x in range(128)], float)
FX_PE = np.array([np.where(_al[:, x])[0].max() if _al[:, x].any() else -999 for x in range(128)], float)
MARGEM = 3.0                                                  # margem do EN (pixels cheios) até a borda da faixa


def lim(x):
    xi = int(np.clip(round(x), 0, 127)); lo, hi = max(xi - 2, 0), min(xi + 3, 128)   # vizinhança (o traço tem largura)
    return FX_TOPO[lo:hi].max() + MARGEM + W / 2, FX_PE[lo:hi].min() - MARGEM - W / 2


def tam(pls, h):
    x0, y0, x1, y1 = caixa(pls); return escala(pls, h / (y1 - y0), (x0, y1), (x0, y1))


def encaixar(pls, x_esq, h=None, folga_base=0.0):
    """translada para a borda esquerda x_esq; (opcional) escala para a altura h; põe a letra na linha das bases do EN (o ponto mais baixo
    encosta nela); se algum ponto passar da margem do EN no topo da faixa, desce o necessário; se então passar no pé, reduz a letra"""
    x0, y0, x1, y1 = caixa(pls)
    if h is not None:
        pls = escala(pls, h / (y1 - y0), (x0, y1), (x0, y1)); x0, y0, x1, y1 = caixa(pls)
    pls = mover(pls, x_esq - x0, 0)
    for _ in range(40):
        pls = mover(pls, 0, min(min(interp(BASES, x) + folga_base, lim(x)[1]) - y for pl in pls for x, y in pl))   # base do EN (ou a margem, se mais alta)
        desce = max(lim(x)[0] - y for pl in pls for x, y in pl)
        if desce > 0:
            pls = mover(pls, 0, desce)
        sobra = max(y - lim(x)[1] for pl in pls for x, y in pl)
        if sobra <= 0:
            return pls
        X0, Y0, X1, Y1 = caixa(pls); pls = escala(pls, 0.98, (X0, Y1), (X0, Y1))
    raise RuntimeError("letra não cabe na faixa")


def envelope(xc):
    return interp(BASES, xc) - interp(TOPOS, xc)


def largura(pls):
    x0, _, x1, _ = caixa(pls); return x1 - x0


ALT_PAPEL = (ALT["Y"], ALT["E"], ALT["S"])                   # 28,7 → 24,6 → 21,4 (ritmo decrescente do EN)


def sim_v1(g1=7.5, g2=7.5, hS=26.5, kx_S=0.86, M_w=14.5, hM=20.0, M_v=0.60, I_dy=1.5):
    """1ª candidata (30/11, preservada): vãos de 7,5 px de esqueleto — APERTADA segundo o Mike (vão médio S–I 10,3, I–M 5,5 px;
    no YES: Y–E 12,8, E–S 21,9)."""

    s = S_en(); x0, y0, x1, y1 = caixa(s); s = [[(x0 + kx_S * (x - x0), y) for x, y in pl] for pl in s]
    s = tam(s, hS); i = [[(52.74, 46.93 + I_dy), (50.46, 71.53)]]; m = M_novo(M_w, hM, M_v)
    larg = [largura(q) for q in (s, i, m)]; tot = sum(larg) + g1 + g2; xe = 58.0 - tot / 2
    xs = [xe, xe + larg[0] + g1, xe + larg[0] + g1 + larg[1] + g2]
    S2, I2, M2 = encaixar(s, xs[0]), encaixar(i, xs[1]), encaixar(m, xs[2])
    return desenhar(S2 + I2 + M2), dict(x=[round(v, 2) for v in xs], larguras=[round(v, 2) for v in larg],
                                        alturas=[round(caixa(q)[3] - caixa(q)[1], 2) for q in (S2, I2, M2)])


def vaos(cov, thr=0.5):
    """vão visual entre letras vizinhas: média e mínimo, nas linhas em que as duas aparecem, da distância horizontal entre elas"""
    from scipy import ndimage as ndi
    lab, n = ndi.label(ndi.binary_dilation(cov > thr, iterations=1))
    cs = sorted([i for i in range(1, n + 1) if (lab == i).sum() > 15], key=lambda i: np.where(lab == i)[1].mean()); out = []
    for a, b in zip(cs, cs[1:]):
        ds = [np.where((lab[y] == b) & (cov[y] > thr))[0].min() - np.where((lab[y] == a) & (cov[y] > thr))[0].max() - 1
              for y in range(128) if ((lab[y] == a) & (cov[y] > thr)).any() and ((lab[y] == b) & (cov[y] > thr)).any()]
        out.append((round(float(np.mean(ds)), 2), int(min(ds))))
    return out


def sim(alvo_SI=12.8, alvo_IM=12.0, hS=26.5, kx_S=0.86, M_w=14.5, hM=17.6, M_v=0.60, I_dy=1.5):
    """2ª candidata (complemento do Mike, 30/11): espaçamento pela distribuição visual do YES — vão MÉDIO S–I = Y–E do YES (12,8 px);
    I–M (reta × reta) com vão MÍNIMO 12 px = o maior mínimo do YES (E–S): o espaço cresce da esquerda para a direita, como no YES.
    Letras com os MESMOS tamanhos da 1ª candidata (S 26,5; M 18,7 — a faixa não comporta o M na proporção cheia 0,746 do YES), exceto o I:
    0,857 × S (= E/Y do YES) → 22,7 (antes 23,1). Nenhuma letra é reduzida pela faixa: procura-se o centro da palavra mais próximo do
    centro do YES (58,0) em que todas cabem sem redução (se a faixa reduzisse alguma letra, a posição é descartada)."""
    s = S_en(); x0, y0, x1, y1 = caixa(s); s = tam([[(x0 + kx_S * (x - x0), y) for x, y in pl] for pl in s], hS)
    hI = 0.857 * hS; i = tam([[(52.74, 0.0), (50.46, 24.6)]], hI); m = M_novo(M_w, hM, M_v)
    alt0 = [caixa(q)[3] - caixa(q)[1] for q in (s, i, m)]
    def montar(g1, g2, xc):
        larg = [largura(q) for q in (s, i, m)]; tot = sum(larg) + g1 + g2; xe = xc - tot / 2
        xs = [xe, xe + larg[0] + g1, xe + larg[0] + g1 + larg[1] + g2]
        return [encaixar(q, x) for q, x in zip((s, i, m), xs)], xs
    melhor = None
    for xc in sorted(np.arange(50.0, 66.01, 0.25), key=lambda v: abs(v - 58.0)):
        g1, g2 = 10.0, 12.0
        for _ in range(10):
            L, xs = montar(g1, g2, xc); v = vaos(desenhar(L[0] + L[1] + L[2]))
            g1 += 0.8 * (alvo_SI - v[0][0]); g2 += 0.8 * (alvo_IM - v[1][1])
        L, xs = montar(g1, g2, xc); v = vaos(desenhar(L[0] + L[1] + L[2]))
        alt = [caixa(q)[3] - caixa(q)[1] for q in L]
        if all(a >= b - 0.01 for a, b in zip(alt, alt0)):
            melhor = (xc, g1, g2, L, xs, v, alt); break
    assert melhor, "nenhuma posição comporta as letras sem redução"
    xc, g1, g2, L, xs, v, alt = melhor
    return desenhar(L[0] + L[1] + L[2]), dict(x=[round(q, 2) for q in xs], centro=round(float(xc), 2), vaos_esqueleto=[round(g1, 2), round(g2, 2)],
                                              vaos_visuais_medio_minimo=v, alturas=[round(q, 2) for q in alt], larguras=[round(largura(q), 2) for q in L],
                                              topos=[round(caixa(q)[1], 2) for q in L], pes=[round(caixa(q)[3], 2) for q in L])


def nao(g1=5.0, g2=4.5, hN=25.5, A_w=13.5, hA=20.5, hO=18.0, til_w=9.5, til_amp=1.2, til_gap=1.4, til_larg=3.0, folga_A=2.0, pe_A=-0.30, barra_A=0.33):
    """N (o do EN) no papel do Y, Ã no papel do E, O (o círculo do EN) no papel do S; alturas decrescentes N > A > O"""
    n = tam(N_en(), hN); o = tam(O_en(), hO); a, ap = A_novo(A_w, hA, barra=barra_A, pe=pe_A)
    larg = [largura(q) for q in (n, a, o)]; tot = sum(larg) + g1 + g2; xe = 58.0 - tot / 2
    xs = [xe, xe + larg[0] + g1, xe + larg[0] + g1 + larg[1] + g2]
    N2, O2 = encaixar(n, xs[0]), encaixar(o, xs[2])
    T0 = til(ap[0] + 0.6, ap[1] - til_gap - W / 2 - til_amp, til_w, til_amp)
    AT = encaixar(a + T0, xs[1], folga_base=folga_A); A2, T = AT[:len(a)], AT[len(a):]
    apx, apy = ap[0] + (A2[0][0][0] - a[0][0][0]), ap[1] + (A2[0][0][1] - a[0][0][1])
    cov = np.maximum(desenhar(N2 + A2 + O2), desenhar(T, til_larg))
    return cov, dict(x=[round(v, 2) for v in xs], larguras=[round(v, 2) for v in larg],
                     alturas=[round(caixa(q)[3] - caixa(q)[1], 2) for q in (N2, A2, O2)], til=dict(cx=round(apx + 0.6, 2), w=til_w, amp=til_amp, larg=til_larg))


def compor(k, cov_nova):
    en = np.array(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"))
    c_en = cobertura_en(en); letra_en = c_en > 0
    from scipy import ndimage as ndi
    zona = ndi.binary_dilation(letra_en, iterations=1) & (en[..., 3] == 255)   # borda da faixa (alfa < 255) já é verde: fica como está
    assert (np.abs(en[zona & ~letra_en][:, :3].astype(int) - VERDE.astype(int)).max(-1) <= 20).all(), "vizinhança da letra EN não é verde"
    base = en.copy(); base[zona, :3] = VERDE.astype(np.uint8)
    faixa = (base[..., 3] == 255) & (np.abs(base[..., :3].astype(int) - VERDE.astype(int)).max(-1) <= 20)
    dist = ndi.distance_transform_edt(base[..., 3] >= 128)
    fora = ((cov_nova > 0.05) & (dist < 2.0)) | ((cov_nova > 0.5) & (dist < 3.0))   # margem do EN até a borda da faixa: ≥ 2 px (claros), ≥ 3 px (cheios)
    # paleta: cores fixas fora das letras + níveis de cobertura (os do EN primeiro, depois os novos)
    fixas = np.unique(base[~(cov_nova > 0.002)].reshape(-1, 4), axis=0)
    niveis_en = np.unique(np.round(c_en[letra_en], 4))
    livres = 256 - len(fixas) - 1
    cn = cov_nova[cov_nova > 0.002]
    extra = max(livres - len(niveis_en), 0)
    niv = np.unique(np.concatenate([niveis_en, np.quantile(cn, np.linspace(0, 1, extra)) if extra else []]))
    if len(niv) > livres:
        niv = niv[np.linspace(0, len(niv) - 1, livres).round().astype(int)]
    niv = np.unique(np.concatenate([niv, [1.0]]))
    q = niv[np.abs(cov_nova[..., None] - niv[None, None]).argmin(-1)]
    out = base.copy(); m = cov_nova > 0.002
    cor = VERDE * (1 - q[..., None]) + BRANCO * q[..., None]
    out[m, :3] = np.clip(cor[m] + 0.5, 0, 255).astype(np.uint8)
    # N e O do EN: cores EXATAS do EN onde a cobertura nova veio deles (mesma cobertura)
    return out, dict(cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), px_fora_da_faixa=int(fora.sum()),
                     erro_quant_max=round(float(np.abs(q - cov_nova)[m].max()), 4), alfa_igual_EN=bool((out[..., 3] == en[..., 3]).all()))


def main():
    """SAIDA/: ORN100 SIM v1 (1ª candidata, preservada) e v2 (espaçamento do YES, complemento do Mike) e ORN101 NÃO; grande + pequeno"""
    sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True); med = {}
    for k, nome, f in ((100, "SIM_v1", sim_v1), (100, "SIM_v2_espaco", sim), (101, "NAO_v1", nao)):
        cov, geo = f()
        out, m = compor(k, cov)
        p = sai / f"ORN{k}_ornament_{nome}.png"; assert not p.exists(), p
        Image.fromarray(out, "RGBA").save(p)
        b128 = Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"); bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(out, "RGBA")), bpq)
        pp = sai / f"ORN{k}_main_{nome}.png"; assert not pp.exists(), pp
        pq.save(pp); a = np.array(pq)
        for q in (p, pp): q.chmod(0o444)
        med[f"ORN{k}_{nome}"] = dict(geometria={c: (v.tolist() if hasattr(v, "tolist") else v) for c, v in geo.items()}, grande=m,
                                     vaos_visuais_grande=vaos(cov),
                                     pequeno=dict(cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), px_diferentes_do_EN=int((a != np.array(bpq)).any(-1).sum())))
    en = np.array(Image.open(B / "en/image_ornament__ORN100.gim.png").convert("RGBA"))
    med["referencia_YES"] = dict(vaos_visuais=vaos(cobertura_en(en)), alturas_papeis=[round(v, 2) for v in ALT_PAPEL])
    j = sai / "medidas.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, default=float))


# ======================================================================================================== v3 (30/11, 3ª rodada)
# Pedido do Mike: NÃO IDÊNTICO ao Figma; SIM = v2 com o I centralizado entre S e M e 1–2 px mais baixo. Funções anteriores intactas.
CAP = IF / "referencias_mike/ref_SIMNAO_figma_captura_29nov.png"   # cópia exata da captura do Mike (o original em ~/Imagens/Capturas de tela foi removido em 30/11)
# registro da captura (painel 64×48 a ~2,4×) por ajuste da faixa verde ao pequeno EN: (x0 do painel, sx, sy, ox, oy) — erro médio 0,018
REG_CAP = {"SIM": (4, 2.39, 2.44, -2.0, -1.5), "NAO": (167, 2.42, 2.44, 0.0, -1.5)}
# NÃO do Figma: esqueletos ajustados à captura com o modelo de borrão da captura (128 → 48 LANCZOS → 128 bilinear); erro médio 0,045
# [N: BL, TL, BR, TR | A: pé esq., ápice, pé dir., barra (2 pts) | til: Bézier 4 pts | O: cx, cy, a, b, ângulo | traço letras, traço til]
FIGMA_NAO = [34.498, 72.481, 39.293, 50.731, 48.191, 71.388, 53.434, 48.366, 56.466, 68.374, 68.519, 45.171, 74.263, 64.816, 61.462, 60.434, 69.757, 58.591, 63.88, 41.309, 72.975, 36.374, 67.705, 44.309, 75.942, 40.031, 88.315, 52.847, 8.126, 9.349, 0.317, 3.722, 3.489]


def figma_cobertura(nome):
    """cobertura do branco do Figma (captura) levada às coordenadas do 128×128 (bilinear)"""
    from scipy import ndimage as ndi
    from scipy.ndimage import map_coordinates
    x0, sx, sy, ox, oy = REG_CAP[nome]; p = np.array(Image.open(CAP).convert("RGB")).astype(float)[7:121, x0:x0 + 152]
    verde = (np.abs(p[..., 1] - 193) < 25) & (p[..., 0] < 170); c = np.clip((p[..., 2] - 78) / (250 - 78), 0, 1)
    faixa = ndi.binary_fill_holes(ndi.binary_closing(verde | (c > 0.5) & (p[..., 1] > 200), iterations=2)); c = c * faixa
    Y, X = np.mgrid[0:128, 0:128]
    return map_coordinates(c, [(Y * 0.375 + 0.5) * sy + oy - 0.5, (X * 0.375 + 0.5) * sx + ox - 0.5], order=1, mode="constant")


def borrao_captura(c):
    im = Image.fromarray(np.clip(c * 255, 0, 255).astype(np.uint8)).resize((48, 48), Image.LANCZOS).resize((128, 128), Image.BILINEAR)
    return np.array(im, float) / 255


def nao_figma():
    p = FIGMA_NAO; t = np.linspace(0, 2 * np.pi, 96); ca, sa = np.cos(p[30]), np.sin(p[30])
    N = [[(p[0], p[1]), (p[2], p[3]), (p[4], p[5]), (p[6], p[7])]]
    A = [[(p[8], p[9]), (p[10], p[11]), (p[12], p[13])], [(p[14], p[15]), (p[16], p[17])]]
    T = [bez((p[18], p[19]), (p[20], p[21]), (p[22], p[23]), (p[24], p[25]), 32)]
    O = [[(p[26] + p[28] * np.cos(q) * ca - p[29] * np.sin(q) * sa, p[27] + p[28] * np.cos(q) * sa + p[29] * np.sin(q) * ca) for q in t]]
    cov = np.maximum(desenhar(N + A + O, p[31]), desenhar(T, p[32]))
    alvo = figma_cobertura("NAO"); reg = np.zeros_like(cov, bool); reg[34:80, 26:104] = True
    e = np.abs(borrao_captura(cov) - alvo)[reg]
    return cov, dict(traco=round(p[31], 2), traco_til=round(p[32], 2), fidelidade_figma=dict(erro_medio=round(float(e.mean()), 4),
                     px_dif_025=int((e > 0.25).sum()), px_letra=int((alvo[reg] > 0.25).sum())))


def _sim_v2_letras():
    """as 3 letras da SIM v2 (mesmo cálculo de sim(), devolvendo as polilinhas)"""
    hS, kx_S, M_w, hM, M_v = 26.5, 0.86, 14.5, 17.6, 0.60
    s = S_en(); x0, y0, x1, y1 = caixa(s); s = tam([[(x0 + kx_S * (x - x0), y) for x, y in pl] for pl in s], hS)
    hI = 0.857 * hS; i = tam([[(52.74, 0.0), (50.46, 24.6)]], hI); m = M_novo(M_w, hM, M_v)
    g = sim()[1]; xs = g["x"]
    # refaz com os vãos e o centro achados por sim() (determinístico)
    larg = [largura(q) for q in (s, i, m)]; g1, g2 = g["vaos_esqueleto"]
    xe = g["centro"] - (sum(larg) + g1 + g2) / 2; xs = [xe, xe + larg[0] + g1, xe + larg[0] + g1 + larg[1] + g2]
    return [encaixar(q, x) for q, x in zip((s, i, m), xs)]


def vaos_linhas_I(cov_S, cov_I, cov_M, thr=0.5):
    """vão médio S–I e I–M nas linhas em que o I existe (borda direita do S → esquerda do I; direita do I → esquerda do M)"""
    a, b = [], []
    for y in range(128):
        ri = np.where(cov_I[y] > thr)[0]
        if not len(ri): continue
        rs = np.where(cov_S[y] > thr)[0]; rm = np.where(cov_M[y] > thr)[0]
        if len(rs): a.append(ri.min() - rs.max() - 1)
        if len(rm): b.append(rm.min() - ri.max() - 1)
    return (round(float(np.mean(a)), 2) if a else None, round(float(np.mean(b)), 2) if b else None, int(min(a)) if a else None, int(min(b)) if b else None)


def _x_em_y(pls, y, lado):
    """x da polilinha na altura y (todas as interseções); lado 'dir' → o maior, 'esq' → o menor; None se não cruza"""
    xs = []
    for pl in pls:
        for (x0, y0), (x1, y1) in zip(pl, pl[1:]):
            if (y0 - y) * (y1 - y) <= 0 and y0 != y1:
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
    if not xs: return None
    return max(xs) if lado == "dir" else min(xs)


def vaos_min_geom(S, I, M, n=200):
    """aproximação mais próxima (borda a borda: entre esqueletos − W) do I ao S e ao M, nas alturas em que o I existe"""
    (xa, ya), (xb, yb) = I[0][0], I[0][1]; gs, gm = [], []
    for y in np.linspace(min(ya, yb), max(ya, yb), n):
        xi = xa + (y - ya) * (xb - xa) / (yb - ya)
        xs_, xm_ = _x_em_y(S, y, "dir"), _x_em_y(M, y, "esq")
        if xs_ is not None: gs.append(xi - xs_ - W)
        if xm_ is not None: gm.append(xm_ - xi - W)
    return round(min(gs), 2), round(min(gm), 2)


def sim_v3(dI=1.0):
    """S e M = EXATAMENTE os da v2; I: dI px mais baixo (o pé fica na linha das bases; desce o topo) e CENTRALIZADO entre S e M pela
    aproximação mais próxima de cada lado (vão mínimo S–I = vão mínimo I–M, borda a borda, nas alturas do I; contínuo, por bisseção).
    Na v2 o I estava centrado só pela MÉDIA (12,8 × 12,3 px), mas a ponta de cima e a barriga de baixo do S chegavam a 7 px do I (M a 12)."""
    S2, I2, M2 = _sim_v2_letras()
    (xt, yt), (xb, yb) = I2[0][0], I2[0][1]; L = np.hypot(xb - xt, yb - yt); f = dI / L
    I3 = [[(xt + f * (xb - xt), yt + f * (yb - yt)), (xb, yb)]]
    def com_dx(dx):
        q = encaixar(mover(I3, dx, 0), caixa(I3)[0] + dx); return q, vaos_min_geom(S2, q, M2)
    lo, hi = -8.0, 8.0
    for _ in range(40):
        mid = (lo + hi) / 2; q, v = com_dx(mid)
        if v[0] < v[1]: lo = mid
        else: hi = mid
    q, v = com_dx((lo + hi) / 2)
    cS, cM, cI = desenhar(S2), desenhar(M2), desenhar(q)
    cov = np.maximum(np.maximum(cS, cI), cM)
    return cov, dict(dI=dI, altura_I=round(caixa(q)[3] - caixa(q)[1], 2), altura_I_v2=round(caixa(I2)[3] - caixa(I2)[1], 2),
                     dx_I=round((lo + hi) / 2, 2), vao_min_borda_SI_IM_v2=vaos_min_geom(S2, I2, M2), vao_min_borda_SI_IM_v3=v,
                     vaos_pixels_v2_medio_SI_IM_min_SI_IM=vaos_linhas_I(cS, desenhar(I2), cM), vaos_pixels_v3_medio_SI_IM_min_SI_IM=vaos_linhas_I(cS, cI, cM),
                     alturas_S_I_M=[round(caixa(z)[3] - caixa(z)[1], 2) for z in (S2, q, M2)], topo_I=round(caixa(q)[1], 2), pe_I=round(caixa(q)[3], 2))


def compor_v3(k, cov_nova):
    """= compor(), mas em pré-multiplicado sobre a base (vale também onde a faixa tem alfa < 255: o til do Figma encosta na borda de cima)"""
    out, m = compor(k, cov_nova)
    en = np.array(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    borda = (cov_nova > 0.002) & (en[..., 3] < 255)
    if borda.any():
        c = cov_nova[borda][:, None]; b = en[borda]
        pm = np.concatenate([b[:, :3] * b[:, 3:] / 255, b[:, 3:]], 1) * (1 - c) + np.array([*BRANCO, 255.0]) * c
        a = pm[:, 3:]; rgb = np.where(a > 0, pm[:, :3] * 255 / np.maximum(a, 1e-6), 0)
        out[borda] = np.clip(np.concatenate([rgb, a], 1) + 0.5, 0, 255).astype(np.uint8)
    m["px_sobre_borda_da_faixa"] = int(borda.sum()); m["alfa_igual_EN"] = bool((out[..., 3] == en[..., 3].astype(np.uint8)).all())
    cores = np.unique(out.reshape(-1, 4), axis=0); m["cores"] = int(len(cores))
    if len(cores) > 256:                                   # reduz os níveis do branco sobre a borda até caber
        q = Image.fromarray(out, "RGBA").quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA"); out = np.array(q)
        m["cores"] = int(len(np.unique(out.reshape(-1, 4), axis=0))); m["requantizado"] = True
    return out, m


def main_v3():
    """SAIDA/: ORN100 SIM v3 (I −1 px e I −2 px, centralizado) e ORN101 NÃO do Figma; grande + pequeno (records_pequenos.pequeno, base EN)"""
    sai = Path(sys.argv[2]); sai.mkdir(parents=True, exist_ok=True); med = {}
    for k, nome, f in ((100, "SIM_v3_I-1px", lambda: sim_v3(1.0)), (100, "SIM_v3_I-2px", lambda: sim_v3(2.0)), (101, "NAO_figma", nao_figma)):
        cov, geo = f(); out, m = compor_v3(k, cov)
        p = sai / f"ORN{k}_ornament_{nome}.png"; assert not p.exists(), p; Image.fromarray(out, "RGBA").save(p)
        b128 = Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"); bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(b128, bpq, Image.fromarray(out, "RGBA")), bpq)
        pp = sai / f"ORN{k}_main_{nome}.png"; assert not pp.exists(), pp; pq.save(pp)
        for q in (p, pp): q.chmod(0o444)
        med[nome] = dict(geometria=geo, grande=m, pequeno_cores=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
        print(nome, json.dumps(med[nome], ensure_ascii=False, default=float))
    j = sai / "medidas_v3.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=float)); j.chmod(0o444)


if __name__ == "__main__":
    main_v3() if sys.argv[1:2] == ["--v3"] else main()
