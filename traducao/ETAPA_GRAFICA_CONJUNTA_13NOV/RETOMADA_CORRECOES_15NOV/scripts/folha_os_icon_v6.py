#!/usr/bin/env python3
"""Retomada 17/11 — ESCOLHA / USAR? v6: folhas F1 (1×), F2 (8×), F3 (só palavras / só contornos, 8×), F4 (o "?" do SET? × o
do USAR?, 16×) e F5_medidas.txt (altura, largura média da letra, traço, peso) — original · PT atual (v4) · v5 rejeitada · v6."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
V = lambda d: [("original JP", E / f"_trabalho/png/d{d}/jp/image_main__os_icon.gim.png"), ("PT atual (v4)", N / f"recursos/d{d}_os_icon_v4.png"),
               ("v5 REJEITADA", N / f"_intermediarias/escolha/d{d}_os_icon_v5_REJEITADA.png"), ("NOVA v6", N / f"recursos/d{d}_os_icon_v6.png")]
ROT = [("SELECT → ESCOLHA", (0, 27, 40, 41), (31, 37)), ("SET? → USAR?", (3, 106, 37, 120), (110, 117))]


def sobre(a, cor=(90, 90, 105)):
    im = Image.fromarray(a, "RGBA") if isinstance(a, np.ndarray) else a
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


def arr(p): return np.array(Image.open(p).convert("RGBA"))


cel1, cel2, cel3 = [], [], []
med = []
for d in (2, 1):
    for nome, cx, (t0, t1) in ROT:
        for r, p in V(d):
            a = arr(p)
            ico = a[0:44, 0:40] if "SELECT" in nome else a[80:122, 0:40]
            c = Image.new("RGB", (190, 46), (90, 90, 105)); c.paste(sobre(ico), (4, 1))
            c.paste(sobre(ico).resize((80, 88), Image.NEAREST).crop((0, 42, 80, 88)), (100, 0))
            cel1.append((f"D{d} {nome.split(' → ')[1] if r != 'original JP' else nome.split(' → ')[0]} — {r}", c))
            x0, y0, x1, y1 = cx
            cel2.append((f"D{d} {nome} — {r} (8×)", sobre(a[y0:y1, x0:x1]).resize(((x1 - x0) * 8, (y1 - y0) * 8), Image.NEAREST)))
            z = a[y0:y1, x0:x1].astype(int)
            w = (z[..., :3].min(-1) > 150) & (z[..., 3] > 120)              # corpo claro das letras
            br = np.clip((z[..., :3].min(-1) - 120) / 135, 0, 1) * w        # brancura (tons intermediários do JP contam parcial)
            sat = z[..., :3].max(-1) - z[..., :3].min(-1)
            borda = (z[..., 3] > 0) & ~w & (sat > 60)
            so_p = np.full(z.shape[:2] + (3,), 40, np.uint8); so_p[w] = (np.stack([br[w]] * 3, -1) * 215 + 40).astype(np.uint8)
            so_c = np.full(z.shape[:2] + (3,), 255, np.uint8); so_c[borda] = z[borda][:, :3]
            alto = w[(t0 - 1 - y0):].any(1).sum()                          # linhas com letra (a partir do topo da plaquinha)
            cols = w.any(0); xs = np.where(cols)[0]
            # letras = blocos de colunas separados por coluna vazia
            blocos, ant = 0, False
            for c_ in cols[xs.min():xs.max() + 1]:
                if c_ and not ant: blocos += 1
                ant = c_
            larg = xs.max() - xs.min() + 1
            med.append(f"D{d} {nome:17s} {r:15s} altura {alto} linhas · largura {larg:2d} px · {blocos} letras · largura média/letra "
                       f"{(larg - (blocos - 1)) / blocos:.2f} px · peso (brancura total/letra) {br.sum() / blocos:.1f}")
            cel3.append((f"D{d} {nome} — {r}: só a palavra | só o contorno (8×)",
                         Image.fromarray(np.concatenate([so_p, np.full((z.shape[0], 2, 3), 255, np.uint8), so_c], 1)).resize(((2 * (x1 - x0) + 2) * 8, (y1 - y0) * 8), Image.NEAREST)))
folha("F1_os_icon_v6_1x.png", "ESCOLHA / USAR? — 1× (ícone inteiro) e rótulo 2×: original · PT atual · v5 rejeitada · NOVA v6",
      ["Cada célula: ícone inteiro em 1× (resolução nativa) e, ao lado, o rótulo em 2×.",
       "Disco 2 em cima (SELECT laranja / SET? verde, como a referência); Disco 1 embaixo (cores trocadas no próprio JP)."], cel1, 210, 46, ncol=4)
folha("F2_os_icon_v6_8x.png", "ESCOLHA / USAR? — rótulos ampliados 8×", "", cel2, 40 * 8, 14 * 8, ncol=4)
folha("F3_os_icon_v6_palavras_contornos.png", "Só as palavras (brancura) | só os contornos (borda colorida) — 8×", "",
      cel3, 82 * 8, 14 * 8, ncol=4)
cel4 = []
for d in (2, 1):
    j = arr(V(d)[0][1]); n = arr(V(d)[3][1]); v5 = arr(V(d)[2][1])
    cel4.append((f"D{d} SET? original", sobre(j[108:120, 23:31]).resize((128, 192), Image.NEAREST)))
    cel4.append((f"D{d} v5 (cópia)", sobre(v5[108:120, 24:32]).resize((128, 192), Image.NEAREST)))
    cel4.append((f"D{d} NOVA v6", sobre(n[108:120, 26:34]).resize((128, 192), Image.NEAREST)))
folha("F4_os_icon_v6_interrogacao.png", "A interrogação: SET? original × v5 (cópia, borrada) × v6 (redesenhada no traçado do SET?)",
      ["16×. v6: barra no alto (3 px), gancho à direita, diagonal, linha vazia, ponto —",
       "4 × 7 px como o original, branco puro, borda opaca de 1 px."], cel4, 150, 192, ncol=3)
(N / "comparacoes/F5_os_icon_v6_medidas.txt").write_text("\n".join(med) + "\n")
print("\n".join(med))
