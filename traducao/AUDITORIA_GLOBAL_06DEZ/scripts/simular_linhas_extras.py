"""Simula as linhas além da altura da arte (até a potência de 2) que a GPU do PSP lê quando o GIM fica contíguo na
memória: os bytes que seguem os pixels (bloco de paleta) viram índices P8 na ordem swizzled (16 bytes x 8 linhas).
Só leitura. Saída: por linha extra, nº de px com alfa > 0 e a cor média desses px. Etapa D (06/12/2026)."""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gim_estrutura import analisar  # noqa: E402


def pow2(n):
    p = 1
    while p < n:
        p *= 2
    return p


def linhas_extras(g, n_linhas=None):
    a = analisar(g)
    im, pl = a["img"], a["pal"]
    w, h = im["w"], im["h"]
    h2 = pow2(h)
    pal = [tuple(g[pl["px_ini"] + 4 * i:pl["px_ini"] + 4 * i + 4]) for i in range(256)]
    resto = g[im["px_fim"]:] + bytes(w * (h2 - h))          # depois do arquivo: zeros (hipótese)
    blocos_por_linha = w // 16
    out = []
    for y in range(h, h2 if n_linhas is None else min(h2, h + n_linhas)):
        yy = y - h
        br, ry = yy // 8, yy % 8
        linha = []
        for x in range(w):
            bx, rx = x // 16, x % 16
            off = (br * blocos_por_linha + bx) * 128 + ry * 16 + rx
            linha.append(pal[resto[off]])
        out.append(linha)
    return out, pal
