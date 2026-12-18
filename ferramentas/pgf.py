#!/usr/bin/env python3
"""Leitura e escrita de fontes PGF (revisão 2) do PSP, com bitmaps de 4 bits por pixel.

    python3 ferramentas/pgf.py info <fonte.pgf>

O layout segue o leitor de código aberto do PPSSPP (Core/Font/PGF.cpp). Bits em ordem LSB primeiro, dentro de palavras de 32 bits.
"""
import struct
import sys
from dataclasses import dataclass, field

CAB = struct.Struct("<HH4siiiiii2sBB4i")   # até vResolution
TAM_CAB = 392


class Bits:
    def __init__(self, dados, pos=0):
        self.d, self.p = dados, pos

    def ler(self, n):
        v, i = 0, 0
        while i < n:
            b = self.d[self.p >> 3] if (self.p >> 3) < len(self.d) else 0
            o = self.p & 7
            q = min(8 - o, n - i)
            v |= ((b >> o) & ((1 << q) - 1)) << i
            self.p += q
            i += q
        return v


class Escrita:
    def __init__(self):
        self.b = bytearray()
        self.n = 0

    def por(self, v, n):
        for i in range(n):
            if self.n % 8 == 0:
                self.b.append(0)
            self.b[-1] |= ((v >> i) & 1) << (self.n % 8)
            self.n += 1

    def alinhar(self, bytes_):
        while self.n % (bytes_ * 8):
            self.por(0, 1)


def tabela_bits(valores, bpe):
    e = Escrita()
    for v in valores:
        e.por(v, bpe)
    e.alinhar(4)
    return bytes(e.b)


@dataclass
class Glifo:
    w: int = 0
    h: int = 0
    left: int = 0
    top: int = 0
    flags: int = 1
    dim: tuple = (0, 0)
    bearing_x: tuple = (0, 0)
    bearing_y: tuple = (0, 0)
    avanco: tuple = (0, 0)
    pixels: bytes = b""          # w×h valores 0–15, por linhas, a partir do topo
    ptr: int = field(default=0, repr=False)


def _s32(v):
    return v - (1 << 32) if v >= (1 << 31) else v


def ler(dados, com_pixels=False):
    """-> (cabeçalho dict, {código Unicode: Glifo})"""
    c = CAB.unpack_from(dados, 0)
    h = dict(cab=c[1], magia=c[2], rev=c[3], versao=c[4], cmap_n=c[5], cptr_n=c[6], cmap_bpe=c[7], cptr_bpe=c[8], bpp=c[10],
             hsize=c[12], vsize=c[13], hres=c[14], vres=c[15])
    h["nome"] = dados[0x35:0x75].split(b"\0")[0].decode("latin1")
    h["tipo"] = dados[0x75:0xB5].split(b"\0")[0].decode("latin1")
    h["primeiro"], h["ultimo"] = struct.unpack_from("<HH", dados, 0xB6)
    desloc = 0xB6 + 4 + 26
    h["ascendente"], h["descendente"], h["esq"], h["base"], h["centro"], h["topo"] = struct.unpack_from("<6i", dados, desloc)
    h["avanco_max"] = struct.unpack_from("<2i", dados, desloc + 24)
    h["tam_max"] = struct.unpack_from("<2i", dados, desloc + 32)
    h["glifo_max"] = struct.unpack_from("<2H", dados, desloc + 40)
    p = desloc + 46
    h["n_dim"], h["n_x"], h["n_y"], h["n_av"] = dados[p:p + 4]
    p += 4 + 102
    h["sombra_n"], h["sombra_bpe"] = struct.unpack_from("<2i", dados, p)
    p = h["cab"]
    tab = {}
    for nome, n in (("dim", h["n_dim"]), ("x", h["n_x"]), ("y", h["n_y"]), ("av", h["n_av"])):
        v = struct.unpack_from(f"<{2 * n}I", dados, p)
        tab[nome] = [(_s32(v[2 * i]), _s32(v[2 * i + 1])) for i in range(n)]
        p += 8 * n
    p += ((h["sombra_n"] * h["sombra_bpe"] + 31) & ~31) // 8
    r = Bits(dados, p * 8)
    cmap = [r.ler(h["cmap_bpe"]) for _ in range(h["cmap_n"])]
    p += ((h["cmap_n"] * h["cmap_bpe"] + 31) & ~31) // 8
    r = Bits(dados, p * 8)
    ptrs = [r.ler(h["cptr_bpe"]) for _ in range(h["cptr_n"])]
    p += ((h["cptr_n"] * h["cptr_bpe"] + 31) & ~31) // 8
    h["dados"] = p
    fonte = dados[p:]
    glifos = {}
    for i, v in enumerate(cmap):
        if v >= h["cptr_n"]:
            continue
        cod = h["primeiro"] + i
        g = Glifo()
        b = Bits(fonte, ptrs[v] * 32)
        b.ler(14)
        g.w, g.h = b.ler(7), b.ler(7)
        g.left, g.top = b.ler(7), b.ler(7)
        g.left -= 128 if g.left >= 64 else 0
        g.top -= 128 if g.top >= 64 else 0
        g.flags = b.ler(6)
        b.ler(7)
        b.ler(9)

        def metrica(bit, nome):
            if g.flags & bit:
                k = b.ler(8)
                return tab[nome][k] if k < len(tab[nome]) else (0, 0)
            return _s32(b.ler(32)), _s32(b.ler(32))
        g.dim = metrica(0x04, "dim")
        g.bearing_x = metrica(0x08, "x")
        g.bearing_y = metrica(0x10, "y")
        g.avanco = metrica(0x20, "av")
        if com_pixels:
            g.pixels = desenhar(g, b)
        glifos[cod] = g
    return h, glifos


