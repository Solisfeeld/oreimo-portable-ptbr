#!/usr/bin/env python3
"""E7 (07/12/2026) — USOU!! (células 4 = pequeno e 5 = grande do os_icon.gim, 64×40 cada) × SET!! do JP, nos dois discos.
Só leitura. Separa: (1) transparência (RGB dos texels alfa 0 + simulação bilinear 2×, a mesma do E5); (2) tipografia (caixa da
tinta branca, altura/largura, nº de colunas de tinta, meios-tons, "!!", proporção grande/pequeno); (3) animação (pulsação = código do
EBOOT, inalterado — registrado na etapa D). Grava MEDIDAS_E7.tsv e FOLHA_E7_USOU_SET.png na pasta de saída.

Uso: e7_usou_set_07dez.py SAIDA_DIR RES_D1_ENTREGUE RES_D2_22NOV_ap"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from imagens import percorrer  # noqa: E402
from e5_transparencias_07dez import rgba, metricas, simular, sangramento, FUNDOS  # noqa: E402
from rotulos import fonte  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
R = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos"


def tex(dat):
    for k, g in percorrer(Path(dat).read_bytes()):
        if k == "image_main/os_icon.gim":
            return rgba(g)


fontes = {"D1 JP (SET!!)": tex(ROOT / "build/extraido/disco1_jp/RES.DAT"),
          "D1 entregue": tex(sys.argv[2]),
          "D1 v6 (manifesto l.347)": np.array(Image.open(R / "d1_os_icon_v6.png").convert("RGBA")),
          "D2 JP (SET!!)": tex(ROOT / "build/extraido/disco2_jp/RES.DAT"),
          "D2 v6 = ISO 22NOV_ap": tex(sys.argv[3])}
fontes["D2 v6 + correção B (E5)"] = sangramento(fontes["D2 v6 = ISO 22NOV_ap"])[0]
fontes["D1 v6 + correção B (E5)"] = sangramento(fontes["D1 v6 (manifesto l.347)"])[0]


def medir(A, cel):
    c = A[cel * 40:(cel + 1) * 40]
    a = c[..., 3].astype(int)
    branco = (c[..., :3].min(-1) >= 200) & (a >= 128)
    meio = (c[..., :3].min(-1) >= 120) & (c[..., :3].min(-1) < 200) & (a >= 128) & (c[..., 1] > 90)  # tons claros (antisserrilhado)
    ys, xs = np.nonzero(branco); ya, xa = np.nonzero(a > 0)
    tr = a == 0
    from e5_transparencias_07dez import viz
    borda = tr & viz(a > 0)
    rgbt = c[borda][:, :3]
    escuros = int((rgbt.max(-1) < 64).sum())
    _, m = metricas(c)
    return dict(tinta_x=f"{xs.min()}–{xs.max()}" if len(xs) else "-", tinta_y=f"{ys.min()}–{ys.max()}" if len(ys) else "-",
                tinta_larg=int(xs.max() - xs.min() + 1) if len(xs) else 0, tinta_alt=int(ys.max() - ys.min() + 1) if len(ys) else 0,
                px_brancos=int(branco.sum()), px_meios_tons=int(meio.sum()),
                alfa_x=f"{xa.min()}–{xa.max()}", alfa_y=f"{ya.min()}–{ya.max()}", col39_alfa=int(a[:, 39].max()),
                transp_viz_escuros=f"{escuros}/{int(borda.sum())}", franja_esc_cla_2x=f"{m[0]}/{m[1]}")


linhas = ["fonte\tcelula\t" + "\t".join(medir(fontes["D2 JP (SET!!)"], 4).keys())]
for nome, A in fontes.items():
    for cel in (4, 5):
        d = medir(A, cel)
        linhas.append(f"{nome}\t{cel} ({'pequeno' if cel == 4 else 'grande'})\t" + "\t".join(map(str, d.values())))
(saida / "MEDIDAS_E7.tsv").write_text("\n".join(linhas) + "\n")
print("\n".join(linhas))

# folha: por fonte, células 4 e 5 em 1:1 ×6 sobre bege e noite + simulação 2× (×3) sobre bege
Z = 6
nomes = list(fontes)
colw = 64 * Z + 16
F = Image.new("RGB", (8 + len(nomes) * colw, 60 + 4 * (2 * 240 + 30)), (40, 40, 40))
dr = ImageDraw.Draw(F)
dr.text((8, 4), "E7 · USOU!! × SET!! (células 4 pequeno / 5 grande do os_icon). Linhas 1–2: textura 1:1 ×6 (bege, noite). "
        "Linhas 3–4: SIMULAÇÃO bilinear 2× ×3 (bege, noite) — não é captura.", fill=(255, 220, 120), font=fonte(11))
for i, nome in enumerate(nomes):
    A = fontes[nome]; x = 8 + i * colw; y = 22
    dr.text((x, y), nome, fill=(255, 255, 255), font=fonte(11)); y += 16
    for fn in ("bege", "noite"):
        bg = np.array(FUNDOS[fn], float)
        for cel in (4, 5):
            c = A[cel * 40:(cel + 1) * 40].astype(float)
            al = c[..., 3:4] / 255
            im = (c[..., :3] * al + bg * (1 - al)).astype(np.uint8)
            F.paste(Image.fromarray(im).resize((64 * Z, 40 * Z), Image.NEAREST), (x, y)); y += 40 * Z
        y += 30
    for fn in ("bege", "noite"):
        for cel in (4, 5):
            im, _ = simular(A[cel * 40:(cel + 1) * 40], FUNDOS[fn])
            F.paste(Image.fromarray(im).resize((128 * 3, 80 * 3), Image.NEAREST), (x, y)); y += 80 * 3
        y += 30
F.save(saida / "FOLHA_E7_USOU_SET.png")
print("folha", F.size)
