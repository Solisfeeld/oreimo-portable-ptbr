#!/usr/bin/env python3
"""D1 ICON0.PNG (ícone do jogo no menu do PSP, 144×80) — decisão do Mike (17/11): tudo igual ao JAPONÊS; só o texto final
「インストールデータ」 vira "INSTALL DATA" na fonte/estilo do inglês, centralizado sobre o traço inferior, em cima dele como no JP.
Medido: JP texto x 26–114, y 64–76 (1 linha livre, y 77, antes do traço y 78–79, que ocupa a largura toda); EN texto x 17–127,
y 63–74. Candidata: JP; a faixa do texto JP (y 63–77; o pé do círculo 続 em y 62 fica) volta ao branco do fundo; os pixels do "INSTALL DATA" do EN (mesma
fonte, cor e antisserrilhado) são colados centralizados no ícone (= no traço) e com a base em y 76, como o texto JP.
  build/venv/bin/python icon0_install_data.py
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent


def main():
    j = np.array(Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG").convert("RGBA"))
    e = np.array(Image.open(ROOT / "build/extraido/disco1_en/ICON0.PNG").convert("RGBA"))
    branco = np.array([255, 255, 255, 255], np.uint8)
    ei = e.astype(int)
    tinta = (ei[..., :3].min(-1) < 245); tinta[:63] = False; tinta[77:] = False      # texto EN (y ≥ 63; y 62 = pé do círculo 続)
    ys, xs = np.where(tinta); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    out = j.copy()
    jt = j.astype(int); faixa = jt[63:78]; nb = faixa[..., :3].min(-1) < 245
    assert (faixa[nb][:, 1] >= faixa[nb][:, 0]).all(), "há arte não verde na faixa do texto"
    out[63:78, :] = branco                                                          # tira só o texto JP (y 64–76; 63 e 77 vazias)
    dx = int(round((144 - (x1 - x0)) / 2)) - int(x0)                                     # centro do texto = centro do traço
    dy = 76 - int(y1 - 1)                                                              # base em y 76, como o JP
    bloco = e[y0:y1, x0:x1]
    out[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = bloco
    sai = OUT / "candidatas/d1"; sai.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(sai / "ICON0.PNG")
    r = out.astype(int)
    fora = np.abs(r - j.astype(int)).max(-1) > 0; fora[63:78] = False
    t2 = (r[..., :3].min(-1) < 245); t2[:63] = False; t2[77:] = False
    yy, xx = np.where(t2)
    info = dict(texto_en_original=[int(x0), int(y0), int(x1), int(y1)], deslocamento=[dx, dy], texto_final=[int(xx.min()), int(yy.min()), int(xx.max() + 1), int(yy.max() + 1)],
                centro_texto_x=float(round((xx.min() + xx.max() + 1) / 2, 1)), centro_traco_x=72.0, linhas_livres_ate_o_traco=int(78 - (yy.max() + 1)),
                traco_igual_JP=bool((r[78:80] == j[78:80].astype(int)).all()), px_alterados_fora_da_faixa_do_texto=int(fora.sum()),
                tamanho=[int(v) for v in out.shape])
    json.dump(info, open(sai / "medidas_ICON0.json", "w"), indent=1)
    print(info)


if __name__ == "__main__":
    main()
