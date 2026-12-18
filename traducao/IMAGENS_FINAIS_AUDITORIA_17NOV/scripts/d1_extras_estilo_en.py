#!/usr/bin/env python3
"""D1 image_title/et_bg.gim.gz — cabeçalho dos Extras em PT-BR com o MÉTODO e o ACABAMENTO do EN do Disco 2 (pedido do Mike, 20/11).
O que a análise mostrou (JP × EN, nos dois discos):
  * nas linhas do texto (164–171) o JP NÃO é faixa transparente sobre a arte: é uma PLACA ROSA OPACA em degradê vertical
    (linhas 164–166: modelo de cor constante erra 4–7 níveis × 28–34 do modelo transparente, com a arte atrás variando 40–50);
    as linhas 161–162 e 172–173 são faixa transparente; 163 é a borda. O EN dos dois discos refez exatamente essa placa
    (uma cor por linha) e pôs as letras por cima — não reconstruiu arte nenhuma;
  * letras do EN do D2: núcleo cinza (98,96,93) + sombra creme (251,239,229) deslocada (+1,+1), fonte de pixel nítida;
  * o EN do D1 usou a mesma placa e o mesmo traçado de letra, apertado para caber na faixa mais curta do D1 (o texto do D2,
    308 px, não cabe nos ~270 px do D1), mas em rosa-escuro, sem a sombra, e com duas letras estragadas (o meio do "m" de "imouto" e
    do "n" do 1º "nai" virou um bloco de tom único).
Esta versão do D1:
  1. linhas 164–171, do coração ao fim da faixa (x 107–379): placa com a cor de cada linha MEDIDA NO PRÓPRIO JP do D1 (moda dos
     pixels rosados longe das letras japonesas) — mesma técnica do EN, cores do original;
  2. linha 172 (faixa transparente): só os pixels contaminados pelas letras japonesas (contorno creme) mudam — onde há a arte
     verdadeira (D2 et_bg2, −51,−15) recebem a faixa medida sobre ela (α 0,76, S 251,195,220); onde não há, a cor da placa da linha;
  3. letras: o TRAÇADO do EN do D1 (cobertura de cada pixel em relação ao rosa liso do EN do D1), com o "m" de "imouto" e o "n" do 1º "nai"
     trocados pelo "m" de "omake" e pelo "n" de "no" do mesmo texto; ACABAMENTO do EN do D2: núcleo (98,96,93) e sombra creme (+1,+1);
  4. tudo o mais = JP (coração, borda, linhas 161–163 e 173, ponta arredondada, arte, link do rodapé do EN NÃO copiado);
  5. paleta P8 (≤ 256) por escolha ávida; erro medido.
O anterior (camadas, rejeitado) → candidatas/_HISTORICO_ETBG/d1_et_bg.gim.gz_camadas_REJEITADA.png
  build/venv/bin/python d1_extras_estilo_en.py
"""
import json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402  (paleta_final)

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens"
JP = B / "jp/image_title__image_title__et_bg.gim.gz.png"; EN1 = B / "en/image_title__image_title__et_bg.gim.gz.png"
D2JP = B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png"
SAI = OUT / "candidatas/d1/et_bg.gim.gz.png"; HIST = OUT / "candidatas/_HISTORICO_ETBG"
XA, XB = 107, 379                    # da direita do coração ao fim da borda da faixa (linha 163)
NUCLEO, SOMBRA = np.array([98, 96, 93.]), np.array([251, 239, 229.])     # EN do D2
S, ALFA = np.array([251, 195, 220.]), 0.76
LUM_NUCLEO_EN1 = 98.0                # núcleo mais escuro das letras do EN do D1
M_DEFEITO, M_BOM = (133, 138), (365, 370)     # colunas do "m" de "imouto" (estragado) e do "m" de "omake"
N_DEFEITO, N_BOM = (244, 248), (112, 116)     # "n" do 1º "nai" (estragado: miolo virou bloco liso) e "n" de "no"


def moda_rosada(linha, perto_de_letra):
    px = linha[(linha[:, 0] - linha[:, 1] > 40) & (linha.mean(-1) > 185) & ~perto_de_letra]
    u, c = np.unique(px, axis=0, return_counts=True); return u[c.argmax()].astype(float), int(c.max()), len(px)


