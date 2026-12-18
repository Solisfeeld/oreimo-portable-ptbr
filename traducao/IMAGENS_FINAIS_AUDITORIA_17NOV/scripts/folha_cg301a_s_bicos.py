#!/usr/bin/env python3
"""CG301A — FOLHA DA CORREÇÃO DOS BICOS DO "s" (21/11): referência PT × s atual × S1 (corte nítido) × S2 (corte suave regular) ×
"S" inglês original; 1×, 6×, 12×, 24×; bicos superior e inferior ampliados; mapa dos pixels alterados; contorno antes/depois;
teste dentro de "História" (posições e espaçamento da prévia INALTERADOS). Só estudo.
  build/venv/bin/python cg301a_s_bicos.py && build/venv/bin/python folha_cg301a_s_bicos.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402
import folha_cg301a_composicao as FC  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import cg301a_referencia_escala as RS  # noqa: E402
import cg301a_glifos_referencia as R  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2600
SUP = (124, 131, 5, 19)        # bico superior: linhas y0–y1 (inclusive), colunas c0–c1 (exclusivo) do glifo s
INF = (130, 137, 0, 11)        # bico inferior
S_SUP = (119, 126, 9, 21)      # bico superior do "S" inglês (recorte x 208–228)
S_INF = (128, 135, 0, 12)      # bico inferior do "S" inglês


def dados_ref():
    js = [d for d in json.load(open(G.DEST / "glifos_referencia_contorno.json")) if d["glifo"] == "s_1"][0]
    L = R.letras_ref("contorno"); d = [x for x in L if x["ch"] == "s"][0]
    w = R.cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False
    lab, _ = R.componentes(m); return js, d, w, lab


def ref_recorte(js, largura_col, esc, y0=115, y1=141, c0=0):
    """a letra na própria referência, na escala esc× da textura (só visualização: nearest a partir dos pixels da referência)"""
    r = RS.ref_rgb(); ya = int(round(R.S * y0 + R.OY)); yb = int(round(R.S * y1 + R.OY))
    xa = int(round(js["x_ref_coluna0"] + c0 * R.S)); xb = int(round(js["x_ref_coluna0"] + (c0 + largura_col) * R.S))
    im = Image.fromarray(r[ya:yb, xa:xb].astype(np.uint8)); f = esc / R.S
    return im.resize((max(1, round(im.size[0] * f)), max(1, round(im.size[1] * f))), Image.LANCZOS if esc < R.S else Image.NEAREST)


def mapa_alteracoes(antes, depois, esc=36):
    h, w = antes.shape; ys = [y for y in range(h) if (antes[y] > 0.02).any() or (depois[y] > 0.02).any()]; y0, y1 = ys[0], ys[-1] + 1
    im = Image.new("RGB", (w * esc + 44, (y1 - y0) * esc), "white"); d = ImageDraw.Draw(im)
    for y in range(y0, y1):
        d.text((2, (y - y0) * esc + 10), str(115 + y), fill=(120, 120, 120))
        for x in range(w):
            v = depois[y, x]; c = tuple(int(G.VERDE[i] + v * (255 - G.VERDE[i])) for i in range(3)); mud = abs(antes[y, x] - v) > 1e-9
            d.rectangle([44 + x * esc, (y - y0) * esc, 44 + (x + 1) * esc - 1, (y - y0 + 1) * esc - 1], fill=c, outline=(230, 0, 0) if mud else (205, 205, 205), width=3 if mud else 1)
            if mud:
                d.text((44 + x * esc + 3, (y - y0) * esc + 4), f"{int(round(antes[y, x] * 9))}→{int(round(v * 9))}", fill=(200, 0, 0))
            elif v > 0.02:
                d.text((44 + x * esc + 12, (y - y0) * esc + 10), str(int(round(v * 9))), fill=(0, 0, 0))
    return im


def janela(m, y0, y1, c0, c1, esc=48):
    """recorte do glifo (linhas y0–y1 da textura, colunas c0–c1) a esc× com a cobertura em nonos em cada pixel"""
    im = Image.new("RGB", ((c1 - c0) * esc + 44, (y1 - y0 + 1) * esc), "white"); d = ImageDraw.Draw(im)
    for y in range(y0, y1 + 1):
        d.text((2, (y - y0) * esc + esc // 2 - 6), str(y), fill=(120, 120, 120))
        for x in range(c0, c1):
            v = m[y - 115, x]; c = tuple(int(G.VERDE[i] + v * (255 - G.VERDE[i])) for i in range(3))
            d.rectangle([44 + (x - c0) * esc, (y - y0) * esc, 44 + (x - c0 + 1) * esc - 1, (y - y0 + 1) * esc - 1], fill=c, outline=(205, 205, 205))
            if v > 0.02:
                d.text((44 + (x - c0) * esc + esc // 2 - 4, (y - y0) * esc + esc // 2 - 6), str(int(round(v * 9))), fill=(0, 0, 0) if v > 0.5 else (60, 60, 60))
    return im


def compor(g, pos):
    W = np.zeros((26, 560))
    for c, xn, _ in pos:
        m = g[c]; n0 = int(np.where((m > 0.5).any(0))[0].min()); x0 = xn - n0
        sl = W[:, x0:x0 + m.shape[1]]; W[:, x0:x0 + m.shape[1]] = 1 - (1 - sl) * (1 - m)
    return W


def main():
    pal = FG.paleta(); Z = np.load(G.DEST / "s_bicos.npz"); ed = json.load(open(G.DEST / "s_bicos.json"))
    js, d, w, lab = dados_ref(); W0 = G.original_w(); S_en = W0[115:141, 208:229]
    ver = [("s ATUAL (com defeito)", Z["atual"]), ("S1 — corte nítido", Z["S1"]), ("S2 — corte suave regular", Z["S2"])]
    P = [rot("CG301A — CORREÇÃO DOS DOIS BICOS DO “s” (só os bicos; corpo, posição, espaçamento e demais glifos inalterados) — estudo, nada aprovado", LARG, FL.FB, 28)]
    P += [rot(t, LARG) for t in (
        "CAUSA: na referência os bicos são cortes HORIZONTAIS e cada abertura é um olho redondo com uma FENDA de ~0,3 px (da textura) — a de cima corre para a direita sob o bico, a de baixo para a esquerda sobre o bico. "
        "Os cortes caem em y 128,7 e 133,4 (frações de pixel): integrados, viram linha cinza irregular (128: 5 7 7 7 7 5 · 133: 3 4 4 4 7 7 3 em nonos) que funde bico e fenda e entope a abertura.",
        "Não é recorte que perdeu pixels nem efeito do WebP (o limiar 0,5 tira a rampa de desfoque e põe a borda no lugar certo): é o corte fracionário + uma fenda mais fina que 1 px. "
        "O “S” inglês tem os cortes na borda exata do pixel (bicos nítidos); o “e” inglês renderiza um corte fracionário como linha UNIFORME de 4/9. Pixel solto (127, col. 17) = 1/9 vindo do “t” vizinho (dilatação da máscara).",
        f"S1 = corte nítido (fenda de 1 px aberta; bicos ~0,6–0,7 px mais finos que na referência) · S2 = corte suave regular 4/9 (espessura mais perto da referência; fenda em verde parcial) · "
        f"pixels alterados: S1 {ed['px_alterados']['S1']} · S2 {ed['px_alterados']['S2']} · núcleo x {ed['nucleo_x']} (largura e posição iguais)")]
    # 1. lado a lado
    for esc in (1, 6, 12, 24):
        P.append(rot(f"{esc}× — referência PT · s atual · S1 · S2 · “S” inglês (complementar)", LARG, FL.FB, 20))
        itens = [pilha([rot("REFERÊNCIA PT (a própria imagem)", max(150, 19 * esc)), FE_ref(js, esc)], 0)]
        itens += [pilha([rot(t, max(150, m.shape[1] * esc)), FA.com_guias(m, pal, esc) if esc > 1 else FG.img(m, pal, 1)], 0) for t, m in ver]
        itens.append(pilha([rot("“S” inglês original", max(150, S_en.shape[1] * esc)), FA.com_guias(S_en, pal, esc) if esc > 1 else FG.img(S_en, pal, 1)], 0))
        P.append(lado(itens, 16 if esc > 1 else 40))
    # 2. bicos ampliados
    for nome, (y0, y1, c0, c1), (sy0, sy1, sc0, sc1) in (("BICO SUPERIOR", SUP, S_SUP), ("BICO INFERIOR", INF, S_INF)):
        P.append(rot(f"{nome} — 48× (linhas {y0}–{y1}, colunas {c0}–{c1 - 1} do glifo) · referência · atual · S1 · S2 · bico correspondente do “S” inglês", LARG, FL.FB, 20))
        itens = [pilha([rot("REFERÊNCIA PT", 300), ref_recorte(js, c1 - c0, 48, y0, y1 + 1, c0)], 0)]
        itens += [pilha([rot(t, 300), janela(m, y0, y1, c0, c1)], 0) for t, m in ver]
        itens.append(pilha([rot("“S” inglês", 300), janela(S_en, sy0, sy1, sc0, sc1)], 0))
        P.append(lado(itens, 14))
    # 3. mapa exato
    P.append(rot("MAPA EXATO DOS PIXELS ALTERADOS (contorno vermelho; antes→depois em nonos de cobertura) — S1 e S2 sobre o s atual", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(f"S1 — {ed['px_alterados']['S1']} px", 760), mapa_alteracoes(Z["atual"], Z["S1"])], 0),
                   pilha([rot(f"S2 — {ed['px_alterados']['S2']} px", 760), mapa_alteracoes(Z["atual"], Z["S2"])], 0)], 30))
    for k in ("S1", "S2"):
        P.append(rot(f"{k}: " + " · ".join(f"({e['y']},{e['coluna']}) {e['antes_nonos']}→{e['depois_nonos']}" for e in ed[k]), LARG))
    # 4. contorno
    P.append(rot("CONTORNO ANTES E DEPOIS — pontos vermelhos = contorno 0,5 da letra na referência, sobre cada versão (24×)", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(t, 470), FE.contorno_sobre(m, d, w, lab)], 0) for t, m in ver], 16))
    # 5. dentro de "História"
    comp = json.load(open(G.DEST / "composicao_ref.json")); pos = comp["posicoes"]; en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); esc_c = CR.escolher(occ)
    g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: esc_c[c]["g"] for c in CR.DA_REFERENCIA})
    assert np.array_equal(g["s"], Z["atual"])
    x0, x1 = pos[0][1] - 4, pos[7][2] + 5
    P.append(rot("TESTE DENTRO DE “História” — mesmas posições da prévia (só o s muda) · referência PT na mesma escala", LARG, FL.FB, 20))
    for esc in (1, 4, 12):
        rf = FE_hist(esc); linhas = [pilha([rot(f"REFERÊNCIA PT {esc}×", max(420, rf.size[0])), rf], 0)]
        for (t, m), nome in zip(ver, ("atual", "S1", "S2")):
            gg = dict(g); gg["s"] = m; Wc = compor(gg, pos); a = FC.faixa_pt(Wc, pal)
            im = Image.fromarray(a[112:144, x0:x1]); linhas.append(pilha([rot(f"{t} {esc}×", max(420, im.size[0] * esc)), im.resize((im.size[0] * esc, im.size[1] * esc), Image.NEAREST)], 0))
            if esc == 1:
                Image.fromarray(a[:, :480]).save(G.DEST / f"previa_ref_s_{nome}.png")
        P.append(lado(linhas, 30) if esc == 1 else pilha(linhas, 6))
    out = FL.F / "CG301A_s_bicos.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


def FE_ref(js, esc):
    return ref_recorte(js, 19, esc)


def FE_hist(esc):
    """'História' na referência, na escala esc× da textura (só visualização)"""
    r = Image.open(RS.REF).convert("RGB"); f = esc / R.S; ya = round(R.S * 112 + R.OY); yb = round(R.S * 144 + R.OY)
    im = r.crop((490, ya, 980, yb)); return im.resize((max(1, round(im.size[0] * f)), max(1, round(im.size[1] * f))), Image.LANCZOS)


if __name__ == "__main__":
    main()
