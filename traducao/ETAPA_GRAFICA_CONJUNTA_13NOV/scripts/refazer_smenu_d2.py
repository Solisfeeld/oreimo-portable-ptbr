#!/usr/bin/env python3
"""Etapa gráfica (lote 5): bd_smenu.gim do DISCO 2 (nomes das personagens na seleção do minijogo) — cópia isolada.

  build/venv/bin/python refazer_smenu_d2.py SAIDA.png --fonte CAMINHO.otf --tam N [--espaco PX] [--negrito R]

A arte JP do Disco 2 (128×208 = 8 faixas de 26 px) tem, em cada faixa: um arabesco roxo dos dois lados (com as pequenas
asas/folhas), o nome numa cor própria da personagem, um contorno branco de ~2 px e um brilho rosa de ~2 px.
Este script parte SÓ dessa arte (não usa o rascunho antigo nem nada do Disco 1):
  1. ARABESCO LIMPO: o arabesco é o mesmo desenho nas 8 faixas; cada nome esconde um trecho diferente dele. Para cada
     pixel da faixa toma-se a mediana das faixas em que ele NÃO está sob o nome/contorno/brilho. O miolo que todas as
     faixas escondem (onde ficam os nomes de 2 kanji) não é conhecido: fica transparente e é medido (coluna a coluna)
     para garantir que o nome PT o cubra — nada é inventado.
  2. CONTORNO E BRILHO: medidos no JP em função da distância à letra (cor e alfa medianos por distância, só onde não há
     arabesco por baixo) e reaplicados em volta das letras PT.
  3. LETRAS: cor chapada de cada nome amostrada do JP; mesma fonte, mesmo corpo e mesmo espaçamento nos 7 nomes;
     centralizadas no eixo do JP (x = 63,5) e na altura das letras JP.
  4. "???" (8ª faixa) não tem tradução: fica idêntica ao JP, pixel a pixel.
  5. PALETA: os pixels alterados vão à cor mais próxima da paleta JP (256 cores, P8, sem reconversão).
"""
import argparse
import glob
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
NOMES = ["Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Sena", None]      # None = "???" (igual ao JP)
JP_NOMES = ["桐乃", "黒猫", "沙織", "麻奈実", "あやせ", "加奈子", "瀬菜", "???"]
AH, W, SS = 26, 128, 4
COR_DOMINANTE = False


def mascaras(r):
    rgb, al = r[..., :3].astype(int), r[..., 3].astype(int)
    hsv = cv2.cvtColor(r[..., :3].astype(np.uint8).reshape(-1, 1, 3), cv2.COLOR_RGB2HSV).reshape(AH, W, 3).astype(int)
    h = hsv[..., 0] * 2
    mx, mn = rgb.max(2), rgb.min(2)
    roxo = (al > 20) & (h >= 250) & (h <= 295) & (hsv[..., 1] > 70) & (mx < 200)
    claro = (al > 120) & (mn > 170)
    letra = (al > 200) & ~roxo & ~claro & (mx - mn > 60)
    return roxo, letra


# Contorno branco + brilho rosa medidos no JP em função da distância ao miolo da letra (cobertura > 50 %), nas faixas
# 桐乃, 沙織 e 瀬菜 (mediana dos pixels sem arabesco por baixo): (distância, R, G, B, alfa)
PERFIL = [(0.0, 255, 252, 253, 255), (1.0, 255, 249, 252, 255), (1.5, 254, 243, 247, 252), (2.0, 250, 214, 228, 245),
          (2.5, 246, 176, 207, 218), (3.0, 243, 152, 193, 140), (3.5, 243, 140, 186, 82), (4.0, 243, 140, 186, 42),
          (4.5, 243, 140, 186, 12), (5.0, 243, 140, 186, 0)]


def nucleo_letra(r):
    """miolo das letras JP da faixa: pixels mais perto da cor do nome que do branco (inclui o antisserrilhado forte)"""
    roxo, letra = mascaras(r)
    if COR_DOMINANTE:
        # v3: cor DOMINANTE (moda) do miolo das letras JP; a mediana incluía o antisserrilhado e clareava a cor
        # (Ayase 246,103,111 × JP 245,51,60 — apontado pelo Mike, 14/11)
        from collections import Counter
        cor = np.array(Counter(map(tuple, r[letra][:, :3].round().astype(int))).most_common(1)[0][0], float)
    else:
        cor = np.median(r[letra][:, :3], 0)
    v, w = 255 - r[..., :3], 255 - cor
    cob = np.clip((v * w).sum(2) / (w * w).sum(), 0, 1)
    cob[roxo | (r[..., 3] < 200)] = 0
    return cob > 0.5, cor


