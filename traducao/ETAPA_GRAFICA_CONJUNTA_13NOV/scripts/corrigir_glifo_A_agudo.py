#!/usr/bin/env python3
"""Etapa gráfica (13/11): cópia da FONTE.PGF com o glifo 'Á' (U+00C1) corrigido — só o bitmap desse glifo muda.

  corrigir_glifo_A_agudo.py <ISO de origem (só leitura)> <saida.pgf> [--deslocar N]

Problema: no 'Á' da FTT-NewRodin Pro DB do projeto, o agudo (linhas 0–3) termina na coluna 4, à esquerda do vértice do A
(colunas 5–7) e encostado nele; no tamanho reduzido do cabeçalho "Álbum" o acento vira 1 px acima/à esquerda do vértice e
se lê como grave ('À'). Correção: desloca as linhas do acento N colunas para a direita (padrão 2), mantendo largura,
altura, métricas, avanço e o resto do glifo. O RLE novo é gravado no lugar do antigo (tem de caber antes do glifo
seguinte); o campo de tamanho de 14 bits é atualizado. Conferência: todos os outros glifos decodificam idênticos.
"""
import argparse
import sys
from pathlib import Path

P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import isofs  # noqa: E402
import pgf  # noqa: E402

LINHAS_ACENTO = 4


def localizar(dados, codigo):
    """-> (bit inicial do glifo no arquivo, bit inicial do RLE, bit do glifo seguinte) — mesma leitura de pgf.ler."""
    h, _ = pgf.ler(dados)
    import struct
    p = h["cab"]
    for n in (h["n_dim"], h["n_x"], h["n_y"], h["n_av"]):
        p += 8 * n
    p += ((h["sombra_n"] * h["sombra_bpe"] + 31) & ~31) // 8
    r = pgf.Bits(dados, p * 8)
    cmap = [r.ler(h["cmap_bpe"]) for _ in range(h["cmap_n"])]
    p += ((h["cmap_n"] * h["cmap_bpe"] + 31) & ~31) // 8
    r = pgf.Bits(dados, p * 8)
    ptrs = [r.ler(h["cptr_bpe"]) for _ in range(h["cptr_n"])]
    p += ((h["cptr_n"] * h["cptr_bpe"] + 31) & ~31) // 8
    base = p * 8
    v = cmap[codigo - h["primeiro"]]
    ini = base + ptrs[v] * 32
    prox = min((base + q * 32 for q in ptrs if q > ptrs[v]), default=len(dados) * 8)
    b = pgf.Bits(dados, ini)
    b.ler(14)
    b.ler(7), b.ler(7), b.ler(7), b.ler(7)
    flags = b.ler(6)
    b.ler(7), b.ler(9)
    for bit in (0x04, 0x08, 0x10, 0x20):
        b.ler(8 if flags & bit else 64)
    return ini, b.p, prox, flags


def gravar_bits(buf, pos, valor, n):
    for i in range(n):
        byte, off = (pos + i) >> 3, (pos + i) & 7
        if (valor >> i) & 1:
            buf[byte] |= 1 << off
        else:
            buf[byte] &= ~(1 << off) & 0xFF


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("iso"); ap.add_argument("saida"); ap.add_argument("--deslocar", type=int, default=2)
    a = ap.parse_args()
    dados = isofs.read_file(a.iso, "/PSP_GAME/INSDIR/FONTE.PGF")
    h, g = pgf.ler(dados, com_pixels=True)
    A = g[0xC1]
    ini, pix, prox, flags = localizar(dados, 0xC1)
    assert flags & 3 == 1, "glifo por colunas não previsto"
    px = bytearray(A.pixels)
    novo = bytearray(px)
    for y in range(LINHAS_ACENTO):
        linha = px[y * A.w:(y + 1) * A.w]
        assert not any(linha[A.w - a.deslocar:]), "acento encostaria na borda"
        novo[y * A.w:(y + 1) * A.w] = bytes(a.deslocar) + linha[:A.w - a.deslocar]
    nibbles = pgf.rle(bytes(novo))
    fim = pix + 4 * len(nibbles)
    assert fim <= prox, f"não cabe: {fim - prox} bits a mais"
    buf = bytearray(dados)
    for k, n in enumerate(nibbles):
        gravar_bits(buf, pix + 4 * k, n, 4)
    gravar_bits(buf, ini, (fim - ini + 7) // 8, 14)
    # conferência
    h2, g2 = pgf.ler(bytes(buf), com_pixels=True)
    assert set(g2) == set(g)
    difs = [c for c in g if (g[c].pixels, g[c].w, g[c].h, g[c].left, g[c].top, g[c].avanco, g[c].dim, g[c].bearing_x, g[c].bearing_y)
            != (g2[c].pixels, g2[c].w, g2[c].h, g2[c].left, g2[c].top, g2[c].avanco, g2[c].dim, g2[c].bearing_x, g2[c].bearing_y)]
    assert difs == [0xC1], difs
    assert g2[0xC1].pixels == bytes(novo)
    Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.saida).write_bytes(bytes(buf))
    print(f"ok: só U+00C1 mudou; RLE {len(nibbles)} nibbles, folga {prox - fim} bits; {len(buf)} bytes -> {a.saida}")
    for y in range(7):
        print("  antes", "".join(" .:-=+*#%@ABCDEF"[v] for v in px[y * A.w:(y + 1) * A.w]),
              "  depois", "".join(" .:-=+*#%@ABCDEF"[v] for v in novo[y * A.w:(y + 1) * A.w]))


if __name__ == "__main__":
    main()
