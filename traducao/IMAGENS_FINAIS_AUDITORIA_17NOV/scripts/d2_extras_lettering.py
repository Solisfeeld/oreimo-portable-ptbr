#!/usr/bin/env python3
"""D2 image_title/et_bg2.gim.gz — lettering refeito pixel a pixel com a MESMA fonte e o mesmo acabamento do D1 aprovado (20/11):
alfabeto de d1_extras_lettering.py (variante A, tom cheio), núcleo (98,96,93), sombra creme (251,239,229) a +1,+1.
Romanização do EN do D2, com UMA correção pedida pelo Mike (20/11): "nai omake" → "nai_omake" (o JP tem 「ない_おまけ」 e o D1
já usa "_"); o "_" é o mesmo glifo do D1 (2 px, linha 172, núcleo + sombra) com o mesmo kerning.
Por que refazer: no EN do D2 o tom do núcleo não é uniforme (mediana da tinta: "ore" 112, "ga" 112–115, mas "kawaii" 162 — só 16 %
de núcleo escuro —, "no" 145, "konna" 145; "ni" com 12 % de núcleo) e algumas hastes são fracas (ex.: a esquerda do "n" de "no").
Base = JP do D2:
  * placa rosa lisa nas linhas 164–171 SÓ na extensão do texto japonês (x 52–317, coração → fim do texto JP + contorno), com as
    cores de cada linha tiradas do próprio JP do D2 na coluna x 53 (placa pura entre o coração e o texto) — como o EN fez;
  * de x 239 a 317 (ainda sob o texto JP) a faixa translúcida passa sobre o vestido escuro: no JP esse trecho é LILÁS (o "bloco"
    atrás de 「くわけがない_おまけ」); cada linha recebe a mediana do JP na mesma linha logo depois do texto (x 320–360, mesma arte);
  * depois disso a faixa do D2 é TRANSLÚCIDA (a espada e o vestido da Alpha Omega aparecem por trás, com o pontilhado original):
    fica o JP intacto, e as letras são desenhadas por cima (como o EN fez com "omake");
  * linha 172: só os pixels contaminados pelo contorno das letras JP recebem a cor da linha (não há arte descoberta no D2);
  * coração, borda, pontas, linhas 161–163/173 e toda a arte = JP.
Espaço: o D2 tem largura sobrando → 1 px entre letras (como o D1) e 4 px entre palavras (o D1 usa 3 por falta de espaço); início
em x 54 (2 px depois do coração, como o EN do D2).
  build/venv/bin/python d2_extras_lettering.py [--saida ARQ]
"""
import argparse, json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402
import d1_extras_lettering as D1  # noqa: E402  (ALFABETO, NUCLEO, SOMBRA, Y_TOPO)

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
JP = ROOT / "build/imagens/disco2/jp/image_title__image_title__et_bg2.gim.gz.png"
FRASE = "ore no imouto ga konna ni kawaii wake ga nai portable ga tsuzuku wake ga nai_omake"   # "_" como no JP e no D1 (Mike, 20/11)
X_INI = 54; XA, XB = 52, 317; X_MAX = 432; X_PLACA = 53
XZ = 239; XREF = (320, 360)          # a partir de x 239 a faixa translúcida passa sobre o vestido escuro (lilás no JP)               # placa lisa só até o fim do texto JP (+contorno); faixa termina em 434
VAO_LETRA, VAO_PALAVRA = 1, 4


