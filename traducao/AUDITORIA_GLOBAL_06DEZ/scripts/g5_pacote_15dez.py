#!/usr/bin/env python3
"""G-5 — pacote de conferência da candidata com o lettering no tamanho do original (15/12).

Gera as candidatas (`g5_sg_auto_skip_glifos_en_15dez.py`), confere A3 (PNG -> encode_to_gim P8 -> decodifica = idêntico), mede
as 4 versões por faixa e monta as folhas por disco: JP/EN × PT vigente × candidata anterior (P11, texto +1/−1/+1) × nova.
  - 1x nativa sobre azul da HUD, branco, preto, cinza e transparente;
  - ×8 sem suavização sobre o azul da HUD, com guias (ciano = base 13/31/49, magenta = topo do ■ 8/26/44 = topo da altura-x do EN);
  - simulação 2× bilinear com alfa direto (como o OpenGL 2× do PPSSPP), mostrada ×2 sem suavização, nos mesmos fundos.
Uso: build/venv/bin/python g5_pacote_15dez.py SAIDA_DIR
"""
import hashlib
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import g5_sg_auto_skip_glifos_en_15dez as C  # noqa: E402
from e5_transparencias_07dez import verificar_a3  # noqa: E402

P11 = AG / "P11_modo_pular"
VERS = {
    "d2": [("JP/EN original", P11 / "referencias_extraidas/d2jp_sg_auto_skip.png"),
           ("PT vigente v1 (22NOV_ap l.344)", ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png"),
           ("candidata anterior (P11 v2)", P11 / "sg_auto_skip_CANDIDATA_P11_v2_texto_dy+1-1+1.png")],
    "d1": [("JP/EN original", P11 / "referencias_extraidas/d1jp_sg_auto_skip.png"),
           ("PT vigente (entrega 1ea0b2ba)", P11 / "referencias_extraidas/d1ent_sg_auto_skip.png"),
           ("candidata anterior (P11 recomposta)", P11 / "d1_sg_auto_skip_CANDIDATA_P11_recomposta_JP_texto_dy+1-1+1.png")],
}
FUNDOS = [("azul HUD", (30, 30, 60)), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)),
          ("transparente", None)]
FONTE = ImageFont.truetype(str(next((ROOT / "ferramentas/fontes/notosansjp").glob("*.ttf"))), 13)


