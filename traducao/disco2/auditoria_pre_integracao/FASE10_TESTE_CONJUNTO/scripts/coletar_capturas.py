#!/usr/bin/env python3
"""Fase 10: copia as capturas principais das execuções do PPSSPP para capturas/ (nomes descritivos) e monta as folhas de
contato por item (Records e falas). As execuções completas ficam em testes/inspecao_v4_f10/execucoes/."""
import shutil
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/home/mike/Documentos/Oreimo")
E = ROOT / "testes/inspecao_v4_f10/execucoes"
OUT = Path(__file__).resolve().parents[1] / "capturas"
A1, A2 = "_GSEN_0024A_A1_record54_direita", "_GSEN_0024A_A2_record_esquerda"
C2 = "_GSEN_0024A_C2_cadeia_RT_0024A_0025A_0027E"
B29, B29C = "_GSEN_0013T_B29_replica115", "_GSEN_0013T_B29c_sem_replica"
B31, B32 = "_GSEN_0022A_B31_padrao", "_GSEN_0023A_B32_padrao_sem_R52"
B25 = "_GSEN_0000A_B25_cadeia_0000A_0003A"
GRUPOS = {
    "A_record54_0024A": [(A1, "q/00234.6_b0186_pedido_cursor_right.png", "janela2_cursor_direita_R54"),
                         (A1, "q/00248.4_b0188.png", "188_ultima_fala_da_janela"),
                         (A1, "q/00250.5_b0251.png", "251_inicio_do_ramo"),
                         (A1, "q/00265.5_b0254.png", "254"), (A1, "q/00270.8_b0255.png", "255_continuacao"),
                         (A1, "q/00286.9_b0259.png", "259"), (A1, "q/00291.1_b0267.png", "267"),
                         (A1, "q/00293.3_b0268.png", "268_fim_do_ramo"), (A1, "q/00298.6_b0288.png", "288_retorno")],
    "A_record53_0024A_esquerda": [(A2, "q/00300.2_b0186_pedido_cursor_left.png", "janela2_cursor_esquerda_R53"),
                                  (A2, "q/00316.0_b0190.png", "190_ramo_opcao1"), (A2, "q/00438.4_b0249.png", "249"),
                                  (A2, "q/00443.8_b0288.png", "288_retorno")],
    "B33_0025A_156": [(C2, "q/00917.4__GSEN_0025A_b0058_pedido2_cursor_right.png", "0025A_janela57_cursor_direita_R54"),
                      (C2, "u/0139__GSEN_0025A_b0155.png", "155_anterior"), (C2, "u/0140__GSEN_0025A_b0156.png", "156_FALA33"),
                      (C2, "u/0141__GSEN_0025A_b0157.png", "157_seguinte_sem_PT_preexistente"),
                      (C2, "u/0142__GSEN_0025A_b0158.png", "158")],
    "B34_0027E_13": [(C2, "u/0154__GSEN_0027E_b0010.png", "010_anterior"), (C2, "u/0155__GSEN_0027E_b0013.png", "013_FALA34"),
                     (C2, "u/0156__GSEN_0027E_b0016.png", "016_seguinte")],
    "B29_0013T_124": [(B29, "u/039_b0114.png", "114"), (B29, "u/040_b0117.png", "117"), (B29, "u/042_b0123.png", "123_anterior"),
                      (B29, "u/043_b0124.png", "124_FALA29_caixa1"), (B29, "u/044_b0125.png", "125_FALA29_caixa2_continuacao"),
                      (B29, "u/045_b0127.png", "127_seguinte_sem_PT_preexistente"), (B29, "u/048_b0142.png", "142_retorno"),
                      (B29C, "u/065_b0117.png", "controle_sem_replica_117"), (B29C, "u/068_b0134.png", "controle_sem_replica_134")],
    "B31_0022A_28": [(B31, "u/004_b0027.png", "027_anterior"), (B31, "u/005_b0028.png", "028_FALA31_caixa1"),
                     (B31, "u/006_b0029.png", "029_FALA31_caixa2_continuacao"), (B31, "u/007_b0030.png", "030_seguinte")],
    "B32_0023A_77": [(B32, "u/019_b0074.png", "074"), (B32, "u/020_b0075.png", "075_anterior"),
                     (B32, "u/021_b0077.png", "077_FALA32"), (B32, "u/022_b0079.png", "079_seguinte")],
    "B25_0003A_69": [(B25, "q/01028.4__GSEN_0003A_b0063_pedido1_cursor_left.png", "janela62_cursor_R47"),
                     (B25, "u/0146__GSEN_0003A_b0064.png", "064_usou"), (B25, "u/0149__GSEN_0003A_b0068.png", "068_anterior"),
                     (B25, "u/0150__GSEN_0003A_b0069.png", "069_FALA25_caixa1"),
                     (B25, "u/0151__GSEN_0003A_b0070.png", "070_FALA25_caixa2_continuacao"),
                     (B25, "u/0152__GSEN_0003A_b0071.png", "071_seguinte_sem_PT_preexistente")],
}


def main():
    OUT.mkdir(exist_ok=True)
    for g, itens in GRUPOS.items():
        d = OUT / g
        d.mkdir(exist_ok=True)
        ims = []
        for k, (ex, rel, nome) in enumerate(itens):
            src = E / ex / rel
            dst = d / f"{k:02d}_{nome}.png"
            shutil.copy2(src, dst)
            ims.append((dst.name, Image.open(src).convert("RGB")))
        W, H, cols = 480, 272, 3
        rows = (len(ims) + cols - 1) // cols
        folha = Image.new("RGB", (W * cols, (H + 16) * rows), "white")
        dr = ImageDraw.Draw(folha)
        for i, (n, im) in enumerate(ims):
            x, y = (i % cols) * W, (i // cols) * (H + 16)
            folha.paste(im, (x, y + 16))
            dr.text((x + 4, y + 2), n, fill="black")
        folha.save(OUT / f"folha_{g}.png")
        print(g, len(ims))


if __name__ == "__main__":
    main()
