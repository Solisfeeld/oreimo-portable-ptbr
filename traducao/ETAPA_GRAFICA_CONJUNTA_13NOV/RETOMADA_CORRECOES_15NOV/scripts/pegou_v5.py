#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v5: AMOSTRA (3 cut-ins) das propostas tipográficas, com o gerador aprovado (refazer_pegou:
encaixe na caixa do "Get!", "g" compacto, contorno/sombra/degradê medidos em cada "Get!"). Cópia isolada; não regenera os
121 recursos.

  pegou_v5.py SAIDA --proposta nunito|nunito800|fredoka|rubik|combinada [--ks D1:5,D1:10,D2:113]

"combinada": P, g, u da Nunito 900 (base mais próxima do "Get!": sobreposição 0,71–0,73); "e" e "!" = o "e" e o "!" do
PRÓPRIO "Get!" japonês (máscara de preenchimento do CUT_ORN05 do Disco 1, ampliada 8× com suavização), encaixados nas
métricas da Nunito (mesma altura de x / de maiúscula, mesmas margens laterais); "o" = o bojo do "e" japonês (metade
esquerda espelhada): hastes grossas e horizontais finas, como no original.
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import refazer_pegou as rp  # noqa: E402

GLIFOS_JP = {}


_CACHE_JP = {}


