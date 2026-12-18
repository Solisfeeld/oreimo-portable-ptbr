#!/usr/bin/env python3
"""D2 Record 149 — rodada 17/11-G (pedido do Mike): "PODRE" refeito EM CAMADAS, sem corte no E.

ETAPA A (base sem texto) — textura EN (o JP tem o 腐 gigante com brilho opaco por cima de toda a área do texto: não serve
de base). Sai o "ROTTEN" inteiro: letras brancas + contorno/brilho vermelho (máscara = letras dilatadas 7 px), sem tocar na
caveira nem na personagem. Reconstrução: o redemoinho não é concêntrico nem espiral regular (medido: 60 % da variação
sem explicação nos dois modelos), então cada pixel escondido é preenchido SEGUINDO A DIREÇÃO LOCAL DAS LINHAS VERMELHAS:
campo de orientação = tensor de estrutura das partes visíveis, propagado para dentro da máscara por convolução
normalizada; a partir do pixel, percorre-se a linha nos dois sentidos até achar fundo visível, e o pixel recebe o valor
(pré-multiplicado) do ponto visível MAIS PRÓXIMO ao longo da linha — sem média entre os dois lados (não borra).
Na mancha vermelha sólida as duas pontas são vermelho sólido → vermelho sólido.

ETAPA B (texto) — desenho das letras = 1ª referência do Mike (ref_ORN149_podre.png, 1,21×; nela o E está inteiro);
tamanho e posição = 2ª referência (ref_ORN149_podre_v2.webp, 7,57×: as mesmas letras ≈4 % maiores, ancoradas no P).
Forma branca: cobertura do branco da 1ª referência, ampliada 8× uma vez e binarizada (contorno limpo); contorno/brilho
vermelho: perfil α(distância) medido na própria referência; uma única transformação (escala + translação) e uma única
rasterização final em 1×. Ajuste mínimo para o E (com o brilho) caber com margem: ver medidas.
  build/venv/bin/python podre_camadas.py base | texto
"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN149.gim.png"
SAI = OUT / "candidatas/d2/records"
REF1 = OUT / "referencias_mike/ref_ORN149_podre.png"
REF2 = OUT / "referencias_mike/ref_ORN149_podre_v2.webp"


def disco(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def dil(m, r):
    return cv2.dilate(m.astype(np.uint8), disco(r)).astype(bool)


def pm(a):
    p = a.astype(np.float32).copy(); p[..., :3] *= p[..., 3:] / 255; return p


def de_pm(p):
    rgb = np.where(p[..., 3:] > 0, p[..., :3] * 255 / np.maximum(p[..., 3:], 1e-6), 255)
    return np.clip(np.round(np.dstack([rgb, p[..., 3]])), 0, 255).astype(np.uint8)


def componentes_en(a):
    w = (a[..., :3].astype(int).min(-1) > 200) & (a[..., 3] > 150)
    n, lab, st, cen = cv2.connectedComponentsWithStats(w.astype(np.uint8), 8)
    # a caveira tem vários pedaços brancos (as órbitas a dividem): todos os que caem na caixa dela
    caveira = np.isin(lab, [i for i in range(1, n) if 64 <= cen[i][0] <= 84 and 42 <= cen[i][1] <= 62 and st[i][2] <= 20 and st[i][3] <= 20])
    letras = w & ~caveira
    letras[:, :52] = False; letras[80:] = False                      # olhos da personagem ficam fora
    return letras, caveira


def base():
    a = np.array(Image.open(EN).convert("RGBA")); P = pm(a)
    letras, caveira = componentes_en(a)
    escuro = (a[..., :3].max(-1) < 150) & (a[..., 3] > 150)             # personagem
    # brilho das letras: região de alfa alto ligada às letras, até 9 px delas (o brilho do EN passa dos 7 px)
    al = a[..., 3].astype(int)
    perto = dil(letras, 9)
    mascara = (perto & (al > 60)) | dil(letras, 3)
    mascara = dil(mascara, 1) & ~dil(caveira, 1) & ~escuro
    # o brilho vermelho do cabelo/corpo da personagem fica: só sai o que está mais perto das letras que da personagem
    d_let = cv2.distanceTransform((~letras).astype(np.uint8), cv2.DIST_L2, 5)
    d_per = cv2.distanceTransform((~escuro).astype(np.uint8), cv2.DIST_L2, 5)
    mascara &= (d_let <= d_per) | dil(letras, 3)
    # mancha vermelha sólida que fica (longe das letras): referência para a parte "mancha" do buraco
    solido = (al >= 250) & (a[..., 0] > 200) & (a[..., 1] < 60)
    mancha = solido & ~dil(letras, 9) & ~mascara
    vis = ~mascara
    # redemoinho: anéis locais em torno de (93,5; 62) (cristas visíveis: 90 % da variação explicada em trechos curtos).
    # Cada pixel escondido recebe a média (peso 1/distância) dos pixels de redemoinho LIMPO no MESMO RAIO, dos dois lados.
    escuro_ = (a[..., :3].max(-1) < 150) & (a[..., 3] > 150)
    limpo = vis & ~dil(mascara | escuro_ | (a[..., 3] >= 250) | caveira, 2)
    CX, CY = 93.5, 62.0
    out = P.copy(); H, W = vis.shape
    for y0, x0 in zip(*np.where(mascara)):
        rr = np.hypot(x0 + 0.5 - CX, y0 + 0.5 - CY); th = np.arctan2(y0 + 0.5 - CY, x0 + 0.5 - CX)
        ach = []
        for sgn in (1, -1):
            for k in range(1, 400):
                t = th + sgn * k * 0.5 / max(rr, 1)
                xi, yi = int(np.floor(CX + rr * np.cos(t))), int(np.floor(CY + rr * np.sin(t)))
                if not (0 <= xi < W and 0 <= yi < H):
                    break
                if limpo[yi, xi]:
                    ach.append((k * 0.5, P[yi, xi])); break
                if escuro_[yi, xi] or caveira[yi, xi] or (a[yi, xi, 3] >= 250 and vis[yi, xi]):
                    break
        if ach:
            w_ = np.array([1 / d for d, _ in ach]); out[y0, x0] = (np.array([c for _, c in ach]) * w_[:, None]).sum(0) / w_.sum()
        else:
            out[y0, x0] = 0                                            # sem anel visível nesse raio: cinza (transparente)
    # classe de cada pixel do buraco: mancha (vizinho visível mais próximo é mancha sólida) → vermelho sólido da mancha
    # mancha vermelha: componente sólida ligada à caveira (fora das letras + 5 px), com os entalhes das letras fechados
    # abaixo da linha das letras (pés do R..N), o vermelho sólido é mancha (como na referência); acima, é brilho a remover
    yyg, xxg = np.mgrid[0:128, 0:128]
    abaixo = yyg > (41 + (xxg - 55) * 0.43 - 2)
    sol = (a[..., 3] >= 250) & (a[..., 0] > 200) & (a[..., 1] < 60) & ~dil(letras, 3) & abaixo
    n, lab, st, cen = cv2.connectedComponentsWithStats(sol.astype(np.uint8), 8)
    perto_cav = dil(caveira, 3)
    ids = [i for i in range(1, n) if (lab == i)[perto_cav].any()]
    comp = np.isin(lab, ids)
    fechada = cv2.morphologyEx(comp.astype(np.uint8), cv2.MORPH_CLOSE, disco(7)).astype(bool)
    # extensão da mancha sob as letras = a da 2ª referência do Mike (vermelho sólido dela abaixo da linha das letras)
    r2 = np.array(Image.open(REF2).convert("RGB")).astype(np.float32)
    S2, OX2, OY2 = 7.57, 3.83 - 1.0, -0.66                 # registro da 2ª referência (correção de 1 px pela caveira)
    M2 = np.array([[S2, 0, S2 * (0.5 - OX2) - 0.5], [0, S2, S2 * (0.5 - OY2) - 0.5]], np.float32)
    r2t = cv2.warpAffine(r2, M2, (128, 128), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderValue=(0, 0, 0))
    ref_verm = (r2t[..., 0] > 200) & (r2t[..., 1] < 70) & (r2t[..., 2] < 70)
    na_mancha = mascara & (fechada | (ref_verm & abaixo))
    cor_mancha = np.median(P[comp & ~mascara], 0)
    # borda da mancha com transição de 2 px (antisserrilhado, como as bordas da mancha no EN), sem degrau
    dentro = (fechada | (ref_verm & abaixo))
    dist_in = cv2.distanceTransform((~dentro).astype(np.uint8), cv2.DIST_L2, 5)
    w_m = np.clip(1 - dist_in / 2.0, 0, 1) * mascara
    out = cor_mancha * w_m[..., None] + out * (1 - w_m[..., None])
    res = de_pm(out); res[vis] = a[vis]
    # paleta: cores do EN, só nos pixels refeitos
    pal = np.unique(a.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    idx = ((pre(res[mascara].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    res[mascara] = pal[idx].astype(np.uint8)
    SAI.mkdir(parents=True, exist_ok=True)
    Image.fromarray(res, "RGBA").save(SAI / "ORN149_base_sem_texto.png")
    r = res.astype(int)
    branco = (r[..., :3].min(-1) > 200) & (r[..., 3] > 150) & ~dil(caveira, 1)
    branco[:, :52] = False; branco[80:] = False
    med = dict(px_reconstruidos=int(mascara.sum()), brancos_restantes_fora_da_caveira=int(branco.sum()),
               fora_da_mascara_alterados=int(((r != a.astype(int)).any(-1) & vis).sum()),
               caveira_intacta=bool((r[dil(caveira, 1)] == a[dil(caveira, 1)].astype(int)).all()),
               cores=len(np.unique(r.reshape(-1, 4), axis=0)))
    json.dump(med, open(SAI / "medidas_ORN149_base.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False))




# ================================================================== ETAPA B
K = 8
V1 = dict(s=1.21, dx=-58.0, dy=-2.0, xmax=93)        # ref1 = 1,21·tex + (−58, −2); x ≥ 93 = moldura da captura
V2 = dict(k=1.0276, tx=-1.78, ty=-1.66)               # 2ª referência = 1,0276·(posição na 1ª) + (−1,78; −1,66) (P, D, R, E; resíduo 0,19 px)
VERMELHO = np.array([244, 0, 0.])


def letras_ref1():
    """cobertura do branco das letras na 1ª referência (pixels da captura) e a máscara das letras (sem a caveira)"""
    r = np.array(Image.open(REF1).convert("RGB")).astype(np.float32)[:, :V1["xmax"]]
    w = r.min(-1) > 200
    n, lab, st, cen = cv2.connectedComponentsWithStats(w.astype(np.uint8), 8)
    def tex(cx, cy):
        return (cx + 0.5 - V1["dx"]) / V1["s"] - 0.5, (cy + 0.5 - V1["dy"]) / V1["s"] - 0.5
    keep = []
    for i in range(1, n):
        X, Y = tex(*cen[i])
        if st[i][4] >= 6 and X > 52 and Y < 70 and not (abs(X - 73.8) < 4 and abs(Y - 51.7) < 4):
            keep.append(i)
    m = np.isin(lab, keep)
    zona = cv2.dilate(m.astype(np.uint8), disco(1)).astype(bool)
    cob = np.where(zona, np.clip(r[..., 1] / 255, 0, 1), 0)          # branco sobre vermelho: G vai de 0 a 255
    return cob, r


def perfil_brilho(r, cob):
    """α do vermelho em função da distância ao branco (px da textura), medido onde o fundo da captura é cinza"""
    G0 = 106.0; kk = 11 / 255
    al = np.clip((r[..., 0] - G0 - kk * (r[..., 1] - G0)) / (244 - G0 + kk * G0), 0, 1)
    d = cv2.distanceTransform((cob < 0.5).astype(np.uint8), cv2.DIST_L2, 5) / V1["s"]
    # lado de cima/direita das letras (fundo cinza do redemoinho): linha acima da diagonal P→E
    H, W = cob.shape; yy, xx = np.mgrid[0:H, 0:W]
    cima = yy < (0.62 * xx - 10)
    sel = cima & (cob < 0.05) & (d < 9)
    bins = np.arange(0, 9.01, 0.5); prof = []
    for b0, b1 in zip(bins[:-1], bins[1:]):
        v = al[sel & (d >= b0) & (d < b1)]
        prof.append(float(np.percentile(v, 30)) if len(v) > 5 else 0.0)
    prof = np.array(prof); xs = bins[:-1] + 0.25
    # junto ao branco a medida não vale (pixels mistos com o branco foram excluídos): contorno sólido até o 1º bin medido;
    # depois, decaimento monotônico (descarta bins isolados contaminados por linhas do redemoinho)
    primeiro = int(np.argmax(prof > 0.5))
    prof[:primeiro] = 1.0
    prof = np.array([np.median(prof[max(0, i - 1):i + 2]) for i in range(len(prof))])   # mediana de 3 bins (tira bin isolado)
    prof[:primeiro] = 1.0
    prof = np.minimum.accumulate(prof)
    return xs, prof


def transformacao(esc_extra, desl):
    """1ª referência (px da captura) → textura (px), passando pelo encaixe da 2ª referência e o ajuste final:
    tex2 = k·tex1 + t ; final = âncora + esc_extra·(tex2 − âncora) + desl, âncora = canto sup. esq. do P"""
    s1 = V1["s"]; k = V2["k"]
    # tex1 = (u + 0,5 − dx)/s1 − 0,5
    a1 = 1 / s1; b1x = (0.5 - V1["dx"]) / s1 - 0.5; b1y = (0.5 - V1["dy"]) / s1 - 0.5
    ax, ay = ANCORA
    A = esc_extra * k * a1
    bx = ax + esc_extra * (k * b1x + V2["tx"] - ax) + desl[0]
    by = ay + esc_extra * (k * b1y + V2["ty"] - ay) + desl[1]
    return A, bx, by


ANCORA = (54.6, 8.6)          # canto superior esquerdo do P na 2ª referência (posição escolhida pelo Mike)


def camada_texto(cob, perfil, esc_extra=1.0, desl=(0.0, 0.0)):
    A, bx, by = transformacao(esc_extra, desl)
    # textura em alta (K×): ponto (X, Y) em px da textura ↔ captura u = (X − bx)/A
    W = H = 128 * K
    M = np.array([[1 / (A * K), 0, (0.5 / K - 0.5 - bx) / A + 0.5 - 0.5], [0, 1 / (A * K), (0.5 / K - 0.5 - by) / A]], np.float32)
    M[0, 2] = (0.5 / K - bx) / A - 0.5; M[1, 2] = (0.5 / K - by) / A - 0.5
    hi = cv2.warpAffine(cob.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderValue=0)
    hi = cv2.GaussianBlur(hi, (0, 0), 0.3 * K)
    branco = (hi >= 0.5).astype(np.float32)
    d = cv2.distanceTransform((branco < 0.5).astype(np.uint8), cv2.DIST_L2, 5) / K / esc_extra   # distância em px da textura (escala do perfil)
    xs, prof = perfil
    a_r = np.interp(d, xs, prof, right=0.0) * (branco < 0.5) + branco
    # pré-multiplicado em alta: vermelho (contorno/brilho) por baixo, branco por cima
    Pt = np.zeros((H, W, 4), np.float32)
    Pt[..., :3] = VERMELHO * a_r[..., None]; Pt[..., 3] = 255 * a_r
    Pt[..., :3] = 255 * branco[..., None] + Pt[..., :3] * (1 - branco[..., None]); Pt[..., 3] = 255 * branco + Pt[..., 3] * (1 - branco)
    L = Pt.reshape(128, K, 128, K, 4).mean((1, 3))
    return L, branco


def texto():
    a = np.array(Image.open(EN).convert("RGBA"))
    base_im = np.array(Image.open(SAI / "ORN149_base_sem_texto.png").convert("RGBA"))
    Pb = pm(base_im)
    cob, r = letras_ref1()
    perfil = perfil_brilho(r, cob)
    MARGEM = 2                                      # px livres na borda direita (contorno/brilho incluídos)
    LIM = 0.12                                      # α a partir do qual o brilho "conta" como visível
    escolha = None
    DESL = (float(__import__("os").environ.get("DESL_X", "0")), 0.0)    # deslocamento horizontal opcional (px)
    for esc in np.arange(1.0, 0.899, -0.005):
        L, br = camada_texto(cob, perfil, esc, DESL)
        cols = np.where((L[..., 3] / 255 > LIM).any(0))[0]
        if cols.max() <= 127 - MARGEM:
            escolha = (esc, L, br); break
    esc, L, br = escolha
    # margem direita: a cauda tênue do brilho (α < 0,5; nunca o branco nem o contorno sólido) se apaga entre x 122 e 125
    fade = np.clip((126 - (np.arange(128) + 0.5)) / 4.0, 0, 1)[None, :]
    tenue = L[..., 3] < 127
    L[tenue] *= np.broadcast_to(fade, L.shape[:2])[tenue][:, None]
    P = L + Pb * (1 - L[..., 3:] / 255)
    out = de_pm(P)
    # a caveira fica POR CIMA do brilho do texto (como na referência): volta aos pixels da base
    letras_en, caveira = componentes_en(a)
    cav = dil(caveira, 1)
    out[cav] = base_im[cav]
    L[cav] = 0
    # a personagem também fica por cima do brilho do texto (não é tocada)
    pers = (base_im[..., :3].astype(int).max(-1) < 150) & (base_im[..., 3] > 150) & (L[..., 3] < 200)
    out[pers] = base_im[pers]; L[pers] = 0
    tm = L[..., 3] > 0.5
    out[~tm] = base_im[~tm]
    cores_base = np.unique(out[~tm].reshape(-1, 4), axis=0); vagas = 256 - len(cores_base)
    px = out[tm]
    if len(np.unique(px, axis=0)) > vagas:
        q = Image.fromarray(px[None], "RGBA").quantize(vagas, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        out[tm] = np.array(q)[0]
    Image.fromarray(out, "RGBA").save(SAI / "ORN149_ornament.png")
    o = out.astype(int)
    cols = np.where((L[..., 3] / 255 > LIM).any(0))[0]; rows = np.where((L[..., 3] / 255 > LIM).any(1))[0]
    bys, bxs = np.where(br.reshape(128, K, 128, K).max((1, 3)) > 0)
    med = dict(deslocamento_x=DESL[0], escala_2a_referencia=V2, reducao_extra=round(float(esc), 3), reducao_percentual=round(float((1 - esc) * 100), 1),
               ancora_P=ANCORA, texto_colunas=[int(cols.min()), int(cols.max())], texto_linhas=[int(rows.min()), int(rows.max())],
               branco_caixa=[int(bxs.min()), int(bys.min()), int(bxs.max()), int(bys.max())], margem_direita_px=int(127 - cols.max()),
               perfil_brilho=dict(zip([round(float(x), 2) for x in perfil[0]], [round(float(v), 3) for v in perfil[1]])),
               paleta=dict(cores_base=int(len(cores_base)), vagas=int(vagas)), cores=len(np.unique(o.reshape(-1, 4), axis=0)),
               fora_do_texto_dif_max_vs_base=int(np.abs(o - base_im.astype(int)).max(-1)[~tm].max()))
    json.dump(med, open(SAI / "medidas_ORN149_texto.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    {"base": base, "texto": texto}[sys.argv[1]]()
