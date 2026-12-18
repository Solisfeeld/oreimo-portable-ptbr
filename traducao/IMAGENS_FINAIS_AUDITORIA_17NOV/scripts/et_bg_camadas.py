#!/usr/bin/env python3
"""Cabeçalho rosa dos Extras reconstruído EM CAMADAS (pedido do Mike, 18/11) — D1 image_title/et_bg.gim.gz, D2 image_title/et_bg2.gim.gz.
Por que a cópia retangular do EN ficou embaçada: nas linhas do texto (164–172) o EN NÃO reconstruiu a arte atrás da faixa — pôs um
rosa liso pontilhado (as personagens somem ali). Aqui cada camada é tratada à parte, a partir do JP:
  1. FAIXA (medida no JP do D1 contra a mesma arte descoberta no D2): camada rosa semitransparente, P = α·S + (1−α)·A;
     linhas 161–162: α 0,75, S (251,195,220); linha 163: borda quase opaca (fica a do JP); linhas 164–173: α 0,76, S (251,195,220)
     (resíduo de 1–2 níveis nas linhas sem letras). A arte contribui com ~24 % através da faixa.
  2. ARTE atrás da faixa (A): onde o JP mostra a faixa sem letra, A = (P − α·S)/(1 − α) (inversão exata da camada); atrás das letras
     japonesas (linhas 163–172, que no JP são inteiramente letra + contorno claro):
       D1 — a personagem rosa (e a varinha) é a MESMA arte do D2 et_bg2, deslocada (−51, −15): nas colunas em que a arte acima da
            faixa é idêntica nas duas texturas, A vem do D2 pixel a pixel (no D2 essas linhas estão acima da faixa, descobertas);
       demais colunas e o D2 inteiro — nenhuma textura dos dois discos mostra essas linhas descobertas (no D2 a personagem fica
            atrás do quadro branco do D1; a loira do et_bg está espelhada e na mesma altura) → preenchimento no espaço da ARTE
            (cv2 inpaint Telea, raio 3) só a partir de pixels reais vizinhos (acima da faixa e linhas 161–162/173 invertidas), sem
            inventar detalhe: o resultado entra na imagem a ~24 % por baixo da faixa;
  3. a FAIXA é recomposta por cima (α, S medidos) — nada de rosa opaco;
  4. LETRAS: só os pixels das letras do EN (núcleo escuro + contorno claro + antisserrilhado) — pixels do EN que diferem do rosa
     liso do próprio EN na linha (> 14 níveis) — colados exatamente; o fundo inglês NÃO vem junto. Coração = o do JP.
Fora das linhas 164–173 da faixa nada é reconstruído; a paleta P8 (≤ 256) = cores das letras EN (exatas) + cores escolhidas por
avidez; o resto vai à cor mais próxima (só ajuste de paleta, medido). Anteriores → candidatas/_HISTORICO_ETBG/.
  build/venv/bin/python et_bg_camadas.py
"""
import json, shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens"; HIST = OUT / "candidatas/_HISTORICO_ETBG"
D2JP = B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png"
ALVOS = [("1", "et_bg.gim.gz", B / "jp/image_title__image_title__et_bg.gim.gz.png", B / "en/image_title__image_title__et_bg.gim.gz.png"),
         ("2", "et_bg2.gim.gz", D2JP, B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png")]
CAMADA = {161: (0.75, (251, 195, 220)), 162: (0.75, (251, 195, 220))}
CAMADA.update({y: (0.76, (251, 195, 220)) for y in range(164, 174)})
Y_REC = range(164, 173)                         # linhas reconstruídas (texto JP + contorno); 163 = borda opaca do JP; 173 = JP
DESLOC_D1_D2 = (-51, -15)
LIM_D1 = 190                                    # D1: limiar de luminância das letras do EN do D1 (sem contorno)
DIAG = {}                                       # intermediários reais por disco (inspeção; preenchido por reconstruir)
pre = lambda q: np.concatenate([q[:, :3] * q[:, 3:] / 255, q[:, 3:]], 1).astype(float)


def extensao(img, y0=164, y1=172, limiar=140):
    """colunas com tinta escura de letra nas linhas do texto (dentro da faixa, x < 470)"""
    lum = img[y0:y1 + 1, :470, :3].mean(-1); xs = np.where((lum < limiar).any(0))[0]
    return int(xs.min()), int(xs.max())


def coracao(img):
    sub = img[161:174, :200]; r = (sub[..., 0] > 200) & (sub[..., 1] < 110)
    xs = np.where(r.any(0))[0]; return int(xs.min()), int(xs.max())


def reconstruir(d, j, e):
    jf = j[..., :3].astype(float)
    h0, h1 = coracao(j)
    xj0, xj1 = extensao(j); xe0, xe1 = extensao(e)
    X0, X1 = h1 + 1, min(469, max(xj1, xe1) + 2)                 # da direita do coração ao fim do texto (+2)
    # --- arte A (espaço da arte) num recorte das linhas 140–173
    Y0 = 140; A = jf[Y0:174].copy(); conhecido = np.ones(A.shape[:2], bool)
    for y in (161, 162, 173):
        al, S = CAMADA[y]; A[y - Y0, X0:X1 + 1] = (jf[y, X0:X1 + 1] - al * np.array(S)) / (1 - al)
    conhecido[163 - Y0:173 - Y0, X0:X1 + 1] = False            # linhas 163–172 atrás das letras/borda
    # depois do fim do texto JAPONÊS o JP já mostra a faixa sem letra → inversão exata da camada (não é preciso preencher)
    xl = min(X1, xj1 + 3)
    for y in range(164, 173):
        al, S = CAMADA[y]
        A[y - Y0, xl + 1:X1 + 1] = (jf[y, xl + 1:X1 + 1] - al * np.array(S)) / (1 - al); conhecido[y - Y0, xl + 1:X1 + 1] = True
    fonte = np.full(j.shape[1], "inpaint", object)
    if d == "1":
        d2 = np.array(Image.open(D2JP).convert("RGB")).astype(float); dx, dy = DESLOC_D1_D2
        for x in range(X0, X1 + 1):
            if not (0 <= x + dx < 480):
                continue
            # arte idêntica acima da faixa E coerente com a arte invertida logo acima (161–162) e logo abaixo (173) das letras
            coerente = all(np.abs(A[y - Y0, x] - d2[y + dy, x + dx]).max() <= 40 for y in (161, 162, 173))
            if x <= xj1 + 3 and coerente and np.abs(jf[135:158, x] - d2[135 + dy:158 + dy, x + dx]).max() <= 24:
                A[163 - Y0:173 - Y0, x] = d2[163 + dy:173 + dy, x + dx]; conhecido[163 - Y0:173 - Y0, x] = True; fonte[x] = "D2"
    # origem de cada pixel da arte no recorte (só diagnóstico): 0 = JP sem faixa (acima de 161) ou fora de X0–X1;
    # 1 = inversão exata da camada; 2 = outra textura original (D2); 3 = preenchimento (aproximação)
    origem = np.zeros(A.shape[:2], np.uint8)
    for y in (161, 162, 173):
        origem[y - Y0, X0:X1 + 1] = 1
    origem[164 - Y0:173 - Y0, xl + 1:X1 + 1] = 1
    for x in range(X0, X1 + 1):
        if fonte[x] == "D2":
            origem[163 - Y0:173 - Y0, x] = 2
    origem[~conhecido] = 3
    A_cru = A.copy()
    A8 = np.clip(np.round(A), 0, 255).astype(np.uint8)
    A_rec = cv2.inpaint(np.ascontiguousarray(A8[..., ::-1]), (~conhecido).astype(np.uint8), 3, cv2.INPAINT_TELEA)[..., ::-1].astype(float)
    A_rec[conhecido] = A[conhecido]
    # --- faixa recomposta por cima, nas linhas reconstruídas
    out = j.astype(float).copy()
    for y in Y_REC:
        al, S = CAMADA[y]; out[y, X0:X1 + 1, :3] = al * np.array(S) + (1 - al) * A_rec[y - Y0, X0:X1 + 1]
    # --- letras do EN (da versão inglesa CORRESPONDENTE ao disco): o fundo do EN nas linhas do texto não é liso (o EN deixou
    # parte da arte), então as letras são separadas pela COR, não por diferença de fundo:
    #   D2 — núcleo cinza (98,96,93) + contorno creme (251,239,229): letra = lum < 150 ou R−G < 30 (a faixa rosa tem R−G ≥ ~37
    #        mesmo sobre a arte escura, porque o rosa pesa 76 %);
    #   D1 — o EN do D1 desenhou as letras sem contorno, em rosa-escuro (121,79,95) com antisserrilhado: letra = lum < LIM_D1
    DIAG[d] = dict(A_rec=A_rec.copy(), A_cru=A_cru, origem=origem, Y0=Y0, X0=X0, X1=X1, coracao=(h0, h1), antes_letras=out.copy())
    letra = np.zeros(j.shape[:2], bool)
    sub = e[164:174, X0:X1 + 1, :3].astype(int); lum = sub.mean(-1); rg = sub[..., 0] - sub[..., 1]
    nucleo = ((lum < 150) | (rg < 30)) if d == "2" else (lum < LIM_D1)
    # + antisserrilhado: vizinho (8-conexo) de núcleo e mais escuro que o rosa do EN (lum < 200)
    viz = cv2.dilate(nucleo.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    letra[164:174, X0:X1 + 1] = nucleo | (viz & (lum < 200))
    letra[:, h0:h1 + 1] = False
    out[letra] = e[letra]
    regiao = np.zeros(j.shape[:2], bool); regiao[164:173, X0:X1 + 1] = True; regiao |= letra
    info = dict(coracao_x=[h0, h1], texto_jp_x=[xj0, xj1], texto_en_x=[xe0, xe1], regiao_x=[X0, X1], linhas_reconstruidas=[min(Y_REC), max(Y_REC)],
                colunas_arte_do_D2=int((fonte[X0:X1 + 1] == "D2").sum()), colunas_inpaint=int((fonte[X0:X1 + 1] == "inpaint").sum()),
                colunas_invertidas_apos_texto_jp=int(max(0, X1 - min(X1, xj1 + 3))), px_letra_EN=int(letra.sum()))
    return out, regiao, letra, info, A_rec, (Y0, X0, X1)


def paleta_final(out, j, fixos_mask):
    """cores das letras EN exatas + escolha ávida das demais; devolve a imagem mapeada"""
    o = np.round(out).astype(int)
    fix = np.unique(o[fixos_mask].reshape(-1, 4), axis=0)
    resto = o[~fixos_mask].reshape(-1, 4); cf, cnt = np.unique(resto, axis=0, return_counts=True)
    sb = set(map(tuple, fix)); livres = np.array([i for i, c in enumerate(cf) if tuple(c) not in sb])
    vagas = 256 - len(fix); C = cf[livres]; Cp = pre(C); w = cnt[livres].astype(float)
    cur = ((Cp[:, None] - pre(fix)[None]) ** 2).sum(2).min(1); esc = np.zeros(len(C), bool)
    for _ in range(min(vagas, len(C))):
        g = np.where(esc, -1, w * cur); k = int(g.argmax()); esc[k] = True
        cur = np.minimum(cur, ((Cp - Cp[k]) ** 2).sum(1)); cur[k] = 0
    final = np.vstack([fix, C[esc]])
    idx = ((pre(cf)[:, None] - pre(final)[None]) ** 2).sum(2).argmin(1); mapa = {tuple(c): final[i] for c, i in zip(cf, idx)}
    r = o.copy(); pos = np.where(~fixos_mask); r[pos] = np.array([mapa[tuple(c)] for c in o[pos]])
    transp = (j[..., 3] == 0) & (r[..., 3] == 0); sf = set(map(tuple, final))
    for y, x in zip(*np.where(transp)):
        if tuple(j[y, x]) in sf:
            r[y, x] = j[y, x]
    return r.astype(np.uint8), len(final)


def main():
    HIST.mkdir(parents=True, exist_ok=True); med = {}
    for d, nome, jp, en in ALVOS:
        j = np.array(Image.open(jp).convert("RGBA")).astype(int); e = np.array(Image.open(en).convert("RGBA")).astype(int)
        out, regiao, letra, info, A_rec, (Y0, X0, X1) = reconstruir(d, j, e)
        r, ncores = paleta_final(out, j, letra)
        sai = OUT / f"candidatas/d{d}/{nome}.png"
        hist = HIST / f"d{d}_{nome}_retangulo_EN_embacada.png"
        if sai.exists() and not hist.exists():
            shutil.copy2(sai, hist)
        Image.fromarray(r, "RGBA").save(sai)
        rr = r.astype(int); dif = np.abs(rr - j).max(-1)
        fora = dif.copy(); fora[regiao] = 0
        alvo_reg = np.round(out[regiao]).astype(int)
        info.update(dict(jp=str(jp.relative_to(ROOT)), en=str(en.relative_to(ROOT)), dimensoes=list(r.shape[:2][::-1]), cores=ncores,
                         letras_identicas_ao_EN=bool((rr[letra] == e[letra]).all()), px_letras_diferentes_do_EN=int((rr[letra] != e[letra]).any(-1).sum()),
                         regiao_px=int(regiao.sum()), regiao_erro_paleta_max=int(np.abs(rr[regiao] - alvo_reg).max()),
                         regiao_erro_paleta_medio=round(float(np.abs(rr[regiao] - alvo_reg).max(-1).mean()), 2),
                         fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()),
                         fora_dif_media=round(float(fora[fora > 0].mean()), 2) if (fora > 0).any() else 0,
                         alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all())))
        med[f"d{d}/{nome}"] = info; print(d, nome, json.dumps(info, ensure_ascii=False))
    json.dump(med, open(OUT / "candidatas/medidas_et_bg_camadas.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
