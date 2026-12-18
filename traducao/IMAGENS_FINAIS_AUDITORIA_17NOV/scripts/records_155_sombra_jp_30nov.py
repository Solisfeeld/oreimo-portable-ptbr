#!/usr/bin/env python3
"""ORN155 'GOLPE ESPECIAL' — sombra com o MESMO tratamento do kana JP (30/11, pedido do Mike). = records_155.py com UMA mudança: a sombra.
Antes: receita genérica (dilata 1, desce 1, σ 2,5, ×1,14). Agora: o NÚCLEO DE SOMBRA MEDIDO NO JP — 13×13, estimado por mínimos quadrados não negativos sobre os
pixels do kana JP 「ひっさつわざ」 (alfa da sombra = soma do núcleo sobre os traços, saturada em 1; erro médio 6 níveis no próprio JP; centro de massa 0,06 px à
direita e 0,91 px abaixo; intensidade total 2,24) → `sombra_jp_30nov/nucleo_sombra_JP_ORN155.npy`. Letras, moldura, janela, paleta, posição: iguais.
Pequeno = o mesmo método do records_155 (ornamentos.pequeno base 155 + paleta do pequeno JP). Cut-in = o cut-in aprovado com o ícone novo FORA da zona do 'Pegou!'
(letra + contorno das camadas do lote, dilatados 5 px = alcance da sombra); dentro dela nada muda. Saída: candidatas/d2/records/sombra_jp_30nov/."""
import contextlib, hashlib, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import records_155 as R5  # noqa: E402

e = R5.e; OUT = R5.OUT / "candidatas/d2/records/sombra_jp_30nov"
K = np.load(OUT / "nucleo_sombra_JP_ORN155.npy")
CUT_ANT = R5.ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORN155.png"
ORN_ANT = R5.OUT / "candidatas/d2/records/ORN155_ornament.png"


def emblema_sombra_jp(jp):
    a = np.array(jp); ms = [e.mascara(t) for t in R5.LINHAS_TXT]; h = ms[0].shape[0]; total = 2 * h + R5.ENTRE
    y0 = int(round(63.5 - (total - 1) / 2)); limpas = np.r_[44:51, 78:85]
    for x in list(range(10, 20)) + list(range(108, 118)):
        a[52:78, x] = np.round(np.median(a[limpas, x].astype(float), 0)).astype(np.uint8)
    a[46:84, 20:108] = (255, 255, 255, 0)
    let = np.zeros(a.shape[:2], bool)
    for i, m in enumerate(ms):
        w = m.shape[1]; x0 = int(round(63.5 - (w - 1) / 2)); yy = y0 + i * (h + R5.ENTRE); let[yy:yy + h, x0:x0 + w] = m
    s = np.clip(cv2.filter2D(let.astype(np.float32), -1, np.flip(K).astype(np.float32), borderType=cv2.BORDER_CONSTANT), 0, 1)   # núcleo do JP
    s[:44] = 0; s[86:] = 0; s[:, :16] = 0; s[:, 112:] = 0
    al = a[..., 3].astype(np.float32) / 255; preto = a[..., :3].max(-1) < 40
    novo = 1 - (1 - np.where(preto | (a[..., 3] == 0), al, 0)) * (1 - s); upd = (s > 0.002) & (preto | (a[..., 3] == 0))
    a[upd, :3] = 0; a[upd, 3] = np.round(novo[upd] * 255).astype(np.uint8); a[a[..., 3] == 0] = (255, 255, 255, 0); a[let] = (255, 255, 255, 255)
    return Image.fromarray(a, "RGBA")


def main():
    e.LINHAS = 7; e.G.update(R5.NOVOS)
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401
        import ornamentos as o
    from textura_jp import textura
    jp = textura(2, "image_ornament/ORN155.gim")
    g = e.na_paleta(emblema_sombra_jp(jp), jp)
    with contextlib.redirect_stdout(io.StringIO()):
        p = o.pequeno(155, g, base=155)
    p = e.na_paleta(p, textura(2, "image_main/ORN155.gim"))
    go = np.array(g); ant = np.array(Image.open(ORN_ANT).convert("RGBA")); cut = np.array(Image.open(CUT_ANT).convert("RGBA"))
    from scipy import ndimage as ndi
    zp = np.load(R5.ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_30nov/camadas_d2/camadas_polidas_155.npz")
    zona_pegou = ndi.binary_dilation((zp["letra"] > 0.002) | (zp["forma"] > 0.002), iterations=5)   # letra + contorno + alcance da sombra do 'Pegou!'
    livre = ~zona_pegou; troca = livre & (go != ant).any(-1); nc = cut.copy()
    # paleta do cut-in: cores dos pixels não trocados fixas; vagas pelas cores novas (maior erro primeiro); resto → mais próxima (pré-mult.)
    pm = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    fixas = np.unique(cut[~troca].reshape(-1, 4), axis=0).astype(float); vagas = 256 - len(fixas)
    tgt = go[troca].astype(float); PA = pm(tgt); pal = fixas.copy(); dist = np.sqrt(((PA[:, None] - pm(pal)[None]) ** 2).sum(-1)).min(1)
    for _ in range(max(vagas, 0)):
        i = int(np.argmax(dist))
        if dist[i] < 1: break
        pal = np.vstack([pal, tgt[i][None]]); dist = np.minimum(dist, np.sqrt(((PA - pm(tgt[i][None])) ** 2).sum(-1)))
    idx = np.sqrt(((PA[:, None] - pm(pal)[None]) ** 2).sum(-1)).argmin(1); nc[troca] = pal[idx].astype(np.uint8)
    erro_cut = float(np.abs(pm(nc[troca].astype(float)) - PA).max())
    assert len(np.unique(nc.reshape(-1, 4), axis=0)) <= 256
    med = {}
    for nome, im in (("ORN155_ornament_sombraJP.png", go), ("ORN155_main_sombraJP.png", np.array(p)), ("CUT_ORN155_sombraJP.png", nc)):
        q = OUT / nome; assert not q.exists(), q; Image.fromarray(im.astype(np.uint8), "RGBA").save(q); q.chmod(0o444)
        med[nome] = dict(md5=hashlib.md5(q.read_bytes()).hexdigest(), cores=int(len(np.unique(im.reshape(-1, 4), axis=0))))
    med["ornamento_px_mudados"] = int((go != ant).any(-1).sum())
    med["cutin_px_mudados"] = int((nc != cut).any(-1).sum()); med["cutin_erro_paleta_max"] = round(erro_cut, 1); med["cutin_px_onde_o_Pegou_toca_preservados"] = int((zona_pegou & (go != ant).any(-1)).sum())
    pa = np.array(Image.open(R5.OUT / "candidatas/d2/records/ORN155_main.png").convert("RGBA")); med["pequeno_px_mudados"] = int((np.array(p) != pa).any(-1).sum())
    (OUT / "medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1)); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
