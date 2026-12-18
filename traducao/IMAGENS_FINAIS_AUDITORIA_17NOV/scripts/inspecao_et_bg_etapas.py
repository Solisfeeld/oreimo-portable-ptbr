#!/usr/bin/env python3
"""INSPEÇÃO (20/11, nada é promovido nem regravado nas candidatas): etapas REAIS da reconstrução em camadas do cabeçalho rosa dos
Extras (D1 image_title/et_bg.gim.gz, D2 image_title/et_bg2.gim.gz), tiradas da mesma função et_bg_camadas.reconstruir() que gerou
as candidatas (conferido: ela as reproduz pixel a pixel antes de gerar as etapas).
  A — JP original;
  B — ARTE RECONSTRUÍDA LIMPA: na área que o processo reconstruiu (linhas 161–173, da direita do coração ao fim do texto), a
      arte A sem a faixa e sem texto; FORA dessa área a faixa do JP continua (coração e pontas da faixa sem texto: o processo não
      os reconstrói — a candidata mantém ali os pixels do JP). Nada é inventado para a apresentação;
  C — ARTE + FAIXA (sem letras): a imagem do processo imediatamente antes de colar as letras (sem a quantização da paleta);
  D — CANDIDATA FINAL (arquivo atual).
  DIAGNÓSTICO (imagem separada, sobre B em cinza): verde = pixels de OUTRA TEXTURA ORIGINAL (D2 et_bg2, deslocada −51,−15);
      azul = recuperados MATEMATICAMENTE (inversão da camada medida: (P − α·S)/(1 − α)); vermelho = reconstruídos por APROXIMAÇÃO
      (preenchimento cv2 Telea a partir de pixels vizinhos); amarelo = faixa rosa ORIGINAL do JP que o processo não removeu;
      sem cor = JP original sem faixa.
Saídas: candidatas/_testes_ETBG/d{1,2}_{B_arte_limpa,C_arte_mais_faixa,DIAG_origem}.png; folhas/D{1,2}_extras_etapas.png
  build/venv/bin/python inspecao_et_bg_etapas.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as T  # noqa: E402

OUT = T.OUT; SAI = OUT / "candidatas/_testes_ETBG"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
CORES = {1: (0, 90, 255), 2: (0, 170, 0), 3: (230, 0, 0), 4: (240, 200, 0)}


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=14):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def rgb_sobre(a):
    im = Image.fromarray(np.clip(np.round(a), 0, 255).astype(np.uint8), "RGBA"); bg = Image.new("RGBA", im.size, (90, 90, 90, 255))
    bg.alpha_composite(im); return bg.convert("RGB")


def extensao_faixa(j):
    """colunas da faixa: linha 163 (borda rosa) com a cor da borda"""
    r = j[163, :480, :3].astype(int); m = (np.abs(r - np.array([241, 158, 194])).max(-1) <= 14)
    xs = np.where(m)[0]; return int(xs.min()), int(xs.max())


def main():
    SAI.mkdir(parents=True, exist_ok=True); resumo = {}
    for d, nome, jp, en in T.ALVOS:
        j = np.array(Image.open(jp).convert("RGBA")).astype(int); e = np.array(Image.open(en).convert("RGBA")).astype(int)
        out, regiao, letra, info, A_rec, (Y0, X0, X1) = T.reconstruir(d, j, e)
        r, _ = T.paleta_final(out, j, letra)
        cand = np.array(Image.open(OUT / f"candidatas/d{d}/{nome}.png").convert("RGBA"))
        assert (r == cand).all(), "a função não reproduz a candidata atual — etapas não seriam as reais"
        g = T.DIAG[d]; Y1 = Y0 + g["A_rec"].shape[0]
        # B: arte limpa na área reconstruída (linhas 161–173, X0–X1)
        B = j.astype(float).copy(); B[161:Y1, X0:X1 + 1, :3] = np.clip(g["A_rec"][161 - Y0:, X0:X1 + 1], 0, 255)
        C = g["antes_letras"]
        # diagnóstico
        fx0, fx1 = extensao_faixa(j)
        origem = np.zeros(j.shape[:2], np.uint8); origem[Y0:Y1, X0:X1 + 1] = g["origem"][:, X0:X1 + 1]
        resto = np.zeros(j.shape[:2], bool); resto[161:174, fx0:fx1 + 1] = True; resto[161:174, X0:X1 + 1] = False
        origem[resto & (origem == 0)] = 4
        cinza = np.array(rgb_sobre(B).convert("L").convert("RGB")).astype(float) * 0.55 + 255 * 0.45
        diag = cinza.copy()
        for k, c in CORES.items():
            diag[origem == k] = c
        for nm, arr in (("B_arte_limpa", B), ("C_arte_mais_faixa", C)):
            Image.fromarray(np.clip(np.round(arr), 0, 255).astype(np.uint8), "RGBA").save(SAI / f"d{d}_{nm}.png")
        Image.fromarray(diag.astype(np.uint8)).save(SAI / f"d{d}_DIAG_origem.png")
        cont = {n: int((origem == k).sum()) for k, n in ((2, "outra_textura_D2"), (1, "matematica_inversao"), (3, "aproximacao_preenchimento"), (4, "faixa_JP_nao_removida"))}
        # fora do intervalo 0–255 na inversão (ruído de quantização amplificado ×4) — informado
        cru = g["A_cru"][:, X0:X1 + 1]; inv = (g["origem"][:, X0:X1 + 1] == 1)
        fora = int(((cru < 0) | (cru > 255)).any(-1)[inv].sum())
        resumo[f"d{d}/{nome}"] = dict(area_reconstruida=dict(linhas=[161, 173], x=[X0, X1]), faixa_x=[fx0, fx1], coracao_x=list(g["coracao"]),
                                      px_por_origem=cont, inversao_px_fora_de_0_255_cortados=fora)
        # folha
        etapas = [("A — JP original", rgb_sobre(j)), ("B — arte reconstruída limpa (sem faixa e sem texto na área reconstruída)", rgb_sobre(B)),
                  ("C — arte + faixa rosa recolocada (sem letras)", rgb_sobre(C)), ("D — candidata final", rgb_sobre(cand.astype(float))),
                  ("DIAGNÓSTICO de origem (sobre B em cinza)", Image.fromarray(diag.astype(np.uint8)))]
        nat = lado([pilha([rot(n, 512), im], 0) for n, im in etapas])
        metades = ((fx0 - 4, (fx0 + fx1) // 2 + 4), ((fx0 + fx1) // 2 - 4, min(479, fx1 + 6)))
        zs = []
        for x0, x1 in metades:
            zs.append(pilha([pilha([rot(f"{n.split(' — ')[0]} — zoom 8× (x {x0}–{x1 - 1}, y 140–179)", (x1 - x0) * 8),
                                    im.crop((x0, 140, x1, 180)).resize(((x1 - x0) * 8, 320), Image.NEAREST)], 0) for n, im in etapas], 4))
        leg = [f"Legenda do diagnóstico: VERDE = outra textura original (D2 et_bg2, −51,−15) {cont['outra_textura_D2']} px · AZUL = recuperado matematicamente "
               f"(inversão da camada α 0,75–0,76, S 251,195,220) {cont['matematica_inversao']} px · VERMELHO = reconstruído por APROXIMAÇÃO (preenchimento a partir "
               f"de vizinhos) {cont['aproximacao_preenchimento']} px · AMARELO = faixa rosa original do JP não removida (coração e pontas sem texto: a candidata "
               f"mantém esses pixels do JP) {cont['faixa_JP_nao_removida']} px · sem cor = JP original.",
               f"Área reconstruída: linhas 161–173, x {X0}–{X1}. Faixa inteira: x {fx0}–{fx1}. Na inversão, {fora} px saíram de 0–255 (ruído de quantização "
               f"ampliado ~4×) e foram cortados — aparecem como grão em B nas linhas 161–162/173; em C/D eles não entram (essas linhas ficam com o JP).",
               "B/C/diagnóstico são intermediários reais (et_bg_camadas.reconstruir), sem a paleta P8; D é o arquivo da candidata. Linha 163 (borda quase opaca): "
               "em B mostra a arte estimada; em C/D volta a ser a borda do JP."]
        folha = pilha([rot(f"DISCO {d} — image_title/{nome} — etapas da reconstrução (A JP · B arte limpa · C arte+faixa · D final · diagnóstico)", 2700, FB, 30),
                       nat] + [rot(t, 2700) for t in leg] + zs, 8)
        folha.save(OUT / f"folhas/D{d}_extras_etapas.png"); print(d, nome, json.dumps(resumo[f"d{d}/{nome}"], ensure_ascii=False), folha.size)
    json.dump(resumo, open(SAI / "medidas_etapas.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
