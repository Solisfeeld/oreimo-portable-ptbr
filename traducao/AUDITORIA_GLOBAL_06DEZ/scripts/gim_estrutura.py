"""Lê a estrutura de um GIM (blocos, cabeçalho de imagem, paleta) — só leitura. Usado na etapa D (06/12) para
investigar texturas de altura não potência de 2 (borda inferior / linhas além da arte)."""
import struct


def blocos(g, off=16, fim=None, nivel=0, out=None):
    out = [] if out is None else out
    fim = len(g) if fim is None else fim
    while off + 16 <= fim:
        bid, _u, tam, prox, dado = struct.unpack_from("<HHIII", g, off)
        out.append((nivel, bid, off, tam, dado))
        if bid in (2, 3):
            blocos(g, off + dado, off + tam, nivel + 1, out)
        if prox == 0 or tam == 0:
            break
        off += prox
    return out


def imagem(g, off_bloco, dado):
    h = off_bloco + dado
    (hsz, ref, fmt, ordem, w, hh, bpp_al, pitch_al, h_al) = struct.unpack_from("<HHHHHHHHH", g, h)
    off_idx, off_px, off_fim = struct.unpack_from("<III", g, h + 0x18)
    return dict(fmt=fmt, ordem=ordem, w=w, h=hh, pitch_al=pitch_al, h_al=h_al, px_ini=h + off_px, px_fim=h + off_fim,
                cab=h)


def analisar(g):
    bl = blocos(g)
    res = {"blocos": bl}
    for nivel, bid, off, tam, dado in bl:
        if bid == 4:
            res["img"] = imagem(g, off, dado)
        if bid == 5:
            res["pal"] = imagem(g, off, dado)
    return res
