#!/usr/bin/env python3
"""Etapa gráfica (13/11): carimbos dourados s2_t001–007 (Discos 1 e 2) — v9. Cópia isolada; não altera o gerador oficial.

  build/venv/bin/python refazer_carimbos_v9.py SUFIXO --tam N [--excecao K=N ...] [--rotulo-dy N] [--so-molde]

Pedidos do Mike (13/11):
  1. ponta superior esquerda da explosão (linha vermelha): a reconstrução de 27/10 (imagens_texto.carimbos_kyousuke,
     função _topo) ligava o bico esquerdo direto a um vale em (65,9; 32,5), por trás de 京介 — a ponta que existe ali no
     JP (ápice (38,7; 20,0), borda esquerda vertical, borda de cima descendo até o vale (70,6; 22,5)) ficou de fora;
  2. mesmo tamanho de fonte nas 7 frases.

O que este script faz, por carimbo:
  MOLDE (balão sem texto) = pixels do JP em tudo que não é tinta de texto JP; sob a tinta JP:
      * ovais (t003/004/007): espelho do lado direito do próprio JP (simetria exata, eixo 127,5) — igual ao oficial;
      * explosões (t001/002/005/006): silhueta pela geometria medida no JP (superamostragem 8×8):
          bico esquerdo  : ponta (4; 48,5), lado de cima y = 49,07 − 0,252x, lado de baixo y = 48,5 + 0,83(x − 4)
          ponta marcada  : x ≥ 38,7 e y ≥ 20,19 + 0,08(x − 41,5), até o vale (70,6; 22,5)
          ponta grande   : lado esquerdo x = 72,95 − 0,39(y − 16,5) (medido nas linhas 16–22), lado direito
                           y = 0,4636x − 26,23
        e cor pelo degradê do próprio JP em função da distância à borda (mediana por distância, fora do texto);
      * sob a frase grande JP (miolo do balão): o mesmo degradê por distância.
  TEXTO = os estilos, cores e centros do gerador oficial (lidos em execução, sem alterá-lo): "Kyousuke" tamanho 26 e a
      frase com o MESMO centro de tinta da versão anterior, no tamanho pedido (--tam; --excecao K=N para a frase K).
      --rotulo-dy N desce o nome N px nas explosões (para a ponta aparecer acima das letras, como aparece entre os kanjis).
      --frase-dy K=N desce a frase do carimbo K em N px (P3: "Nem pensar!!" na mesma linha de base das outras explosões).
      --fonte-frase/--fonte-nome (peso: arred_negrito, arred_medio…), --contorno/--contorno-nome (largura do contorno
      marrom) e --sem-sombra ajustam SÓ a espessura; tamanho (31/26), degradê, cor e inclinação continuam os oficiais.
  PALETA = os pixels diferentes do JP vão à cor mais próxima da paleta JP (P8, sem reconversão).
Saída: RECURSOS_CORRIGIDOS/imagens/d1d2_s2_t00K_v9<SUFIXO>.png e _trabalho/v9/molde_s2_t00K.png.
"""
import argparse
import inspect
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

P = Path("/home/mike/Documentos/Oreimo")
E = P / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(P / "ferramentas"))
sys.path.insert(0, str(E / "scripts"))
import imagens_texto as it  # noqa: E402  (só leitura: jp(), estilos e medidas)
import arte_texto as at  # noqa: E402
import recompor_carimbo_jp as rc  # noqa: E402

rc.ESTRITA = True
SS = 8


def estado_oficial():
    """Roda o gerador oficial em memória e copia, por carimbo, os estilos/tamanhos/centros que ele usa."""
    cod = it.carimbos_kyousuke.__code__
    fonte, ini = inspect.getsourcelines(it.carimbos_kyousuke)
    fim = next(ini + k for k, l in enumerate(fonte) if l.strip() == "out[nome] = im")
    snap = {}

    def tr(frame, ev, arg):
        if frame.f_code is not cod:
            return None

        def loc(fr, e, a):
            if e == "line" and fr.f_lineno == fim:
                l = fr.f_locals
                snap[l["i"]] = {k: l[k] for k in ("p", "grad", "cont", "caixa_rot", "est_rot", "t_rot", "est", "t", "caixa", "ox", "oy")}
            return loc
        return loc
    sys.settrace(tr)
    it.carimbos_kyousuke()
    sys.settrace(None)
    return snap


