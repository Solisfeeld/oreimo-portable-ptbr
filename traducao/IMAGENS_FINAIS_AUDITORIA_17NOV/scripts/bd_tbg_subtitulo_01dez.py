#!/usr/bin/env python3
"""D2 image_block/title/bd_tbg.gim — subtítulo do título do quebra-blocos (01/12, pedido do Mike). CANDIDATA; nada integrado.

Composição: BILÍNGUE INTENCIONAL (logotipo caligráfico 「着せ替えブロック崩し」 + linha em romaji "■kise kae block kuzushi").
Só a linha em romaji vira PT ("■quebra-blocos troca-roupa", texto da PT atual); o logotipo rosa fica byte a byte.

PT atual (F14 = recoloração da PT do D1): texto em M PLUS Rounded 1c Bold encolhido para caber (ascendentes 7 px contra 9 no JP),
traço mais fino/claro (núcleo 255,115,177 contra 255,100,169), linha de base 1 px acima, ■ 7×7 4 px à esquerda (JP 10×10), e restos do
antisserrilhado do romaji JP (a máscara antiga só tirava os pixels com G−R > 40).

Correção (reproduzível a partir do JP):
  1) base = textura JP; na faixa do subtítulo (linhas 94–106, colunas 216–353) todo pixel volta ao branco do fundo, EXCETO a caligrafia
     (componentes que saem da faixa, + 1 px de antisserrilhado) e o ■ original do JP (mantido como está: mesmo tamanho, posição, cor);
  2) texto PT na fonte que reproduz o romaji do JP: Jost (geométrica estilo Futura, OFL) — ajuste ao próprio "kise kae block kuzushi"
     do JP (mínimo erro com desfoque σ 0,8): corpo 10,75 px, peso 525, entreletra −0,1 px, linha de base y 103,75, início x 229,5
     (= o 'k' do JP); 8×8 amostras por pixel;
  3) cor = mistura linear branco → núcleo do JP (255,100,169) pela cobertura, exatamente como o antisserrilhado do JP (desvio ≤ 1,9);
     onde o texto encosta no antisserrilhado do ■, as coberturas se somam (operador 'over').
Saída: candidatas/d2/bd_tbg_subtitulo_01dez.png + mapa_bd_tbg_subtitulo_01dez.npy (pixels alterados) + medidas_bd_tbg_subtitulo_01dez.json
(0444; recusa sobrescrever).   build/venv/bin/python bd_tbg_subtitulo_01dez.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = Path(__file__).resolve().parents[1]; C = IF / "candidatas/d2"
JP = ROOT / "build/imagens/disco2/jp/image_block__title__bd_tbg.gim.png"
ATUAL = ROOT / "build/imagens/disco2/pt_ui/bd_tbg.gim.png"
SAI = C / "bd_tbg_subtitulo_01dez.png"
FONTE = ROOT / "ferramentas/fontes/jost/Jost[wght].ttf"
TXT = "quebra-blocos troca-roupa"
CORPO, PESO, TRACK, BASE, X0 = 10.75, 525, -0.1, 103.75, 229.5
NUCLEO = np.array([255, 100, 169], float)
FAIXA = (slice(94, 107), slice(216, 354))
QUAD = (slice(94, 106), slice(218, 230))           # ■ do JP + 1 px de antisserrilhado
K = 8


def cobertura_tinta(a):
    return np.clip((255 - a[..., 1].astype(float)) / 155, 0, 1)


def mascaras_jp(a):
    """romaji do JP (componentes inteiras dentro da faixa) e caligrafia que encosta na faixa (sai dela)"""
    tinta = (255 - a[..., 1].astype(int)) > 8
    lab, n = ndi.label(tinta, np.ones((3, 3), bool))
    f = np.zeros(tinta.shape, bool); f[FAIXA] = True
    romaji = np.zeros_like(f); calig = np.zeros_like(f)
    for i in np.unique(lab[f]):
        if i == 0:
            continue
        comp = lab == i
        (romaji if not (comp & ~f).any() else calig)[...] |= comp
    return romaji, calig


def texto(shape):
    f = ImageFont.truetype(str(FONTE), int(round(CORPO * K))); f.set_variation_by_axes([PESO])
    H, W = shape[0] * K, shape[1] * K
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im); x = X0 * K
    for ch in TXT:
        d.text((x, BASE * K), ch, font=f, anchor="ls", fill=255); x += f.getlength(ch) + TRACK * K
    return (np.array(im, float) / 255).reshape(shape[0], K, shape[1], K).mean((1, 3))


def main():
    assert not SAI.exists(), SAI
    a = np.array(Image.open(JP).convert("RGBA")); assert (a[85:115, 200:370, 3] == 255).all()    # faixa e entorno opacos (fundo branco)
    romaji, calig = mascaras_jp(a)
    protege = ndi.binary_dilation(calig, np.ones((3, 3), bool))            # caligrafia + 1 px de antisserrilhado
    q = np.zeros(romaji.shape, bool); q[QUAD] = True
    limpar = np.zeros(romaji.shape, bool); limpar[FAIXA] = True; limpar &= ~protege & ~q
    cov = texto(a.shape[:2])
    assert not ((cov > 0.02) & protege).any(), "texto encosta na caligrafia"
    assert not (cov > 0.02)[~np.pad(np.ones((13, 138), bool), ((94, a.shape[0] - 107), (216, a.shape[1] - 354)))].any(), "texto fora da faixa"
    out = a.astype(float).copy()
    out[limpar, :3] = 255
    base_c = np.where(q, cobertura_tinta(a), 0.0)                           # o ■ fica; o resto da faixa é branco
    c = 1 - (1 - base_c) * (1 - cov)
    alvo = limpar | (q & (cov > 0))
    out[alvo, :3] = 255 * (1 - c[alvo, None]) + NUCLEO * c[alvo, None]
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    cores = len(np.unique(out.reshape(-1, 4), axis=0)); assert cores <= 256, cores
    mud = (out != a).any(-1)
    fora = mud.copy(); fora[FAIXA] = False; assert not fora.any()
    assert (out[calig] == a[calig]).all() and (out[q & (cov == 0)] == a[q & (cov == 0)]).all()
    Image.fromarray(out, "RGBA").save(SAI); SAI.chmod(0o444)
    np.save(C / "mapa_bd_tbg_subtitulo_01dez.npy", mud)
    # pixels da PT atual removidos como sujeira: não-brancos na faixa que não são texto PT novo, caligrafia nem ■
    p = np.array(Image.open(ATUAL).convert("RGBA"))
    med = dict(recurso="D2 image_block/title/bd_tbg.gim", base=str(JP), pt_atual=str(ATUAL), saida=str(SAI), fonte="Jost (OFL) corpo 10,75 px peso 525",
               px_alterados_vs_JP=int(mud.sum()), px_alterados_fora_da_faixa=0, cores=cores,
               px_limpos_na_faixa_vs_JP=int((limpar & (a[..., :3] != 255).any(-1) & (cov == 0)).sum()))
    j = C / "medidas_bd_tbg_subtitulo_01dez.json"; assert not j.exists()
    j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444); print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
