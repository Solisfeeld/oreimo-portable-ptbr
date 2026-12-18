#!/usr/bin/env python3
"""Fase 14: balões de réplica do Disco 2 em PT-BR com o método APROVADO do Disco 1 (ferramentas/tukkomi.py, sem alteração).

Usa a cópia de tukkomi.py da raiz isolada (build/fase14/raiz/ferramentas) apontada para:
  * originais JP do Disco 2 (build/imagens/disco2/jp/image_tukkomi__<NOME>.gim.png);
  * moldes limpos do Disco 1 (molde_oval/molde_espinho, copiados para _trabalho/tukkomi/; cache de ajuste próprio).
Desenho = tukkomi.limpar() + tukkomi.desenhar_linha() (decisões do Mike de 30/10: 25 px, sempre 1 linha, centro no □,
linha de base fixa, anel verde quando a letra sai do balão).
Saídas: CANDIDATA_RECURSOS/baloes/<NOME>.gim.png (+ cópia em build/fase14/raiz/build/imagens/disco2/pt_ui/, que o
construtor da raiz isolada aplica como imagem própria do Disco 2: troca a global e a cópia por cena);
_trabalho/baloes_medidas.json (largura da tinta, se sai do balão, área preservada fora do texto).
Rodar com build/fase14/raiz/build/venv/bin/python (OpenCV).
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

R14 = Path("/home/mike/Documentos/Oreimo/build/fase14/raiz")
F14 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R14 / "ferramentas"))
import tukkomi  # noqa: E402

JP2 = Path("/home/mike/Documentos/Oreimo/build/imagens/disco2/jp")
TRAB = F14 / "_trabalho/tukkomi"
TRAB.mkdir(parents=True, exist_ok=True)
for nm in ("oval", "espinho"):
    shutil.copy2(R14 / f"build/imagens/tukkomi/molde_{nm}.png", TRAB / f"molde_{nm}.png")
tukkomi.DIR = TRAB
tukkomi._MOLDES = None
tukkomi.png_jp = lambda nome: Image.open(JP2 / f"image_tukkomi__{nome}.gim.png").convert("RGBA")


def main():
    dec = json.loads((F14 / "_trabalho/baloes_decisoes.json").read_text(encoding="utf-8"))
    out = F14 / "CANDIDATA_RECURSOS/baloes"
    out.mkdir(parents=True, exist_ok=True)
    ui = R14 / "build/imagens/disco2/pt_ui"
    med = {}
    for nome, d in sorted(dec.items()):
        if not d["pt"]:
            continue
        jp = tukkomi.png_jp(nome)
        base, faixa = tukkomi.limpar(jp)
        im = tukkomi.desenhar_linha(base, d["pt"], jp)
        im.save(out / f"{nome}.gim.png")
        shutil.copy2(out / f"{nome}.gim.png", ui / f"{nome}.gim.png")
        a, j, b = np.array(im).astype(int), np.array(jp).astype(int), np.array(base).astype(int)
        tinta = (a[..., :3].mean(2) < 70) & (a[..., 3] > 200) & (np.abs(a - b).sum(-1) > 60)
        xs = np.where(tinta.any(0))[0]
        balao = b[..., 3] >= 128
        mudou = np.abs(a - j).sum(-1) > 0
        # fora da faixa do texto (y < 22 ou y > 94, onde nem o JP nem o PT têm letra) o PNG tem de ser o JP intacto
        fora = np.ones(mudou.shape, bool)
        fora[22:95] = False
        med[nome] = {"pt": d["pt"], "forma": tukkomi.forma(jp), "tinta_x": [int(xs.min()), int(xs.max())] if len(xs) else None,
                     "largura_tinta": int(xs.max() - xs.min() + 1) if len(xs) else 0,
                     "letra_fora_do_balao_px": int((tinta & ~balao).sum()),
                     "pixels_alterados_fora_da_faixa": int((mudou & fora).sum()),
                     "dimensoes": im.size, "modo": im.mode}
    (F14 / "_trabalho/baloes_medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(med), "balões ->", out)


if __name__ == "__main__":
    main()
