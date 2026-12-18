#!/usr/bin/env python3
"""(CÓPIA para o manifesto ATUALIZADO de 17/11 — lê/grava nesta pasta) Pré-integração 17/11 — ENSAIO A SECO da integração das imagens escolhidas (nenhuma ISO é gerada, nada é gravado fora daqui).
Para cada linha do MANIFESTO_IMAGENS_ESCOLHIDAS.tsv (exceto a fonte): acha a(s) entrada(s) no RES.DAT JP do disco
(imagens_pt._formatos), codifica o PNG no formato da textura JP (encode_to_gim, como o construtor e iso_teste_texturas.py),
decodifica de volta e compara com o PNG (pixels visíveis; RGB de pixel 100 % transparente não conta). Resultado em
ENSAIO_CODIFICACAO_IMAGENS.tsv: entrada encontrada?, formato, aviso de quantização, pixels ≠ PNG.
  python3 ensaio_codificacao_imagens.py"""
import csv, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import imagens_pt  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def chave(rec):
    rec = rec.split(" / ")[0].split(" (")[0].strip()
    return rec


def main():
    man = list(csv.DictReader(open(OUT / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", encoding="utf-8"), delimiter="\t"))
    res = {d: (ROOT / f"build/extraido/disco{d}_jp/RES.DAT").read_bytes() for d in ("1", "2")}
    linhas = []
    por_disco = {}
    for r in man:
        if "PGF" in r["recurso"]:
            continue
        for d in (["1", "2"] if r["disco"] == "1 e 2" else [r["disco"]]):
            por_disco.setdefault(d, []).append((chave(r["recurso"]), r))
    for d, itens in por_disco.items():
        fmt = imagens_pt._formatos(res[d], {k for k, _ in itens})
        for k, r in itens:
            p = Path(r["caminho_completo"])
            if k not in fmt:
                linhas.append([d, r["recurso"], k, "ENTRADA NÃO ACHADA", "", "", ""]); continue
            try:
                gim, aviso = encode_to_gim(p.read_bytes(), fmt[k])
                with gim2png(gim, SimpleNamespace(verbose=False)) as im:
                    dec = np.array(im.convert("RGBA"))
                orig = np.array(Image.open(p).convert("RGBA"))
                vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
                dif = int((vis(dec) != vis(orig)).any(2).sum()) if dec.shape == orig.shape else f"tamanho {orig.shape[:2]} × JP {dec.shape[:2]}"
                linhas.append([d, r["recurso"], k, "ok", str(fmt[k]), str(bool(aviso)), str(dif)])
            except Exception as e:
                linhas.append([d, r["recurso"], k, f"ERRO: {e}", str(fmt.get(k)), "", ""])
    with open(OUT / "ENSAIO_CODIFICACAO_IMAGENS.tsv", "w", encoding="utf-8") as fh:
        fh.write("disco\trecurso\tchave\tentrada\tformato\taviso_quantizacao\tpixels_diferentes\n")
        for L in linhas: fh.write("\t".join(L) + "\n")
    from collections import Counter
    print(len(linhas), "codificações;", Counter(L[3] if not L[3].startswith("ERRO") else "ERRO" for L in linhas))
    print("com aviso de quantização:", sum(1 for L in linhas if L[5] == "True"), "| pixels ≠ PNG > 0:",
          [(L[0], L[2], L[6]) for L in linhas if L[6] not in ("0", "")][:20])
    print("problemas:", [(L[0], L[2], L[3]) for L in linhas if L[3] != "ok"][:20])


if __name__ == "__main__":
    main()
