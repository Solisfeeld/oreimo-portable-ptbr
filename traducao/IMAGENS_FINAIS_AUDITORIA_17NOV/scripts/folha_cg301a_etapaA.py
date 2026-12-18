#!/usr/bin/env python3
"""CG301A — FOLHA DA ETAPA A (glifos, 21/11): cada glifo português ao lado das letras inglesas de referência (1×, 6×, 12×, 24×) com
linhas-guia (topo das maiúsculas/ascendentes y 118, topo das minúsculas y 123, linha de base y 138), mapas de pixels, tabela de métricas,
detalhe do "ó" e TESTE DE LEITURA (vãos provisórios — o kerning manual é a Etapa B, ainda não feita). Só estudo.
  build/venv/bin/python folha_cg301a_etapaA.py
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
import folha_cg301a_diagramacao as FD  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
GUIAS = {118: (0, 90, 255), 123: (0, 170, 0), 139: (220, 0, 220)}      # borda de cima da linha 118 / 123; borda de baixo da 138 (= y 139)


def com_guias(m, pal, esc, guias=True):
    im = FG.img(m, pal, esc)
    if guias and esc >= 6:
        d = ImageDraw.Draw(im)
        for y, cor in GUIAS.items():
            yy = (y - 115) * esc; d.line([(0, yy), (im.size[0], yy)], fill=cor, width=max(1, esc // 6))
    return im


def mapa(m, esc=22):
    h, w = m.shape; ys = [y for y in range(h) if (m[y] > 0.02).any()]; y0, y1 = max(0, ys[0] - 1), min(h, ys[-1] + 2)
    im = Image.new("RGB", (w * esc + 40, (y1 - y0) * esc), "white"); d = ImageDraw.Draw(im)
    for y in range(y0, y1):
        d.text((2, (y - y0) * esc + 4), str(115 + y), fill=(120, 120, 120))
        for x in range(w):
            v = m[y, x]; c = tuple(int(G.VERDE[i] + v * (255 - G.VERDE[i])) for i in range(3))
            d.rectangle([40 + x * esc, (y - y0) * esc, 40 + (x + 1) * esc - 1, (y - y0 + 1) * esc - 1], fill=c, outline=(200, 200, 200))
            if v > 0.02:
                d.text((40 + x * esc + 7, (y - y0) * esc + 5), str(min(9, int(round(v * 9)))), fill=(0, 0, 0) if v > 0.5 else (60, 60, 60))
    return im


def main():
    g = FG.glifos(); Z = np.load(G.DEST / "glifos_v2.npz"); pal = FG.paleta(); W0 = G.original_w()
    novos = {"a": Z["a_manual"], "s": Z["s_manual"], "H": Z["H"], "l": Z["l"], "v": Z["v"], "ó": Z["o_acento"]}
    met = json.load(open(G.DEST / "metricas.json")); pares = met["pares"]
    grupos = [("a", [("a 1ª versão", Z["a_v1"]), ("a REFINADO (manual)", novos["a"])], ["o", "e", "u", "n"]),
              ("s", [("s 1ª versão", Z["s_v1"]), ("s REFINADO (manual)", novos["s"])], ["S", "e", "o", "n"]),
              ("H", [("H (estudo)", novos["H"])], ["h", "A", "n"]),
              ("l", [("l (haste do h)", novos["l"])], ["h", "i", "t"]),
              ("v", [("v (estudo)", novos["v"])], ["y", "u"]),
              ("ó", [("ó (estudo)", novos["ó"])], ["o", "i"])]
    P = [rot("CG301A — ETAPA A: GLIFOS de “História alternativa” (estudo — sem composição final; kerning manual = Etapa B, depois da sua aprovação)", 2900, FL.FB, 30),
         rot("linhas-guia (6× ou mais): azul = topo das maiúsculas/ascendentes (y 118) · verde = topo das minúsculas (y 123) · magenta = linha de base (borda de baixo da linha 138)", 2900),
         rot("letras de “História alternativa”: H i s t ó r i a · a l t e r n a t i v a → ORIGINAIS reaproveitados (desenho exato): i, t, r, e, n (e o “o” do ó) · CONSTRUÍDOS: H, l, v, ó · DESENHADOS À MÃO: a, s", 2900)]
    # tabela de métricas (texto)
    P.append(rot("MÉTRICAS (núcleo = cobertura > 0,5) — EN original × PT estudo", 2900, FL.FB, 24))
    for l in met["glifos"]:
        if l["origem"] == "EN original" and l["glifo"] in "AnotheriSyfu" and l["x"][0] in (89, 112, 130, 147, 159, 176, 194, 210, 270, 329, 336, 383) or l["origem"] == "PT estudo":
            P.append(rot(f"{l['origem']:<12} “{l['glifo']}”: largura núcleo {l['largura_nucleo']} / tinta {l['largura_tinta']} · y {l['topo']}–{l['base']} ({l['altura_nucleo']} linhas; tinta {l['topo_tinta']}–{l['base_tinta']}) · "
                         f"hastes em y 131: {l['hastes_y131']} · espessuras na coluna central: {l['espessura_coluna_central']} · contraforma fechada: {l['contraforma']['area']} px "
                         f"({l['contraforma']['largura']}×{l['contraforma']['altura']}) · antisserrilhado: {l['px_intermediarios']} px ({l['razao_intermediarios_nucleo']} por px de núcleo)", 2900))
    P.append(rot("pares do original (vão entre núcleos / vão efetivo): " + " · ".join(f"{p['par']} {p['vao_nucleo']}/{p['vao_efetivo']}" for p in pares), 2900))
    for nome, pts, refs in grupos:
        P.append(rot(f"GLIFO “{nome}” — PT ao lado das referências inglesas", 2900, FL.FB, 24))
        for esc in (1, 6, 12):
            itens = [pilha([rot(t, max(110, m.shape[1] * esc)), com_guias(m, pal, esc)], 0) for t, m in pts]
            itens += [pilha([rot(f"EN “{r}”", max(110, g[r].shape[1] * esc)), com_guias(g[r], pal, esc)], 0) for r in refs]
            P.append(lado(itens, 10 if esc > 1 else 30))
        it24 = [pilha([rot(t + " 24×", m.shape[1] * 24), com_guias(m, pal, 24)], 0) for t, m in pts[-1:]] + \
               [pilha([rot(f"EN “{refs[0]}” 24×", g[refs[0]].shape[1] * 24), com_guias(g[refs[0]], pal, 24)], 0)]
        P.append(lado(it24, 16))
        P.append(lado([pilha([rot(f"mapa de pixels “{nome}” (0–9 = cobertura de branco)", 17 * 22 + 40), mapa(pts[-1][1])], 0),
                       pilha([rot(f"mapa EN “{refs[0]}”", g[refs[0]].shape[1] * 22 + 40), mapa(g[refs[0]])], 0)], 20))
    # detalhe do ó
    o = g["o"]; ao = novos["ó"]; ac = Z["acento"]
    P += [rot("DETALHE DO “ó”: o “o” é o original exato; o agudo é traçado com a pena da fonte no peso do pingo do “i” (5 px de altura, y 116–121); folga de ~1 linha "
              "até o topo do “o” (y 122 só tem a ultrapassagem parcial do o), a mesma folga entre o pingo e a haste do “i” (y 123). O acento ACRESCENTA altura (tinta a partir de y 116, "
              "1 linha acima do topo das maiúsculas y 117) mas não muda a linha de base nem o corpo do “o”.", 2900, FL.FB, 20),
          lado([pilha([rot("“ó” 24×", ao.shape[1] * 24), com_guias(ao, pal, 24)], 0), pilha([rot("EN “i” 24× (pingo de referência)", g["i"].shape[1] * 24), com_guias(g["i"], pal, 24)], 0),
                pilha([rot("só o agudo — mapa", 17 * 22 + 40), mapa(ac)], 0)], 16)]
    # teste de leitura (vãos provisórios)
    g2 = dict(g); g2.update(novos)
    P.append(rot("TESTE DE LEITURA — vãos PROVISÓRIOS (os do original quando o par existe, 2 px nos demais; espaço 7 px) — NÃO é a composição: o kerning par a par é a Etapa B", 2900, FL.FB, 22))
    seqs = ["assa", "rosa", "sorte", "alternativa", "História"]
    for esc in (1, 6):
        itens = [pilha([rot(t, max(120, FG.compor(t, g2).shape[1] * esc)), FG.img(FG.compor(t, g2), pal, esc)], 0) for t in seqs]
        P.append(lado(itens, 30 if esc == 1 else 12) if esc == 1 else pilha([lado(itens[:3], 12), lado(itens[3:], 12)], 8))
    Wb, med = FD.compor_blocos([("História alternativa", FD.INICIO)], g2); ban = FD.banner(Wb, pal); cx = (0, 104, 480, 158)
    P.append(rot(f"no banner real (faixa refeita em verde liso exato; ícone intacto) — 1×, 2×, 4× · texto x {med[0]['x0']}–{med[0]['x1']} ({med[0]['largura']} px) · PROVISÓRIO", 2900, FL.FB, 22))
    P.append(lado([ban.crop(cx), ban.crop(cx).resize((960, 108), Image.NEAREST)], 20)); P.append(ban.crop(cx).resize((1920, 216), Image.NEAREST))
    out = FL.F / "CG301A_etapaA_glifos.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
