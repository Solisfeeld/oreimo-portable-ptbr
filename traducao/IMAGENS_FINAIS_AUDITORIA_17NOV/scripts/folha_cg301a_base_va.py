#!/usr/bin/env python3
"""CG301A — FOLHA: linha de base (i, v e frase inteira), par v-a (−2 / −1 px), conferência do l e do v. Só estudo; nada aprovado.
  build/venv/bin/python cg301a_base_va.py && build/venv/bin/python folha_cg301a_base_va.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402
import folha_cg301a_composicao as FC  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import folha_cg301a_s_bicos as SBF  # noqa: E402
import cg301a_base_va as B  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2800


def guias12(W, x0, x1, pal, esc=12):
    """recorte com guias: azul 118 (maiúsc./ascend.), verde 123 (altura-x), magenta 139,0 (linha de base), laranja 139,5 (ultrapassagem das curvas no original)"""
    im = FA.com_guias(W[:, x0:x1], pal, esc); d = ImageDraw.Draw(im)
    y = int((139.5 - 115) * esc); d.line([(0, y), (im.size[0], y)], fill=(255, 140, 0), width=max(1, esc // 6))
    return im


def desce(m, n=1):
    out = np.zeros_like(m); out[n:] = m[:-n]; return out


def main():
    pal = FG.paleta(); g = B.glifos(); info = json.load(open(G.DEST / "base_va.json"))
    pos0 = [tuple(p) for p in info["posicoes_anterior"]]; pv = {k: [tuple(p) for p in v] for k, v in info["posicoes_variantes"].items()}
    W0 = G.original_w(); orig = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")); ref1 = FE.ref_1x()
    Wa = SBF.compor(g, pos0); Wv2 = SBF.compor(g, pv["VA-2"]); Wv1 = SBF.compor(g, pv["VA-1"])
    ban = {"PT anterior": FC.faixa_pt(Wa, pal), "PT experimental VA-2 (v-a −2 px)": FC.faixa_pt(Wv2, pal), "PT experimental VA-1 (v-a −1 px)": FC.faixa_pt(Wv1, pal)}
    va = info["va"]
    P = [rot("CG301A — LINHA DE BASE (i, v e frase inteira) · PAR v-a · CONFERÊNCIA DO l E DO v — estudo; nada aprovado · aprovados intactos: H1, S2, A2, ó V1, t-ó 2, ó-r 3", LARG, FL.FB, 28)]
    P += [rot(t, LARG, FL.FB, 18) for t in (
        "CONCLUSÃO i: as 3 ocorrências são o “i” de “if” COPIADO EXATO (mesmos pixels, mesmas linhas 115–140) e terminam em 139,00 — a mesma linha de base do original (A, n, h, i, f, r = 139,00). "
        "Deslocamento necessário = 0 px. Descer 1 px poria o i em 140,00, 1 px ABAIXO de todas as letras retas (teste mostrado abaixo, não recomendado).",
        "Por que pode parecer flutuar: os vizinhos do i descem ABAIXO da base por desenho do original — gancho do t até 139,75, curvas (o, e) até 139,50 (linha laranja); é a mesma relação do “i” de “if route” no inglês.",
        "CONCLUSÃO v: na referência o v NÃO tem ponta aguda: termina num PÉ PLANO de ~6 px (26 px da imagem) assentado em 139,0 (como i 138,97, n 139,02, a 138,99 da própria referência). "
        "O v extraído termina em 139,10 → já na base; não flutua e não precisa de correção de geometria. Descer 1 px (teste) poria o pé em 140,10 e o topo dos braços abaixo da altura-x.",
        f"v-a: anterior núcleo {va['anterior']['vao_nucleo']} px (mín. por linha {va['anterior']['vao_min_por_linha']}, efetivo {va['anterior']['vao_efetivo']}) · "
        f"VA-2: núcleo {va['VA-2']['vao_nucleo']} (mín. por linha {va['VA-2']['vao_min_por_linha']}, efetivo {va['VA-2']['vao_efetivo']}; {va['VA-2']['px_encostados']} px claros ENCOSTADOS no alto: canto sup. dir. do braço do v × bico sup. do a, linhas 125–127; 0 compartilhados, 0 pontes) · "
        f"VA-1: núcleo {va['VA-1']['vao_nucleo']} (mín. por linha {va['VA-1']['vao_min_por_linha']}, efetivo {va['VA-1']['vao_efetivo']}; 0 encostados, 0 pontes)")]
    # 1. banners
    P.append(rot("1. BANNER — inglês original · referência PT (integrada a 1×) · PT anterior · PT experimental VA-2 · PT experimental VA-1", LARG, FL.FB, 22))
    itens = [("inglês original", orig), ("referência PT", ref1)] + list(ban.items())
    P.append(lado([pilha([rot(t, 480), Image.fromarray(a[104:157, :480])], 0) for t, a in itens[:3]], 20))
    P.append(lado([pilha([rot(t, 480), Image.fromarray(a[104:157, :480])], 0) for t, a in itens[3:]], 20))
    for esc in (2, 4):
        for t, a in itens:
            im = FE.ref_escala(esc) if t == "referência PT" else Image.fromarray(a[104:157, :480]).resize((480 * esc, 53 * esc), Image.NEAREST)
            P.append(pilha([rot(f"{t} {esc}×", LARG), im], 0))
    # 2. todas as letras 12× com guias
    P.append(rot("2. TODAS AS LETRAS 12× — guias: azul 118 · verde 123 · MAGENTA 139,0 = linha de base · LARANJA 139,5 = até onde as curvas do original ultrapassam", LARG, FL.FB, 22))
    for t, Wx in (("PT anterior", Wa), ("PT experimental VA-2", Wv2), ("PT experimental VA-1", Wv1)):
        P.append(pilha([rot(f"{t} — “História”", LARG), guias12(Wx, pos0[0][1] - 3, pos0[7][2] + 4, pal)], 0))
        P.append(pilha([rot(f"{t} — “Alternativa”", LARG), guias12(Wx, pos0[8][1] - 3, pos0[-1][2] + 5, pal)], 0))
    P.append(pilha([rot("INGLÊS ORIGINAL — “Another” (mesmas guias)", LARG), guias12(W0[115:141], 86, 194, pal)], 0))
    P.append(pilha([rot("INGLÊS ORIGINAL — “Story” e “if route”", LARG), lado([guias12(W0[115:141], 207, 290, pal), guias12(W0[115:141], 326, 430, pal)], 30)], 0))
    # 3. os três i
    P.append(rot("3. AS TRÊS OCORRÊNCIAS DO “i” — vizinhança 12× · ANTERIOR = EXPERIMENTAL (0 px; já na base) · TESTE 1 px abaixo (NÃO recomendado) · “if” original", LARG, FL.FB, 22))
    ii = [k for k, p in enumerate(pos0) if p[0] == "i"]
    gi = dict(g); gi["i"] = desce(g["i"]); Wti = SBF.compor(gi, pos0)
    for n, k in enumerate(ii, 1):
        x0, x1 = pos0[k - 1][1] - 2, pos0[k + 1][2] + 3
        P.append(lado([pilha([rot(f"i nº {n} (x {pos0[k][1]}) — anterior = experimental", (x1 - x0) * 12), guias12(Wa, x0, x1, pal)], 0),
                       pilha([rot(f"TESTE: i nº {n} 1 px abaixo (fica em 140,0)", (x1 - x0) * 12), guias12(Wti, x0, x1, pal)], 0)], 30))
    P.append(pilha([rot("inglês original “if” (o mesmo i, na mesma linha 139,0)", LARG), guias12(W0[115:141], 326, 349, pal)], 0))
    # 4. o v
    P.append(rot("4. O “v” — anterior = experimental (pé em 139,10) · referência PT · TESTE 1 px abaixo (NÃO recomendado) · pé a 48×", LARG, FL.FB, 22))
    js_v = [d for d in json.load(open(G.DEST / "glifos_referencia_contorno.json")) if d["glifo"] == "v_1"][0]
    gv = dict(g); gv["v"] = desce(g["v"]); Wtv = SBF.compor(gv, pos0); kv = [k for k, p in enumerate(pos0) if p[0] == "v"][0]
    x0, x1 = pos0[kv - 1][1] - 2, pos0[kv + 1][2] + 3
    for esc in (12, 24):
        P.append(lado([pilha([rot(f"v {esc}× — anterior/experimental", 20 * esc), FA.com_guias(g["v"], pal, esc)], 0),
                       pilha([rot(f"referência PT {esc}×", 20 * esc), SBF.ref_recorte(js_v, 20, esc)], 0),
                       pilha([rot(f"TESTE v 1 px abaixo {esc}×", 20 * esc), FA.com_guias(desce(g["v"]), pal, esc)], 0)], 20))
    P.append(lado([pilha([rot("i-v-a 12× — anterior", (x1 - x0) * 12), guias12(Wa, x0, x1, pal)], 0), pilha([rot("TESTE v 1 px abaixo", (x1 - x0) * 12), guias12(Wtv, x0, x1, pal)], 0)], 30))
    P.append(lado([pilha([rot("pé do v 48× (linhas 133–139)", 500), SBF.janela(g["v"], 133, 139, 3, 15)], 0),
                   pilha([rot("referência PT (pé)", 500), SBF.ref_recorte(js_v, 12, 48, 133, 140, 3)], 0)], 30))
    # 5. v-a
    P.append(rot("5. PAR v-a — o a final desliza −2 px (VA-2) e −1 px (VA-1); o v fica parado · 12×, 24×, 48×", LARG, FL.FB, 22))
    kv_, ka = kv, kv + 1; x0, x1 = pos0[kv_][1] - 2, pos0[ka][2] + 3
    for esc in (12, 24):
        P.append(lado([pilha([rot(f"{t} {esc}×", (x1 - x0) * esc), guias12(Wx, x0, x1, pal, esc)], 0)
                       for t, Wx in (("ANTERIOR", Wa), ("VA-2", Wv2), ("VA-1", Wv1))], 20))
    j0, j1 = pos0[kv_][2] - 4, pos0[ka][1] + 4
    P.append(lado([pilha([rot(f"{t} 48× (linhas 122–131)", 600), SBF.janela(Wx, 122, 131, j0, j1)], 0) for t, Wx in (("ANTERIOR", Wa), ("VA-2", Wv2), ("VA-1", Wv1))], 20))
    P.append(lado([pilha([rot(f"{t} 48× (linhas 131–139)", 600), SBF.janela(Wx, 131, 139, j0, j1)], 0) for t, Wx in (("ANTERIOR", Wa), ("VA-2", Wv2), ("VA-1", Wv1))], 20))
    P.append(rot("medição v-a (critério anterior: núcleo = cobertura > 0,5; vão efetivo = fundo real médio entre os núcleos; ritmo da frase: na/at/ti/iv = 3,2–3,7 de efetivo):", LARG, FL.FB, 18))
    for k, v in va.items():
        P.append(rot(f"   {k}: vão de núcleo {v['vao_nucleo']} px · mínimo por linha {v['vao_min_por_linha']} px (linha {v['linhas_no_minimo']}) · efetivo {v['vao_efetivo']} · "
                     f"pontes de AA {v['pontes_aa']} · pixels compartilhados {v['px_tinta_dos_dois']} · pixels claros encostados {v['px_encostados']}", LARG))
    # 6. l
    P.append(rot("6. O “l” × haste do “h” inglês — 12×, 24× e 48× (topo e base) · l: haste 6,0 px (h: 5,5 — diferença de peso já conhecida, mantida) · topo 117,67 (h 117,75) · base 138,86 (h 139,00: −0,14 px, imperceptível)", LARG, FL.FB, 20))
    h = W0[115:141, 157:166].copy(); h[:, 0] = 0                       # x 157 = gancho do t vizinho
    for esc in (12, 24):
        P.append(lado([pilha([rot(f"l {esc}×", 9 * esc), FA.com_guias(g["l"], pal, esc)], 0), pilha([rot(f"h inglês (haste) {esc}×", 9 * esc), FA.com_guias(h, pal, esc)], 0)], 40))
    P.append(lado([pilha([rot("l topo 48×", 420), SBF.janela(g["l"], 116, 120, 0, 9)], 0), pilha([rot("h topo 48×", 420), SBF.janela(h, 116, 120, 0, 9)], 0),
                   pilha([rot("l base 48×", 420), SBF.janela(g["l"], 136, 139, 0, 9)], 0), pilha([rot("h base 48×", 420), SBF.janela(h, 136, 139, 0, 9)], 0)], 20))
    # 7. mapas
    P.append(rot("7. MAPA DOS PIXELS MODIFICADOS (vermelho) — anterior → VA-2 e anterior → VA-1", LARG, FL.FB, 22))
    ma = ban["PT anterior"][:, :480]
    for t in ("PT experimental VA-2 (v-a −2 px)", "PT experimental VA-1 (v-a −1 px)"):
        b = ban[t][:, :480]; dif = (b != ma).any(-1); ys, xs = np.where(dif)
        mp = np.full((272, 480, 3), 255, np.uint8); mp[b.sum(-1) < 600] = (200, 200, 200); mp[dif] = (230, 0, 0)
        P.append(rot(f"{t}: {int(dif.sum())} px, x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} (só o a final); resto idêntico", LARG))
        P.append(Image.fromarray(mp[100:160]).resize((1440, 180), Image.NEAREST))
    # 8. tabelas
    P.append(rot("8. TABELA DA LINHA DE BASE (posição vertical de cada letra; borda inferior subpixel: retas = mediana das colunas que chegam à base; curvas/gancho/pé = máxima)", LARG, FL.FB, 22))
    for r in info["tabela"]:
        P.append(rot(f"   {r['n']:2d}. “{r['letra']}” x {r['x'][0]}–{r['x'][1]} · y {r['y_tinta'][0]}–{r['y_tinta'][1]} · {r['classe']} · esperada {r['base_esperada']:.2f} · encontrada {r['base_encontrada']:.2f} · "
                     f"diferença {r['diferenca']:+.2f} · {r['origem']}", LARG))
    P.append(rot("   leitura: i, r, A, n, t, ó, e = exatamente como no original · H e l −0,14 (ficam 0,14 px mais altos; imperceptível) · s e a (referência) chegam a 139,10: ultrapassam menos que as curvas inglesas (139,50) — "
                 "informação, não deslocamento · v +0,10 (pé plano na base) · NENHUMA letra deslocada de 1 px ou mais", LARG))
    P.append(rot("TABELA DE DESLOCAMENTOS: verticais = nenhum (i 0 px, v 0 px; testes de 1 px só para comparação) · horizontais = só o a final: VA-2 −2 px / VA-1 −1 px · todos os demais 0", LARG, FL.FB, 18))
    out = FL.F / "CG301A_base_va.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)
    for t, nome in (("PT experimental VA-2 (v-a −2 px)", "VA2"), ("PT experimental VA-1 (v-a −1 px)", "VA1")):
        Image.fromarray(ban[t][:, :480]).save(G.DEST / f"previa_ref_{nome}.png")


if __name__ == "__main__":
    main()
