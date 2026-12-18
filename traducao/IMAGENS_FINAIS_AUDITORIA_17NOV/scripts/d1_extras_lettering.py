#!/usr/bin/env python3
"""D1 image_title/et_bg.gim.gz — lettering REFEITO PIXEL A PIXEL (pedido do Mike, 20/11): romanização do EN do D1, sem mudar uma letra
("ore no imouto ga konna ni kawaii wake ga nai portable ga tsuzuku wake ga nai_omake"), em fonte de pixel desenhada à mão no
estilo do EN do D2 (letras "quadradas" de 3 px, altura-x 5, ascendentes 2, descendentes 2, hastes de 1 px), com o acabamento do
EN do D2: núcleo cinza (98,96,93) e sombra creme (251,239,229) a +1,+1 — sem antisserrilhado borrado, sem desfoque, sem
interpolação; cada glifo é um mapa de pixels (ALFABETO abaixo), revisado à mão.
Base = JP do D1: placa rosa opaca nas linhas 164–171 (cores medidas no próprio JP, como em d1_extras_estilo_en.py), linha 172
com os pixels contaminados pelas letras JP trocados (arte verdadeira do D2 sob a faixa onde existe; senão a cor da linha);
coração, borda, pontas, linhas 161–163/173 e toda a arte = JP.
Espaço: a faixa do D1 comporta 271 px (x 108–378, com a sombra). Com 1 px entre letras e 3 entre palavras a frase teria 294 px;
cabe com: 2 px entre palavras, "r" e "t" de 2 px (haste + braço — desenho usual em fonte de pixel) e o "_" de 2 px encaixado sob
"i"/"o" sem vão. Kerning por par em KERN.
  build/venv/bin/python d1_extras_lettering.py [--saida ARQ]
"""
import argparse, json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens"
JP = B / "jp/image_title__image_title__et_bg.gim.gz.png"; D2JP = B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png"
FRASE = "ore no imouto ga konna ni kawaii wake ga nai portable ga tsuzuku wake ga nai_omake"
Y_TOPO = 164                         # linha da 1ª linha do glifo (ascendente); altura-x = 166–170; descendente 171–172
X_INI, X_MAX = 108, 378              # 1 px depois do coração (x ≤ 106); sombra até 378 (a ponta arredondada começa em 380)
XA, XB = 107, 379                    # placa
NUCLEO, SOMBRA = np.array([98, 96, 93.]), np.array([251, 239, 229.])
S, ALFA = np.array([251, 195, 220.]), 0.76
VAO_LETRA, VAO_PALAVRA = 1, 3
# glifos: 9 linhas (164 … 172): 2 de ascendente, 5 de altura-x, 2 de descendente
ALFABETO = {
    "a": ["...", "...", "###", "..#", "###", "#.#", "###", "...", "..."],
    "b": ["#..", "#..", "###", "#.#", "#.#", "#.#", "###", "...", "..."],
    "e": ["...", "...", "###", "#.#", "###", "#..", "###", "...", "..."],
    "g": ["...", "...", "###", "#.#", "#.#", "#.#", "###", "..#", "###"],
    "i": ["#", ".", "#", "#", "#", "#", "#", ".", "."],
    "k": ["#..", "#..", "#.#", "#.#", "##.", "#.#", "#.#", "...", "..."],
    "l": ["#", "#", "#", "#", "#", "#", "#", ".", "."],
    "m": [".....", ".....", "####.", "#.#.#", "#.#.#", "#.#.#", "#.#.#", ".....", "....."],
    "n": ["...", "...", "##.", "#.#", "#.#", "#.#", "#.#", "...", "..."],
    "o": ["...", "...", "###", "#.#", "#.#", "#.#", "###", "...", "..."],
    "p": ["...", "...", "###", "#.#", "#.#", "#.#", "###", "#..", "#.."],
    "r": ["..", "..", "##", "#.", "#.", "#.", "#.", "..", ".."],
    "s": ["...", "...", "###", "#..", "###", "..#", "###", "...", "..."],
    "t": ["..", "#.", "##", "#.", "#.", "#.", "##", "..", ".."],
    "u": ["...", "...", "#.#", "#.#", "#.#", "#.#", "###", "...", "..."],      # base cheia: com canto aberto parecia "v"
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#.", ".....", "....."],
    "z": ["...", "...", "###", "..#", ".#.", "#..", "###", "...", "..."],
    "_": ["..", "..", "..", "..", "..", "..", "..", "..", "##"],
}
# variante B (--meio-tom): MESMOS desenhos e larguras; "+" = meio-tom (núcleo a 50 % sobre a placa) nos cantos arredondados e em
# parte das hastes, como os kanas JP e o EN do D2 fazem — reduz o peso (o tom cheio dava ~2× a densidade de núcleo dos kanas)
ALFABETO_MT = dict(ALFABETO)
ALFABETO_MT.update({
    "a": ["...", "...", "##+", "..#", "+##", "#.#", "+##", "...", "..."],
    "b": ["#..", "#..", "##+", "#.#", "#.#", "#.#", "##+", "...", "..."],
    "e": ["...", "...", "+#+", "#.#", "###", "#..", "+##", "...", "..."],
    "g": ["...", "...", "+##", "#.#", "#.#", "#.#", "+##", "..#", "##+"],
    "m": [".....", ".....", "##+#+", "#.#.#", "#.#.#", "#.#.#", "#.#.#", ".....", "....."],
    "n": ["...", "...", "##+", "#.#", "#.#", "#.#", "#.#", "...", "..."],
    "o": ["...", "...", "+#+", "#.#", "#.#", "#.#", "+#+", "...", "..."],
    "p": ["...", "...", "##+", "#.#", "#.#", "#.#", "##+", "#..", "#.."],
    "s": ["...", "...", "+##", "#..", "+#+", "..#", "##+", "...", "..."],
    "u": ["...", "...", "#.#", "#.#", "#.#", "#.#", "+##", "...", "..."],
    "w": [".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", "+#+#+", ".....", "....."],
    "t": ["..", "#.", "##", "#.", "#.", "#.", "+#", "..", ".."],
})
KERN = {("i", "_"): -1, ("_", "o"): -1}      # o "_" fica sob o vão, sem vão próprio


