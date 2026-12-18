"""Transformação MÍNIMA do desenho-mestre v12 (só eixo vertical): a descendente do "g" (linhas abaixo da base de P/e/o/u/!) é
encurtada pelo fator d e a palavra inteira é escalada na vertical até a altura total T (px de 1×). Largura, hastes verticais,
espaçamento e o desenho de cada letra no eixo horizontal NÃO mudam (resize só em y, na alta resolução, corte em 50 %)."""
import numpy as np, cv2


def transforma(img, HR, d, T):
    b = (img > 0).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] > 200], key=lambda i: st[i, 0])
    # ordem: P, e, g, o, u, ! (ponto e haste ordenados por x — os dois últimos)
    g = comp[2]
    base = max(st[i, 1] + st[i, 3] for i in comp if i != g)          # base de P/e/o/u/! (linha HR, exclusiva)
    ys, xs = np.where(b > 0)
    topo, fundo = ys.min(), ys.max() + 1
    gx0, gx1 = st[g, 0], st[g, 0] + st[g, 2]
    gm = (lab == g).astype(np.float32)
    desc = gm[base:fundo, gx0:gx1]
    nd = max(1, int(round(desc.shape[0] * d)))
    desc2 = cv2.resize(desc, (desc.shape[1], nd), interpolation=cv2.INTER_AREA)
    out = b.astype(np.float32).copy()
    out[base:, gx0:gx1] = np.where(lab[base:, gx0:gx1] == g, 0, out[base:, gx0:gx1])   # tira a descendente original
    out[base:base + nd, gx0:gx1] = np.maximum(out[base:base + nd, gx0:gx1], desc2)
    novo_fundo = base + nd
    corpo = out[topo:novo_fundo]
    alvo = int(round(T * HR))
    corpo = cv2.resize(corpo, (corpo.shape[1], alvo), interpolation=cv2.INTER_AREA)
    res = np.zeros((alvo + 2 * HR, img.shape[1]), np.uint8)
    res[HR:HR + alvo] = (corpo > 0.5).astype(np.uint8)
    info = dict(base_hr=int(base), topo_hr=int(topo), fundo_hr=int(fundo), desc_hr=int(fundo - base), desc_novo_hr=int(nd),
                f=round(alvo / (novo_fundo - topo), 4), d=d, T=T)
    return res, info
