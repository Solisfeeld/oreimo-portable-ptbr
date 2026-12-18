#!/usr/bin/env python3
"""D2 bd_tbg — subtítulo PT, V3 (01/12, pedido do Mike): acabamento cromático = 75 % V1 + 25 % V2, pixel a pixel (RGB), só nos pixels de
texto (suporte idêntico ao da V1/V2). Tipografia, geometria, espaçamento, posição, ■, logotipo e limpeza: byte a byte a V1.
Reforço discreto do rosa mantendo a nitidez e o antisserrilhado da V1. V1 e V2 preservadas.
Saída: candidatas/d2/bd_tbg_subtitulo_v3_01dez.png + medidas_bd_tbg_subtitulo_v3_01dez.json (0444; recusa sobrescrever)
  + folhas/D2_bd_tbg_subtitulo_JP_v1_v2_v3_01dez.png (JP × V1 × V2 × V3 em 1×, 10×, 20× + medições)."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bd_tbg_subtitulo_01dez as B  # noqa: E402
import bd_tbg_subtitulo_cor_01dez as C2  # noqa: E402
from folha_bd_tbg_subtitulo_01dez import FT, FB, amp, rot, col, lin, medir  # noqa: E402
from folha_bd_tbg_subtitulo_cor_01dez import histo  # noqa: E402

SAI = B.C / "bd_tbg_subtitulo_v3_01dez.png"; MED = B.C / "medidas_bd_tbg_subtitulo_v3_01dez.json"
FOLHA = B.IF / "folhas/D2_bd_tbg_subtitulo_JP_v1_v2_v3_01dez.png"
P1, P2 = 0.75, 0.25


def main():
    assert not SAI.exists() and not MED.exists() and not FOLHA.exists()
    j, v1, v2 = (np.array(Image.open(p).convert("RGBA")) for p in (B.JP, B.SAI, C2.SAI))
    nw = lambda a: (a[..., :3] != 255).any(-1)
    alvo = (v1 != v2).any(-1)                                      # = pixels de texto que a V2 retonalizou
    assert (nw(v1) == nw(v2)).all()
    v3 = v1.copy()
    v3[alvo, :3] = np.round(P1 * v1[alvo, :3].astype(float) + P2 * v2[alvo, :3].astype(float)).astype(np.uint8)
    assert (nw(v3) == nw(v1)).all() and not ((v3 != v1).any(-1) & ~alvo).any()
    cores = len(np.unique(v3.reshape(-1, 4), axis=0)); assert cores <= 256, cores
    fora = (v3 != j).any(-1); fora[B.FAIXA] = False; assert not fora.any()
    Image.fromarray(v3, "RGBA").save(SAI); SAI.chmod(0o444)

    romaji, _ = B.mascaras_jp(j); q = np.zeros(romaji.shape, bool); q[B.QUAD] = True
    cov = B.texto(j.shape[:2]); tj = romaji & ~q & nw(j); tv = (cov > 0) & nw(v1) & ~q
    st = {"JP": C2.stats(j, tj), "V1": C2.stats(v1, tv), "V2": C2.stats(v2, tv), "V3": C2.stats(v3, tv)}
    geo = {"JP": medir(j, tj, q), "V1": medir(v1, tv, q), "V2": medir(v2, tv, q), "V3": medir(v3, tv, q)}
    nuc = lambda a, m: [int(v) for v in np.median(a[m & (C2.cob(a) >= 0.97)][:, :3], 0)] if (m & (C2.cob(a) >= 0.97)).any() else None
    med = dict(saida=str(SAI), mistura="75 % V1 + 25 % V2 (RGB, pixel a pixel)", px_alterados_vs_v1=int((v3 != v1).any(-1).sum()), cores_textura=cores,
               suporte_identico_v1=True, tons=st, geometria={k: {x: g[x] for x in ("texto_x", "topo_ascendentes_y", "altura_x_px", "linha_de_base_y",
                                                                                   "espessura_traco_vertical_px", "espessura_traco_horizontal_px")} for k, g in geo.items()},
               nucleo_quadrado=nuc(j, q & nw(j)), nucleo_subtitulo={"JP": nuc(j, tj), "V1": nuc(v1, tv), "V2": nuc(v2, tv), "V3": nuc(v3, tv)})
    MED.write_text(json.dumps(med, ensure_ascii=False, indent=1)); MED.chmod(0o444)

    V = [("JP original", j), ("V1", v1), ("V2", v2), ("V3", v3)]
    sb = (slice(90, 110), slice(208, 358))
    rows = [rot(lin([x[..., :3] for _, x in V], gap=10), "1× — textura inteira 512×272: JP | V1 | V2 | V3"),
            rot(lin([x[sb][..., :3] for _, x in V], gap=40), "1× — subtítulo (x 208–357, y 90–109): JP | V1 | V2 | V3")]
    for nm, x in V:
        rows.append(rot(amp(x[sb][..., :3], 10), f"10× — {nm}"))
    for nm, x in V:
        rows.append(rot(lin([amp(x[92:108, 212:262][..., :3], 20), np.full((320, 6, 3), 90, np.uint8), amp(x[92:108, 306:356][..., :3], 20)], gap=60),
                        f"20× — {nm}: início (x 212–261) | fim (x 306–355)"))
    rows.append(lin([histo(st["JP"], "JP", (255, 100, 169)), histo(st["V1"], "V1", (255, 150, 195)), histo(st["V2"], "V2", (255, 100, 169)),
                     histo(st["V3"], "V3", (255, 125, 182))], gap=24))
    t = ["Medições do texto (sem o ■; c = cobertura pela queda do verde, núcleo JP 255,100,169 → c = 1):"]
    for k in ("JP", "V1", "V2", "V3"):
        s, g = st[k], geo[k]
        t.append(f"  {k}: cobertura média {s['cobertura_media']} · cheios (c ≥ 0,9) {s['frac_c90'] * 100:.1f} % · franja (c < 0,2) {s['frac_franja_c20'] * 100:.1f} % · saturação {s['saturacao_media']} · "
                 f"cor média {s['cor_media']} · núcleo {med['nucleo_subtitulo'][k]} · traço V {g['espessura_traco_vertical_px']} / H {g['espessura_traco_horizontal_px']} px")
    t += [f"  V3 = 75 % V1 + 25 % V2 pixel a pixel: {med['px_alterados_vs_v1']} px mudaram só de tom; mesmos pixels com tinta da V1 (não engrossa); fonte, corpo, espaçamento,",
          f"  posição (texto x {geo['V3']['texto_x'][0]}–{geo['V3']['texto_x'][1]}, base y {geo['V3']['linha_de_base_y']}), limpeza, ■, logotipo e caligrafia = V1/JP; 0 px fora do texto; {cores} cores.",
          f"  ■ original: núcleo {med['nucleo_quadrado']}; núcleo do subtítulo V3 {med['nucleo_subtitulo']['V3']}."]
    im = Image.new("RGB", (1700, 22 * len(t) + 8), "white"); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    tit = Image.new("RGB", (1700, 34), "white")
    ImageDraw.Draw(tit).text((4, 4), "D2 bd_tbg — subtítulo: JP × V1 × V2 × V3 (V3 = 75 % V1 + 25 % V2; 01/12; não formalizada)", fill=(0, 0, 0), font=FB)
    Image.fromarray(col([np.array(tit)] + rows)).save(FOLHA); FOLHA.chmod(0o444)
    print(json.dumps({k: med[k] for k in ("px_alterados_vs_v1", "cores_textura", "geometria", "nucleo_quadrado", "nucleo_subtitulo")}, ensure_ascii=False))
    for k, s in st.items():
        print(k, s["cobertura_media"], s["frac_c90"], s["frac_franja_c20"], s["saturacao_media"], s["cor_media"])
    print(FOLHA)


if __name__ == "__main__":
    main()