def compor(alfabeto=None):
    """posições (x) de cada glifo, máscara de núcleo e de meio-tom (272×512)"""
    alfabeto = alfabeto or ALFABETO
    nucleo = np.zeros((272, 512), bool); meio = np.zeros((272, 512), bool); x = X_INI; pos = []; ant = None
    for c in FRASE:
        if c == " ":
            x += VAO_PALAVRA - VAO_LETRA; ant = " "; continue
        if ant not in (None, " "):
            x += VAO_LETRA + KERN.get((ant, c), 0)
        g = alfabeto[c]; w = len(g[0])
        for i, linha in enumerate(g):
            for k, ch in enumerate(linha):
                if ch == "#":
                    nucleo[Y_TOPO + i, x + k] = True
                elif ch == "+":
                    meio[Y_TOPO + i, x + k] = True
        pos.append((c, x, x + w - 1)); x += w; ant = c
    return nucleo, meio, pos


def placa_e_linha172(j):
    jf = j[..., :3]; d2 = np.array(Image.open(D2JP).convert("RGB")).astype(float); out = j.copy()
    letraJP = (jf.mean(-1) < 185) | ((jf[..., 0] - jf[..., 1]) < 35); perto = binary_dilation(letraJP, np.ones((3, 3)))
    placa = {}
    for y in range(164, 173):
        seg = jf[y, XA:XB + 1]; m = (seg[:, 0] - seg[:, 1] > 40) & (seg.mean(-1) > 185) & ~perto[y, XA:XB + 1]
        u, c = np.unique(seg[m], axis=0, return_counts=True); placa[y] = u[c.argmax()]
    for y in range(164, 172):
        out[y, XA:XB + 1, :3] = placa[y]
    dx, dy = -51, -15; n_arte = n_cor = 0
    for x in range(XA, XB + 1):
        p = jf[172, x]
        if not ((p[0] - p[1]) < 35 or p.mean() < 185):
            continue
        dc = np.abs(jf[135:158, x] - d2[135 + dy:158 + dy, x + dx]).max(-1)
        if np.percentile(dc, 95) <= 24 and dc.max() <= 64:
            out[172, x, :3] = ALFA * S + (1 - ALFA) * d2[172 + dy, x + dx]; n_arte += 1
        else:
            out[172, x, :3] = placa[172]; n_cor += 1
    return out, placa, n_arte, n_cor


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--saida", default=str(OUT / "candidatas/d1/et_bg.gim.gz.png"))
    ap.add_argument("--meio-tom", action="store_true", help="variante B: alfabeto com meio-tom (ALFABETO_MT)"); a = ap.parse_args()
    j = np.array(Image.open(JP).convert("RGBA")).astype(float)
    out, placa, n_arte, n_cor = placa_e_linha172(j)
    nucleo, meio, pos = compor(ALFABETO_MT if a.meio_tom else ALFABETO)
    assert pos[0][1] >= X_INI and pos[-1][2] + 1 <= X_MAX, (pos[0], pos[-1])
    letra = nucleo | meio
    sombra = np.zeros_like(nucleo); sombra[1:, 1:] = nucleo[:-1, :-1]; sombra &= ~letra          # sombra cheia: de pixel de núcleo
    sombra_m = np.zeros_like(nucleo); sombra_m[1:, 1:] = meio[:-1, :-1]; sombra_m &= ~letra & ~sombra   # de meio-tom: sombra a 50 %
    out[sombra, :3] = SOMBRA
    out[sombra_m, :3] = 0.5 * SOMBRA + 0.5 * out[sombra_m, :3]
    out[meio, :3] = 0.5 * NUCLEO + 0.5 * out[meio, :3]
    out[nucleo, :3] = NUCLEO
    saida = Path(a.saida)
    if not a.meio_tom and saida.resolve() == (OUT / "candidatas/d1/et_bg.gim.gz.png").resolve():
        h = OUT / "candidatas/_HISTORICO_ETBG/d1_et_bg.gim.gz_estilo_EN_antes_do_refinamento.png"
        if saida.exists() and not h.exists():
            shutil.copy2(saida, h)
    fixos = nucleo | sombra; fixos[164:172, XA:XB + 1] = True; fixos &= ~(meio | sombra_m)            # núcleo, sombra e placa: cores exatas
    r, ncores = CAM.paleta_final(out, j.astype(int), fixos)
    Image.fromarray(r, "RGBA").save(saida)
    rr = r.astype(int); reg = np.zeros(j.shape[:2], bool); reg[164:174, XA:XB + 1] = True
    dif = np.abs(rr - j.astype(int)).max(-1); fora = dif.copy(); fora[reg] = 0
    info = dict(frase=FRASE, x_texto=[pos[0][1], pos[-1][2]], largura_com_sombra=pos[-1][2] + 2 - pos[0][1], vao_letra=VAO_LETRA, vao_palavra=VAO_PALAVRA,
                kern=[f"{x_}{y_}:{v}" for (x_, y_), v in KERN.items()], px_nucleo=int(nucleo.sum()), px_meio_tom=int(meio.sum()), px_sombra=int(sombra.sum()),
                variante="B (meio-tom)" if a.meio_tom else "A (tom cheio)",
                placa={y: [int(v) for v in placa[y]] for y in placa}, linha172_arte_D2=n_arte, linha172_cor_da_linha=n_cor,
                cores_exatas_nucleo_sombra=bool((rr[nucleo, :3] == NUCLEO).all() and (rr[sombra, :3] == SOMBRA).all()),
                fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()), cores=ncores, alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all()),
                posicoes=[(c, a_, b_) for c, a_, b_ in pos])
    json.dump(info, open(OUT / ("candidatas/medidas_d1_extras_lettering_B.json" if a.meio_tom else "candidatas/medidas_d1_extras_lettering.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k != "posicoes"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
