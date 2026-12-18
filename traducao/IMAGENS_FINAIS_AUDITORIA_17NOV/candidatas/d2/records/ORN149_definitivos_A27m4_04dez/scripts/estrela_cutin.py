"""Restaura a estrela dos cut-ins (CUT_PCUT03/04/05) a partir dos PRÓPRIOS pixels do original JP.

A estrela é regular (5 pontas): a parte escondida atrás do letreiro JP é preenchida com a parte visível
girada em múltiplos de 72° em torno do centro (centro ajustado por busca, minimizando a diferença entre a
estrela e ela mesma girada). Borda branca, cantos arredondados e cores vêm do original; a variação suave de
cor é compensada por um modelo linear (cor em função da posição). A sombra ↘ é refeita com deslocamento,
desfoque e opacidade medidos na sombra visível do original. Pixels conhecidos ficam exatamente como no JP.
"""
import numpy as np
from PIL import Image, ImageFilter


def _rot(arr, ang, c):
    """Gira um array (H,W[,C]) por ang graus em torno de c=(x,y) (bilinear)."""
    if arr.ndim == 2:
        im = Image.fromarray(arr.astype(np.float32), "F")
        return np.array(im.rotate(ang, Image.BILINEAR, center=c))
    return np.stack([_rot(arr[..., k], ang, c) for k in range(arr.shape[2])], -1)