def compor():
    nucleo = np.zeros((272, 512), bool); x = X_INI; pos = []; ant = None
    for c in FRASE:
        if c == " ":
            x += VAO_PALAVRA - VAO_LETRA; ant = " "; continue
        if ant not in (None, " "):
            x += VAO_LETRA + D1.KERN.get((ant, c), 0)          # "_" encaixado sob o vão, como no D1 (i_ −1, _o −1)
        g = D1.ALFABETO[c]; w = len(g[0])
        for i, linha in enumerate(g):
            for k, ch in enumerate(linha):
                if ch == "#":
                    nucleo[D1.Y_TOPO + i, x + k] = True
        pos.append((c, x, x + w - 1)); x += w; ant = c
    return nucleo, pos


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--saida", default=str(OUT / "candidatas/d2/et_bg2.gim.gz.png")); a = ap.parse_args()
    j = np.array(Image.open(JP).convert("RGBA")).astype(float); jf = j[..., :3]; out = j.copy()
    letraJP = (jf.mean(-1) < 185) | ((jf[..., 0] - jf[..., 1]) < 35); perto = binary_dilation(letraJP, np.ones((3, 3)))
    # cor da placa de cada linha = coluna x 53 do JP (entre o coração e o texto: placa pura, sem letra nem arte translúcida).
    # (A moda dos pixels rosados entre as letras, usada no D1, aqui é contaminada pela arte translúcida → tons lilases fora de ordem.)
    placa = {y: jf[y, X_PLACA].copy() for y in range(164, 173)}
    # zona lilás (x 239–317): cor de cada linha = mediana do JP na mesma linha logo depois do texto (x 320–360), onde a faixa
    # translúcida passa sobre o mesmo vestido escuro — o "bloco" lilás que o próprio JP tem atrás de 「くわけがない_おまけ」
    lilas = {y: np.median(jf[y, XREF[0]:XREF[1] + 1], 0) for y in range(164, 173)}
    for y in range(164, 172):
        out[y, XA:XZ, :3] = placa[y]; out[y, XZ:XB + 1, :3] = lilas[y]
    cont = [(172, x) for x in range(XA, XB + 1) if (jf[172, x, 0] - jf[172, x, 1]) < 35 or jf[172, x].mean() < 185]
    for y, x in cont:
        out[y, x, :3] = placa[172] if x < XZ else lilas[172]
    nucleo, pos = compor()
    assert pos[0][1] >= X_INI and pos[-1][2] + 1 <= X_MAX, pos[-1]
    sombra = np.zeros_like(nucleo); sombra[1:, 1:] = nucleo[:-1, :-1]; sombra &= ~nucleo
    out[sombra, :3] = D1.SOMBRA; out[nucleo, :3] = D1.NUCLEO
    saida = Path(a.saida)
    if saida.resolve() == (OUT / "candidatas/d2/et_bg2.gim.gz.png").resolve():
        h = OUT / "candidatas/_HISTORICO_ETBG/d2_et_bg2.gim.gz_camadas_REJEITADA.png"
        if saida.exists() and not h.exists():
            shutil.copy2(saida, h)
    fixos = nucleo | sombra; fixos[164:172, XA:XZ] = True
    r, ncores = CAM.paleta_final(out, j.astype(int), fixos)
    Image.fromarray(r, "RGBA").save(saida)
    rr = r.astype(int); reg = np.zeros(j.shape[:2], bool); reg[164:174, XA:XB + 1] = True; reg |= nucleo | sombra
    dif = np.abs(rr - j.astype(int)).max(-1); fora = dif.copy(); fora[reg] = 0
    info = dict(frase=FRASE, x_texto=[pos[0][1], pos[-1][2]], largura_com_sombra=pos[-1][2] + 2 - pos[0][1], vao_letra=VAO_LETRA, vao_palavra=VAO_PALAVRA,
                placa_x=[XA, XZ - 1], zona_lilas_x=[XZ, XB], placa={y: [int(v) for v in placa[y]] for y in placa},
                lilas={y: [int(round(v)) for v in lilas[y]] for y in lilas}, linha172_corrigidos=len(cont),
                px_nucleo=int(nucleo.sum()), px_sombra=int(sombra.sum()),
                cores_exatas_nucleo_sombra=bool((rr[nucleo, :3] == D1.NUCLEO).all() and (rr[sombra, :3] == D1.SOMBRA).all()),
                fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()), cores=ncores, alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all()),
                posicoes=[(c, a_, b_) for c, a_, b_ in pos])
    json.dump(info, open(OUT / "candidatas/medidas_d2_extras_lettering.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k != "posicoes"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
