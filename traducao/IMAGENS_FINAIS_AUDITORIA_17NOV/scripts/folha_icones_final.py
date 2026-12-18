#!/usr/bin/env python3
"""FOLHA FINAL (22/11) — ícones de salvamento/instalação (+ ICON0 da raiz) JP · EN · PT final; círculos 1×/4×/12×; PIC1 (círculo); selos V4. Só leitura."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import disco_en_o as DV  # noqa: E402
from folha_disco_v3 import sobre  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; FIN = OUT / "candidatas/_ICONES_FINAIS_22nov"; CI = OUT / "candidatas/_DISCO_CIRCULOS"; FO = OUT / "folhas"
PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
TRIO = {  # chave: (JP, EN, PT final)
    "D1_save_ICON0": ("b8c4e6396f12217237e0f3f902fb1fb8", "66545a7b6888722fa56c0057fbaf2cdf", "D1_save_ICON0"),
    "D1_INSDIR_ICON0": ("5ffe7693d7b4e632af450d8595813320", "33d58e08899ff39469237f13a5e14f55", "D1_INSDIR_ICON0"),
    "D2_save_ICON0": ("6f70cb0b8099f42e86cbacfe03381bae", "6f70cb0b8099f42e86cbacfe03381bae", "D2_save_ICON0"),
    "D2_INSDIR_ICON0": ("4435481647245a4cc554642b91453ee9", "317caaae1bd8b9e6649b08b07be69887", "D2_INSDIR_ICON0"),
    "D1_raiz_ICON0": ("e9ea4e48d10653a32ab26813d94ea56d", "e9ea4e48d10653a32ab26813d94ea56d", "D1_raiz_ICON0"),
    "D2_raiz_ICON0": ("30d253a27e7e79e991dab5cce7462c16", "30d253a27e7e79e991dab5cce7462c16", "D2_raiz_ICON0")}
ROT = {"D1_save_ICON0": "D1 save/ICON0 — DADOS DE SALVAMENTO", "D1_INSDIR_ICON0": "D1 INSDIR/ICON0 (= save/ICON1) — DADOS DE INSTALAÇÃO",
       "D2_save_ICON0": "D2 save/ICON0 — DADOS DE SALVAMENTO", "D2_INSDIR_ICON0": "D2 INSDIR/ICON0 (= save/ICON1) — DADOS DE INSTALAÇÃO",
       "D1_raiz_ICON0": "D1 /PSP_GAME/ICON0 (só logotipo)", "D2_raiz_ICON0": "D2 /PSP_GAME/ICON0 (só logotipo)"}


def main():
    R = json.load(open(CI / "circulos.json"))
    im = {k: (Image.open(PX / f"{j}.png").convert("RGB"), Image.open(PX / f"{e}.png").convert("RGB"), Image.open(FIN / f"{p}_FINAL_APROVADO_22nov.png").convert("RGB")) for k, (j, e, p) in TRIO.items()}
    P = [rot("ÍCONES DE SALVAMENTO E INSTALAÇÃO — VERSÃO FINAL APROVADA (22/11): legenda VB / DADOS DE INSTALAÇÃO + círculo 'Disco' (variante 1) · JP · EN · PT · nada integrado", 4400, FL.FB, 24)]
    for e in (1, 4):
        P.append(rot(f"{e}×", 200, FL.FB, 22))
        for grupo in (("D1_save_ICON0", "D1_INSDIR_ICON0", "D1_raiz_ICON0"), ("D2_save_ICON0", "D2_INSDIR_ICON0", "D2_raiz_ICON0")):
            q = []
            for k in grupo:
                q.append(lado([pilha([rot(f"{n}", max(130, 144 * e)), z(x, (0, 0, 144, 80), e)], 2) for n, x in zip(("JP", "EN", "PT final"), im[k])], 8))
            P.append(lado([pilha([rot(ROT[k], 1000 if e == 4 else 470, FL.FB, 16), qq], 2) for k, qq in zip(grupo, q)], 40))
    P.append(rot("CÍRCULOS PEQUENOS (JP 'Disc' × PT 'Disco' variante 1) — 1×, 4×, 12×", 4400, FL.FB, 22))
    q = []
    for k in ("D1_INSDIR_ICON0", "D1_raiz_ICON0", "D2_INSDIR_ICON0", "D2_raiz_ICON0", "D2_save_ICON0"):
        c = R[k]["circulo"]; r = c["raio"] + 1; bx = (max(0, int(c["cx"] - r) - 1), max(0, int(c["cy"] - r) - 1), min(144, int(np.ceil(c["cx"] + r)) + 1), min(80, int(np.ceil(c["cy"] + r)) + 1))
        q.append(pilha([rot(k, 420, FL.FB, 15)] + [lado([pilha([rot(f"{n} {e}×", max(60, (bx[2] - bx[0]) * e)), grade(z(x, bx, e), e)], 2) for n, x in (("JP", im[k][0]), ("PT", im[k][2]))], 6) for e in (1, 4, 12)], 4))
    P.append(lado(q, 30))
    P.append(rot("CÍRCULOS DO PIC1 (JP × PT variante 1) — 1×, 4×, 12× · a imagem PIC1 completa (créditos) continua CANDIDATA", 4400, FL.FB, 22))
    q = []
    for d, jp in (("D1", "079e57953937bd55b90571fe9fd52107"), ("D2", "8c6c132db2fddb162245fc8ecb998590")):
        k = f"{d}_PIC1"; c = R[k]["circulo"]; r = c["raio"] + 1; bx = (int(c["cx"] - r) - 1, int(c["cy"] - r) - 1, int(np.ceil(c["cx"] + r)) + 1, min(272, int(np.ceil(c["cy"] + r)) + 1))
        J = Image.open(PX / f"{jp}.png").convert("RGB"); T = Image.open(CI / R[k]["variantes"]["1"]["arquivo"]).convert("RGB")
        q.append(pilha([rot(k, 420, FL.FB, 15)] + [lado([pilha([rot(f"{n} {e}×", max(60, (bx[2] - bx[0]) * e)), grade(z(x, bx, e), e)], 2) for n, x in (("JP", J), ("PT", T))], 6) for e in (1, 4, 12)], 4))
    P.append(lado(q, 40))
    P.append(rot("SELOS DA TELA DE TÍTULO (V4 aprovada — só para conferir a consistência), 4×", 4400, FL.FB, 22))
    q = []
    for d in "12":
        a, _ = DV.textura(d); v = np.array(Image.open(OUT / f"candidatas/_DISCO/D{d}_sg_title_disc_PT_APROVADA_22nov.png").convert("RGBA"))
        q += [pilha([rot(f"D{d} EN/JP 'Disc'", 260), z(sobre(a), (0, 0, 64, 48), 4)], 2), pilha([rot(f"D{d} V4 'Disco'", 260), z(sobre(v), (0, 0, 64, 48), 4)], 2)]
    P.append(lado(q, 20))
    o = FO / "ICONES_FINAL_APROVADOS_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