def dentro_explosao(sx, sy):
    bico = (sx >= 4) & (sy > 49.07 - 0.252 * sx) & (sy < 48.5 + 0.83 * (sx - 4))
    ponta = (sx >= 38.7) & (sx <= 70.6) & (sy >= 20.19 + 0.08 * (sx - 41.5))
    grande = (sx > 70.6) & (sx >= 72.95 - 0.39 * (sy - 16.5)) & (sy > 0.4636 * sx - 26.23)
    return bico | ponta | grande


def molde(k):
    j = np.array(it.jp(f"s2_t00{k}.gim").convert("RGBA"))
    tj = rc.tinta(j, 9)                                   # tinta JP (contorno marrom + miolo das letras), 4 px de folga
    rot = np.zeros_like(tj); rot[:52, :104] = True
    out = j.copy()
    alfa = j[..., 3].astype(float)
    if k in (3, 4, 7):                                    # oval: espelho exato (x' = 255 − x)
        ys, xs = np.where(tj & rot)
        xm = 255 - xs
        ok = ~tj[ys, xm]
        out[ys[ok], xs[ok]] = j[ys[ok], xm[ok]]
        alfa = out[..., 3].astype(float)
        resto = np.zeros_like(tj); resto[ys[~ok], xs[~ok]] = True
        refazer = ((tj & ~rot) | resto) & (alfa >= 250)   # a borda antisserrilhada do JP fica como está
    else:
        ys, xs = np.where(tj & rot)
        sub = (np.arange(SS) + 0.5) / SS
        sx = xs[:, None, None] + sub[None, :, None]
        sy = ys[:, None, None] + sub[None, None, :]
        alfa[ys, xs] = dentro_explosao(sx, sy).mean((1, 2)) * 255
        refazer = (tj & rot) | (tj & ~rot & (j[..., 3] >= 250))
    opaco = alfa >= 128
    dist = cv2.distanceTransform(opaco.astype(np.uint8), cv2.DIST_L2, 5)
    dj = cv2.distanceTransform((j[..., 3] >= 128).astype(np.uint8), cv2.DIST_L2, 5)
    amostra = (j[..., 3] >= 250) & ~tj
    lut = {}
    for d in range(0, int(dj.max()) + 2):
        sel = amostra & (np.round(dj) == d)
        if sel.sum() >= 5:
            lut[d] = np.median(j[sel][:, :3], axis=0)
    ks = np.array(sorted(lut))
    tab = np.array([lut[int(ks[np.abs(ks - d).argmin()])] for d in range(0, int(max(dist.max(), dj.max())) + 2)])
    # cor = degradê por distância + RESÍDUO difundido: nos pixels JP conhecidos mede-se (cor JP − degradê); esse resíduo é
    # propagado para dentro da área refeita (equação de Laplace, Jacobi mascarado) — o preenchimento encosta nos pixels JP
    # vizinhos sem emenda e segue o degradê no meio (o degradê sozinho deixava "remendos" retangulares visíveis)
    base_c = tab[np.round(dist).astype(int)]
    valido = amostra | refazer
    res = np.zeros(j.shape[:2] + (3,))
    res[amostra] = j[amostra][:, :3].astype(float) - tab[np.round(dj).astype(int)][amostra]
    v = valido.astype(float)
    for _ in range(3000):
        soma = np.zeros_like(res); n = np.zeros(j.shape[:2])
        for dy_, dx_ in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            soma += np.roll(res * v[..., None], (dy_, dx_), (0, 1)); n += np.roll(v, (dy_, dx_), (0, 1))
        novo = soma / np.maximum(n, 1e-6)[..., None]
        res[refazer] = novo[refazer]
    out[refazer, :3] = np.clip(base_c[refazer] + res[refazer], 0, 255).round().astype(np.uint8)
    rotulo_geom = tj & rot & (k not in (3, 4, 7))         # explosões: alfa da geometria na área do nome
    corpo = refazer & ~rotulo_geom                        # miolo sob a frase JP (e resto do oval): opaco
    out[corpo, 3] = 255
    out[rotulo_geom, 3] = alfa[rotulo_geom].round().astype(np.uint8)
    return j, out, tj


SIGMA_SOMBRA = 0.2
NITIDEZ = 3.0
ACABAMENTO_JP = None       # (raio, sigma) do contorno suave medido no JP; None = contorno duro do gerador oficial
SOMBRA_JP = {}             # id(estilo) -> (dx, dy) fracionários da sombra


