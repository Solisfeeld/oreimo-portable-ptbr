#!/usr/bin/env python3
"""Cabeçalho rosa dos Extras (banner com coração + título) = PIXELS EXATOS do inglês (pedido do Mike, 18/11):
  * D2 image_title/et_bg2.gim.gz  ← EN do D2 (mesmo recurso);
  * D1 image_title/et_bg.gim.gz   ← EN do D1 (o D1 não tem et_bg2; o recurso correspondente é et_bg). Verificado nos pixels: o
    japonês do cabeçalho do D1 é IDÊNTICO ao do D2 (「俺の妹がこんなに可愛いわけがないポータブルが続くわけがない_おまけ」) e o EN
    do D1 também romanizou esse cabeçalho, com a mesma frase e a mesma tipografia do EN do D2 → a versão do D1 no estilo do EN é a
    do próprio EN do D1. O link "http://tiny.cc/buyoreimopsp" que o EN pôs no rodapé do D1 NÃO é copiado.
Método:
  * retângulo copiado = do coração (−1 px) ao fim do texto EN (+2 px), linhas da faixa (diferença EN×JP > 48 + 2 px). Dentro dele,
    RGBA = EN, pixel a pixel (nenhuma conversão);
  * a textura é P8 (≤ 256 cores) e o JP já usa as 256; o EN reconverteu a textura inteira com outra paleta → a faixa EN traz cores
    que o JP não tem. Para caber: a paleta final = TODAS as cores da faixa EN + as cores do JP de fora escolhidas por avidez
    (maior contagem × erro se fossem fundidas); as demais cores do JP, só FORA da faixa, vão para a cor mais próxima da paleta
    (distância pré-multiplicada). Medido: diferença máxima 10–11 níveis (de 255), média 1–2 — alteração necessária e invisível;
  * transparentes (alfa 0) mantêm a cor escondida do JP quando ela continua na paleta.
Anteriores (cabecalho_extras.py, faixa levada à paleta JP — não idêntica ao EN) → candidatas/_HISTORICO_ETBG/.
  build/venv/bin/python et_bg_cabecalho_exato.py
"""
import json, shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens"; HIST = OUT / "candidatas/_HISTORICO_ETBG"
ALVOS = [("1", "et_bg.gim.gz", B / "jp/image_title__image_title__et_bg.gim.gz.png", B / "en/image_title__image_title__et_bg.gim.gz.png"),
         ("2", "et_bg2.gim.gz", B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png", B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png")]
pre = lambda q: np.concatenate([q[:, :3] * q[:, 3:] / 255, q[:, 3:]], 1).astype(float)


def retangulo(j, e):
    dif = np.abs(j - e).max(-1) > 48; dif[:, 478:] = False
    faixa = np.zeros_like(dif); faixa[150:185] = True
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate((dif & faixa).astype(np.uint8), np.ones((5, 5), np.uint8)), 8)
    i = max(range(1, n), key=lambda k: st[k][4]); x, y, w, h = (int(v) for v in st[i][:4])
    x0, y0, x1, y1 = x + 2, y + 2, x + w - 2, y + h - 2                   # caixa da diferença (sem a dilatação)
    # coração: pixels vermelho-rosados à esquerda do texto, nas linhas da faixa
    sub = e[y0 - 2:y1 + 2, max(0, x0 - 16):x0 + 2]
    r = (sub[..., 0] > 200) & (sub[..., 1] < 110) & (sub[..., 3] > 0)
    hx = max(0, x0 - 16) + int(np.where(r.any(0))[0].min()) if r.any() else x0
    return min(hx - 1, x0 - 2), y0 - 2, x1 + 2, y1 + 2, hx, int((dif & faixa).sum())


