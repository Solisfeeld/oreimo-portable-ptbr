#!/usr/bin/env python3
"""CG301A — FOLHA da correção t-ó 0 → 2 px, nas variantes V1 e V2 do "ó" (antes × depois): junção a 1×, 4×, 12×, 24× e 48×;
"História" completa; frase completa; mapa dos pixels alterados. Só estudo.
  build/venv/bin/python cg301a_o_to2.py && build/venv/bin/python folha_cg301a_o_to2.py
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
import cg301a_composicao_ref as CR  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2700


def main():
    pal = FG.paleta(); Z = np.load(G.DEST / "o_acento.npz"); info = json.load(open(G.DEST / "o_to2.json"))
    en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); esc_c = CR.escolher(occ)
    g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: esc_c[c]["g"] for c in CR.DA_REFERENCIA}); g.update({c: m for c, (m, _) in CR.aprovados().items()})
    assert set(CR.aprovados()) == {"s", "a"}
    P = [rot("CG301A — CORREÇÃO PONTUAL t-ó: 0 px → 2 px (o ó e tudo depois dele desliza +2 px; ó-r e demais vãos iguais; nenhum glifo muda) — estudo, nada aprovado", LARG, FL.FB, 28)]
    for nome in ("V1", "V2"):
        d = info[nome]; a0, a1 = d["t_o_antes"], d["t_o_depois"]
        P.append(rot(f"{nome} — t-ó ANTES: núcleo {a0['vao_nucleo']} px (mín. por linha {a0['vao_nucleo_min_por_linha']}), {a0['pixels_com_tinta_dos_dois']} px com tinta dos dois glifos, "
                     f"{a0['pixels_encostados_8viz']} px encostados, barra do t a {a0['colunas_livres_barra_t_ate_o']} col. do ó · DEPOIS: núcleo {a1['vao_nucleo']} px (mín. por linha "
                     f"{a1['vao_nucleo_min_por_linha']}), {a1['pixels_com_tinta_dos_dois']} px compartilhados, {a1['pixels_encostados_8viz']} encostados, barra do t a "
                     f"{a1['colunas_livres_barra_t_ate_o']} col. livres do ó", LARG, FL.FB, 18))
        P.append(rot(f"      vão efetivo {a0['vao_efetivo']} → {a1['vao_efetivo']} · ó-r {d['o_r_antes']} → {d['o_r_depois']} px · "
                     f"largura da frase {d['largura_antes']} → {d['largura_depois']} px · pares alterados: {d['pares_alterados']}", LARG, FL.FB, 18))
    for nome in ("V1", "V2"):
        d = info[nome]; gg = dict(g); gg["ó"] = Z[nome]
        ant, dep = d["posicoes_antes"], d["posicoes_depois"]; i_o = [i for i, p in enumerate(ant) if p[0] == "ó"][0]
        Wa, Wd = SBF.compor(gg, ant), SBF.compor(gg, dep); ba, bd = FC.faixa_pt(Wa, pal), FC.faixa_pt(Wd, pal)
        P.append(rot(f"══ {nome} (acento {'−2' if nome == 'V1' else '−1'} px) ══", LARG, FL.FB, 24))
        x0 = ant[i_o - 1][1] - 2; x1 = dep[i_o][2] + 4                       # junção t-ó (mesma janela antes/depois)
        for esc in (1, 4, 12, 24):
            P.append(rot(f"junção t-ó {esc}× — ANTES (0 px) · DEPOIS (2 px)", LARG, FL.FB, 18))
            P.append(lado([pilha([rot("ANTES 0 px", max(160, (x1 - x0) * esc)), FA.com_guias(Wa[:, x0:x1], pal, esc) if esc > 1 else FG.img(Wa[:, x0:x1], pal, 1)], 0),
                           pilha([rot("DEPOIS 2 px", max(160, (x1 - x0) * esc)), FA.com_guias(Wd[:, x0:x1], pal, esc) if esc > 1 else FG.img(Wd[:, x0:x1], pal, 1)], 0)], 40))
        j0 = ant[i_o - 1][2] - 4; j1 = dep[i_o][1] + 5
        P.append(rot("48× — só o encontro (fim do t → começo do ó), com a cobertura em nonos", LARG, FL.FB, 18))
        P.append(lado([pilha([rot("ANTES 0 px", 400), SBF.janela(Wa, 117, 139, j0, j1)], 0),
                       pilha([rot("DEPOIS 2 px", 400), SBF.janela(Wd, 117, 139, j0, j1)], 0)], 40))
        h0, h1 = ant[0][1] - 3, dep[7][2] + 4
        P.append(rot("“História” completa — 1×, 4×, 12×", LARG, FL.FB, 18))
        for esc in (1, 4, 12):
            P.append(lado([pilha([rot(f"ANTES {esc}×", max(160, (h1 - h0) * esc)), FA.com_guias(Wa[:, h0:h1], pal, esc) if esc > 1 else FG.img(Wa[:, h0:h1], pal, 1)], 0),
                           pilha([rot(f"DEPOIS {esc}×", max(160, (h1 - h0) * esc)), FA.com_guias(Wd[:, h0:h1], pal, esc) if esc > 1 else FG.img(Wd[:, h0:h1], pal, 1)], 0)], 40)
                     if esc < 12 else pilha([pilha([rot(f"ANTES {esc}×", LARG), FA.com_guias(Wa[:, h0:h1], pal, esc)], 0),
                                             pilha([rot(f"DEPOIS {esc}×", LARG), FA.com_guias(Wd[:, h0:h1], pal, esc)], 0)], 6))
        P.append(rot("frase completa na faixa — 1× e 4× (referência PT na mesma escala)", LARG, FL.FB, 18))
        P.append(lado([pilha([rot("REFERÊNCIA PT 1×", 480), Image.fromarray(FE.ref_1x()[104:157, :480])], 0),
                       pilha([rot("ANTES 1×", 480), Image.fromarray(ba[104:157, :480])], 0), pilha([rot("DEPOIS 1×", 480), Image.fromarray(bd[104:157, :480])], 0)], 30))
        for t, b in (("ANTES 4×", ba), ("DEPOIS 4×", bd)):
            P.append(pilha([rot(t, LARG), Image.fromarray(b[104:157, :480]).resize((1920, 212), Image.NEAREST)], 0))
        dif = (ba[:, :480] != bd[:, :480]).any(-1); ys, xs = np.where(dif)
        mapa = np.full((272, 480, 3), 255, np.uint8); mapa[bd[:, :480].sum(-1) < 600] = (200, 200, 200); mapa[dif] = (230, 0, 0)
        P.append(rot(f"mapa dos pixels alterados (vermelho) ANTES → DEPOIS: {int(dif.sum())} px, x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} — do ó até o fim da frase "
                     f"(tudo desliza 2 px); H, i, s, t intactos; ícone, faixas, fundo e paleta intactos", LARG, FL.FB, 18))
        P.append(Image.fromarray(mapa[100:160]).resize((480 * 3, 60 * 3), Image.NEAREST))
        Image.fromarray(bd[:, :480]).save(G.DEST / f"previa_ref_o_{nome}_to2.png")
    out = FL.F / "CG301A_o_to2.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