def escrever(img, caixa, texto, est, tam):
    """Como arte_texto.escrever, mas com o ACABAMENTO DO CONTORNO MEDIDO NO JP quando ACABAMENTO_JP está definido:
    contorno marrom (cor amostrada do JP) = letra dilatada `raio` px e suavizada (gaussiana `sigma`) — no JP, fora do
    traço: 1 px de marrom cheio e franja de ~2 px (opacidade 0,95 / 0,75 / 0,30 / 0,06 a 1–4 px da letra); sombra = o
    mesmo contorno deslocado (dx, dy) para baixo e para a direita (no JP: ~1,5 px na frase, ~0,5 px no nome).
    O preenchimento (degradê, inclinação, posição) é desenhado pelo arte_texto.escrever oficial, sem contorno."""
    if ACABAMENTO_JP is None:
        return at.escrever(img, caixa, texto, est, tam=tam)
    from dataclasses import replace
    from PIL import ImageFilter
    raio, sigma = ACABAMENTO_JP
    dx, dy = SOMBRA_JP.get(est.fonte + str(tam), (0.0, 0.0))
    e_ant = sum(w for w, _ in est.contornos)                 # o estilo oficial alinha "esq" em x0 + contorno
    cor = est.contornos[0][1]
    est0 = replace(est, contornos=[], sombra=None)
    x0, y0, x1, y1 = caixa
    cx0 = (x0 + e_ant, y0, x1 + e_ant, y1) if est.alinhar == "esq" else caixa
    m = at._bloco_mask(texto, est0, tam)
    W, H = img.size
    px = {"centro": cx0[0] + (cx0[2] - cx0[0] - m.width) / 2, "esq": cx0[0], "dir": cx0[2] - m.width}[est.alinhar]
    py = cx0[1] + (cx0[3] - cx0[1] - m.height) / 2
    base = Image.new("L", (W, H), 0)
    base.paste(m, (int(round(px)), int(round(py))))
    def dilatar(rr, sg, desl=(0, 0)):    # dilatação com raio fracionário (superamostragem 4×) + gaussiana
        g = base.resize((W * 4, H * 4), Image.BICUBIC).filter(ImageFilter.MaxFilter(2 * int(round(4 * rr)) + 1))
        g = g.filter(ImageFilter.GaussianBlur(4 * sg))
        if desl != (0, 0):               # sombra: deslocamento feito AINDA em 4× (v11) — a borda fica seca como no JP;
            from PIL import ImageChops   # na v10 o deslocamento bilinear em 1× alargava a rampa para ~2 px
            g = ImageChops.offset(g, int(round(4 * desl[0])), int(round(4 * desl[1])))
        return g.resize((W, H), Image.BOX)
    anel = dilatar(raio, sigma)
    if dx or dy:
        from PIL import ImageChops
        anel = ImageChops.lighter(anel, dilatar(raio, SIGMA_SOMBRA, (dx, dy)))
    cam = Image.new("RGBA", (W, H), tuple(cor[:3]) + (0,))
    cam.putalpha(anel)
    img.alpha_composite(cam)
    # preenchimento: desenhado pelo arte_texto oficial numa camada à parte; a borda letra × contorno é deixada mais
    # seca (ganho NITIDEZ no alfa, em torno de 50 %), como no JP, onde o amarelo começa cheio logo depois do marrom
    cheio = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    r = at.escrever(cheio, cx0, texto, est0, tam=tam)
    if NITIDEZ != 1:
        al = np.array(cheio.getchannel("A")).astype(float) / 255
        cheio.putalpha(Image.fromarray((np.clip((al - 0.5) * NITIDEZ + 0.5, 0, 1) * 255).round().astype(np.uint8)))
    img.alpha_composite(cheio)
    return r


