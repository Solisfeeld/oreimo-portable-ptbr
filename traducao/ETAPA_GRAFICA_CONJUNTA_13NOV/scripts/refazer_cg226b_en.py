#!/usr/bin/env python3
"""Etapa gráfica (lote 8): CG226B do Disco 2 mantendo o "Love" da VERSÃO INGLESA (decisão do Mike, 15/11: neste
recurso fica "Love", não "Te amo"). Cópia isolada; nenhuma letra é renderizada de novo.

  build/venv/bin/python refazer_cg226b_en.py SAIDA.png [--repintura en|cg226a]

Verificado: a CG226B inglesa tem as dimensões, o formato (P8) e o canal alfa da japonesa; fora das duas inscrições é
a imagem JP requantizada (diferença mediana 1, p99 7). Nas inscrições ela tem (1) as letras "LOVE"/"Love" com
contorno e (2) a arte repintada à mão onde ficavam os kanji.
  * base = CG226B JP (todos os pixels fora das inscrições ficam idênticos ao JP);
  * letras = pixels do EN na máscara das letras inglesas + 6 px (contorno e halo), sem alteração;
  * arte onde havia kanji e não há letra inglesa:
      --repintura en (padrão, ADOTADA): a repintura do próprio EN, como está. Conferida de perto: sem resíduos; as
          diferenças medidas contra a CG226A (1.120 de 5.397 px acima de 24 níveis) são os coraçõezinhos e brilhos
          que o EN redesenhou, não defeitos;
      --repintura cg226a (REJEITADA, só para registro): trocar essa repintura pela arte da CG226A criou defeitos
          novos (mancha dentro do "O", coraçãozinho cortado, contorno do "e" sujo) — _trabalho/lote8/tentativas_rejeitadas.
  * emenda suavizada em 2 px; cores levadas à paleta da CG226B JP (P8).
Obs.: no EN a inscrição rosa desce na diagonal em dois níveis (LO / VE), acompanhando a diagonal do 「大好き」 JP; a
vermelha fica numa linha. É a composição da versão inglesa, mantida como está.
"""
import argparse
import glob
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--repintura", default="en", choices=["cg226a", "en"])
    a = ap.parse_args()
    J = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG226B.gim.png"))[0]).convert("RGBA"))
    EN = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/en/*__CG226B.gim.png"))[0]).convert("RGBA"))
    base_p = E / "_trabalho/lote8/cg226b_base_limpa.png"
    if not base_p.exists():
        subprocess.run([sys.executable, str(E / "scripts/refazer_cg226b.py"), str(base_p), "--sem-texto"], check=True)
    B = np.array(Image.open(base_p).convert("RGB")).astype(np.float32)
    mk = np.load(str(base_p) + ".mascara.npy")                       # kanji JP + contorno (dilatado)
    r, g, b = (EN[..., i].astype(int) for i in range(3))
    let = ((r > 200) & (g < 150) & (b > 180) & (np.abs(r - b) < 60)) | ((r > 200) & (g < 70) & (b < 90))
    n, lab, st, _ = cv2.connectedComponentsWithStats(let.astype(np.uint8), 8)
    let = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 60])
    letd = cv2.dilate(let.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
    en = EN[..., :3].astype(np.float32)
    out = J[..., :3].astype(np.float32)
    if a.repintura == "en":
        reg = letd | mk
        w = cv2.GaussianBlur(reg.astype(np.float32), (0, 0), 1.0)
        w = np.maximum(w, reg.astype(np.float32))
        out = out * (1 - w[..., None]) + en * w[..., None]
    else:
        out[mk] = B[mk]                                               # arte verdadeira onde havia kanji
        w = cv2.GaussianBlur(letd.astype(np.float32), (0, 0), 1.0)
        w = np.maximum(w, letd.astype(np.float32)) * (letd | mk | cv2.dilate(letd.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool))
        out = out * (1 - w[..., None]) + en * w[..., None]            # letras do EN por cima, intactas
    o = np.dstack([out.round().clip(0, 255), J[..., 3]]).astype(np.uint8)
    mudou = np.abs(o.astype(int) - J.astype(int)).max(-1) > 0
    pal = np.unique(J.reshape(-1, 4), axis=0).astype(float)
    px = o[mudou].astype(float)
    un, inv = np.unique(px, axis=0, return_inverse=True)
    idx = ((un[:, None, :3] - pal[None, :, :3]) ** 2).sum(2) + (pal[None, :, 3] < 250) * 1e9
    esc = pal[idx.argmin(1)]
    err = np.abs(esc[:, :3] - un[:, :3]).max(1)[inv.ravel()]
    o[mudou] = esc[inv.ravel()].astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a.saida)
    letras_iguais = np.abs(o[let][:, :3].astype(int) - EN[let][:, :3].astype(int)).max(1)
    print(Path(a.saida).name, f"| repintura: {a.repintura} | {int(mudou.sum())} px diferentes do JP | passagem à paleta JP: erro mediano "
          f"{np.median(err):.0f}, p99 {np.percentile(err, 99):.0f} | miolo das letras × EN: dif. mediana {np.median(letras_iguais):.0f}, máx {letras_iguais.max()} | "
          f"cores {len(np.unique(o.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