def restaurar(a, texto, cor_estrela):
    """a = RGBA uint8 do JP; texto = máscara bool do letreiro JP (letras + contorno + sombra).
    -> (RGBA só com a estrela restaurada + sombra, máscara da estrela)"""
    H, W = a.shape[:2]
    f = a.astype(np.float32)
    rgb, al = f[..., :3], f[..., 3]
    lum = rgb.mean(2)
    conhecido = ~texto
    sombra = conhecido & (lum < 90) & (al > 0)
    corpo = conhecido & (al > 0) & ~sombra                  # amarelo/ciano + borda branca
    corpo_a = np.where(corpo, al, 0)
    # centro: centroide do corpo conhecido como ponto de partida; busca local
    ys, xs = np.where(corpo & (al > 200))
    c0 = (xs.mean(), ys.mean())
    melhor = None
    for dx in np.arange(-12, 12.5, 1.0):
        for dy in np.arange(-12, 12.5, 1.0):
            c = (c0[0] + dx, c0[1] + dy)
            erro, n = 0.0, 0
            for k in (1, 2):
                r = _rot(corpo_a, 72 * k, c)
                rk = _rot(conhecido.astype(np.float32), 72 * k, c) > 0.99
                ok = rk & conhecido
                erro += np.abs(r[ok] - corpo_a[ok]).sum()
                n += ok.sum()
            e = erro / max(n, 1)
            if melhor is None or e < melhor[0]:
                melhor = (e, c)
    _e, c = melhor
    # preenchimento: média das rotações cuja origem é conhecida
    alvo = texto
    soma = np.zeros((H, W, 4), np.float32)
    peso = np.zeros((H, W), np.float32)
    corpo_rgba = np.where(corpo[..., None], f, 0)
    # modelo linear de cor do corpo opaco (compensa o degradê ao girar)
    oy, ox = np.where(corpo & (al > 250) & (lum > 120) & (lum < 245))
    A = np.stack([ox, oy, np.ones_like(ox)], 1).astype(np.float32)
    coef = np.linalg.lstsq(A, f[oy, ox, :3], rcond=None)[0]
    gy, gx = np.mgrid[0:H, 0:W]
    modelo = np.stack([gx, gy, np.ones_like(gx)], -1).astype(np.float32) @ coef
    est = np.where(corpo[..., None], f, 0).astype(np.float32)
    fonte_ok = conhecido.copy()                      # pixels que já valem como origem
    falta = alvo.copy()
    for _passada in range(4):                        # passadas: o que foi restaurado vira origem na seguinte
        soma = np.zeros((H, W, 4), np.float32)
        peso = np.zeros((H, W), np.float32)
        for k in (1, 2, 3, 4):
            ang = 72 * k
            src = _rot(est, ang, c)
            srck = _rot(fonte_ok.astype(np.float32), ang, c) > 0.99
            srcmod = _rot(modelo, ang, c)
            cor = src[..., :3] + (modelo - srcmod) * (src[..., 3:4] / 255.0)
            ok = falta & srck
            soma[ok, :3] += cor[ok] * src[ok, 3:4]
            soma[ok, 3] += src[ok, 3]
            peso[ok] += 1
        tem = falta & (peso > 0)
        if not tem.any():
            break
        est[tem, 3] = soma[tem, 3] / peso[tem]
        est[tem, :3] = soma[tem, :3] / np.maximum(soma[tem, 3:4], 1e-3)
        fonte_ok |= tem
        falta &= ~tem
    # limpeza: alfa da estrela = fechamento morfológico (some pontos soltos e buracos de 1–2 px)
    m = Image.fromarray(est[..., 3].clip(0, 255).astype(np.uint8))
    aberto = np.array(m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))).astype(np.float32)
    fechado = np.array(Image.fromarray(aberto.astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
                       .filter(ImageFilter.MinFilter(3))).astype(np.float32)
    est[..., 3] = np.where(alvo, fechado, est[..., 3])
    # interior: silhueta da estrela com os buracos fechados (flood fill a partir da borda do quadro) e erodida
    # 3 px → cor do modelo do próprio corpo JP, alfa 255 (some o buraco do centro e restos claros do
    # contorno do letreiro antigo); a borda branca de 3 px continua com os pixels originais/restaurados
    sil = est[..., 3] > 128
    fundo = np.zeros_like(sil)
    pil = Image.fromarray((~sil * 255).astype(np.uint8)).copy()   # cópia: o floodfill não altera imagem que compartilha memória com o numpy
    from PIL import ImageDraw
    ImageDraw.floodfill(pil, (0, 0), 128)
    fundo = np.array(pil) == 128
    cheia = ~fundo
    interior = np.array(Image.fromarray((cheia * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7))) > 0
    est[interior, :3] = modelo[interior].clip(0, 255)
    est[interior, 3] = 255
    # borda branca refeita pela silhueta na área restaurada, com o perfil medido no JP (23/10: no PCUT04 a borda
    # saía falhada/mais fina na aresta de baixo do braço inferior direito e com um ponto ciano no vértice côncavo
    # da direita — apontado pelo Mike): distância ≤ 2 px = branco; 2–3 px = transição; depois, o corpo
    import cv2
    sil_u8 = (est[..., 3] > 128).astype(np.uint8)
    d = cv2.distanceTransform(sil_u8, cv2.DIST_L2, 5)
    perto_alvo = np.array(Image.fromarray((alvo * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    zona = perto_alvo & (sil_u8 > 0) & (d <= 3.5)          # inclui a franja de 2 px (sombra suave do letreiro JP)
    t = np.clip(d - 2.0, 0, 1)[..., None]                       # 0 = branco, 1 = corpo
    branco = np.array([255.0, 255.0, 255.0])
    est[zona, :3] = (branco * (1 - t) + modelo * t)[zona].clip(0, 255)
    # sombra suave do letreiro JP caída sobre a estrela, FORA da máscara do letreiro (pixels "conhecidos"): deixava
    # uma fileira de ciano mais escuro colada por dentro da borda branca, perto da junção com o texto (círculo do Mike,
    # 23/10, PCUT04) → no corpo perto do letreiro, o que for mais escuro que o modelo de cor do próprio corpo volta a ele
    perto9 = np.array(Image.fromarray((alvo * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(13))) > 0
    escuro = perto9 & (sil_u8 > 0) & (d > 3.0) & ~zona & (f[..., :3].mean(2) < modelo.mean(2) - 3) & (al > 250)
    est[escuro, :3] = modelo[escuro].clip(0, 255)
    est_m = est[..., 3] > 128
    # sombra: deslocamento/opacidade medidos na sombra visível do original
    sa = np.where(sombra, al, 0)
    corpo_full = est[..., 3]
    melhor = None
    for dx in range(0, 7):
        for dy in range(0, 7):
            desl = np.roll(np.roll(corpo_full, dy, 0), dx, 1)
            m = sombra
            if m.sum() < 20:
                continue
            esc = (desl[m] > 0).mean()
            if melhor is None or esc > melhor[0]:
                melhor = (esc, dx, dy)
    _, sdx, sdy = melhor if melhor else (0, 3, 3)
    alfa_s = float(np.percentile(sa[sombra], 90)) if sombra.any() else 120.0
    s_img = Image.fromarray(np.roll(np.roll(corpo_full, sdy, 0), sdx, 1).clip(0, 255).astype(np.uint8))
    s_img = s_img.filter(ImageFilter.GaussianBlur(2.0))
    s_al = np.array(s_img).astype(np.float32) * (alfa_s / 255.0)
    out = np.zeros((H, W, 4), np.float32)
    out[..., :3] = 8
    out[..., 3] = s_al
    # corpo por cima da sombra (alpha-over)
    ea = est[..., 3:4] / 255.0
    oa = out[..., 3:4] / 255.0
    na = ea + oa * (1 - ea)
    out[..., :3] = (est[..., :3] * ea + out[..., :3] * oa * (1 - ea)) / np.maximum(na, 1e-6)
    out[..., 3] = na[..., 0] * 255
    # onde é conhecido, fica o pixel original exato (estrela, borda e sombra do JP)
    fora_texto = conhecido & corpo & ~interior & ~zona & ~escuro   # a sombra é toda refeita (a do JP mistura a do letreiro antigo)
    out[fora_texto] = f[fora_texto]
    info = dict(centro=(round(c[0], 1), round(c[1], 1)), erro=round(float(_e), 2), sombra=(sdx, sdy, round(alfa_s)))
    return out.clip(0, 255).astype(np.uint8), est_m, info
