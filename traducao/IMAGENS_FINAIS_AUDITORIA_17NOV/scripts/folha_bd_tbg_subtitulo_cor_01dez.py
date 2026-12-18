#!/usr/bin/env python3
"""Folha do acabamento cromático do subtítulo do bd_tbg (D2), 01/12: JP × candidata atual (v1) × nova candidata (v2) em 1×, 10× e 20×;
distribuição dos tons (histograma da cobertura) e consistência com o ■ original. Recusa sobrescrever.
  build/venv/bin/python folha_bd_tbg_subtitulo_cor_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bd_tbg_subtitulo_01dez as B  # noqa: E402
import bd_tbg_subtitulo_cor_01dez as C2  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin, medir  # noqa: E402

SAI = B.IF / "folhas/D2_bd_tbg_subtitulo_cor_JP_v1_v2_01dez.png"


def histo(stats, nome, cor):
    h = stats["histograma_cobertura_10"]; tot = sum(h); W, H = 360, 150
    im = Image.new("RGB", (W, H + 40), "white"); d = ImageDraw.Draw(im)
    for i, v in enumerate(h):
        bh = int(H * (v / tot) / 0.25); d.rectangle([10 + 34 * i, H - bh, 10 + 34 * i + 28, H], fill=cor)
        d.text((10 + 34 * i, H + 2), f"{i / 10:.1f}", fill=(0, 0, 0), font=FT)
    d.text((10, H + 20), f"{nome}: % dos pixels por faixa de cobertura (0–1)", fill=(0, 0, 0), font=FT)
    return np.array(im)


def main():
    assert not SAI.exists()
    j, v1, v2 = (np.array(Image.open(p).convert("RGBA")) for p in (B.JP, B.SAI, C2.SAI))
    med = json.loads(C2.MED.read_text())
    romaji, _ = B.mascaras_jp(j); q = np.zeros(romaji.shape, bool); q[B.QUAD] = True
    nw = lambda a: (a[..., :3] != 255).any(-1)
    cov = B.texto(j.shape[:2]); tj = romaji & ~q & nw(j); tv = (cov > 0) & nw(v1) & ~q
    mj, m1, m2 = medir(j, tj, q), medir(v1, tv, q), medir(v2, tv, q)
    V = [("JP original", j), ("candidata atual (v1)", v1), ("nova candidata (v2)", v2)]
    sb = (slice(90, 110), slice(208, 358))
    rows = [rot(lin([x[..., :3] for _, x in V]), "1× — textura inteira 512×272: JP | v1 | v2"),
            rot(lin([x[sb][..., :3] for _, x in V], gap=40), "1× — subtítulo (x 208–357, y 90–109): JP | v1 | v2")]
    for nm, x in V:
        rows.append(rot(amp(x[sb][..., :3], 10), f"10× — {nm}"))
    for nm, x in V:
        rows.append(rot(lin([amp(x[92:108, 212:262][..., :3], 20), np.full((320, 6, 3), 90, np.uint8), amp(x[92:108, 306:356][..., :3], 20)], gap=60),
                        f"20× — {nm}: início (x 212–261) | fim (x 306–355)"))
    rows.append(lin([histo(med["JP"], "JP (romaji)", (255, 100, 169)), histo(med["v1"], "v1", (255, 160, 200)), histo(med["v2"], "v2", (255, 100, 169))], gap=30))
    s = lambda k: med[k]
    t = ["Medições do texto (sem o ■; c = cobertura pela queda do verde, núcleo JP 255,100,169 → c = 1):"]
    for nm, k, m in (("JP romaji", "JP", mj), ("v1", "v1", m1), ("v2", "v2", m2)):
        x = s(k)
        t.append(f"  {nm}: {x['px']} px · cobertura média {x['cobertura_media']} · cheios (c ≥ 0,9) {x['frac_c90'] * 100:.1f} % · franja (c < 0,2) {x['frac_franja_c20'] * 100:.1f} % · "
                 f"saturação média {x['saturacao_media']} · cor média {x['cor_media']} · núcleo {s('nucleo_subtitulo')[k]}")
        t.append(f"        geometria: texto x {m['texto_x'][0]}–{m['texto_x'][1]} · topo y {m['topo_ascendentes_y']} · altura-x {m['altura_x_px']} px · base y {m['linha_de_base_y']} · "
                 f"traço vertical {m['espessura_traco_vertical_px']} px · horizontal {m['espessura_traco_horizontal_px']} px")
    t += [f"  v2 × v1: {med['px_alterados_vs_v1']} px mudaram só de tom; suporte idêntico (mesmos pixels com tinta: as letras não engrossam); fonte, corpo, espaçamento, posição e",
          "  limpeza = v1; logotipo, caligrafia e ■ = JP byte a byte; 0 px alterados fora do texto.",
          f"  Tons: cada pixel recebe a cobertura do mesmo quantil no romaji JP e a cor REAL do JP mais próxima ({med['paleta_romaji_jp_cores']} tons tirados do romaji) — mesma",
          "  distribuição de tons (histogramas), mesma saturação e cor média do JP. O traço medido sobe um pouco porque os meios-tons ficam tão fortes quanto os do JP (geometria igual à v1).",
          f"  ■ original: núcleo {med['quadrado_nucleo']} · núcleo do subtítulo v2 {s('nucleo_subtitulo')['v2']} (= JP {s('nucleo_subtitulo')['JP']}; diferença ≤ 2 no G/B, imperceptível)."]
    im = Image.new("RGB", (1560, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    tit = Image.new("RGB", (1560, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "D2 bd_tbg — subtítulo: acabamento cromático — JP × candidata atual (v1) × nova candidata (v2) (01/12; não formalizada)", fill=(0, 0, 0), font=FB)
    Image.fromarray(col([np.array(tit)] + rows)).save(SAI); SAI.chmod(0o444)
    print(SAI, json.dumps(dict(JP=mj, v1=m1, v2=m2), ensure_ascii=False))


if __name__ == "__main__":
    main()
