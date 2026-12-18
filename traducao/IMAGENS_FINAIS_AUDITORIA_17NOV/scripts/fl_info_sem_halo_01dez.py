#!/usr/bin/env python3
"""D2 image_main/fl_info.gim — "Informações" SEM HALO (01/12, pedido do Mike). Mesmo tratamento aprovado no fl_info2 (22NOV_x):
  * base = textura JP; o INTERIOR da faixa do título volta inteiro ao fundo do painel (branco, alfa 128) — no fl_info a faixa
    fica 1 px abaixo e 2 px à direita da do fl_info2: linhas 5–21, colunas 8–126 (a moldura pontilhada, linha 22, fica);
  * texto PT composto sobre o fundo semitransparente pelo operador "over" (alfa pré-multiplicado):
      alfa = c + (1 − c)·alfa_fundo ; cor = (c·verde + (1 − c)·alfa_fundo·cor_fundo) / alfa
  * TIPOGRAFIA PRESERVADA: a cobertura c de cada pixel é a MESMA da PT atual (mesma chamada do construtor
    ferramentas/disco2_imagens.diversos_d2: M PLUS Rounded 1c Black corpo 14, x 10 + avanço + 0,9, linha de base y 17, verde 89,214,0);
    só a mistura da borda muda. Fora da faixa: byte a byte o JP (= a PT atual).
Saída: candidatas/d2/fl_info_sem_halo_01dez.png (+ cobertura .npy, medidas .json), 0444; recusa sobrescrever. Nada é integrado.
  build/venv/bin/python fl_info_sem_halo_01dez.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = Path(__file__).resolve().parents[1]
JP = ROOT / "build/imagens/disco2/jp/image_main__fl_info.gim.png"
ATUAL = ROOT / "build/imagens/disco2/pt_ui/fl_info.gim.png"            # = F14 CANDIDATA_RECURSOS/imagens/fl_info.gim.gz.png
SAI = IF / "candidatas/d2/fl_info_sem_halo_01dez.png"
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
TXT = "Informações"; VERDE = np.array([89, 214, 0], float)
FAIXA = (slice(5, 22), slice(8, 127))


def cobertura(shape):
    """exatamente o que o construtor desenha (mesma fonte, corpo, avanço e linha de base) — só a máscara"""
    f = ImageFont.truetype(str(FONTE), 14); L = Image.new("L", (shape[1], shape[0]), 0); d = ImageDraw.Draw(L); x = 10.0
    for c in TXT:
        d.text((x, 17), c, font=f, anchor="ls", fill=255); x += f.getlength(c) + 0.9
    return np.array(L) / 255.0


def erro_borda(z, bg):
    """régua comum a JP/EN/PT: nos pixels de borda (alfa entre o do fundo e 255), cobertura estimada pelo alfa e cor esperada
    pelo operador 'over' com a cor cheia da própria letra; devolve mediana e máximo do erro de cor (0–255)"""
    z = z.astype(float); af = bg[3] / 255; cf = bg[:3].astype(float)
    faixa = np.zeros(z.shape[:2], bool); faixa[FAIXA] = True
    cheio = faixa & (z[..., 3] >= 254) & ((z[..., :3].max(-1) - z[..., :3].min(-1)) > 60)
    if not cheio.any():
        return None
    tinta = np.median(z[cheio, :3], 0)
    borda = faixa & (z[..., 3] > bg[3] + 2) & (z[..., 3] < 253)
    c = (z[..., 3] / 255 - af) / (1 - af)
    esp = (c[..., None] * tinta + (1 - c[..., None]) * af * cf) / np.maximum(z[..., 3:] / 255, 1e-6)
    e = np.abs(z[..., :3] - esp).max(-1)[borda]
    return dict(px_borda=int(borda.sum()), erro_cor_mediano=round(float(np.median(e)), 1), erro_cor_max=round(float(e.max()), 1))


def restos(z, cov, bg):
    m = np.zeros(cov.shape, bool); m[FAIXA] = True
    return int((m & (cov == 0) & (np.abs(z.astype(int) - bg).max(-1) > 0)).sum())


def main():
    assert not SAI.exists(), SAI
    a = np.array(Image.open(JP).convert("RGBA")); p = np.array(Image.open(ATUAL).convert("RGBA"))
    bg = a[30, 100].astype(int); assert tuple(bg) == (255, 255, 255, 128)
    # a faixa não pode tocar a moldura: no JP, dentro dela só há fundo e o texto JP (verde e seu antisserrilhado)
    rgb = a[..., :3].astype(int); dif = (np.abs(a.astype(int) - bg).max(-1) > 0)
    assert not (dif[FAIXA] & (a[FAIXA][..., :3].min(-1) < 200) & (a[FAIXA][..., 3] == 255) & (np.abs(rgb[FAIXA][..., 1] - rgb[FAIXA][..., 0]) < 12)).any()
    assert (a[22, 8:127, 3] == 255).sum() > 30 and (a[4, 8:127] == bg).all()          # moldura pontilhada na linha 22, fora da faixa
    cov = cobertura(a.shape)
    assert ((cov > 0) <= np.pad(np.ones((17, 119), bool), ((5, a.shape[0] - 22), (8, a.shape[1] - 127)))).all()   # texto inteiro na faixa
    out = a.copy().astype(float); out[FAIXA] = bg
    af = out[..., 3:] / 255; cf = out[..., :3]
    A = cov[..., None] + (1 - cov[..., None]) * af
    C = (cov[..., None] * VERDE + (1 - cov[..., None]) * af * cf) / np.maximum(A, 1e-6)
    tem = cov > 0; out[tem, :3] = C[tem]; out[tem, 3] = 255 * A[tem, 0]
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    cores = len(np.unique(out.reshape(-1, 4), axis=0))
    if cores > 256:                    # paleta P8: as cores dos pixels que não mudaram ficam; o texto vai para as vagas (= fl_info2)
        mud = (out != a).any(-1); fixas = np.unique(out[~mud].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        q = Image.fromarray(out[mud][None], "RGBA").quantize(vagas, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        out[mud] = np.array(q)[0]
    transp = (a[..., 3] == 0) & (out[..., 3] == 0); out[transp] = a[transp]
    Image.fromarray(out, "RGBA").save(SAI); SAI.chmod(0o444)
    np.save(IF / "candidatas/d2/cobertura_fl_info_sem_halo_01dez.npy", cov)
    vis = lambda z: np.where(z[..., 3:] == 0, 0, z.astype(int))
    fora = (vis(out) != vis(a)).any(-1); fora[FAIXA] = False
    fora_atual = (vis(out) != vis(p)).any(-1); fora_atual[FAIXA] = False
    EN = np.array(Image.open(ROOT / "build/imagens/disco2/en/image_main__fl_info.gim.png").convert("RGBA"))
    info = dict(recurso="D2 image_main/fl_info.gim", base=str(JP), pt_atual=str(ATUAL), saida=str(SAI),
                faixa_limpa="linhas 5–21, colunas 8–126", tipografia="idêntica à PT atual (mesma cobertura; M PLUS Rounded 1c Black 14, x 10 + avanço + 0,9, base y 17)",
                px_alterados_fora_da_faixa_vs_JP=int(fora.sum()), px_alterados_fora_da_faixa_vs_PT_atual=int(fora_atual.sum()),
                px_texto=int(tem.sum()), cores=int(len(np.unique(out.reshape(-1, 4), axis=0))),
                restos_na_faixa=dict(pt_atual=restos(p, cov, bg), corrigida=restos(out, cov, bg)),
                borda=dict(jp=erro_borda(a, bg), en=erro_borda(EN, bg), pt_atual=erro_borda(p, bg), corrigida=erro_borda(out, bg)),
                alfa_texto_igual_pt_atual=int((np.abs(out[..., 3].astype(int) - p[..., 3])[tem] <= 1).mean() * 100))
    j = IF / "candidatas/d2/medidas_fl_info_sem_halo_01dez.json"; assert not j.exists()
    j.write_text(json.dumps(info, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
