#!/usr/bin/env python3
"""D2 image_title/et_bg.gim.gz — correção (autorizada pelo Mike, 29/11) no PADRÃO TIPOGRÁFICO APROVADO EM 20/11 (et_bg do D1 + et_bg2 do D2).
A versão de 17/11 (candidatas/d2/et_bg.gim.gz.png, construtor pt_ui) estava fora do padrão; fica preservada. Nada do lettering EN é usado.
Base = JP do D2 et_bg (arte, fundo, personagem, cores, logotipo, caixa de texto, coração, borda e ponta da placa intactos).
Placa deste arquivo: OPACA, degradê rosa por pares de linhas (161–173), cor constante ao longo de cada linha (≠ et_bg2, translúcida).
Texto JP: x 79–338, linhas 165–172. Limpeza: só o trecho do texto (x 78–341, linhas 163–172) recebe a cor de cada linha medida no próprio
JP onde não há texto (x 345–405: moda). Lettering = mesmo alfabeto de pixel (d1_extras_lettering.ALFABETO, variante A), núcleo (98,96,93) e
sombra creme (251,239,229) a +1,+1, mesma frase do D2 ('…wake ga nai_omake', '_' como no JP), mesmo espaçamento do et_bg2 do D2
(1 px entre letras, 4 entre palavras), linha do topo 164 (como no D1 e no et_bg2); início em x 78 (2 px após o coração, x ≤ 76).
  build/venv/bin/python d2_et_bg_lettering_29nov.py
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402
import d1_extras_lettering as D1  # noqa: E402
import d2_extras_lettering as D2  # noqa: E402  (FRASE, VAO_LETRA, VAO_PALAVRA do et_bg2)

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
JP = ROOT / "build/imagens/disco2/jp/image_title__image_title__et_bg.gim.gz.png"
SAIDA = OUT / "candidatas/d2/et_bg_D2_padrao20nov_29nov.png"
X_INI, XL0, XL1, Y0, Y1 = 78, 78, 341, 163, 172; X_MAX = 412; REF = (345, 405)


def compor():
    nucleo = np.zeros((272, 512), bool); x = X_INI; pos = []; ant = None
    for c in D2.FRASE:
        if c == " ":
            x += D2.VAO_PALAVRA - D2.VAO_LETRA; ant = " "; continue
        if ant not in (None, " "):
            x += D2.VAO_LETRA + D1.KERN.get((ant, c), 0)
        g = D1.ALFABETO[c]; w = len(g[0])
        for i, linha in enumerate(g):
            for k, ch in enumerate(linha):
                if ch == "#": nucleo[D1.Y_TOPO + i, x + k] = True
        pos.append((c, x, x + w - 1)); x += w; ant = c
    return nucleo, pos


def main():
    assert not SAIDA.exists(), "candidata já existe"
    j = np.array(Image.open(JP).convert("RGBA")).astype(float); jf = j[..., :3]; out = j.copy()
    placa = {}
    for y in range(Y0, Y1 + 1):
        u, c = np.unique(jf[y, REF[0]:REF[1] + 1].astype(int), axis=0, return_counts=True); placa[y] = u[c.argmax()].astype(float)
        out[y, XL0:XL1 + 1, :3] = placa[y]
    nucleo, pos = compor()
    assert pos[0][1] >= X_INI and pos[-1][2] + 2 <= X_MAX, pos[-1]
    sombra = np.zeros_like(nucleo); sombra[1:, 1:] = nucleo[:-1, :-1]; sombra &= ~nucleo
    assert not (nucleo | sombra)[:, :XL0].any() and not (nucleo | sombra)[:Y0].any()
    out[sombra, :3] = D1.SOMBRA; out[nucleo, :3] = D1.NUCLEO
    fixos = nucleo | sombra; fixos[Y0:Y1 + 1, XL0:XL1 + 1] = True
    r, ncores = CAM.paleta_final(out, j.astype(int), fixos)
    Image.fromarray(r, "RGBA").save(SAIDA); SAIDA.chmod(0o444)
    rr = r.astype(int); reg = np.zeros(j.shape[:2], bool); reg[Y0:Y1 + 1, XL0:XL1 + 1] = True; reg |= nucleo | sombra
    dif = np.abs(rr - j.astype(int)).max(-1); fora = dif.copy(); fora[reg] = 0
    info = dict(frase=D2.FRASE, x_texto=[pos[0][1], pos[-1][2]], largura_com_sombra=pos[-1][2] + 2 - pos[0][1], vao_letra=D2.VAO_LETRA, vao_palavra=D2.VAO_PALAVRA,
                linha_topo=D1.Y_TOPO, limpeza=dict(x=[XL0, XL1], y=[Y0, Y1]), placa={y: [int(v) for v in placa[y]] for y in placa},
                px_nucleo=int(nucleo.sum()), px_sombra=int(sombra.sum()),
                cores_exatas_nucleo_sombra=bool((rr[nucleo, :3] == D1.NUCLEO).all() and (rr[sombra, :3] == D1.SOMBRA).all()),
                fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()), cores=ncores, alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all()),
                posicoes=[(c, a_, b_) for c, a_, b_ in pos])
    json.dump(info, open(OUT / "candidatas/medidas_d2_et_bg_lettering_29nov.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k not in ("posicoes", "placa")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
