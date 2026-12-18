#!/usr/bin/env python3
"""G-11 (17/12/2026) — bd_tbg V4 (D1 verde e D2 rosa): correção tipográfica localizada do subtítulo "■quebra-blocos troca-roupa".

Diagnóstico (g11_tipografia_analise/ajuste_letras_17dez): o romaji JP usa o "a" de UM andar (estilo Futura); a V3 usou o "a" padrão da
Jost (DOIS andares). Com o "a" de um andar da própria Jost (recurso OpenType ss01 → a.alt), cada letra do JP ajusta com erro 1–3
(o "a" cai de 5,1 para 2,4) e as posições das 19 letras do JP batem com os avanços da Jost com RMS de 0,16 px (0,32 com o "a" padrão).

V4 = método da V3 (aprovado) com SÓ duas mudanças:
  1) "a" → a.alt (ss01), nas 3 ocorrências;
  2) espaçamento = o medido no JP (avanço × 1,0151 − 0,189 px por letra; sem kerning, que não muda o ajuste), início do "q" em 229,27
     (a tinta começa onde começa a do "k" do JP, mesma distância do ■).
Fonte, corpo (10,75 px), peso (525), linha de base (103,75), faixa, ■, logotipo, fundo, limpeza, equalização de tons pelo romaji JP (V2) e
acabamento 75 % V1 + 25 % V2 (V3): idênticos. Cor de cada disco = a do próprio JP (D2 rosa 255,100,169; D1 verde 90,213,0). No D1, ajuste à
paleta do JP (≤ 256 cores), como na V3 do D1. Reaproveita sem alteração g11_bd_tbg_v3_d1_17dez.py (que reproduz a V3 aprovada do D2).
Saída: AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/candidatas/{D1,D2}_bd_tbg_subtitulo_v4_17dez.png + medidas_v4_17dez.json (0444; recusa sobrescrever).
As V3 não são tocadas."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import g11_bd_tbg_v3_d1_17dez as V3  # noqa: E402
B = V3.B

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_TIPOGRAFIA_17DEZ/candidatas"
ESCALA, TRACK, Q0 = 1.0151, -0.189, 229.27
JP = {"D2": B.JP, "D1": ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/texturas/D1_JP_bd_tbg.png"}
V3PNG = {"D2": ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png",
         "D1": ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/candidata/D1_bd_tbg_subtitulo_v3_17dez.png"}


def posicoes():
    f = ImageFont.truetype(str(B.FONTE), int(round(B.CORPO * B.K))); f.set_variation_by_axes([B.PESO])
    x, out = Q0, []
    for ch in B.TXT:
        feat = ["ss01"] if ch == "a" else None
        out.append((ch, x, feat)); x += ESCALA * f.getlength(ch, features=feat) / B.K + TRACK
    return f, out


def texto_v4(shape):
    f, pos = posicoes(); K = B.K
    im = Image.new("L", (shape[1] * K, shape[0] * K), 0); d = ImageDraw.Draw(im)
    for ch, x, feat in pos:
        d.text((x * K, B.BASE * K), ch, font=f, anchor="ls", fill=255, features=feat)
    return (np.array(im, float) / 255).reshape(shape[0], K, shape[1], K).mean((1, 3))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    original = B.texto
    try:
        B.texto = texto_v4
        med = {}
        for disco in ("D2", "D1"):
            sai = OUT / f"{disco}_bd_tbg_subtitulo_v4_17dez.png"; assert not sai.exists(), sai
            cov = texto_v4((272, 512)); fora = np.ones(cov.shape, bool); fora[B.FAIXA] = False
            assert not (cov > 0.02)[fora].any(), "texto fora da faixa"
            j, a1, a2, a4, m = V3.gerar(JP[disco])
            v3 = np.array(Image.open(V3PNG[disco]).convert("RGBA"))
            dif = (a4 != v3).any(-1); ys, xs = np.where(dif)
            Image.fromarray(a4, "RGBA").save(sai); sai.chmod(0o444)
            tinta = np.where((cov > 0.02).any(0))[0]
            m.update(arquivo=str(sai), md5=hashlib.md5(sai.read_bytes()).hexdigest(), sha256=hashlib.sha256(sai.read_bytes()).hexdigest(),
                     px_diferentes_da_V3=int(dif.sum()), caixa_diferenca_V3=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())],
                     px_fora_da_faixa_vs_JP=int(((a4 != j).any(-1) & fora).sum()), tinta_x=[int(tinta.min()), int(tinta.max())],
                     cores_todas_do_JP=bool(set(map(tuple, a4.reshape(-1, 4))) <= set(map(tuple, j.reshape(-1, 4)))))
            med[disco] = m
            print(disco, json.dumps(m, ensure_ascii=False))
        med["parametros"] = dict(a="a.alt (ss01)", escala_avanco=ESCALA, track_px=TRACK, inicio_q=Q0, corpo=B.CORPO, peso=B.PESO, base=B.BASE,
                                 posicoes=[(c, round(x, 3)) for c, x, _ in posicoes()[1]])
        mj = OUT / "medidas_v4_17dez.json"; assert not mj.exists()
        mj.write_text(json.dumps(med, ensure_ascii=False, indent=1)); mj.chmod(0o444)
    finally:
        B.texto = original


if __name__ == "__main__":
    main()
