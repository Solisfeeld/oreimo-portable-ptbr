#!/usr/bin/env python3
"""CG301A — FOLHA DO "ó" pela regra de fidelidade: corpo = "o" inglês exato + acento da referência (V1 −2 px · V2 −1 px), contra o
"ó" atual (inteiro da referência). 1×, 6×, 12×, 24×; acento a 48×; mapa de origem dos pixels; contorno da referência; na frase.
Só estudo.
  build/venv/bin/python cg301a_o_acento.py && build/venv/bin/python folha_cg301a_o_acento.py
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
import folha_cg301a_s_bicos as SBF  # noqa: E402
import cg301a_glifos_referencia as R  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402
import cg301a_o_acento as OA  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2700


def mapa_origem(m, fonte, esc=30):
    cores = {"o": (150, 200, 255), "R": (255, 190, 120), ".": (255, 255, 255)}
    h, w = m.shape; ys = [y for y in range(h) if (m[y] > 0.02).any()]; y0, y1 = ys[0], ys[-1] + 1
    im = Image.new("RGB", (w * esc + 44, (y1 - y0) * esc), "white"); d = ImageDraw.Draw(im)
    for y in range(y0, y1):
        d.text((2, (y - y0) * esc + 8), str(115 + y), fill=(120, 120, 120))
        for x in range(w):
            d.rectangle([44 + x * esc, (y - y0) * esc, 44 + (x + 1) * esc - 1, (y - y0 + 1) * esc - 1], fill=cores[fonte[y, x]], outline=(210, 210, 210))
            if m[y, x] > 0.02:
                d.text((44 + x * esc + 10, (y - y0) * esc + 8), str(int(round(m[y, x] * 9))), fill=(0, 0, 0))
    return im


def main():
    pal = FG.paleta(); Z = np.load(G.DEST / "o_acento.npz"); info = json.load(open(G.DEST / "o_acento.json"))
    js = [d for d in json.load(open(G.DEST / "glifos_referencia_contorno.json")) if d["glifo"] == "ó_1"][0]
    L = R.letras_ref("contorno"); d = [x for x in L if x["ch"] == "ó"][0]
    w = R.cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False; lab, _ = R.componentes(m)
    W0 = G.original_w(); o_en = W0[115:141, 129:146]; i_en = W0[115:141, 328:335]
    ver = [("ó ATUAL (inteiro da referência)", Z["atual"]), ("V1 — o inglês + acento −2 px", Z["V1"]), ("V2 — o inglês + acento −1 px", Z["V2"])]
    v1, v2 = info["variantes"]["V1"], info["variantes"]["V2"]
    P = [rot("CG301A — PRÓXIMO GLIFO: “ó” — corpo pela REGRA DE FIDELIDADE (o “o” existe no inglês → cópia exata) + acento da referência PT (estudo; nada aprovado)", LARG, FL.FB, 28)]
    P += [rot(t, LARG) for t in (
        "DEFEITO: o “ó” da prévia veio INTEIRO da referência — corpo de outra fonte (núcleo 16 px × 15 do “o” inglês; lados 6,27 × 6,0 px; tinta 196 × 186), ao lado de t, r, n, e, A copiados do inglês. "
        "Viola a regra 2.1: o “o” existe em “Another / Story / route”.",
        "CORREÇÃO (0 pixel desenhado à mão): corpo = “o” de “Another” (x 129–145) byte a byte (o mais limpo; os de “Story” e “route” trazem resíduo do t / r) · acento = linhas 117–121 do “ó” extraído da referência, "
        f"só deslocado por colunas inteiras. Na referência o acento fica +{info['desloc_ref']} px à direita do centro do corpo → sobre o “o” inglês pede {info['desloc_ideal']} px: "
        f"V1 = −2 px (fica +{v1['centro_acento_menos_corpo']}; erro {v1['erro_acento']}) · V2 = −1 px (fica +{v2['centro_acento_menos_corpo']}; erro {v2['erro_acento']}).",
        f"ESPAÇAMENTO: só t-ó e ó-r medidos de novo (o corpo ficou 1 px mais estreito): t-ó {v1['pares']['tó']['vao_nucleo']} px (efetivo {v1['pares']['tó']['efetivo']} × “to” inglês {v1['pares']['tó']['ref_efetivo']}; "
        f"1 px de antisserrilhado compartilhado entre a ponta da barra do t e o o — como o “ro” de “route” no original) · ó-r {v1['pares']['ór']['vao_nucleo']} px (efetivo {v1['pares']['ór']['efetivo']} × “or” {v1['pares']['ór']['ref_efetivo']}) · "
        f"o resto da frase desliza {v1['deslize_resto']} px em bloco (largura {v1['largura_antes']} → {v1['largura_frase']} px); nenhum outro par muda.")]
    for esc in (1, 6, 12, 24):
        P.append(rot(f"{esc}× — referência PT · ó atual · V1 · V2 · complementares: “o” e “i” ingleses", LARG, FL.FB, 20))
        itens = [pilha([rot("REFERÊNCIA PT", max(150, 20 * esc)), SBF.ref_recorte(js, 20, esc)], 0)]
        for t, mm in ver + [("“o” inglês (x 129–145)", o_en), ("“i” inglês (pingo)", i_en)]:
            itens.append(pilha([rot(t, max(150, mm.shape[1] * esc)), FA.com_guias(mm, pal, esc) if esc > 1 else FG.img(mm, pal, 1)], 0))
        P.append(lado(itens, 14 if esc > 1 else 40))
    P.append(rot("ACENTO — 48× (linhas 116–124) · referência · atual · V1 · V2", LARG, FL.FB, 20))
    itens = [pilha([rot("REFERÊNCIA PT", 300), SBF.ref_recorte(js, 14, 48, 116, 125, 4)], 0)]
    itens += [pilha([rot(t, 300), SBF.janela(mm, 116, 124, c0, c0 + 14)], 0) for (t, mm), c0 in zip(ver, (4, 2, 2))]
    P.append(lado(itens, 14))
    P.append(rot("MAPA DE ORIGEM DOS PIXELS — azul = “o” inglês (cópia exata) · laranja = acento da referência (deslocado) · nenhum pixel desenhado à mão", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(n, 600), mapa_origem(Z[n], Z[n + "_fonte"])], 0) for n in ("V1", "V2")], 30))
    P.append(rot("CONTORNO — pontos vermelhos = contorno 0,5 do “ó” da referência, alinhado pelo CENTRO DO CORPO sobre cada versão (24×): mostra a diferença do corpo e a posição do acento", LARG, FL.FB, 20))
    ref = Z["atual"]; corpo = ref.copy(); corpo[:7] = 0
    itens = []
    for t, mm in ver:
        cm = mm.copy(); cm[:7] = 0; dd = dict(d); dd["x_ref_coluna0"] = d["x_ref_coluna0"] + (OA.cx(corpo) - OA.cx(cm)) * R.S
        itens.append(pilha([rot(t, 500), FE.contorno_sobre(mm, dd, w, lab)], 0))
    P.append(lado(itens, 16))
    # na frase
    comp = json.load(open(G.DEST / "composicao_ref.json")); en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); esc_c = CR.escolher(occ)
    g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: esc_c[c]["g"] for c in CR.DA_REFERENCIA}); g.update({c: mm for c, (mm, _) in CR.aprovados().items()})
    casos = [("ó ATUAL", Z["atual"], comp["posicoes"]), ("V1", Z["V1"], v1["posicoes"]), ("V2", Z["V2"], v2["posicoes"])]
    P.append(rot("NA FRASE — s = S2 e a = A2 aprovados; só o ó (e o deslize de −1 px depois dele) muda · referência PT na mesma escala", LARG, FL.FB, 20))
    for esc in (1, 4):
        rf = FE.ref_escala(esc) if esc > 1 else Image.fromarray(FE.ref_1x()[104:157, :480]); P.append(pilha([rot(f"REFERÊNCIA PT {esc}×", LARG), rf], 0))
        for t, mm, pos in casos:
            gg = dict(g); gg["ó"] = mm; a = FC.faixa_pt(SBF.compor(gg, pos), pal); im = Image.fromarray(a[104:157, :480])
            P.append(pilha([rot(f"{t} {esc}×", LARG), im.resize((480 * esc, 53 * esc), Image.NEAREST)], 0))
            if esc == 1:
                Image.fromarray(a[:, :480]).save(G.DEST / f"previa_ref_o_{t.split()[-1] if t.startswith('ó') else t}.png")
    for t, mm, pos in casos:
        gg = dict(g); gg["ó"] = mm; Wc = SBF.compor(gg, pos); x0, x1 = pos[0][1] - 3, pos[7][2] + 4
        P.append(pilha([rot(f"{t} — “História” 12× (à direita: “tor” de “Story”, inglês original, mesma escala)", LARG),
                        lado([FA.com_guias(Wc[:, x0:x1], pal, 12), FA.com_guias(W0[115:141, 236:270], pal, 12)], 30)], 0))
    out = FL.F / "CG301A_o_acento.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