def _jp_glifos():
    if _CACHE_JP:
        return dict(_CACHE_JP)
    import ornamentos as o
    est = o.estilo_get(5, None); m = est["miolo"].astype(np.float32)
    x0, y0, x1, y1 = est["caixa_miolo"]
    sub = m[y0:y1, x0:x1]
    def corta(c0, c1, todos=False):
        g = sub[:, c0:c1 + 1].copy()
        if not todos:
            n, lab, st, _ = cv2.connectedComponentsWithStats((g > 0.5).astype(np.uint8), 8)
            maior = 1 + int(np.argmax(st[1:, 4])); g[lab != maior] = 0  # só a letra (sem pedaços de vizinhas)
        ys, xs = np.where(g > 0.5); return g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    e = corta(39, 68); exc = corta(89, 101, todos=True)   # "!" = haste + ponto
    # "o": contorno EXTERNO do bojo esquerdo do "e" japonês, espelhado, com o miolo vazado na espessura medida no próprio
    # "e" (haste vertical ≈ 10 px, traço horizontal ≈ 4 px a 1×) — sem a barra do "e" (a 1ª tentativa espelhava a barra: θ)
    S = 8
    meio = e.shape[1] // 2
    big = cv2.resize(e, (e.shape[1] * S, e.shape[0] * S), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), S * 0.45) > 0.5
    lado = np.zeros((big.shape[0], meio * S), bool)
    for y in range(big.shape[0]):                                       # metade esquerda CHEIA: do contorno até o centro
        xs = np.where(big[y, :meio * S])[0]
        if len(xs): lado[y, xs.min():] = True
    externo = np.concatenate([lado, lado[:, ::-1]], axis=1).astype(np.uint8)
    hx, vy = 10 * S, 4 * S
    ys, xs = np.where(externo > 0)
    ey0, ey1, ex0, ex1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    menor = cv2.resize(externo[ey0:ey1, ex0:ex1], (ex1 - ex0 - 2 * hx, ey1 - ey0 - 2 * vy), interpolation=cv2.INTER_NEAREST)
    interno = np.zeros_like(externo); interno[ey0 + vy:ey1 - vy, ex0 + hx:ex1 - hx] = menor     # oval paralelo ao contorno
    anel = (externo & (1 - interno)).astype(np.float32)
    o_ = cv2.resize(anel, (anel.shape[1] // S, anel.shape[0] // S), interpolation=cv2.INTER_AREA)
    _CACHE_JP.update({"e": e, "o": o_, "!": exc})
    return dict(_CACHE_JP)


def _amplia(g, alt, larg):
    S = 8
    big = cv2.resize(g, (g.shape[1] * S, g.shape[0] * S), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), S * 0.45)
    big = cv2.resize(big, (larg, alt), interpolation=cv2.INTER_AREA)
    return np.clip((big - 0.5) * 6 + 0.5, 0, 1)                         # bordas firmes, levemente suavizadas


_glifo_orig = rp.glifo


def glifo_misto(ch, f):
    m, base = _glifo_orig(ch, f)
    if ch not in GLIFOS_JP:
        return m, base
    ys, xs = np.where(m > 0.5)
    bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1     # caixa do glifo da Nunito
    g = GLIFOS_JP[ch]
    alt = by1 - by0; larg = int(round(alt * g.shape[1] / g.shape[0]))
    novo = np.zeros_like(m)
    novo[by0:by1, bx0:bx0 + larg] = _amplia(g, alt, larg)
    glifo_misto.extra[ch] = larg - (bx1 - bx0)                            # diferença de largura → avanço
    return novo, base
glifo_misto.extra = {}


class FonteMista:
    def __init__(self, f): self.f = f
    def getlength(self, s): return sum(self.f.getlength(c) + glifo_misto.extra.get(c, 0) for c in s)
    def __getattr__(self, k): return getattr(self.f, k)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--proposta", required=True)
    ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alarga", default="0,0"); ap.add_argument("--altura", default="1.0")
    ap.add_argument("--minusculas", type=float, default=1.0); ap.add_argument("--largura-fredoka", type=int, default=75)
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    if a.proposta == "v8":
        prepara_v8(a.minusculas, a.largura_fredoka)
        a.proposta = "fredoka_v8"
    if a.proposta == "combinada2":
        rp.GANCHO_LETRA = gancho_e_exclamacao
    if a.proposta in ("combinada", "combinada2"):
        GLIFOS_JP.update(_jp_glifos())
        rp.glifo = glifo_misto
        base_abre = rp.abre_fonte
        def abre(tam):
            f = base_abre(tam)
            for c in GLIFOS_JP: glifo_misto(c, f)                            # calcula as diferenças de avanço
            return FonteMista(f)
        rp.abre_fonte = abre
        fonte = "nunito"
    else:
        fonte = a.proposta if a.proposta in rp.FONTES_PEGOU else a.proposta
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", fonte, "--alarga", a.alarga, "--altura", a.altura]
        rp.main()



# ---------------------------------------------------------------------------------------------------------------------
# Proposta combinada CORRIGIDA ("combinada2", 16/11 — pedido do Mike: defeito na perna do "e"; "!" diferente do JP).
# Diagnóstico (máscara final 1× do CUT_ORN05): o encaixe na caixa do "Get!" comprime a palavra ~0,57 na horizontal; o "e"
# JP (30×31) virava 17×29 com hastes ~6 px e horizontais ~4 px (contraste perdido), pixels fracos ligando a barra à perna
# (fenda de 1 linha) e o começo da perna como um bloquinho solto; o "!" virava 6×40 (proporção 0,15; JP 11×44 = 0,25).
# Correção: depois do encaixe, na camada 4× das letras, SÓ os componentes do "e" e do "!" são trocados:
#   * "e": o desenho JP redesenhado NA MESMA CAIXA (alinhada à grade de 1×), com os traços horizontais afinados na mesma
#     proporção das hastes (contraste do JP ≈ 2,2), fenda de uma linha inteira limpa, sem pixels soltos;
#   * "!": o "!" JP em escala IGUAL nos dois eixos (proporção 11:44), mesma altura e mesma borda esquerda (fica ~3 px mais
#     largo para a direita, dentro do cut-in), vão entre haste e ponto preservado.
# P, g, o, u: os mesmos pixels da combinada anterior (conferido).
def _rasteriza(g, W1, H1, K, afina_h=0.0):
    """desenho JP (máscara 1×) → máscara K× de W1×H1 px (1×), alinhada à grade; afina_h = px (1×) tirados de CADA lado
    dos traços horizontais (erosão só vertical, com pré-esticamento para não perder altura)"""
    S = 8
    big = cv2.resize(g.astype(np.float32), (g.shape[1] * S, g.shape[0] * S), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), S * 0.35)
    alvo_h = H1 * K + int(round(2 * afina_h * K))
    m = cv2.resize(big, (W1 * K, alvo_h), interpolation=cv2.INTER_AREA)
    m = (m > 0.5).astype(np.uint8)
    if afina_h > 0:
        r = int(round(afina_h * K))
        m = cv2.erode(m, np.ones((2 * r + 1, 1), np.uint8))
        m = m[r:r + H1 * K]
    return m.astype(np.float32)


