#!/usr/bin/env python3
"""Degraus pontuais no miolo translúcido (01/12, KIFK_0030TA e auditoria dos 91) — resíduo da P8 + ajuste do degradê que escapou das correções
anteriores: (a) faixa de 1 px entre a zona da faixa branca (texto dilatado 1) e a zona excluída do fundo (texto dilatado 2), ex.: KIFK_0030TA
(340–341, 71), α f7 entre e8 e df (sem P8: e1); (b) pixels isolados nas bordas da arte (pontas de espinho, cauda), 12–19 níveis acima do degradê.
Detecção: pixel branco translúcido (sem P8 α ≤ f0), fora da área do texto (dilatada 1), cujo degrau vertical (em relação às duas linhas vizinhas)
EXCEDE o da saída sem P8 em ≥ 12 níveis. Correção (mesma regra do fundo aprovada): α = α_sem_P8 + desvio local (mediana 2D do fundo, sem os pixels
suspeitos); RGB = o atual. Nada mais muda.
Uso (lib): aplicar(nome, o) → (saída, máscara); degraus(nome, o) → máscara."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faixa_branca_baloes_01dez as K  # noqa: E402
import fundo_bordas_baloes_01dez as F  # noqa: E402


def _forca(al):
    s = np.zeros(al.shape, int); up, c, dn = al[:-2], al[1:-1], al[2:]
    s[1:-1] = np.maximum(c - np.maximum(up, dn), np.minimum(up, dn) - c); return s


def _ref(nome):
    inter = np.array(Image.open(K.inter_de(nome)).convert("RGBA")).astype(int)
    tk = K.BR.tukkomi; limpo = np.array(tk.limpar(tk.png_jp(nome))[0]).astype(int)
    return inter, ndi.binary_dilation((inter != limpo).any(-1), np.ones((3, 3), bool))


def degraus(nome, o, ref=None):
    inter, t1 = ref or _ref(nome)
    br = (o[..., :3].min(-1) >= 245) & (o[..., 3] >= 100) & (inter[..., :3].min(-1) >= 245) & (inter[..., 3] <= 0xf0)
    return ((_forca(o[..., 3]) - np.maximum(_forca(inter[..., 3]), 0)) >= 12) & br & ~t1


def aplicar(nome, o):
    """Para cada degrau, corrige na janela vertical de 3 px o pixel que MAIS se afasta de α_sem_P8 + desvio local (o degrau pode estar no vizinho:
    ex. (161, 103), a1 = JP, com b2 acima contra a6 no JP); α escolhido entre as cores JÁ presentes na paleta com o mesmo RGB (P8 ≤ 256;
    rascunho _RASCUNHO_proprio_pixel: corrigia só o pixel marcado e criava cor nova)."""
    o = o.astype(int).copy(); inter, t1 = _ref(nome); tot = np.zeros(o.shape[:2], bool)
    pal = np.unique(o.reshape(-1, 4), axis=0)
    for _ in range(4):
        m = degraus(nome, o, (inter, t1))
        if not m.any():
            break
        zona = (o[..., :3].min(-1) >= 245) & (o[..., 3] >= 100) & (inter[..., :3].min(-1) >= 245) & ~t1
        r = np.where(zona, (o[..., 3] - inter[..., 3]).astype(float), np.nan)
        b = F._mediana(r, ndi.binary_dilation(m, np.ones((3, 1), bool)) | tot); b = np.where(np.isnan(b), 0, np.round(b)).astype(int)
        alvo = np.clip(inter[..., 3] + b, 0, 255)
        for y, x in zip(*np.where(m)):
            cand = [(abs(o[yy, x, 3] - alvo[yy, x]), yy) for yy in (y - 1, y, y + 1) if zona[yy, x]]
            if not cand:
                continue
            dev, yy = max(cand)
            if dev < 4:
                continue
            mesmos = pal[(pal[:, :3] == o[yy, x, :3]).all(-1)]
            o[yy, x, 3] = mesmos[np.abs(mesmos[:, 3] - alvo[yy, x]).argmin(), 3] if len(mesmos) else alvo[yy, x]
            tot[yy, x] = True
    # reserva: onde a referência sem P8 diverge do próprio JP (área refeita pelo limpar()), o pixel isolado recebe a média das linhas vizinhas
    # (ex. (372, 62)): na borda da arte, a coluna de 3 px recebe o RGBA do JP; no miolo branco, a média das vizinhas (rascunho _RASCUNHO_reserva_media)
    jp = np.array(Image.open(K.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")).astype(int)
    jcr = jp[..., :3].max(-1) - jp[..., :3].min(-1)
    for y, x in zip(*np.where(degraus(nome, o, (inter, t1)))):
        if jcr[y - 1, x] >= 12 or jcr[y + 1, x] >= 12:          # borda da arte (antisserrilhado colorido no JP): coluna de 3 px = RGBA do JP
            for yy in (y - 1, y, y + 1):
                o[yy, x] = jp[yy, x]; tot[yy, x] = True
        else:                                                    # miolo branco: média das linhas vizinhas (valor da paleta)
            alvo = int(round((o[y - 1, x, 3] + o[y + 1, x, 3]) / 2)); mesmos = pal[(pal[:, :3] == o[y, x, :3]).all(-1)]
            o[y, x, 3] = mesmos[np.abs(mesmos[:, 3] - alvo).argmin(), 3] if len(mesmos) else alvo; tot[y, x] = True
    if len(np.unique(o.reshape(-1, 4), axis=0)) > 256:                      # P8: redução sem acúmulo de erro, protegendo contorno JP e restaurados
        import acabamento_contorno_01dez as AC
        o = AC.reduzir(o, tot | AC.banda(nome, jp, inter))[0]
    return o, tot
