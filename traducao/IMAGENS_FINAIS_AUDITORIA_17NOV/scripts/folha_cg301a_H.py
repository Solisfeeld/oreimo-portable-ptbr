#!/usr/bin/env python3
"""CG301A — FOLHA DO "H": referência PT × H atual × H1 (quinas vivas) × maiúsculas inglesas (A, S) e junção do "t" inglês;
1×, 6×, 12×, 24×; barra a 48×; mapa dos pixels alterados; contorno; teste em "História" (posições congeladas). Só estudo.
  build/venv/bin/python cg301a_H_quinas.py && build/venv/bin/python folha_cg301a_H.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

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

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2700


def main():
    pal = FG.paleta(); Z = np.load(G.DEST / "H_quinas.npz"); ed = json.load(open(G.DEST / "H_quinas.json"))
    js = [d for d in json.load(open(G.DEST / "glifos_referencia_contorno.json")) if d["glifo"] == "H_1"][0]
    L = R.letras_ref("contorno"); d = [x for x in L if x["ch"] == "H"][0]
    w = R.cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False; lab, _ = R.componentes(m)
    W0 = G.original_w(); A_en = W0[115:141, 88:111]; S_en = W0[115:141, 208:229]; t_en = W0[115:141, 146:159]
    ver = [("H ATUAL", Z["atual"]), ("H1 — quinas vivas (3 px)", Z["H1"])]
    P = [rot("CG301A — “H” maiúsculo: QUINAS INTERNAS DA BARRA (estudo; nada aprovado) · aprovados intactos: s S2, a A2, ó V1, t-ó 2 / ó-r 3", LARG, FL.FB, 28)]
    P += [rot(t, LARG) for t in (
        "DIAGNÓSTICO: a fonte original tem quinas internas VIVAS (junções do “t” e barra do “A”: na quina só a mistura haste + barra). No “H” extraído, a borda de CIMA da barra (linha 125, col. 7–12) "
        "está 6 3 2 2 2 5 (nonos): as duas quinas saíram com um pequeno filete — efeito do desfoque da referência (rampa de ~3 px na junção) + limiar 0,5. Quina viva = 4 2 2 2 2 3.",
        "A borda de BAIXO (linha 130: 7 6 6 6 6 7) já bate com quina viva; base (haste esq. 7–8/9 × dir. 9/9 + 1/9 abaixo, ~0,15 px) e topo (3/9) imperceptíveis — não mexidos. Hastes NÃO afinadas.",
        f"H1 = {ed['px_alterados']} px na linha 125 (col. 7: 6→4 · col. 8: 3→2 · col. 12: 5→3); maior variação {ed['variacao_max_cobertura']} de cobertura; núcleo x {ed['nucleo_x']} igual. "
        "AVALIAÇÃO: diferença visível a 6× ou mais; em 1× é de 2–3 tons em 2 pixels isolados → defeito NÃO relevante em resolução nativa.")]
    for esc in (1, 6, 12, 24):
        P.append(rot(f"{esc}× — referência PT · H atual · H1 · maiúsculas inglesas A e S · “t” inglês (junção barra/haste)", LARG, FL.FB, 20))
        itens = [pilha([rot("REFERÊNCIA PT", max(150, 20 * esc)), SBF.ref_recorte(js, 20, esc)], 0)]
        for t, mm in ver + [("“A” inglês", A_en), ("“S” inglês", S_en), ("“t” inglês", t_en)]:
            itens.append(pilha([rot(t, max(150, mm.shape[1] * esc)), FA.com_guias(mm, pal, esc) if esc > 1 else FG.img(mm, pal, 1)], 0))
        P.append(lado(itens, 12 if esc > 1 else 40))
    P.append(rot("BARRA — 48× (linhas 123–132, col. 5–15) · referência · atual · H1 · junção do “t” inglês (linhas 121–130) · barra do “A” inglês (linhas 133–137)", LARG, FL.FB, 20))
    P.append(lado([pilha([rot("REFERÊNCIA PT", 300), SBF.ref_recorte(js, 10, 48, 123, 133, 5)], 0)]
                  + [pilha([rot(t, 300), SBF.janela(mm, 123, 132, 5, 15)], 0) for t, mm in ver]
                  + [pilha([rot("“t” inglês", 300), SBF.janela(t_en, 121, 130, 0, 12)], 0), pilha([rot("“A” inglês", 300), SBF.janela(A_en, 133, 137, 3, 19)], 0)], 12))
    P.append(rot("MAPA EXATO DOS PIXELS ALTERADOS (contorno vermelho; antes→depois em nonos)", LARG, FL.FB, 20))
    P.append(SBF.mapa_alteracoes(Z["atual"], Z["H1"]))
    P.append(rot("H1: " + " · ".join(f"({e['y']},{e['coluna']}) {e['antes_nonos']}→{e['depois_nonos']}" for e in ed["H1"]), LARG))
    P.append(rot("CONTORNO — pontos vermelhos = contorno 0,5 do “H” na referência (24×)", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(t, 500), FE.contorno_sobre(mm, d, w, lab)], 0) for t, mm in ver], 16))
    comp = json.load(open(G.DEST / "composicao_ref.json")); pos = comp["posicoes"]
    assert comp["posicoes_congeladas_de"] and set(comp["glifos_aprovados_no_desenho"]) == {"s", "a", "ó"}
    en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); esc_c = CR.escolher(occ)
    g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: esc_c[c]["g"] for c in CR.DA_REFERENCIA}); g.update({c: mm for c, (mm, _) in CR.aprovados().items()})
    P.append(rot("TESTE EM “História” (posições congeladas; só o H muda) — 1×, 4×, 12× · referência PT", LARG, FL.FB, 20))
    h0, h1 = pos[0][1] - 4, pos[7][2] + 4; bans = {}
    for t, mm in ver:
        gg = dict(g); gg["H"] = mm; Wc = SBF.compor(gg, pos); bans[t] = (Wc, FC.faixa_pt(Wc, pal))
    P.append(lado([pilha([rot("REFERÊNCIA PT 1×", 480), Image.fromarray(FE.ref_1x()[104:157, :480])], 0)]
                  + [pilha([rot(f"{t} 1×", 480), Image.fromarray(b[104:157, :480])], 0) for t, (_, b) in bans.items()], 30))
    P.append(lado([pilha([rot(f"{t} 4×", (h1 - h0) * 4), FA.com_guias(Wc[:, h0:h1], pal, 4)], 0) for t, (Wc, _) in bans.items()], 40))
    for t, (Wc, _) in bans.items():
        P.append(pilha([rot(f"{t} 12×", LARG), FA.com_guias(Wc[:, h0:h1], pal, 12)], 0))
    ba, bb = bans["H ATUAL"][1], bans["H1 — quinas vivas (3 px)"][1]; dif = (ba != bb).any(-1)
    P.append(rot(f"diferença no banner 1×: {int(dif.sum())} px de textura (só no H); o resto idêntico", LARG, FL.FB, 18))
    Image.fromarray(bb[:, :480]).save(G.DEST / "previa_ref_H_H1.png")
    out = FL.F / "CG301A_H_quinas.png"; pilha(P, 10).save(out); print(out, Image.open(out).size, "dif banner", int(dif.sum()))


if __name__ == "__main__":
    main()