def paleta(j, e, m):
    """paleta final (≤ 256): cores da faixa EN + cores do JP de fora escolhidas por avidez; devolve o mapa cor JP → cor final"""
    band = np.unique(e[m].reshape(-1, 4), axis=0); fora = j[~m].reshape(-1, 4)
    cf, cnt = np.unique(fora, axis=0, return_counts=True)
    sb = set(map(tuple, band)); livres = np.array([i for i, c in enumerate(cf) if tuple(c) not in sb])
    vagas = 256 - len(band); assert vagas > 0
    C = cf[livres]; Cp = pre(C); w = cnt[livres].astype(float)
    cur = ((Cp[:, None] - pre(band)[None]) ** 2).sum(2).min(1); esc = np.zeros(len(C), bool)
    for _ in range(min(vagas, len(C))):
        g = np.where(esc, -1, w * cur); k = int(g.argmax()); esc[k] = True
        cur = np.minimum(cur, ((Cp - Cp[k]) ** 2).sum(1)); cur[k] = 0
    final = np.vstack([band, C[esc]])
    idx = ((pre(cf)[:, None] - pre(final)[None]) ** 2).sum(2).argmin(1)
    return final, {tuple(c): tuple(final[i]) for c, i in zip(cf, idx)}


def main():
    # 18/11: SUBSTITUÍDO por et_bg_camadas.py (cópia retangular do EN = fundo embaçado, reprovada pelo Mike). Não grava mais nada.
    print('et_bg_cabecalho_exato.py: desativado — use et_bg_camadas.py'); return
    HIST.mkdir(parents=True, exist_ok=True); med = {}
    for d, nome, jp, en in ALVOS:
        j = np.array(Image.open(jp).convert("RGBA")).astype(int); e = np.array(Image.open(en).convert("RGBA")).astype(int)
        x0, y0, x1, y1, hx, n48 = retangulo(j, e)
        m = np.zeros(j.shape[:2], bool); m[y0:y1, x0:x1] = True
        final, mapa = paleta(j, e, m)
        out = j.copy()
        fora_idx = np.where(~m)
        cores = j[fora_idx]; novas = np.array([mapa[tuple(c)] for c in cores]); out[fora_idx] = novas
        transp = (~m) & (j[..., 3] == 0) & (out[..., 3] == 0)
        ok_jp = np.array([tuple(c) in set(map(tuple, final)) for c in j[transp]]) if transp.any() else np.array([], bool)
        if transp.any():
            t_idx = np.where(transp); sel = ok_jp
            out[t_idx[0][sel], t_idx[1][sel]] = j[t_idx[0][sel], t_idx[1][sel]]
        out[m] = e[m]                                                          # faixa: EN exato
        sai = OUT / f"candidatas/d{d}/{nome}.png"
        if sai.exists() and not (HIST / f"d{d}_{nome}_paleta_JP_anterior.png").exists():
            shutil.copy2(sai, HIST / f"d{d}_{nome}_paleta_JP_anterior.png")
        o8 = out.astype(np.uint8); Image.fromarray(o8, "RGBA").save(sai)
        r = np.array(Image.open(sai).convert("RGBA")).astype(int)
        dif_fora = np.abs(r - j).max(-1); dif_fora[m] = 0
        med[f"d{d}/{nome}"] = dict(jp=str(jp.relative_to(ROOT)), en=str(en.relative_to(ROOT)),
                                   retangulo_copiado_do_EN=[x0, y0, x1, y1], coracao_x=hx, px_EN_x_JP_dif_48=n48,
                                   faixa_identica_ao_EN=bool((r[m] == e[m]).all()), px_faixa=int(m.sum()),
                                   px_faixa_diferentes_do_EN=int((r[m] != e[m]).any(-1).sum()),
                                   cores_final=int(len(np.unique(r.reshape(-1, 4), axis=0))), cores_da_faixa_EN=int(len(np.unique(e[m].reshape(-1, 4), axis=0))),
                                   fora_px_alterados=int((dif_fora > 0).sum()), fora_dif_max=int(dif_fora.max()),
                                   fora_dif_media_alterados=round(float(dif_fora[dif_fora > 0].mean()), 2) if (dif_fora > 0).any() else 0,
                                   fora_px_dif_maior_que_6=int((dif_fora > 6).sum()),
                                   alfa_igual_ao_JP_fora=bool((r[..., 3][~m] == j[..., 3][~m]).all()),
                                   rodape_link_EN_copiado=False)
        print(d, nome, json.dumps(med[f"d{d}/{nome}"], ensure_ascii=False))
    json.dump(med, open(OUT / "candidatas/medidas_et_bg_cabecalho_exato.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