def analisar(jp):
    """-> arabesco limpo (26×128 RGBA, float), máscara 'conhecido', cor de cada nome"""
    ds, tab = np.array([p[0] for p in PERFIL]), np.array([p[1:] for p in PERFIL], float)
    puros, desf, cores, proprios = [], [], [], []
    for i in range(8):
        r = jp[i * AH:(i + 1) * AH].astype(float)
        nuc, cor = nucleo_letra(r)
        cores.append(cor)
        dist = cv2.distanceTransform((~nuc).astype(np.uint8), cv2.DIST_L2, 5)
        p = r.copy(); p[dist < 5.0] = np.nan                    # fora do contorno e do brilho: pixel do JP como está
        puros.append(p)
        proprios.append(dist >= 5.0)
        # entre 3 e 5 px da letra o brilho rosa é fraco (alfa ≤ 0,55): desfaz-se a mistura para recuperar o arabesco
        ah = np.interp(dist, ds, tab[:, 3]) / 255
        rosa = np.stack([np.interp(dist, ds, tab[:, k]) for k in range(3)], -1)
        ao = r[..., 3] / 255
        ab = np.clip((ao - ah) / np.maximum(1 - ah, 1e-6), 0, 1)
        cb = (r[..., :3] * ao[..., None] - rosa * ah[..., None]) / np.maximum(ab * (1 - ah), 1e-6)[..., None]
        q = np.concatenate([np.clip(cb, 0, 255), ab[..., None] * 255], -1)
        q[ab < 0.08] = 0
        q[(dist < 3.0) | (dist >= 5.0)] = np.nan
        q[:, 41:89] = np.nan            # no miolo (sob os nomes de 2 kanji) só valem os pixels puros: desfazer a mistura
        desf.append(q)                  # colado às letras deixava pontos falsos
    with np.errstate(all="ignore"):
        a1, a2 = np.nanmedian(np.stack(puros), 0), np.nanmedian(np.stack(desf), 0)
    plate = np.where(np.isnan(a1), a2, a1)
    conhecido = ~np.isnan(plate).any(2)
    plate[~conhecido] = 0
    plate[plate[..., 3] < 8] = 0
    # MIOLO: onde alguma faixa deixa ver o que há atrás do nome (vãos do "???", alto e baixo da faixa) não há arabesco
    # (conferido: 0 pixels roxos entre os conhecidos de x 41–88). O resto do miolo, que nenhuma faixa mostra, é tratado
    # como transparente pela mesma evidência; a máscara 'conhecido' continua marcando o que não foi visto.
    return plate, conhecido, cores, proprios


def desenhar(fonte, tam, texto, espaco, negrito):
    """máscara de cobertura (26×128, float 0–1) do texto centrado em x = 63,5; linha de base comum; superamostragem 4×"""
    f = ImageFont.truetype(fonte, tam * SS)
    larg = [f.getlength(c) for c in texto]
    total = sum(larg) + espaco * SS * (len(texto) - 1)
    m = Image.new("L", (W * SS, AH * SS), 0)
    d = ImageDraw.Draw(m)
    cap = f.getbbox("K", anchor="ls")                           # altura das maiúsculas: centra-se a maiúscula em y = 12,5
    base = (12.5 * SS) - (cap[1] + cap[3]) / 2 + DY * SS
    x = 63.5 * SS + SS / 2 - total / 2
    for c, lw in zip(texto, larg):
        d.text((x, base), c, font=f, fill=255, anchor="ls")
        x += lw + espaco * SS
    if negrito:
        m = m.filter(ImageFilter.MaxFilter(2 * int(round(negrito * SS)) + 1))
    return m


DY = 0.0