def centro_tinta(base, caixa, texto, est, tam):
    tmp = base.copy()
    escrever(tmp, caixa, texto, est, tam)
    d = np.array(tmp).astype(int)
    mud = np.abs(d - np.array(base).astype(int)).sum(-1) > 0
    marrom = mud & (d[..., :3].mean(2) < 140) & (d[..., 0] > d[..., 1]) & (d[..., 1] >= d[..., 2])
    ys, xs = np.where(marrom)
    return (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sufixo"); ap.add_argument("--tam", type=int, required=True)
    ap.add_argument("--excecao", action="append", default=[]); ap.add_argument("--rotulo-dy", type=int, default=0)
    ap.add_argument("--so-molde", action="store_true")
    ap.add_argument("--frase-dy", action="append", default=[], help="K=N: desce a frase do carimbo K em N px (P3)")
    ap.add_argument("--fonte-frase"); ap.add_argument("--fonte-nome")          # chave de arte_texto.FONTES (peso da letra)
    ap.add_argument("--contorno", type=float); ap.add_argument("--contorno-nome", type=float)   # largura do contorno marrom
    ap.add_argument("--sem-sombra", action="store_true")
    ap.add_argument("--so", type=int, nargs="*", help="só estes carimbos (teste)")
    ap.add_argument("--versao", default="v9")
    ap.add_argument("--acabamento-jp", action="store_true", help="contorno suave medido no JP (raio 2, sigma 0,8) + sombra fracionária")
    # raio/sigma ajustados para o PERFIL MEDIDO depois de pronto bater com o do JP (o antisserrilhado da letra soma ~0,4 px)
    ap.add_argument("--raio", type=float, default=1.6); ap.add_argument("--sigma", type=float, default=0.72)
    ap.add_argument("--sombra-frase", type=float, default=1.5); ap.add_argument("--sombra-nome", type=float, default=0.5)
    a = ap.parse_args()
    global ACABAMENTO_JP
    if a.acabamento_jp:
        ACABAMENTO_JP = (a.raio, a.sigma)
    exc = dict((int(x.split("=")[0]), int(x.split("=")[1])) for x in a.excecao)
    fdy = dict((int(x.split("=")[0]), int(x.split("=")[1])) for x in a.frase_dy)
    of = estado_oficial()
    (E / "_trabalho/v9").mkdir(parents=True, exist_ok=True)
    from dataclasses import replace

    def estilo(e, fonte, cont):
        if fonte:
            e = replace(e, fonte=fonte)
        if cont is not None:
            e = replace(e, contornos=[(cont, e.contornos[0][1])])
        if a.sem_sombra:
            e = replace(e, sombra=None)
        return e
    for k in (a.so or range(1, 8)):
        s = of[k]
        s["est"], s["est_rot"] = estilo(s["est"], a.fonte_frase, a.contorno), estilo(s["est_rot"], a.fonte_nome, a.contorno_nome if a.contorno_nome is not None else a.contorno)
        cache = E / f"_trabalho/v9/molde_s2_t00{k}.png"
        if cache.exists() and not a.so_molde:              # o molde não depende das opções de texto
            j, m = np.array(it.jp(f"s2_t00{k}.gim").convert("RGBA")), np.array(Image.open(cache).convert("RGBA"))
        else:
            j, m, tj = molde(k)
            Image.fromarray(m, "RGBA").save(cache)
        if a.so_molde:
            continue
        im = Image.fromarray(m, "RGBA")
        cr = tuple(int(v) for v in s["caixa_rot"])
        dyr = a.rotulo_dy if k not in (3, 4, 7) else 0
        if a.acabamento_jp:
            SOMBRA_JP[s["est_rot"].fonte + str(s["t_rot"])] = (a.sombra_nome, a.sombra_nome)
            SOMBRA_JP[s["est"].fonte + str(exc.get(k, a.tam))] = (a.sombra_frase, a.sombra_frase)
        escrever(im, (cr[0], cr[1] + dyr, cr[2], cr[3] + dyr), "Kyousuke", s["est_rot"], s["t_rot"])
        tam = exc.get(k, a.tam)
        cx = s["caixa"]
        nx, ny, _ = centro_tinta(im, cx, s["p"], s["est"], tam)
        dx, dy = int(round(s["ox"] - nx)), int(round(s["oy"] - ny)) + fdy.get(k, 0)
        escrever(im, (cx[0] + dx, cx[1] + dy, cx[2] + dx, cx[3] + dy), s["p"], s["est"], tam)
        o = np.array(im)
        pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
        dif = (o != j).any(2)
        pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
        o[dif] = pal[((pre(o[dif].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
        nome = E / f"RECURSOS_CORRIGIDOS/imagens/d1d2_s2_t00{k}_{a.versao}{a.sufixo}.png"
        Image.fromarray(o, "RGBA").save(nome)
        _, _, bb = centro_tinta(Image.fromarray(m, "RGBA"), (cx[0] + dx, cx[1] + dy, cx[2] + dx, cx[3] + dy), s["p"], s["est"], tam)
        print(f"s2_t00{k} {s['p']!r}: tamanho {tam} (antes {s['t']}), nome {s['t_rot']} dy {dyr}; tinta da frase x {bb[0]}–{bb[2]}, y {bb[1]}–{bb[3]}; "
              f"cores {len(np.unique(o.reshape(-1, 4), axis=0))}; idênticos ao JP {int((o == j).all(2).sum())}/{o.shape[0] * o.shape[1]}")


if __name__ == "__main__":
    main()