def desenhar(g, b):
    total = g.w * g.h
    saida = bytearray(total)
    i = 0
    while i < total:
        n = b.ler(4)
        if n < 8:
            v = b.ler(4)
            for _ in range(n + 1):
                if i < total:
                    saida[i] = v
                    i += 1
        else:
            for _ in range(16 - n):
                v = b.ler(4)
                if i < total:
                    saida[i] = v
                    i += 1
    if (g.flags & 3) == 2:                       # linhas verticais: o bitmap vem por colunas
        p = bytearray(total)
        for k, v in enumerate(saida):
            x, y = k // g.h, k % g.h
            p[y * g.w + x] = v
        saida = p
    return bytes(saida)


def rle(pixels):
    """Nibbles RLE: n < 8 = repete o valor seguinte n+1 vezes; n ≥ 8 = 16−n valores literais."""
    e = []
    i, total = 0, len(pixels)
    while i < total:
        k = 1
        while i + k < total and k < 8 and pixels[i + k] == pixels[i]:
            k += 1
        if k >= 2:
            e += [k - 1, pixels[i]]
            i += k
            continue
        j = i + 1
        while j < total and j - i < 8 and not (j + 1 < total and pixels[j] == pixels[j + 1]):
            j += 1
        e.append(16 - (j - i))
        e += list(pixels[i:j])
        i = j
    return e


def escrever(glifos, nome, tipo="Regular", hsize=648, vsize=648, hres=8192, vres=8192, limites=None):
    """glifos = {código: Glifo}, ordenados por código. Sem sombras; métricas diretas (32 bits) em cada glifo.
    limites: valores do cabeçalho que o motor usa para o entrelinhamento, em vez dos calculados dos glifos."""
    cods = sorted(glifos)
    primeiro, ultimo = cods[0], cods[-1]
    indice = {c: i for i, c in enumerate(cods)}
    corpo = Escrita()
    ptrs = []
    for c in cods:
        g = glifos[c]
        corpo.alinhar(4)
        ptrs.append(corpo.n // 32)
        ini = len(corpo.b)
        e = Escrita()
        e.por(g.w, 7), e.por(g.h, 7), e.por(g.left & 127, 7), e.por(g.top & 127, 7)
        e.por(1, 6), e.por(0, 7), e.por(0, 9)                     # linhas horizontais, sem sombra
        for par in (g.dim, g.bearing_x, g.bearing_y, g.avanco):
            for v in par:
                e.por(v & 0xFFFFFFFF, 32)
        for n in rle(g.pixels):
            e.por(n, 4)
        total = 14 + e.n
        corpo.por((total + 7) // 8, 14)
        for i in range(e.n):
            corpo.por((e.b[i >> 3] >> (i & 7)) & 1, 1)
        assert len(corpo.b) >= ini
    corpo.alinhar(4)
    corpo.b += b"\0" * 128                 # o leitor do PPSSPP exige margem depois do último glifo
    n_cmap = ultimo - primeiro + 1
    n_cptr = len(cods)
    bpe_cmap = max(n_cptr.bit_length(), 1)
    bpe_cptr = max(ptrs).bit_length()
    vazio = n_cptr
    cmap = [indice.get(primeiro + i, vazio) for i in range(n_cmap)]
    max_av = max(g.avanco[0] for g in glifos.values())
    cab = bytearray(TAM_CAB)
    CAB.pack_into(cab, 0, 0, TAM_CAB, b"PGF0", 2, 6, n_cmap, n_cptr, bpe_cmap, bpe_cptr, b"\x04\x04", 4, 0, hsize, vsize, hres, vres)
    cab[0x35:0x35 + len(nome)] = nome.encode("latin1")
    cab[0x75:0x75 + len(tipo)] = tipo.encode("latin1")
    struct.pack_into("<HH", cab, 0xB6, primeiro, ultimo)
    d = 0xB6 + 4 + 26
    gs = list(glifos.values())
    topo, base = max(g.top for g in gs), min(g.top - g.h for g in gs)
    larg, alt = max(g.w for g in gs), max(g.h for g in gs)
    v = dict(ascendente=topo * 64, descendente=base * 64, esq=min(g.left for g in gs) * 64, base=topo * 64, centro=0, topo=topo * 64,
             avanco=(max_av, max_av), tam=(larg * 64, alt * 64), glifo=(larg, alt))      # em 1/64 de pixel
    v.update(limites or {})
    struct.pack_into("<6i", cab, d, v["ascendente"], v["descendente"], v["esq"], v["base"], v["centro"], v["topo"])
    struct.pack_into("<2i", cab, d + 24, *v["avanco"])
    struct.pack_into("<2i", cab, d + 32, *v["tam"])
    struct.pack_into("<2H", cab, d + 40, *v["glifo"])
    return bytes(cab) + tabela_bits(cmap, bpe_cmap) + tabela_bits(ptrs, bpe_cptr) + bytes(corpo.b)


if __name__ == "__main__":
    dados = open(sys.argv[2], "rb").read()
    h, gl = ler(dados)
    print({k: v for k, v in h.items()})
    print(len(gl), "glifos")