def main():
    j = np.array(Image.open(JP).convert("RGBA")).astype(float); jf = j[..., :3]
    e1 = np.array(Image.open(EN1).convert("RGB")).astype(float)
    d2 = np.array(Image.open(D2JP).convert("RGB")).astype(float)
    out = j.copy()
    # pixels "perto de letra" no JP (escuros ou creme, e vizinhos) — para medir a placa sem contaminação
    letraJP = (jf.mean(-1) < 185) | ((jf[..., 0] - jf[..., 1]) < 35)
    from scipy.ndimage import binary_dilation  # noqa: E402
    pertoJP = binary_dilation(letraJP, np.ones((3, 3)))
    placa = {}
    for y in range(164, 173):
        cor, n, tot = moda_rosada(jf[y, XA:XB + 1], pertoJP[y, XA:XB + 1]); placa[y] = (cor, n, tot)
    # 1. placa nas linhas 164–171
    for y in range(164, 172):
        out[y, XA:XB + 1, :3] = placa[y][0]
    # 2. linha 172: só pixels contaminados pelas letras JP (creme/escuro) — arte do D2 sob a faixa, senão cor da placa da linha
    dx, dy = -51, -15; cont72 = 0; arte72 = 0
    for x in range(XA, XB + 1):
        p = jf[172, x]
        if not ((p[0] - p[1]) < 35 or p.mean() < 185):
            continue
        cont72 += 1
        dc = np.abs(jf[135:158, x] - d2[135 + dy:158 + dy, x + dx]).max(-1) if 0 <= x + dx < 480 else None
        if dc is not None and np.percentile(dc, 95) <= 24 and dc.max() <= 64:
            out[172, x, :3] = ALFA * S + (1 - ALFA) * d2[172 + dy, x + dx]; arte72 += 1
        else:
            out[172, x, :3] = placa[172][0]
    # 3. letras: cobertura a partir do EN do D1 (fundo do EN do D1 = cor lisa de cada linha; linha 173 = faixa do JP)
    fundoEN = {}
    for y in range(164, 173):
        seg = e1[y, XA:XB + 1]; perto = binary_dilation(seg.mean(-1) < 190, np.ones(3))
        fundoEN[y] = moda_rosada(seg, perto)[0]
    cov = np.zeros(j.shape[:2])
    for y in range(164, 174):
        bg = np.tile(fundoEN[y], (XB - XA + 3, 1)) if y in fundoEN else jf[y, XA:XB + 3]
        lb = bg.mean(-1); lp = e1[y, XA:XB + 3].mean(-1)
        cov[y, XA:XB + 3] = np.clip((lb - lp) / np.maximum(lb - LUM_NUCLEO_EN1, 1), 0, 1)
    cov[cov < 0.1] = 0
    cov[165:170, M_DEFEITO[0]:M_DEFEITO[1]] = cov[165:170, M_BOM[0]:M_BOM[1]]       # "m" de "imouto" ← "m" de "omake"
    cov[165:170, N_DEFEITO[0]:N_DEFEITO[1]] = cov[165:170, N_BOM[0]:N_BOM[1]]       # "n" do 1º "nai" ← "n" de "no"
    cov[167:170, N_DEFEITO[0] - 1] = 0                                               # resto do bloco à esquerda do "n" (é vão)
    # 4. acabamento do EN do D2: sombra creme (+1,+1) e núcleo cinza
    sombra = np.zeros_like(cov); sombra[1:, 1:] = cov[:-1, :-1]; sombra = np.clip(sombra - cov, 0, 1)
    reg = (cov > 0) | (sombra > 0)
    base = out[..., :3]
    p1 = base * (1 - sombra[..., None]) + SOMBRA * sombra[..., None]
    p2 = p1 * (1 - cov[..., None]) + NUCLEO * cov[..., None]
    out[reg, :3] = p2[reg]
    # histórico e paleta
    HIST.mkdir(parents=True, exist_ok=True)
    h = HIST / "d1_et_bg.gim.gz_camadas_REJEITADA.png"
    if SAI.exists() and not h.exists():
        shutil.copy2(SAI, h)
    # cores fixas (exatas) = a placa nas linhas 164–171 fora das letras/sombra (cores medidas do JP); o resto é escolhido por avidez
    fixos = np.zeros(j.shape[:2], bool); fixos[164:172, XA:XB + 1] = True; fixos &= ~reg
    r, ncores = CAM.paleta_final(out, j.astype(int), fixos)
    Image.fromarray(r, "RGBA").save(SAI)
    rr = r.astype(int); alvo = np.round(out).astype(int)
    regiao = np.zeros(j.shape[:2], bool); regiao[164:174, XA:XB + 3] = True
    dif = np.abs(rr - j.astype(int)).max(-1); fora = dif.copy(); fora[regiao] = 0
    info = dict(placa_por_linha={y: dict(cor=[int(v) for v in placa[y][0]], pixels_iguais=placa[y][1], pixels_rosados=placa[y][2]) for y in placa},
                linha172_px_contaminados=cont72, linha172_px_com_arte_do_D2=arte72, linha172_px_cor_da_placa=cont72 - arte72,
                letras_px=int((cov > 0).sum()), sombra_px=int(((sombra > 0) & (cov == 0)).sum()),
                m_corrigido=dict(de=list(M_BOM), para=list(M_DEFEITO)), n_corrigido=dict(de=list(N_BOM), para=list(N_DEFEITO)),
                erro_paleta_regiao_max=int(np.abs(rr[regiao] - alvo[regiao]).max()), erro_paleta_regiao_medio=round(float(np.abs(rr[regiao] - alvo[regiao]).max(-1).mean()), 2),
                fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()), cores=ncores, alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all()))
    json.dump(info, open(OUT / "candidatas/medidas_d1_extras_estilo_en.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