def main():
    global DY, COR_DOMINANTE
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--fonte", required=True); ap.add_argument("--tam", type=float, required=True)
    ap.add_argument("--espaco", type=float, default=0.0); ap.add_argument("--negrito", type=float, default=0.0)
    ap.add_argument("--dy", type=float, default=0.0); ap.add_argument("--so-plate")
    ap.add_argument("--espaco-nome", action="append", default=[], help="NOME=PX: espaçamento entre letras só desse nome")
    ap.add_argument("--limpar-residuos", action="store_true", help="v2: remove restos do brilho rosa dos kanji longe do nome PT")
    ap.add_argument("--cor-dominante", action="store_true", help="v3: cor de cada nome = cor dominante do miolo JP")
    a = ap.parse_args()
    DY = a.dy
    COR_DOMINANTE = a.cor_dominante
    jp = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__bd_smenu.gim.png"))[0]).convert("RGBA"))
    plate, conhecido, cores, proprios = analisar(jp)
    if a.so_plate:
        Image.fromarray(plate.round().astype(np.uint8), "RGBA").save(a.so_plate)
        cols = np.where(~conhecido.all(0))[0]
        print("colunas com miolo desconhecido:", cols.min(), "–", cols.max(), "| pixels desconhecidos:", int((~conhecido).sum()))
        return
    ds = np.array([p[0] for p in PERFIL])
    tab = np.array([p[1:] for p in PERFIL], float)
    esp = dict((x.split("=")[0], float(x.split("=")[1])) for x in a.espaco_nome)
    out = jp.copy().astype(float)
    rel, nres = [], {}
    for i, nome in enumerate(NOMES):
        if nome is None:
            continue
        m4 = desenhar(a.fonte, int(round(a.tam)), nome, esp.get(nome, a.espaco), a.negrito)
        cob = np.array(m4.resize((W, AH), Image.BOX)).astype(float) / 255
        d4 = cv2.distanceTransform((np.array(m4) < 128).astype(np.uint8), cv2.DIST_L2, 5) / SS
        dist = cv2.resize(d4, (W, AH), interpolation=cv2.INTER_AREA)
        cel = plate.copy()
        # fora do nome JP desta faixa valem os PRÓPRIOS pixels JP da faixa (idênticos, sem passar pela mediana);
        # o arabesco limpo só entra onde o nome JP desta faixa escondia o desenho
        cel[proprios[i]] = jp[i * AH:(i + 1) * AH].astype(float)[proprios[i]]
        # contorno + brilho pelo perfil medido (interpolado na distância), composto sobre o arabesco
        halo = np.stack([np.interp(dist, ds, tab[:, k], left=tab[0, k], right=0 if k == 3 else tab[-1, k]) for k in range(4)], -1)
        halo[dist > ds[-1], 3] = 0
        ah = halo[..., 3:] / 255
        ab = cel[..., 3:] / 255
        ao = ah + ab * (1 - ah)
        cel[..., :3] = np.where(ao > 0, (halo[..., :3] * ah + cel[..., :3] * ab * (1 - ah)) / np.maximum(ao, 1e-6), 0)
        cel[..., 3:] = ao * 255
        # letra (cor chapada do JP), com a cobertura do antisserrilhado
        c = cob[..., None]
        cel[..., :3] = cores[i] * c + cel[..., :3] * (1 - c)
        cel[..., 3:] = 255 * c + cel[..., 3:] * (1 - c)
        if a.limpar_residuos:
            # v2: resíduos do brilho dos KANJI — pixels rosados (matiz 300–355°) a mais de 5 px da letra PT e a menos de
            # 6 px do kanji JP (onde o brilho japonês estava). Não é arabesco (roxo) nem brilho do nome PT: fica transparente
            # ou volta ao arabesco limpo, se houver
            import cv2 as _cv
            hsv = _cv.cvtColor(np.clip(cel[..., :3], 0, 255).astype(np.uint8).reshape(-1, 1, 3), _cv.COLOR_RGB2HSV).reshape(AH, W, 3).astype(int)
            h, sat = hsv[..., 0] * 2, hsv[..., 1]
            nj, _ = nucleo_letra(jp[i * AH:(i + 1) * AH].astype(float))
            dj = _cv.distanceTransform((~nj).astype(np.uint8), _cv.DIST_L2, 5)
            res = (cel[..., 3] > 0) & (h >= 300) & (h <= 355) & (sat > 40) & (dist > 5.0) & (dj < 6.0)
            roxo_p, _ = mascaras(plate)
            cel[res] = np.where(roxo_p[res][:, None], plate[res], 0)
            nres[nome] = int(res.sum())
        out[i * AH:(i + 1) * AH] = cel
        tinta = cob > 0.5
        xs, ys = np.where(tinta.any(0))[0], np.where(tinta.any(1))[0]
        exposto = (~conhecido) & (dist > 3.0)                  # miolo desconhecido que o nome PT deixaria à mostra
        rel.append(f"{nome}: espaçamento {esp.get(nome, a.espaco):+.1f}; tinta x {xs.min()}–{xs.max()} ({xs.max() - xs.min() + 1} px), y {ys.min()}–{ys.max()}; "
                   f"miolo desconhecido exposto: {int(exposto.sum())} px")
    o = out.round().clip(0, 255).astype(np.uint8)
    # paleta JP
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    dif = (o != jp).any(2)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    o[dif] = pal[((pre(o[dif].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
    o[o[..., 3] == 0] = jp[jp[..., 3] == 0][0] if (jp[..., 3] == 0).any() else 0
    Image.fromarray(o, "RGBA").save(a.saida)
    print(Path(a.saida).name, "| cores:", len(np.unique(o.reshape(-1, 4), axis=0)), "| faixa ??? idêntica ao JP:",
          bool((o[7 * AH:] == jp[7 * AH:]).all()))
    for l in rel:
        print("  ", l)
    if nres:
        print("   resíduos do brilho dos kanji removidos:", nres)


if __name__ == "__main__":
    main()