def sobre(im, cor, quad=4):
    if cor is None:
        f = Image.new("RGB", im.size, (205, 205, 205)); d = ImageDraw.Draw(f)
        for y in range(0, im.height, quad):
            for x in range(0, im.width, quad):
                if (x // quad + y // quad) % 2:
                    d.rectangle([x, y, x + quad - 1, y + quad - 1], fill=(150, 150, 150))
    else:
        f = Image.new("RGB", im.size, cor)
    f.paste(im, (0, 0), im)
    return f


def bilinear_direto(im, tam):
    return Image.merge("RGBA", [b.resize(tam, Image.BILINEAR) for b in im.split()])


def medir(A):
    F = C.fundo_linhas(A)
    c = C.cobertura(A, F); c[:, 107:] = 0
    out = []
    for k in range(3):
        sub = c[C.FX[k]:C.FX[k] + 18]
        forte = sub >= 0.4
        cols = np.where(forte.any(0))[0]
        topo_col = [int(np.where(forte[:, x])[0][0]) for x in cols]
        base_col = [int(np.where(forte[:, x])[0][-1]) for x in cols]
        tinta = np.where(sub.max(0) >= C.LIM)[0]
        out.append(dict(topo_tinta=int(np.where(forte.any(1))[0][0]) + C.FX[k],
                        topo_altura_x=Counter(topo_col).most_common(1)[0][0] + C.FX[k],
                        base=Counter(base_col).most_common(1)[0][0] + C.FX[k],
                        x0=int(tinta[0]), x1=int(tinta[-1]), margem_dir=106 - int(tinta[-1]),
                        massa=round(float(sub[:, 38:107].sum()), 1)))
    return out


def folha(dest, titulo, versoes):
    Z = 8
    blocos = []
    # 1x nativa
    for nf, cor in FUNDOS:
        blocos.append((f"1x — {nf}", [sobre(Image.fromarray(a, "RGBA"), cor, 2) for _, a in versoes]))
    # ×8 com guias
    linha = []
    for _, a in versoes:
        im = Image.fromarray(a, "RGBA").resize((128 * Z, 56 * Z), Image.NEAREST)
        im = sobre(im, (30, 30, 60)); d = ImageDraw.Draw(im)
        for y in (13, 31, 49):
            d.line([(0, (y + 1) * Z - 1), (128 * Z, (y + 1) * Z - 1)], fill=(0, 220, 220))
        for y in (8, 26, 44):
            d.line([(0, y * Z), (128 * Z, y * Z)], fill=(230, 0, 230))
        linha.append(im)
    blocos.append(("×8 sem suavização — azul HUD (ciano = base; magenta = topo da altura-x do EN / do ■)", linha))
    for nf, cor in FUNDOS[:4]:
        blocos.append((f"sim. 2× bilinear (×2) — {nf}",
                       [sobre(bilinear_direto(Image.fromarray(a, "RGBA"), (256, 112)), cor).resize((512, 224), Image.NEAREST)
                        for _, a in versoes]))
    pad, top = 8, 46
    cw = max(max(c.width for c in l) for _, l in blocos)
    W = pad + len(versoes) * (cw + pad)
    H = top + sum(max(c.height for c in l) + 22 + pad for _, l in blocos)
    o = Image.new("RGB", (W, H), (232, 232, 232)); d = ImageDraw.Draw(o)
    d.text((pad, 4), titulo, fill=(0, 0, 0), font=FONTE)
    for j, (rot, _) in enumerate(versoes):
        d.text((pad + j * (cw + pad), 24), rot, fill=(0, 0, 0), font=FONTE)
    y = top
    for rot, l in blocos:
        d.text((pad, y), rot, fill=(60, 60, 60), font=FONTE); y += 20
        for j, c in enumerate(l):
            o.paste(c, (pad + j * (cw + pad), y))
        y += max(c.height for c in l) + pad
    o.save(dest)


def main():
    saida = Path(sys.argv[1])
    cand = saida / "candidatas"
    (saida / "folhas").mkdir(parents=True, exist_ok=True)
    r = subprocess.run([sys.executable, str(Path(__file__).resolve().parent / "g5_sg_auto_skip_glifos_en_15dez.py"), str(cand)],
                       capture_output=True, text=True, check=True)
    print(r.stdout.strip())
    linhas = ["disco\tversao\tfaixa\ttopo_tinta\ttopo_altura_x\tbase\tx0\tx1\tmargem_dir\tmassa"]
    for disco in ("d2", "d1"):
        nova = cand / f"{disco}_sg_auto_skip_G5_CAND_glifos_EN_originais.png"
        A = C.rgba(nova)
        J = C.rgba(VERS[disco][0][1])
        _, _, _, a3 = verificar_a3(A, J)
        print(f"{disco}: A3 (encode_to_gim P8 -> decodifica) idêntico: {a3} | md5 {hashlib.md5(nova.read_bytes()).hexdigest()} "
              f"sha256 {hashlib.sha256(nova.read_bytes()).hexdigest()}")
        versoes = [(rot, C.rgba(p)) for rot, p in VERS[disco]] + [("NOVA: glifos do EN original", A)]
        for rot, a in versoes:
            for k, m in enumerate(medir(a)):
                linhas.append("\t".join([disco, rot, str(k)] + [str(v) for v in m.values()]))
        folha(saida / f"folhas/{disco.upper()}_G5_JP_vigente_anterior_nova.png",
              f"G-5 {disco.upper()} — sg_auto_skip: JP/EN × PT vigente × candidata anterior × nova (glifos do EN original)", versoes)
    (saida / "METRICAS_G5.tsv").write_text("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