def gancho_e_exclamacao(letra, K):
    b = (letra > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 4 * K * K], key=lambda i: st[i, 0])
    assert len(comps) == 7, len(comps)          # P e g o u ! (haste) ! (ponto)
    ie, ih, ip = comps[1], comps[5], comps[6]
    novo = letra.copy()
    outros = np.isin(lab, [c for c in comps if c not in (ie, ih, ip)])
    alvo = np.isin(lab, [ie, ih, ip]).astype(np.uint8)
    halo = cv2.dilate(alvo, np.ones((2 * K + 1, 2 * K + 1), np.uint8)) & (cv2.dilate(outros.astype(np.uint8), np.ones((3, 3), np.uint8)) == 0)
    novo[halo > 0] = 0
    jp = _jp_glifos()
    # "e": mesma caixa (1×), hastes JP 10/30 da largura; horizontais com o contraste do JP (≈ 2,2)
    x, y, w, h = st[ie, 0], st[ie, 1], st[ie, 2], st[ie, 3]
    bx0, by0 = x // K, y // K; bx1, by1 = -(-(x + w) // K), -(-(y + h) // K)
    W1, H1 = bx1 - bx0, by1 - by0
    haste = 10 * W1 / 30; horiz_atual = 4.5 * H1 / 31; horiz_alvo = haste / 2.2
    afina = max(0.0, (horiz_atual - horiz_alvo) / 2)
    e = _rasteriza(jp["e"], W1, H1, K, afina)
    novo[by0 * K:by1 * K, bx0 * K:bx1 * K] = np.maximum(novo[by0 * K:by1 * K, bx0 * K:bx1 * K], e)
    gancho_e_exclamacao.info = dict(e=(bx0, by0, W1, H1, round(afina, 2)))
    # "!": proporção JP, mesma altura e mesma borda esquerda
    xs0 = min(st[ih, 0], st[ip, 0]); ys0 = min(st[ih, 1], st[ip, 1])
    ys1 = max(st[ih, 1] + st[ih, 3], st[ip, 1] + st[ip, 3])
    ex0, ey0, ey1 = xs0 // K, ys0 // K, -(-ys1 // K)
    H1x = ey1 - ey0; W1x = int(round(H1x * 11 / 44))
    ex = _rasteriza(jp["!"], W1x, H1x, K)
    novo[ey0 * K:ey1 * K, ex0 * K:(ex0 + W1x) * K] = np.maximum(novo[ey0 * K:ey1 * K, ex0 * K:(ex0 + W1x) * K], ex)
    gancho_e_exclamacao.info["!"] = (ex0, ey0, W1x, H1x)
    return novo



# ---------------------------------------------------------------------------------------------------------------------
# v8 (16/11, referência "Peguei!" do Mike): as minúsculas da referência têm 0,77 da altura da maiúscula (Fredoka 0,72) —
# é o que deixa e/g/o/u "cheios" ao lado do P. Ajuste tipográfico controlado: as minúsculas e/g/o/u são AMPLIADAS POR
# IGUAL (nos dois eixos, em torno da origem e da linha de base, com o avanço proporcional) — mesma relação traço/miolo,
# nada de engrossamento; P e ! intactos.
ESCALA_MINUSCULAS = {"e": 1.0, "g": 1.0, "o": 1.0, "u": 1.0}
_glifo_base_v8 = rp.glifo


def glifo_escalado(ch, f):
    m, base = _glifo_base_v8(ch, f)
    s = ESCALA_MINUSCULAS.get(ch, 1.0)
    if s == 1.0:
        return m, base
    x0 = rp.PT // 2
    M = np.float32([[s, 0, (1 - s) * x0], [0, s, (1 - s) * base]])
    return cv2.warpAffine(m, M, (m.shape[1], m.shape[0]), flags=cv2.INTER_LINEAR), base


class FonteEscalada:
    def __init__(self, f): self.f = f
    def getlength(self, s): return sum(self.f.getlength(c) * ESCALA_MINUSCULAS.get(c, 1.0) for c in s)
    def __getattr__(self, k): return getattr(self.f, k)


def prepara_v8(escala, largura_fredoka):
    for c in ESCALA_MINUSCULAS: ESCALA_MINUSCULAS[c] = escala
    rp.FONTES_PEGOU["fredoka_v8"] = (rp.ARRED / "Fredoka[wdth,wght].ttf", [700, largura_fredoka])
    rp.glifo = glifo_escalado
    base = rp.abre_fonte
    if not getattr(base, "_v8", False):
        def abre(tam): return FonteEscalada(base(tam))
        abre._v8 = True
        rp.abre_fonte = abre


if __name__ == "__main__":
    main()
