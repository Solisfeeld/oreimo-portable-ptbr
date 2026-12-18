#!/usr/bin/env python3
"""CG301A — FOLHA DE EXTRAÇÃO DE GLIFOS + 1ª COMPOSIÇÃO EXPERIMENTAL "⚠ História Alternativa" (21/11). Só estudo; nada promovido.
  build/venv/bin/python cg301a_glifos_referencia.py && build/venv/bin/python cg301a_composicao_ref.py && build/venv/bin/python folha_cg301a_extracao.py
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
import cg301a_referencia_escala as RS  # noqa: E402
import cg301a_glifos_referencia as R  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402
import cg301a_metricas as M  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2800
EN_ORIGEM = {"A": (88, 110, "“A” de “Another”"), "n": (111, 128, "“n” de “Another”"), "t": (146, 158, "“t” de “Another”"),
             "e": (175, 192, "“e” de “Another”"), "r": (193, 206, "“r” de “Another”"), "i": (328, 334, "“i” de “if”")}
OX_ICONE = 336 - 55 * R.S          # referência alinhada pelo ícone (começa em x 336 da imagem ≈ x 55 da textura)


def ref_1x():
    """a referência inteira integrada por área na grade da textura (só para VER a referência em 1×; alinhada pelo ícone)"""
    r = RS.ref_rgb(); out = np.full((272, 512, 3), 255.0)
    for ch in range(3):
        My = RS.pesos(272, R.S, R.OY, r.shape[0]); Mx = RS.pesos(512, R.S, OX_ICONE, r.shape[1])
        cob_y = My.sum(1) > 0.999; cob_x = Mx.sum(1) > 0.999
        v = My @ r[..., ch] @ Mx.T; out[..., ch] = np.where(cob_y[:, None] & cob_x[None, :], v, 255)
    return out.clip(0, 255).astype(np.uint8)


def ref_escala(esc):
    """a referência na escala esc× da textura (redução da própria imagem; só para visualização)"""
    im = Image.open(RS.REF).convert("RGB"); f = esc / R.S
    im = im.resize((round(im.size[0] * f), round(im.size[1] * f)), Image.LANCZOS)
    x0 = round((OX_ICONE) * f); y0 = round((R.OY + R.S * 104) * f)
    tela = Image.new("RGB", (480 * esc, 53 * esc), "white"); tela.paste(im, (x0, -y0)); return tela


def contorno_sobre(gl, d, w, lab, esc=24):
    """glifo 1× a esc× (cores da paleta) + contorno 0,5 da letra da referência (pontos vermelhos) na mesma escala"""
    pal = FG.paleta(); im = FG.img(gl, pal, esc).convert("RGB"); dr = ImageDraw.Draw(im)
    m = np.isin(lab, d["ks"]); er = m.copy(); er[1:-1, 1:-1] = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
    y115 = R.S * 115 + R.OY
    for y, x in zip(*np.where(m & ~er)):
        X = (x + 0.5 - d["x_ref_coluna0"]) / R.S * esc; Y = (y + 0.5 - y115) / R.S * esc
        dr.ellipse([X - 2, Y - 2, X + 2, Y + 2], fill=(230, 0, 0))
    for k in range(gl.shape[1] + 1):
        dr.line([(k * esc, 0), (k * esc, im.size[1])], fill=(200, 200, 200))
    return im


def main():
    pal = FG.paleta(); comp = json.load(open(G.DEST / "composicao_ref.json")); Wc = np.load(G.DEST / "composicao_ref_maiuscula.npy")
    W0 = G.original_w(); en = CR.K.glifos()
    occ_c, info_c = CR.carregar("contorno"); occ_d, _ = CR.carregar("direta"); esc_c = CR.escolher(occ_c)
    Lref = R.letras_ref("contorno"); w = R.cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False
    lab, _ = R.componentes(m)
    cont = {}; refd = {}
    for d in Lref:
        cont[d["ch"]] = cont.get(d["ch"], 0) + 1; refd[(d["ch"], cont[d["ch"]])] = d
    orig = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")); prev = FC.faixa_pt(Wc, pal); r1 = ref_1x()
    P = [rot("CG301A — EXTRAÇÃO DE GLIFOS (inglês original + imagem de referência PT) e 1ª COMPOSIÇÃO EXPERIMENTAL “⚠ História Alternativa” — estudo, nada aprovado", LARG, FL.FB, 30)]
    P += [rot(t, LARG) for t in (
        "PRIORIDADE: 1º inglês original do CG301A (A, i, t, r, e, n = pixels reais recortados, vizinhos limpos) · 2º imagem de referência PT (H, s, ó, a, l, v) · 3º ajustes manuais: NENHUM (0 px editados).",
        "LIMITAÇÃO DA REFERÊNCIA (medida): 2000×181 WebP com perda (12 190 cores); escala ≈ 4,144 (NÃO inteira); bordas com rampa de ~5 px (≈ 1,2 px da textura) e halo de nitidez; "
        "o ÍCONE e as FAIXAS da referência foram REDESENHADOS (cantos arredondados, pingo redondo) → não é ampliação dos pixels de uma textura: cópia pixel a pixel exata é impossível.",
        "Por isso cada letra da referência é INTEGRADA POR ÁREA na grade da textura (= rasterização do desenho dela): CONTORNO = borda onde a rampa cruza 0,5 (posição da borda desenhada), "
        "integrada sem o desfoque; DIRETA = cobertura como está (herda o desfoque). Sem redimensionar para caber, sem afinar/engrossar, sem suavização genérica.",
        "Métrica da referência na grade da textura (alinhada pela faixa verde): linha de base 138,98 (original 139,0) · altura-x 122,9 (123) · maiúsculas 117,55 (117/118) · "
        "hastes ≈ 6,0 px (original 5,5) → a fonte da referência é ~9 % MAIS PESADA; pingo do i 2 linhas mais alto (116 × 118).")]
    # 1. três referências
    P.append(rot("1. LADO A LADO — imagem completa 1× (y 104–157, x 0–480): original · referência (integrada a 1×, alinhada pelo ícone) · prévia PT", LARG, FL.FB, 22))
    tri = [("CG301A inglês original", Image.fromarray(orig[104:157, :480])), ("imagem de referência PT (integrada a 1× por área)", Image.fromarray(r1[104:157, :480])),
           ("PRÉVIA PT (glifos extraídos)", Image.fromarray(prev[104:157, :480]))]
    P.append(lado([pilha([rot(t, 480), im], 0) for t, im in tri], 20))
    P.append(rot("a prévia na imagem 480×272 inteira (o resto da textura = original)", LARG))
    P.append(lado([Image.fromarray(orig[:, :480]), Image.fromarray(prev[:, :480])], 20))
    for esc in (2, 4):
        P.append(rot(f"banner {esc}× — original (sem interpolação) · referência (a própria imagem reduzida a {esc}×, só para ver) · prévia (sem interpolação)", LARG, FL.FB, 20))
        for t, im in ((tri[0][0], tri[0][1].resize((480 * esc, 53 * esc), Image.NEAREST)), ("imagem de referência PT", ref_escala(esc)),
                      (tri[2][0], tri[2][1].resize((480 * esc, 53 * esc), Image.NEAREST))):
            P.append(pilha([rot(t, LARG), im], 0))
    # 2. inventário
    P.append(rot("2. INVENTÁRIO LETRA A LETRA — “História Alternativa” (cada ocorrência; letra repetida = o MESMO glifo)", LARG, FL.FB, 22))
    for i, (c, xn, xf) in enumerate(comp["posicoes"]):
        g = en[c] if c in CR.DO_INGLES else esc_c[c]["g"]; md = M.medir(g, c)
        if c in CR.DO_INGLES:
            x0, x1, nome = EN_ORIGEM[c]; ident = bool(np.array_equal(g, W0[115:141, x0:x1 + 1]))
            linha = (f"{i + 1:2d}. “{c}” x {xn}–{xf} ← INGLÊS ORIGINAL: {nome}, textura x {x0}–{x1}, y 115–140 · caixa {g.shape[1]}×26, núcleo {md['largura_nucleo']}×{md['altura_nucleo']} (y {md['topo']}–{md['base']}) · "
                     f"sem reamostragem · 0 px modificados · idêntico ao recorte da textura: {'SIM' if ident else 'NÃO'}")
        else:
            n = esc_c[c]["n"]; d = refd[(c, n)]
            linha = (f"{i + 1:2d}. “{c}” x {xn}–{xf} ← REFERÊNCIA PT, ocorrência {n} de {len(esc_c[c]['desvios'])} (x {d['x_ref'][0]}–{d['x_ref'][1]}, y {d['y_ref'][0]}–{d['y_ref'][1]} da imagem"
                     f"{', + acento/pingo' if d['sinal'] else ''}) · caixa {g.shape[1]}×26, núcleo {md['largura_nucleo']}×{md['altura_nucleo']} (y {md['topo']}–{md['base']}) · "
                     f"REAMOSTRADO: integração por área do contorno 0,5 (4,144 → 1), fase horizontal {d['fase']} · 0 px modificados · forma = a da referência (contorno abaixo); "
                     f"não existe versão 1× da referência para comparar pixel a pixel")
        P.append(rot(linha, LARG))
    P.append(rot("ocorrência escolhida = a mais parecida com a média das ocorrências (desvio médio por pixel): " +
                 " · ".join(f"{c}: {d['desvios']} → {d['n']}" for c, d in esc_c.items() if len(d["desvios"]) > 1), LARG))
    # 3. glifos da referência
    P.append(rot("3. GLIFOS DA REFERÊNCIA (H, s, ó, a, l, v) — 24×: contorno da letra na referência (pontos vermelhos) sobre o glifo 1× extraído · a letra na referência (mesma escala) · modo DIRETA (com o desfoque)", LARG, FL.FB, 22))
    for c in "Hsóalv":
        n = esc_c[c]["n"]; d = refd[(c, n)]; g = esc_c[c]["g"]; gd = dict(occ_d[c])[n]
        crop = RS.ref_rgb()[int(R.S * 115 + R.OY):int(R.S * 141 + R.OY), int(d["x_ref_coluna0"]):int(d["x_ref_coluna0"] + g.shape[1] * R.S)].astype(np.uint8)
        ci = Image.fromarray(crop); ci = ci.resize((round(ci.size[0] * 24 / R.S), round(ci.size[1] * 24 / R.S)), Image.NEAREST)
        P.append(lado([pilha([rot(f"“{c}” extraído (contorno) + contorno da referência", 400), contorno_sobre(g, d, w, lab)], 0),
                       pilha([rot("a letra na referência (24× da textura)", 400), ci], 0),
                       pilha([rot("modo DIRETA (herda o desfoque)", 400), FA.com_guias(gd, pal, 24)], 0),
                       pilha([rot("1× · 4× · 12×", 300), lado([FG.img(g, pal, 1), FG.img(g, pal, 4), FA.com_guias(g, pal, 12)], 10)], 0)], 16))
        P.append(rot(f"   “{c}”: " + FC.linha_medida("extraído", g), LARG))
    # 4. validação: letras comuns
    P.append(rot("4. VALIDAÇÃO DO MÉTODO — as letras que existem nas DUAS fontes: inglês original (usado) × a mesma letra extraída da referência (NÃO usada) · 12×", LARG, FL.FB, 22))
    for c in "Aitren":
        v = comp["validacao_letras_comuns"][c]; gr = esc_c[c]["g"]
        P.append(lado([pilha([rot(f"EN “{c}” (usado)", 260), FA.com_guias(en[c], pal, 12)], 0), pilha([rot(f"REF “{c}” (só validação)", 260), FA.com_guias(gr, pal, 12)], 0),
                       pilha([rot("medidas", 1500)] + [rot(FC.linha_medida(f"EN {c}", en[c]), 1500), rot(FC.linha_medida(f"REF {c}", gr), 1500),
                                                       rot(f"dif. média {v['dif_media']}/px · IoU do núcleo {v['iou_nucleo']} · tinta EN {v['tinta_a']} × REF {v['tinta_b']}", 1500)], 0)], 16))
    # 5. altura e espessura
    P.append(rot("5. ALTURA E ESPESSURA — todos os glifos da prévia", LARG, FL.FB, 22))
    for c in "HistóraAlenv":
        g = en[c] if c in CR.DO_INGLES else esc_c[c]["g"]
        P.append(rot(f"   {'EN ' if c in CR.DO_INGLES else 'REF'} " + FC.linha_medida(c, g), LARG))
    # 6. composição a 12× e kerning
    P.append(rot("6. PRÉVIA a 12× (guias: azul y 118 · verde y 123 · magenta base) × “Another Story” original", LARG, FL.FB, 22))
    pos = comp["posicoes"]; i_esp = 8
    for nome, Wm, (x0, x1) in (("PRÉVIA História", Wc, (pos[0][1] - 2, pos[i_esp - 1][2] + 3)), ("EN Another", W0, (87, 194)),
                               ("PRÉVIA Alternativa", Wc, (pos[i_esp][1] - 2, pos[-1][2] + 3)), ("EN Story / if route", W0, (207, 289))):
        P.append(pilha([rot(nome, LARG), FA.com_guias(Wm[:, x0:x1] if Wm.shape[0] == 26 else Wm[115:141, x0:x1], pal, 12)], 0))
    P.append(rot(f"7. KERNING PAR A PAR — prévia x {comp['x_inicio']}–{comp['x_fim']} = {comp['largura']} px (EN “Another Story if route” 338 px; texto da referência ≈ 281 px) · "
                 f"espaço a␣A: núcleo {comp['espaco']['vao_nucleo']} → efetivo {comp['espaco']['efetivo']} (EN r␣S 7,62; na referência {[d['vao_ref_tex'] for d in comp['espacamento_da_referencia'] if d['par'] == 'aA'][0]} entre núcleos)", LARG, FL.FB, 20))
    esp_ref = {d["par"]: d["vao_ref_tex"] for d in comp["espacamento_da_referencia"]}
    for t in comp["pares"]:
        P.append(rot(f"   {t['par']}: vão de núcleo {t['vao_nucleo']} px → efetivo {t['efetivo']} · par inglês de referência “{t['ref']}” {t['ref_efetivo']} · "
                     f"na imagem de referência: {esp_ref.get(t['par'], '—')} px entre núcleos · contato de borda {t['contato_borda']} px · opções {t['opcoes']}", LARG))
    # 8. mapa de pixels alterados
    dif = (prev[:, :480] != orig[:, :480]).any(-1); ys, xs = np.where(dif)
    mapa = np.full((272, 480, 3), 255, np.uint8); mapa[orig[:, :480].sum(-1) < 600] = (200, 200, 200); mapa[dif] = (230, 0, 0)
    P.append(rot(f"8. MAPA DE PIXELS ALTERADOS (vermelho) — prévia × original: {int(dif.sum())} px, todos em x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} "
                 f"(texto); ícone, faixas e resto da textura intactos · cores usadas: só as {len(pal)} da faixa original", LARG, FL.FB, 20))
    P.append(Image.fromarray(mapa[100:160]).resize((480 * 3, 60 * 3), Image.NEAREST))
    out = FL.F / "CG301A_extracao_glifos_referencia.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)
    Image.fromarray(prev[:, :480]).save(G.DEST / "previa_ref_Historia_Alternativa.png")


if __name__ == "__main__":
    main()
