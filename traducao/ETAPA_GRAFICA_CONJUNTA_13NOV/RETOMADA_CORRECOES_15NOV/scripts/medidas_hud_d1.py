"""Medidas reais do balão vermelho (simulação calibrada pela captura H21: diferença ≤ 1): por linha de "vidas"
(y 183–191), o vermelho do círculo começa em x 435; visível = pixel com mín(R,G,B) > 140 (≈ 45 % de branco sobre o
vermelho). Margem esq. = 1ª coluna visível de "vidas" − 435; folga = 1ª coluna do número − última de "vidas" − 1;
margem dir. = 467 (fim da célula do motor) − última coluna do número; e até o fim do vermelho na mesma faixa."""
import sys
import numpy as np
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/scripts")
from sim_hud_d1 import hud  # noqa: E402

VERM0 = 435


def medir(gbg, blno, zano, vi):
    return medir_arr(np.array(hud(gbg, blno, zano, 101, vi)).astype(int))


def medir_arr(a):
    """mesmas medidas sobre um quadro qualquer (simulado ou capturado no PPSSPP), RGB 480×272"""
    m = a[178:198].min(-1)
    vis = lambda x: (m[:, x] > 140).any()
    v = [x for x in range(436, 461) if vis(x)]
    n = [x for x in range(459, 470) if vis(x) and x > max(v) + 0]
    # o número = colunas visíveis a partir da 1ª depois do vão
    xs = list(range(max(v) + 1, 470)); ini = next(x for x in xs if vis(x)); fim = max(x for x in range(ini, 470) if vis(x))
    # fim do vermelho do círculo na faixa do número (linhas 180–195)
    r = a[180:196]; verm = (r[..., 0] > 150) & (r[..., 1] < 140)
    fim_verm = max(np.where(verm.any(0))[0])
    return dict(margem=min(v) - VERM0, vidas=(min(v), max(v)), folga=ini - max(v) - 1, num=(ini, fim),
                dir_celula=467 - fim, dir_circulo=fim_verm - fim)


def vaos_letras(gbg):
    from PIL import Image
    a = np.array(Image.open(gbg).convert("RGB")).astype(int)[183:192, 430:462].min(-1)
    cols = (a > 140).any(0)
    runs, prev = [], False
    for i, c in enumerate(cols):
        if c and not prev: runs.append([i, i])
        if c: runs[-1][1] = i
        prev = c
    return [runs[k + 1][0] - runs[k][1] - 1 for k in range(len(runs) - 1)], len(runs)
