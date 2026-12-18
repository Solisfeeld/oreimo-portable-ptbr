"""Ícones O.R.E. com texto → PT-BR (padrão de imagens do CLAUDE.md).

Cada palavra-chave O.R.E. tem até 3 imagens com a MESMA arte:
  * image_ornament/ORNk.gim   128×128 — ícone grande, limpo (Lista O.R.E.);
  * image_cutin/CUT_ORNk.gim  128×128 — o mesmo ícone + "Get!" (aviso ao obter a palavra-chave; + cópias por cena);
  * image_main/ORN(k-1).gim   64×48   — o ícone grande reduzido a 48×48 em (0,0) + barra de cor (canto da tela).
Conferido por casamento de imagem (erro médio 3,6–9 em 0–255, escala 48/128 exata). Então: traduz-se SÓ a versão
128 e as outras duas são derivadas dela — a pequena pelo delta da redução (pixel sem mudança = pixel JP intacto),
o CUT trocando apenas os pixels fora do "Get!" (máscara = onde o CUT JP difere do ícone JP). "Get!" fica (decisão
em imagens_qa.tsv). Ícone só pequeno: ORN99 (aviso da Fuga de emergência).

Decisões por ícone (função, composição, técnica) em traducao/disco1/sistema/imagens_qa.tsv.
"""
from dataclasses import replace
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import arte_texto as at
from arte_texto import Estilo

ROOT = Path(__file__).resolve().parents[1]
JP = ROOT / "build" / "imagens" / "jp"
FONTES = ROOT / "ferramentas" / "fontes"
at.FONTES.setdefault("pincel", FONTES / "knewave" / "Knewave-Regular.ttf")
at.FONTES.setdefault("pincel_fino", FONTES / "kaushanscript" / "KaushanScript-Regular.ttf")
at.FONTES.setdefault("condensada_pesada", FONTES / "anton" / "Anton-Regular.ttf")
at.FONTES.setdefault("ultracondensada", FONTES / "sixcaps" / "SixCaps.ttf")
BRANCO, PRETO = (255, 255, 255, 255), (0, 0, 0, 255)


def _png(nome):
    return Image.open(JP / nome).convert("RGBA")


def grande(k):
    return _png(f"image_ornament__ORN{k:02d}.gim.png")


def _pm(img):
    """RGBA → array pré-multiplicado (float)."""
    return np.array(img.convert("RGBa")).astype(float)


def _de_pm(p):
    al = p[..., 3:4]
    rgb = np.where(al > 0, p[..., :3] * 255 / np.maximum(al, 1e-6), 0)
    return np.clip(np.concatenate([rgb, al], -1) + 0.5, 0, 255).astype(np.uint8)


def pequeno(k, pt128, base=None):
    """image_main/ORN(k-1) (ou `base`): JP pequeno + (redução do PT − redução do JP), só onde a redução muda."""
    s = _png(f"image_main__ORN{(k - 1) if base is None else base:02d}.gim.png")
    jb = np.array(grande(k).convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    pb = np.array(pt128.convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    d = pb - jb
    ps = _pm(s)
    reg = ps[:48, :48] + d
    reg[..., 3] = np.clip(reg[..., 3], 0, 255)
    reg[..., :3] = np.clip(reg[..., :3], 0, reg[..., 3:4])
    muda = np.abs(d).max(-1) >= 2
    # onde a mudança é grande (texto removido/novo) usa a redução PT direto: o pequeno JP não é idêntico à redução
    # do grande (reamostragem própria), e o delta deixaria fantasmas dos traços JP
    forte = np.abs(d).max(-1) >= 8
    reg[forte] = pb[forte]
    ps[:48, :48][muda] = reg[muda]
    out = np.array(s)
    out[:48, :48][muda] = _de_pm(ps[:48, :48])[muda]
    return Image.fromarray(out, "RGBA")


_GET = None


def camada_get():
    """Alfa do "Get!" por pixel, estimado nos 64 pares (CUT_ORNk, ORNk): em pré-multiplicado
    CUT = G + (1−α)·ícone  →  por pixel, mínimos quadrados em (G, α) com os 64 fundos diferentes."""
    global _GET
    if _GET is None:
        C, B = [], []
        for k in range(1, 65):
            C.append(_pm(_png(f"image_cutin__CUT_ORN{k:02d}.gim.png")) / 255)
            B.append(_pm(grande(k)) / 255)
        C, B = np.array(C), np.array(B)
        n, H, W = C.shape[:3]
        A = np.zeros((n * 4, 4, H, W))
        y = np.zeros((n * 4, H, W))
        for i in range(n):
            for ch in range(3):
                A[i * 4 + ch, ch] = 1
                A[i * 4 + ch, 3] = -B[i, ..., ch]
                y[i * 4 + ch] = C[i, ..., ch] - B[i, ..., ch]
            A[i * 4 + 3, 3] = 1 - B[i, ..., 3]
            y[i * 4 + 3] = C[i, ..., 3] - B[i, ..., 3]
        AtA = np.einsum("kihw,kjhw->hwij", A, A) + np.eye(4) * 1e-6
        Aty = np.einsum("kihw,khw->hwi", A, y)
        _GET = np.clip(np.linalg.solve(AtA, Aty[..., None])[..., 3, 0], 0, 1)
    return _GET


def caixa_get(k):
    """Caixa (x0, y0, x1, y1) do "Get!" do CUT_ORNk JP — letra + contorno branco, sem a sombra. O "Get!" NÃO é o mesmo em
    todos os cut-ins: posição e largura variam com a arte (ex.: ORN47 mais estreito) → medido por ícone, onde o CUT
    difere do ícone (pré-multiplicado, > 40) e o pixel é verde ou branco."""
    c = np.array(_png(f"image_cutin__CUT_ORN{k:02d}.gim.png")).astype(int)
    d = np.abs(_pm(_png(f"image_cutin__CUT_ORN{k:02d}.gim.png")) - _pm(grande(k))).max(-1)
    rgb = c[..., :3]
    if COR_GET == "laranja":   # Disco 2: "Get!" laranja (R alto, B baixo)
        cor_ou_branco = ((rgb[..., 0] - rgb[..., 2] > 80) & (rgb[..., 0] > 150)) | (rgb.min(2) > 235)
    else:
        cor_ou_branco = ((rgb[..., 1] - rgb[..., 0] > 80) & (rgb[..., 1] > 150)) | (rgb.min(2) > 235)
    verde_branco = cor_ou_branco
    m = (d > 40) & verde_branco & (c[..., 3] > 150)
    m &= np.arange(128)[:, None] >= 60                       # o "Get!" fica sempre na metade de baixo
    ys, xs = np.where(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def _base_spline(t, nseg=6):
    """Base B-spline cúbica uniforme em t ∈ [0, 1] (nseg segmentos) → matriz [len(t), nseg + 3]."""
    t = np.clip(np.asarray(t, float), 0, 1) * nseg
    i = np.minimum(t.astype(int), nseg - 1)
    u = t - i
    b = np.stack([(1 - u) ** 3 / 6, (3 * u ** 3 - 6 * u ** 2 + 4) / 6, (-3 * u ** 3 + 3 * u ** 2 + 3 * u + 1) / 6, u ** 3 / 6], 1)
    M = np.zeros((len(t), nseg + 3))
    for j in range(4):
        M[np.arange(len(t)), i + j] = b[:, j]
    return M


def _resolver_perfil(mask, C, B, ytop, ybot, nseg=6, g0=None, peso=3.0):
    """Camada de cor uniforme na HORIZONTAL e suave na VERTICAL sobre arte conhecida: em pré-multiplicado
    C = G(y) + (1 − α(y))·B, com G e α como splines em y (topo → base da letra). Mínimos quadrados com todos os pixels
    da máscara (fundos diferentes) → função y ↦ (G[3], α)."""
    ys, xs = np.where(mask)
    if not len(ys):
        return None
    t = (ys - ytop) / max(1, ybot - ytop)
    M = _base_spline(t, nseg)
    nb = M.shape[1]
    Bp = B[ys, xs]
    Cp = C[ys, xs]
    linhas, rhs = [], []
    for ch in range(3):                                     # C_c − B_c = G_c(y) − α(y)·B_c
        L = np.zeros((len(ys), 4 * nb))
        L[:, ch * nb:(ch + 1) * nb] = M
        L[:, 3 * nb:] = -M * Bp[:, ch:ch + 1]
        linhas.append(L)
        rhs.append(Cp[:, ch] - Bp[:, ch])
    L = np.zeros((len(ys), 4 * nb))                          # C_a − B_a = α(y)·(1 − B_a)
    L[:, 3 * nb:] = M * (1 - Bp[:, 3:4])
    linhas.append(L)
    rhs.append(Cp[:, 3] - Bp[:, 3])
    reg = np.eye(4 * nb) * 1e-3                              # leve regularização (coeficientes fora dos dados)
    linhas.append(reg)
    rhs.append(np.zeros(4 * nb))
    if g0 is not None:
        # onde a arte por baixo é uniforme (ex.: o azul do ORN10) cor e transparência não se separam pelos dados:
        # prior fraco G_c ≈ α·g0_c (cor medida no topo da letra, onde α ≈ 1); as linhas com fundo variado decidem pelos dados
        Mr = _base_spline(np.linspace(0, 1, max(8, ybot - ytop)), nseg)
        for ch in range(3):
            L = np.zeros((len(Mr), 4 * nb))
            L[:, ch * nb:(ch + 1) * nb] = peso * Mr
            L[:, 3 * nb:] = -peso * g0[ch] * Mr
            linhas.append(L)
            rhs.append(np.zeros(len(Mr)))
    A = np.vstack(linhas)
    y_ = np.concatenate(rhs)
    u = np.linalg.lstsq(A, y_, rcond=None)[0].reshape(4, nb)

    def perfil(y):
        m = _base_spline([(y - ytop) / max(1, ybot - ytop)], nseg)[0]
        al = float(np.clip(u[3] @ m, 0, 1))
        G = np.clip(u[:3] @ m, 0, al)
        return G, al
    return perfil


def estilo_get(k, arte=None):
    """Mede o "Get!" do CUT_ORNk JP — cada cut-in tem o seu (posição, largura, verde, brilho, clareamento embaixo das
    letras, contorno, sombra). Sabendo a arte por baixo (o ícone JP), resolve a camada do "Get!":
      * miolo (letra verde, separada pela cor): cor + transparência em perfil vertical suave (degradê, brilho, o branco
        embaixo das letras nos "Get!" claros);
      * contorno: anel ao redor da letra, espessura medida (onde o branco some), cor + transparência pelo mesmo perfil;
      * sombra: preta, deslocada (dx, dy), suavizada (σ) e com intensidade medidas, só fora da letra + contorno."""
    import cv2
    C = _pm(_png(f"image_cutin__CUT_ORN{k:02d}.gim.png")) / 255
    B = _pm(arte if arte is not None else grande(k)) / 255
    x0, y0, x1, y1 = caixa_get(k)
    caixa = np.zeros((128, 128), bool)
    caixa[y0:y1, x0:x1] = True
    al_c = np.maximum(C[..., 3], 1e-6)
    rgb = C[..., :3] / al_c[..., None]
    if COR_GET == "laranja":   # Disco 2: miolo laranja do "Get!"
        verde = ((rgb[..., 0] - rgb[..., 2]) > 0.25) & (rgb[..., 0] > 0.6) & (rgb[..., 0] >= rgb[..., 1])
    else:
        verde = ((rgb[..., 1] - np.maximum(rgb[..., 0], rgb[..., 2])) > 0.06) & (rgb[..., 1] > 0.45)
    D = np.abs(C - B).max(-1) > 0.04
    miolo = caixa & verde & D & (C[..., 3] > 0.5)
    # remove pontos soltos (núcleo 3×3 em cruz: simétrico — um núcleo par desloca a máscara 1 px)
    miolo = cv2.morphologyEx(miolo.astype(np.uint8), cv2.MORPH_OPEN,
                             cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))).astype(bool)
    ys, xs = np.where(miolo)
    caixa_miolo = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    dist = cv2.distanceTransform((~miolo).astype(np.uint8), cv2.DIST_L2, 3)
    branco = (rgb.min(-1) > 0.80) & (C[..., 3] > 0.5)
    al_b = np.maximum(B[..., 3], 1e-6)
    arte_clara = (B[..., :3] / al_b[..., None]).min(-1) > 0.70   # onde a arte já é branca o anel não se distingue
    # espessura do contorno: comprimento das corridas brancas encostadas no verde (linhas e colunas, nos 2 sentidos),
    # descartando as que encostam em arte branca → mediana
    corridas = []
    lum_ = lambda P: P[..., 0] * 0.3 + P[..., 1] * 0.59 + P[..., 2] * 0.11
    # uma corrida vale se termina em arte não branca OU numa sombra (escura contra a arte) — sobre arte branca o fim do
    # contorno só se vê pela sombra (ORN64)
    fim_ok = ~arte_clara | (lum_(C) < lum_(B) - 0.2)
    for M_, Mb, Mc in ((miolo, branco, ~fim_ok), (miolo.T, branco.T, (~fim_ok).T)):
        for i in range(M_.shape[0]):
            for passo in (1, -1):
                lin, lb, lc = M_[i][::passo], Mb[i][::passo], Mc[i][::passo]
                j = 0
                while j < len(lin) - 1:
                    if lin[j] and not lin[j + 1] and lb[j + 1]:
                        n = 0
                        while j + 1 + n < len(lin) and lb[j + 1 + n] and not lin[j + 1 + n]:
                            n += 1
                        fim = j + 1 + n
                        if fim < len(lin) and not lc[fim] and not lin[fim] and n <= 6:
                            corridas.append(n)
                        j = fim
                    else:
                        j += 1
    # pouca medida confiável (arte quase toda branca em volta, ex. ORN64) → os 2 px do desenho padrão
    esp = float(np.median(corridas)) if len(corridas) >= 30 else 2.0
    forma = miolo | ((dist <= esp) & ~miolo)
    contorno = forma & ~miolo & branco
    # perfil medido só no interior da letra (a borda de 1 px mistura o verde com o branco do contorno)
    interior = cv2.erode(miolo.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    p0 = _resolver_perfil(interior, C, B, caixa_miolo[1], caixa_miolo[3])
    topo = [p0(y) for y in range(caixa_miolo[1], caixa_miolo[1] + 8)]
    g0 = np.mean([G / max(al, 1e-6) for G, al in topo if al > 0.85] or [G / max(al, 1e-6) for G, al in topo], 0)
    p_miolo = _resolver_perfil(interior, C, B, caixa_miolo[1], caixa_miolo[3], g0=g0)
    # contorno: branco OPACO em todos os 64 originais (α 255 medido) → camada sólida com a cor medida (resolver a
    # transparência sobre arte uniforme dava α falso e um contorno apagado/borrado, ex. ORN10)
    cor_cont = np.median(rgb[contorno & (C[..., 3] > 0.95)], 0) if (contorno & (C[..., 3] > 0.95)).any() else np.ones(3)
    p_cont = lambda y, _c=cor_cont: (np.clip(_c, 0, 1), 1.0)
    lum = lambda P: P[..., 0] * 0.3 + P[..., 1] * 0.59 + P[..., 2] * 0.11
    reg = np.zeros((128, 128), bool)
    reg[max(0, y0 - 2):min(128, y1 + 5), max(0, x0 - 2):min(128, x1 + 5)] = True
    # α da sombra medido: sobre arte opaca pela queda de luminância; sobre arte transparente/translúcida pelo canal alfa
    # (C_a = a + (1 − a)·B_a) — sem isso a sombra sobre fundo branco translúcido sumia (ORN64)
    opaca = B[..., 3] > 0.9
    valido = (opaca & (lum(B) > 0.12)) | ~opaca
    fora = reg & ~cv2.dilate(forma.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & valido
    a_lum = 1 - lum(C) / np.maximum(lum(B), 1e-6)
    a_alfa = (C[..., 3] - B[..., 3]) / np.maximum(1 - B[..., 3], 1e-6)
    a_med = np.clip(np.where(opaca, a_lum, a_alfa), 0, 1)
    melhor = None
    for dx in range(0, 5):
        for dy in range(0, 5):
            base = np.roll(np.roll(forma.astype(np.float32), dy, 0), dx, 1)
            for sg in (0.4, 0.7, 1.0, 1.4):
                m = cv2.GaussianBlur(base, (0, 0), sg) * (1 - forma)
                v, w = m[fora], a_med[fora]
                amp = float(np.clip((v * w).sum() / max((v * v).sum(), 1e-6), 0, 1))
                err = float(((amp * v - w) ** 2).sum())
                if melhor is None or err < melhor[0]:
                    melhor = (err, dx, dy, sg, amp)
    _, dx, dy, sg, amp = melhor
    return {"k": k, "caixa": (x0, y0, x1, y1), "caixa_miolo": caixa_miolo, "forma": forma, "miolo": miolo,
            "miolo_par": p_miolo, "contorno_par": p_cont, "sombra": (dx, dy, sg, amp), "espessura": esp}


def _compor_get(est, cobertura_letra, cobertura_forma, base_pm):
    """Aplica o estilo medido (sombra → contorno → miolo) sobre a arte (pré-multiplicada, 0–1) com as coberturas dadas
    (letra e letra+contorno, 0–1, em 128×128)."""
    import cv2
    dx, dy, sg, amp = est["sombra"]
    sombra = cv2.GaussianBlur(np.roll(np.roll(cobertura_forma.astype(np.float32), dy, 0), dx, 1), (0, 0), sg)
    sombra = amp * sombra * (1 - cobertura_forma)
    P = base_pm * (1 - sombra[..., None])
    P[..., 3] = base_pm[..., 3] * (1 - sombra) + sombra
    anel = np.clip(cobertura_forma - cobertura_letra, 0, 1)
    for camada, cob in (("contorno_par", anel), ("miolo_par", cobertura_letra)):
        perfil = est[camada]
        if perfil is None:
            continue
        for y in np.where(cob.max(1) > 0)[0]:
            G, al = perfil(y)
            c = cob[y][:, None]
            a = al * c
            P[y, :, :3] = G * c + (1 - a) * P[y, :, :3]
            P[y, :, 3:4] = a + (1 - a) * P[y, :, 3:4]
    return P


# "Get!" com desenho de letra próprio: escolhida a fonte cuja forma mais coincide com o "Get!" daquele ícone (IoU das letras
# esticadas para a mesma caixa) — ORN47: condensada pesada (Anton, engrossada) 0,85 × arredondada 0,60
FONTE_GET = {47: ("condensada_pesada", 4)}
COR_GET = "verde"   # cor do miolo do "Get!": "verde" (Disco 1) ou "laranja" (Disco 2; definido por disco2_imagens.py)


def camada_pegou(k, texto="Pegou!", arte=None):
    """"Get!" → "Pegou!" (decisão final do Mike, 25/10: só a 1ª maiúscula, como o "Get!"; MESMA altura total e MESMA largura do "Get!" de cada
    ícone; o estilo de cada "Get!" reproduzido — verde, brilho, degradê, o clareamento embaixo das letras quando existe,
    contorno, sombra, transparência). Fonte M PLUS Rounded Black (arredondada pesada como o "Get!"), esticada para a caixa
    do miolo do "Get!" daquele ícone; contorno com a espessura medida; tudo por estilo_get(k)."""
    import cv2
    est = estilo_get(k, arte)
    K = 4
    mx0, my0, mx1, my1 = est["caixa_miolo"]
    fonte, negrito = FONTE_GET.get(k, ("arred_preto", 0))
    # as massas das letras não podem se encostar (só o contorno branco se sobrepõe, como no "Get!" — Mike, 25/10): se
    # na caixa final as letras se tocam (menos de 7 peças: P e g o u + haste e ponto do "!"), abre o espaçamento aos
    # poucos, mantendo a mesma caixa (altura e largura)
    for espaco in range(0, 61, 4):
        _, mm = letreiro(1024, 400, texto, fonte, 160, espaco=espaco, negrito=negrito, cor=BRANCO)
        ys_, xs_ = np.where(mm > 0.5)
        mm = mm[ys_.min():ys_.max() + 1, xs_.min():xs_.max() + 1].astype(np.float32)
        mm = cv2.resize(mm, ((mx1 - mx0) * K, (my1 - my0) * K), interpolation=cv2.INTER_AREA)
        um = cv2.resize(mm, (mx1 - mx0, my1 - my0), interpolation=cv2.INTER_AREA) > 0.35
        if cv2.connectedComponents(um.astype(np.uint8), connectivity=8)[0] - 1 >= 7:
            break
    letra = np.zeros((128 * K, 128 * K), np.float32)
    letra[my0 * K:my1 * K, mx0 * K:mx1 * K] = mm
    dist = cv2.distanceTransform(((letra < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5)
    forma = np.maximum(np.clip(est["espessura"] * K - dist + 0.5, 0, 1), letra)
    reduz = lambda m: cv2.resize(m, (128, 128), interpolation=cv2.INTER_AREA)
    cob_letra, cob_forma = reduz(letra), reduz(forma)
    marcas = ROOT / "traducao" / "disco1" / "sistema" / "ref_mike" / f"pegou_ORN{k:02d}_marcas_mike_1x1.png"
    if marcas.exists():
        # edição do Mike (25/10): ele marcou em branco os miolos que a fonte condensada fechava (barriga do P, fenda e
        # barra do "e", miolos do g/o/u — no "Get!" desse ícone os miolos aparecem como fendas brancas). Nesses pixels a
        # letra vira contorno branco, com a cobertura de verde lida da cor dele (≈ 10–20 %): sai na paleta do ícone
        m = np.array(Image.open(marcas).convert("RGBA")).astype(np.float32)
        sel = m[..., 3] > 0
        cob_letra[sel] = np.clip((255 - m[..., 0][sel]) / (255 - 90), 0, 1)
        cob_forma[sel] = 1.0
    return est, cob_letra, cob_forma


def corte(k, base, arte=None):
    """image_cutin/CUT_ORNk = arte (a PT se o ícone foi traduzido; a limpa sem letreiro no NOVO; senão a JP) + "Pegou!"
    com o estilo do "Get!" daquele ícone (`arte` = a arte que fica sob o "Get!" no CUT JP, se não for o ícone JP)."""
    est, cob_letra, cob_forma = camada_pegou(k, arte=arte)
    P = _compor_get(est, cob_letra, cob_forma, _pm(base) / 255)
    im = Image.fromarray(_de_pm(P * 255), "RGBA")
    # textura P8: redução a 256 cores aqui com libimagequant (erro médio 2–5× menor que o Fast Octree do encoder nos
    # degradês do "Pegou!"; mesma decisão do os_icon)
    return im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")


def validar_estilo(k):
    """Reconstrói o "Get!" JP com o estilo medido (máscaras do próprio JP) sobre o ícone JP → erro médio/máx (0–255)
    na região do "Get!": mede se o modelo captura o acabamento daquele cut-in."""
    est = estilo_get(k)
    forma = est["forma"].astype(np.float32)
    letra = est["miolo"].astype(np.float32)
    P = _compor_get(est, letra, forma, _pm(grande(k)) / 255)
    C = _pm(_png(f"image_cutin__CUT_ORN{k:02d}.gim.png")) / 255
    x0, y0, x1, y1 = est["caixa"]
    d = np.abs(P - C)[max(0, y0 - 2):y1 + 5, max(0, x0 - 2):x1 + 5].max(-1) * 255
    return float(d.mean()), float(np.percentile(d, 99))


def escrever_ss(im, caixa, texto, est, ss=4, tam=None):
    """at.escrever com superamostragem (texto pequeno sem serrilhado); compõe sobre `im`."""
    W, H = im.size
    e = replace(est, tam_max=est.tam_max * ss, tam_min=est.tam_min * ss, espaco=est.espaco * ss,
                contornos=[(w * ss, c) for w, c in est.contornos],
                sombra=(est.sombra[0] * ss, est.sombra[1] * ss, est.sombra[2] * ss, est.sombra[3]) if est.sombra else None,
                brilho=(est.brilho[0] * ss, est.brilho[1], est.brilho[2]) if est.brilho else None)
    big = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    t = at.escrever(big, tuple(v * ss for v in caixa), texto, e, tam=tam * ss if tam else None)
    im.alpha_composite(big.convert("RGBa").resize((W, H), Image.LANCZOS).convert("RGBA"))
    return t / ss


def _mascara_texto(big, est, caixa, texto, ss=4, tam=None):
    """Máscara (float 0–1, tamanho de `big`) do preenchimento do texto, superamostrada."""
    W, H = big.size
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    escrever_ss(tmp, caixa, texto, replace(est, contornos=[], sombra=None, brilho=None, grad=None, cor=BRANCO), ss, tam)
    return np.array(tmp)[..., 3] / 255.0


def letreiro(W, H, texto, fonte, tam, espaco=0.0, negrito=0.0, grad=None, cor=BRANCO, contornos=(), ss=4,
             inclinacao=0.0):
    """Camada RGBA (W×H) + máscara do preenchimento de um letreiro de uma linha, superamostrado: a máscara pode ser
    engrossada (`negrito` px, dilatação circular na superamostragem — mesma forma, traço mais pesado), depois recebe
    o degradê vertical (`grad`, paradas) e os contornos [(largura, cor)] do mais externo ao mais interno."""
    import cv2
    big = Image.new("L", (W * ss, H * ss), 0)
    f = at._fonte(fonte, tam * ss)
    d = ImageDraw.Draw(big)
    x = 4 * ss
    for ch in texto:
        d.text((x, H * ss * 0.8), ch, font=f, fill=255, anchor="ls")
        x += f.getlength(ch) + espaco * ss
    if inclinacao:                                         # cisalhamento horizontal (x += k·(base − y))
        big = big.transform(big.size, Image.AFFINE, (1, inclinacao, -inclinacao * H * ss * 0.8, 0, 1, 0), Image.BICUBIC)
    m = np.array(big).astype(np.float32) / 255
    if negrito:                                            # negativo = afina o traço
        r = max(1, int(round(abs(negrito) * ss)))
        elem = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        m = cv2.dilate(m, elem) if negrito > 0 else cv2.erode(m, elem)
    camadas = []
    acum = sum(w for w, _ in contornos)
    for w, c in contornos:
        r = max(1, int(round(acum * ss)))
        camadas.append((cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))), c))
        acum -= w
    reduz = lambda a: np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)) / 255.0
    mm = reduz(m)
    # composição em PRÉ-MULTIPLICADO (cor·alfa) e conversão no fim: antes a cor de borda saía multiplicada pelo alfa
    # e gravada como cor pura → franja escura em volta das letras, que parecia contorno (23/10, "página"/aviso — Mike)
    pre = np.zeros((H, W, 3), float)
    alfa = np.zeros((H, W), float)
    for mk, c in camadas:
        k = reduz(mk) * c[3] / 255
        pre = pre * (1 - k[..., None]) + np.array(c[:3], float) * k[..., None]
        alfa = alfa * (1 - k) + k
    if grad:
        ys, xs = np.where(mm > 0.5)
        par = np.array([tuple(c)[:3] for c in grad], float)
        t = np.clip((np.arange(H) - ys.min()) / max(ys.max() - ys.min(), 1), 0, 1) * (len(par) - 1)
        i0 = np.clip(np.floor(t).astype(int), 0, len(par) - 2)
        fr = (t - i0)[:, None]
        linha = par[i0] * (1 - fr) + par[i0 + 1] * fr
        fill = linha[:, None, :] * np.ones((1, W, 1))
    else:
        fill = np.array(cor[:3], float)[None, None, :] * np.ones((H, W, 1))
    pre = pre * (1 - mm[..., None]) + fill * mm[..., None]
    alfa = alfa * (1 - mm) + mm
    out = np.zeros((H, W, 4), float)
    out[..., :3] = np.where(alfa[..., None] > 1e-6, pre / np.maximum(alfa[..., None], 1e-6), 0)
    out[..., 3] = alfa * 255
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGBA"), mm


def colocar_letreiro(im, camada, mm, cx, y_base, x0=None):
    """Compõe a camada deslocada para o preenchimento ficar centrado em cx (ou começar em x0) com a base em y_base."""
    ys, xs = np.where(mm > 0.5)
    dx = int(round((x0 - xs.min()) if x0 is not None else (cx - (xs.min() + xs.max()) / 2)))
    dy = int(round(y_base - ys.max()))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(camada, (dx, dy))
    im.alpha_composite(out)
    return (xs.min() + dx, ys.min() + dy, xs.max() + dx, ys.max() + dy)


def _colocar(im, desenhar, est_mascara, texto, tam, cx, y_base, ss=4):
    """Desenha (desenhar(camada, caixa, tam)) e desloca a camada para que o PREENCHIMENTO do texto (sem contornos)
    fique centrado em cx com a base em y_base — encaixe medido nas dimensões do letreiro JP."""
    W, H = im.size
    caixa = (0, 0, W, H)
    m = _mascara_texto(im, est_mascara, caixa, texto, ss, tam)
    ys, xs = np.where(m > 0.5)
    dx = int(round(cx - (xs.min() + xs.max()) / 2))
    dy = int(round(y_base - ys.max()))
    cam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    desenhar(cam, caixa, tam)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(cam, (dx, dy))
    im.alpha_composite(out)
    return (xs.min() + dx, ys.min() + dy, xs.max() + dx, ys.max() + dy)


# ===================================================================== ícones
def aviso_cuidado():
    """ORN99 (só 64×48): triângulo verde + 「WARNING!」 (inglês no JP; mostrado no canto da tela junto com o ícone
    SELECT durante a Fuga de emergência) → "CUIDADO!" — mesmo papel de placa de aviso, 8 letras como o original e
    sem acento (a faixa do letreiro tem 6 px de altura útil, encostada na base do triângulo). Letras verde-escuras,
    contorno verde vivo + borda verde-clara (amostrados), sobre transparência."""
    a = np.array(_png("image_main__ORN99.gim.png"))
    a[38:48, 0:48] = 0
    im = Image.fromarray(a, "RGBA")
    # como o JP: base do triângulo até y 37, 1 linha livre (38), letreiro y 39–47 (contorno 39 e 46–47, letras 40–45)
    # 23/10 (Mike): mesmo comprimento do "WARNING!" — letras do JP em x 3–44 (42 px) × y 40–45 (6 px): altura 6 e o
    # espaçamento entre letras ajustado até 42 px (sem esticar a letra), contorno verde vivo + borda clara como o JP
    cont = [(0.75, (160, 234, 110, 210)), (1, (84, 196, 18, 255))]
    for tam in range(6, 20):
        cam, mm = letreiro(64, 48, "CUIDADO!", "jp_black", tam, cor=(14, 34, 0, 255), contornos=cont, ss=6)
        ys_ = np.where((mm > 0.5).any(1))[0]
        if ys_.max() - ys_.min() + 1 >= 6:
            break
    esp = 0.0
    for _ in range(10):
        cam, mm = letreiro(64, 48, "CUIDADO!", "jp_black", tam, espaco=esp, cor=(14, 34, 0, 255), contornos=cont, ss=6)
        xs_ = np.where((mm > 0.5).any(0))[0]
        L = xs_.max() - xs_.min() + 1
        if abs(L - 42) <= 0.5:
            break
        esp += (42 - L) / 7
    colocar_letreiro(im, cam, mm, None, 45, x0=3)
    return im


def irmao(k=22):
    """「兄だろ？」 (palavra-chave 兄だろ？ = "Irmão mais velho da Kirino, não é?" — fala do pai): caligrafia a pincel,
    preta, em coluna à esquerda da silhueta vermelha. SÓ JP → "Irmão mais velho, não é?" a pincel (Knewave, OFL),
    em linhas curtas na mesma coluna, "?" grande. O 「？」 JP cobre o ombro da silhueta: a borda escondida é refeita pela reta ajustada
    aos trechos visíveis da borda (silhueta = vermelho liso)."""
    a = np.array(grande(k)).astype(int)
    H, W = a.shape[:2]
    rgb, al = a[..., :3], a[..., 3]
    verm = (rgb[..., 0] - rgb[..., 1] > 60) & (al > 0)
    texto = (al > 0) & ~verm
    # borda esquerda da silhueta, linha a linha, onde não há texto encostado
    ys, xs = [], []
    for y in range(H):
        r = np.where(verm[y])[0]
        if len(r) and r[0] > 0 and not texto[y, max(0, r[0] - 3):r[0]].any():
            ys.append(y); xs.append(r[0])
    ys, xs = np.array(ys), np.array(xs)
    out = a.copy()
    perto_texto = at.dilatar_mask(texto, 2)                # só se mexe na silhueta onde o texto encostava
    cor_v = np.array([255, 0, 0])
    al_v = 217                                    # silhueta: vermelho liso (255,0,0) com alfa 217 (moda no JP)
    for y in range(H):
        linha = texto[y] | verm[y]
        if not linha.any():
            continue
        # borda: interpolação local dos pontos visíveis mais próximos (acima e abaixo)
        viz = np.argsort(np.abs(ys - y))[:6]
        if len(viz) >= 2 and np.abs(ys[viz] - y).min() <= 25:
            c = np.polyfit(ys[viz], xs[viz], 1)
            xb = np.polyval(c, y)
        else:
            xb = W
        for x in np.where(texto[y])[0]:
            dentro = x - xb
            if dentro >= 0.5:
                out[y, x] = list(cor_v) + [al_v]
            elif dentro > -0.5:
                out[y, x] = list(cor_v) + [int(al_v * (dentro + 0.5))]
            else:
                out[y, x] = 0
        for x in np.where(verm[y] & (al[y] > 150) & perto_texto[y])[0]:   # vermelho escurecido pelo texto → liso
            out[y, x] = list(cor_v) + [al_v]
    im = Image.fromarray(out.astype(np.uint8), "RGBA")
    # 23/10 (revisão pedida pelo Mike): fala do pai ao Kyousuke, BKIR_0045A @43 「おまえは桐乃の【兄だろ？】」 — cobrança/
    # lembrete; 兄 = irmão MAIS VELHO (a palavra-chave no diálogo é 【Irmão mais velho da Kirino, não é?】). O ícone, como o
    # JP, omite 桐乃の: "Irmão / mais / velho, / não é" + "?".
    # 24/10 (referência do Mike): posições das palavras medidas na imagem dele (ícone ×3,18 a partir de (5,3)) — caixa de
    # cada palavra (com acentos) no ícone; cada uma desenhada a 4× na Knewave e ajustada à largura da caixa. O "?" é o
    # 「？」 DO PRÓPRIO JP (mesmo traço, tamanho e peso): cobertura de tinta extraída pixel a pixel e reaplicada na
    # posição ORIGINAL (2ª rodada: deslocado 6 px ele avançava sobre o ombro — "precisa respirar").
    # 24/10 (Mike, 3ª referência — hierarquia): "Irmão" MAIOR; "mais", "velho," e "não é" num MESMO corpo menor; margem
    # esquerda e linha de base de cada linha medidas na referência dele (ícone ×12,1): "Irmão" x 2,6 / base 27,0;
    # "mais" x 9,0 / 46,0; "velho," x 5,9 / 61,6; "não é" x 11,4 / 81,0. Corpos na Knewave que reproduzem as larguras
    # dela: "Irmão" 22,3; as outras três 17,2 (mediana: "mais" 18,5, "velho," 16,4, "não é" 17,2 → um corpo só, como
    # pedido). Folga ≥ 2 px até a silhueta: se faltar, a linha só desloca para a esquerda (o corpo não muda).
    linhas = (("Irmão", 2.6, 27.0, 22.3), ("mais", 9.0, 46.0, 17.2), ("velho,", 5.9, 61.6, 17.2), ("não é", 11.4, 81.0, 17.2))
    _vf = np.array(im).astype(int)
    verm_f = (_vf[..., 0] - _vf[..., 1] > 60) & (_vf[..., 3] > 100)    # (transparentes podem guardar RGB vermelho)
    lay4 = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))

    def folga_verm(cam, px, py):
        t4 = Image.new("RGBA", (W * 4, H * 4), (0, 0, 0, 0))
        t4.alpha_composite(cam, (max(px, 0), max(py, 0)), (max(-px, 0), max(-py, 0)))
        m1 = np.array(t4.resize((W, H), Image.LANCZOS))[..., 3] > 100
        g = []
        for y_ in np.where(m1.any(1))[0]:
            xr = np.where(verm_f[y_])[0]
            if len(xr):
                g.append(xr.min() - np.where(m1[y_])[0].max() - 1)
        return min(g) if g else 99

    for txt, x0_, base, corpo in linhas:
        cam, mm = letreiro(1024, 400, txt, "pincel", corpo * 4, cor=PRETO)
        ys_, xs_ = np.where(mm > 0.5)
        # linha de base = fundo das letras sem descendentes (a vírgula de "velho," desce abaixo dela)
        _c2, mm2 = letreiro(1024, 400, txt.rstrip(","), "pincel", corpo * 4, cor=PRETO)
        base_px = np.where((mm2 > 0.5).any(1))[0].max() + 1
        py = int(round(base * 4 - base_px))
        for _ in range(40):
            px = int(round(x0_ * 4 - xs_.min()))
            if folga_verm(cam, px, py) >= 2 or x0_ <= 1:
                break
            x0_ -= 0.5
        lay4.alpha_composite(cam, (max(px, 0), max(py, 0)), (max(-px, 0), max(-py, 0)))
    import cv2
    im.alpha_composite(lay4.resize((W, H), Image.LANCZOS))
    # 「？」 do JP: componentes escuros abaixo de y 86 (corpo x 14–44 × y 88–114 + ponto 23–31 × 117–125) e o
    # antisserrilhado em volta; tinta preta com cobertura c — sobre o vermelho: c = 1 − r/255; sobre o fundo
    # transparente: c = α·(1 − máx(rgb)/255)
    import cv2
    tinta_jp = (rgb[..., 0] - rgb[..., 1] < 60) & (al > 60)     # máscara estrita: aqui ろ e ？ ficam separados
    _, rot = cv2.connectedComponents(tinta_jp.astype(np.uint8))
    ids = [i for i in range(1, rot.max() + 1) if (rot == i).any() and np.where(rot == i)[0].min() >= 86]
    outros = at.dilatar_mask(tinta_jp & ~np.isin(rot, ids), 1)
    m_q = at.dilatar_mask(np.isin(rot, ids), 1) & ~outros
    sobre_verm = (a[..., 3] >= 200) & (rgb[..., 0] - np.maximum(rgb[..., 1], rgb[..., 2]) > 30)
    c = np.where(sobre_verm, 1 - rgb[..., 0] / 255.0, al / 255.0 * (1 - rgb.max(2) / 255.0))
    c = np.clip(c, 0, 1) * m_q
    dxq, dyq = 0, 0                                       # 「？」 na posição original do JP (respira como no original)
    c = np.roll(np.roll(c, dyq, 0), dxq, 1)
    q = np.zeros((H, W, 4), np.uint8)
    q[..., 3] = np.clip(c * 255 + 0.5, 0, 255).astype(np.uint8)
    im.alpha_composite(Image.fromarray(q, "RGBA"))
    return im


def vitoria(k=8, fonte="ultracondensada", tam=36, espaco=1.4, negrito=0.9):
    """「勝率UP!」 (palavra-chave 勝率は高い方がいい = "Quanto mais chance de vencer, melhor"): letreiro único JP+inglês
    (勝率 + UP + seta). PEÇA ÚNICA → "VITÓRIA UP!": só 「勝率」 (= chance de vencer) vira "VITÓRIA", no mesmo
    degradê vertical (amostrado linha a linha nas letras JP) e contorno branco; "UP", "!" e a seta ficam
    (o próprio JP mistura japonês e inglês; "up" é corrente no português de jogos). Anton (gótica condensada pesada,
    OFL): altura e peso de 「勝率」 e o mesmo encosto no "UP" (23/10: na Barlow a palavra ficava baixa e solta — Mike)."""
    a = np.array(grande(k))
    rgb = a[..., :3].astype(int)
    reg = np.zeros(a.shape[:2], bool)
    reg[10:51, 0:74] = True                       # 勝率 + contorno (y 17–50); o contorno do "UP" começa em 51
    # seta (amarelo/laranja/marrom + o contorno branco colado a ela) fica; o resto da região é o letreiro 勝率
    import cv2
    cor_seta = (rgb[..., 0] > 120) & (rgb[..., 2] < 110) & (rgb[..., 0] - rgb[..., 2] > 80) & (a[..., 3] > 0)
    n_c, rot = cv2.connectedComponents(cor_seta.astype(np.uint8))
    da_seta = [i for i in range(1, n_c) if (np.where(rot == i)[1] >= 75).any()]   # o topo magenta de 勝 não conta
    seta = at.dilatar_mask(np.isin(rot, da_seta), 3)
    letra = reg & ~seta & (a[..., 3] == 255) & (rgb.min(2) < 200)
    # degradê das letras JP (magenta → azul): mediana de cada linha
    ys = [y for y in range(10, 49) if letra[y].sum() >= 4]
    paradas = [tuple(int(v) for v in np.median(rgb[y][letra[y]], 0)) + (255,) for y in ys]
    paradas = paradas[::max(1, len(paradas) // 10)]
    a[reg & ~seta & (a[..., 3] > 0)] = 0
    im = Image.fromarray(a, "RGBA")
    # encaixe medido no JP: preenchimento de 「勝率」 x 7–68 (62 px), maiúsculas de ~29 px, base em y 47 (o contorno
    # encosta no do "UP"). 7 letras na largura de 2 kanji SEM espremer nem sobrepor → gótica ultracondensada (Six Caps,
    # OFL) com o traço engrossado ~0,9 px (dilatação na superamostragem) até o peso dos kanji; maiúsculas na altura
    # deles, espaçamento positivo até ~62 px, mesma base (23/10: Barlow baixa/solta; Anton sobreposta — Mike).
    cam, mm = letreiro(128, 128, "VITÓRIA", fonte, tam, espaco=espaco, negrito=negrito, grad=paradas,
                       contornos=[(1, (255, 255, 255, 150)), (2, BRANCO)])
    bb = colocar_letreiro(im, cam, mm, 37.5, 47)
    print("VITÓRIA preenchimento:", bb)
    return im


def _chanfrado(im, caixa, texto, fonte, escuro, claro, contornos, ss=4, tam=None, inclinacao=0.0, mascara=None):
    """Letreiro com traço "chanfrado" como os do JP: núcleo escuro + realce claro na borda de cima/esquerda de cada
    traço (máscara − máscara deslocada ↘), depois os contornos. Superamostrado."""
    W, H = im.size
    m = mascara if mascara is not None else _mascara_texto(im, Estilo(fonte, 60, tam_min=6, inclinacao=inclinacao), caixa,
                                                           texto, ss, tam)
    import cv2
    desl = np.zeros_like(m)
    desl[1:, 1:] = m[:-1, :-1]
    realce = np.clip(m - desl, 0, 1) * 0.75
    cam = np.zeros((H, W, 4), float)
    acum = sum(w for w, _ in contornos)
    # 23/10 (Mike: borda branca do TORNEIO mais fina, sutil): contornos com largura REAL em px, cobertura fracionária pela
    # distância à borda do traço (antes: dilatação por raio inteiro round(2·largura), que dava ~3 px de branco p/ "1,3")
    dist = cv2.distanceTransform(((m < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5) - 0.5
    for w, cor in contornos:                       # do mais externo ao mais interno
        md = np.maximum(np.clip(acum - dist + 0.5, 0, 1), m)
        a_ = md * cor[3] / 255
        cam[..., :3] = cam[..., :3] * (1 - a_[..., None]) + np.array(cor[:3]) * a_[..., None]
        cam[..., 3] = np.maximum(cam[..., 3], a_ * 255)
        acum -= w
    cor_f = np.array(escuro, float) * (1 - realce[..., None]) + np.array(claro, float) * realce[..., None]
    cam[..., :3] = cam[..., :3] * (1 - m[..., None]) + cor_f * m[..., None]
    cam[..., 3] = np.maximum(cam[..., 3], m * 255)
    im.alpha_composite(Image.fromarray(np.clip(cam, 0, 255).astype(np.uint8), "RGBA"))


def torneio(k=1):
    """「シスカリプス」 logotipo (nome do jogo fictício — fica) + 「ゲーム大会」 (= torneio): BILÍNGUE/camadas distintas →
    só a linha 「ゲーム大会」 vira "TORNEIO". O JP é caligrafia a pincel (traço grosso/fino, pontas afiladas, leve
    inclinação), 18 px de altura (y 85–102), traço chanfrado (núcleo azul (3,112,189) + realce (120,185,228) em cima/à
    esquerda), contorno branco ~1 px e borda escura ~1 px → Kaushan Script (pincel, OFL) com o mesmo acabamento
    (23/10: a 1ª versão em arredondada geométrica perdeu a identidade do logotipo — apontado pelo Mike)."""
    a = np.array(grande(k))
    reg = np.zeros(a.shape[:2], bool)
    reg[83:112, 10:120] = True
    a[reg] = 0                                   # abaixo do "siscalypse" (termina em y≈82) só há o letreiro
    im = Image.fromarray(a, "RGBA")
    # a Kaushan é itálica (~12°); o letreiro JP é quase vertical → cisalhamento contrário. Encaixe medido: preenchimento
    # de 「ゲーム大会」 x 20–110 (91 px) × y 85–102 (18 px), mesmo centro e mesma base. 23/10 (Mike: peso e contorno do
    # JP): traço engrossado ~0,5 px (dilatação na superamostragem), respiro entre letras para cada uma ter o próprio
    # contorno (com 1,8 px as letras se fundiam numa placa), contorno branco ~1,3 px + borda escura.
    tam_t = 22
    for _ in range(6):
        _cam, mm_t = letreiro(128, 128, "TORNEIO", "pincel_fino", tam_t, negrito=0.5, inclinacao=-0.16, espaco=1.4)
        xs_t = np.where((mm_t > 0.5).any(0))[0]
        if xs_t.max() - xs_t.min() + 1 <= 92:
            break
        tam_t -= 0.5
    ys_t = np.where((mm_t > 0.5).any(1))[0]
    dx_t = int(round(65 - (xs_t.min() + xs_t.max()) / 2))
    dy_t = int(round(102 - ys_t.max()))
    mm_t = np.roll(np.roll(mm_t, dy_t, 0), dx_t, 1)
    _chanfrado(im, None, "TORNEIO", "pincel_fino", (3, 112, 189), (120, 185, 228),
               [(1.8, (15, 15, 40, 255)), (1.5, BRANCO)], mascara=mm_t)   # px reais; branco era ~2,5 px — Mike escolheu 1,5 entre 2,5/2,0/1,5
    ys_t, xs_t = np.where(mm_t > 0.5)
    bb = (xs_t.min(), ys_t.min(), xs_t.max(), ys_t.max())
    print("TORNEIO preenchimento:", bb)
    return im


def novo(k=29, k_foto=28, so_base=False):
    """「NEW」 (palavra-chave 新しい自分 = "Um novo eu"): letreiro 3D (face branca com halo, extrusão amarela em faixas
    rumo a um ponto de fuga abaixo) sobre a Kirino. Inglês no JP, mesmo caso do selo NEW → "NOVO" (como sg_new/al_new).
    Fundo sob o letreiro: a mesma arte da Kirino aparece limpa no ORN28 (foto emoldurada) e no ORN23 (na nuvem) —
    copiada de lá (_reconstruir); inpaint só nas sobras (linhas de baixo, sob a extrusão)."""
    a = np.array(grande(k))
    f = np.array(grande(k_foto))
    rgb = a[..., :3].astype(int)
    letreiro = np.zeros(a.shape[:2], bool)
    letreiro[86:128, 22:108] = True
    amarelo_ou_branco = ((rgb[..., 2] < 0.45 * rgb[..., 0]) & (np.abs(rgb[..., 0] - rgb[..., 1]) < 45) &
                         (rgb[..., 0] > 60)) | ((rgb.min(2) > 235) & (rgb.max(2) - rgb.min(2) < 12)) | \
        ((np.abs(rgb[..., 0] - rgb[..., 1]) < 0.15 * rgb[..., 0] + 6) & (rgb[..., 2] < 0.4 * rgb[..., 0]) &
         (rgb[..., 0] > 15) & (rgb[..., 0] <= 60))                     # mesma máscara de _mascara_new
    # branco = branco NEUTRO (máx − mín < 12): o rosa-claro da manga (255,229,247) também tem mín > 235 e era apagado e
    # "reconstruído" por interpolação horizontal → faixa escura horizontal na axila direita (Mike, 23/10)
    # letreiro é opaco: os raios do fundo têm a mesma cor amarela (255,243,94) com α ≈ 2–60 e entravam na máscara
    m = letreiro & amarelo_ou_branco & (a[..., 3] > 128)
    m = at.dilatar_mask(m, 1) & letreiro
    a, falta = _reconstruir(a, m, ("28", "23"), destino="29")
    # 3ª fonte: o próprio ORN28 já sem o carimbo (reconstruído em carimbo(); dentro do disco)
    limpo28, disco = carimbo(so_limpar=True)
    f28 = np.array(grande(k_foto))
    fundo_foto = (f28[..., 3] < 240) | ((f28[..., :3].min(2) > 228) & (f28[..., :3].max(2) - f28[..., :3].min(2) < 12))
    # onde o ORN28 tem o fundo BRANCO translúcido da foto (α≈228), a cópia trazia esse branco para o ORN29 (mancha
    # reta acima do último "O") → esses pixels voltam a faltar e saem pelos raios do próprio ORN29 (abaixo)
    falta |= m & fundo_foto
    yy_, xx_ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    sel = falta & (np.hypot(xx_ - 97, yy_ - 96.5) < 18.5) & ~fundo_foto & (limpo28[..., 3] >= 240)   # longe do aro; sem fundo de foto
    a[sel] = limpo28[sel]
    falta &= ~sel
    # fundo (onde o ORN28 tem o fundo da foto): raios do próprio ORN29 pela reta radial
    bg = falta & (fundo_foto | ((np.hypot(xx_ - 97, yy_ - 96.5) < 18.5) & (limpo28[..., 3] < 240)))
    if bg.any():
        f29 = np.array(grande(k))
        # raios verdadeiros têm α ≤ ~60; o halo branco do "W" (α 217–240) fica fora da caixa da máscara (x ≥ 108) e era
        # copiado para dentro pela reta radial → mancha branca reta acima do último "O"
        ok_bg = (f29[..., 3] < 120) & ~_mascara_new(f29)
        a[bg] = _raios(f29, bg, ok_bg)[bg]
        falta &= ~bg
    # últimas linhas (y ≥ 110: barra azul-marinho e manga, sem fonte em nenhuma cópia): interpolação HORIZONTAL linha a
    # linha entre os pixels válidos de cada lado — continua a faixa quase horizontal da barra com nitidez (o inpaint
    # borrava abaixo do "N" e do "O" — Mike)
    for y_ in range(110, a.shape[0]):
        lin = falta[y_]
        if not lin.any():
            continue
        xs_ok = np.where(~lin & (a[y_, :, 3] > 0))[0]
        for x_ in np.where(lin)[0]:
            esq = xs_ok[xs_ok < x_]
            dir_ = xs_ok[xs_ok > x_]
            if len(esq) and len(dir_):
                x0_, x1_ = esq.max(), dir_.min()
                t = (x_ - x0_) / (x1_ - x0_)
                a[y_, x_] = np.clip(a[y_, x0_].astype(float) * (1 - t) + a[y_, x1_].astype(float) * t + 0.5, 0, 255).astype(np.uint8)
                falta[y_, x_] = False
    if falta.any():
        a = at.remover(a, falta, raio=2)
    print("NOVO: pixels sem fonte limpa (inpaint):", int(falta.sum()))
    im = Image.fromarray(a, "RGBA")
    if so_base:                     # arte limpa, sem letreiro: base do cut-in (o CUT_ORN29 JP não tem o NEW)
        return im
    # NOVO em 3D: face (Noto Sans JP Black) + extrusão em direção a V
    W, H = im.size
    ss = 4
    face = _mascara_texto(im, Estilo("jp_black", 32, tam_min=10), (16, 88, 112, 113), "NOVO", ss)
    # medido no JP (ORN29): face branca pura y 90–114; extrusão em degradê contínuo que escurece ~20 por px de
    # profundidade — coluna central: (236,222,25) → (215,202,29) → (194,183,27) → … → (54,50,10) → (34,31,7), y 116–126 —
    # e desce até a borda de baixo num leque que converge para o centro (y 116: x 28–98; y 121: x 39–88; y 124: x 46–82).
    # 23/10 (Mike, traços na imagem): a base do NOVO tem de descer até embaixo, convergindo ao centro como no NEW (a
    # versão anterior parava em y≈122 e deixava a manga rosa entre os "dedos"), sem escuro invadindo manga/axila.
    # → ponto de fuga baixo e profundidade longa (todos os dedos chegam à borda); cor pela profundidade REAL em px, com a
    # rampa do JP; abaixo da face (y ≥ 115) a extrusão fica dentro do leque que o letreiro JP ocupava (fora dele a arte
    # original da Kirino — manga, axila — é a do JP, intocada).
    V = np.array([64.0, 150.0])
    cam = np.zeros((H, W, 4), float)
    n = 96
    prof = 0.8
    rampa = np.array([(236, 222, 25), (215, 202, 29), (194, 183, 27), (176, 165, 24), (156, 145, 22), (136, 127, 20),
                      (115, 107, 17), (95, 89, 14), (73, 69, 11), (54, 50, 10), (34, 31, 7)], float)
    f29 = np.array(grande(k))
    r29 = f29[..., :3].astype(int)
    leque = ((r29[..., 2] < 0.45 * r29[..., 0]) & (np.abs(r29[..., 0] - r29[..., 1]) < 45) & (r29[..., 0] > 60)) | \
        ((np.abs(r29[..., 0] - r29[..., 1]) < 0.15 * r29[..., 0] + 6) & (r29[..., 2] < 0.4 * r29[..., 0]) &
         (r29[..., 0] > 15) & (r29[..., 0] <= 60)) | ((r29.min(2) > 235) & (r29.max(2) - r29.min(2) < 12))
    leque &= letreiro
    import cv2
    _, rot = cv2.connectedComponents((leque & (np.arange(H)[:, None] >= 115)).astype(np.uint8))
    rot_base = np.unique(rot[116, 40:90])
    leque = np.isin(rot, rot_base[rot_base > 0]) | (np.arange(H)[:, None] < 115)   # só o leque ligado à base
    leque = at.dilatar_mask(leque, 1) | (np.arange(H)[:, None] < 115)
    # sombreamento por parede, como no NEW: paredes LATERAIS (de bordas quase verticais da face) ficam amarelo vivo ao
    # longo de todo o comprimento; paredes de BAIXO (bordas horizontais) escurecem ~20/px até o oliva quase preto
    fb = cv2.GaussianBlur(face.astype(np.float32), (0, 0), 1.0)
    gy_f, gx_f = np.gradient(fb)
    lateral = np.abs(gx_f) / (np.abs(gx_f) + np.abs(gy_f) + 1e-6)
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    # cobertura da extrusão só pela face SÓLIDA: a franja semitransparente (antisserrilhado) também se projetava e
    # deixava uma fileira amarelo-clara na borda esquerda e no topo do "N" (pixels escapando — Mike, 23/10)
    face_s = (face > 0.5).astype(float)
    # à esquerda, como no NEW e nos traços do Mike: abaixo da face a extrusão começa no canto inferior esquerdo do "N"
    # e desce em diagonal até o centro de baixo (reta do canto (x0, 112,5) ao leque JP em (50, 126)); sob a perna
    # esquerda aparece a manga, não uma "laje" amarela
    ys_f, xs_f = np.where(face_s > 0)
    x0_n = xs_f[ys_f == ys_f.max()].min()
    lim_esq = x0_n + (yy - 112.5) * (50 - x0_n) / (126 - 112.5)
    leque = leque & ~((yy >= 112) & (xx < lim_esq))
    for i in range(n, 0, -1):
        t = i / n
        s_ = 1 - prof * t
        sx = V[0] + (xx - V[0]) / s_
        sy = V[1] + (yy - V[1]) / s_
        xi = np.clip(np.round(sx).astype(int), 0, W - 1)
        yi = np.clip(np.round(sy).astype(int), 0, H - 1)
        dentro_q = ((sx >= 0) & (sx < W) & (sy >= 0) & (sy < H)) * leque
        mk = face[yi, xi] * dentro_q                  # cor: como antes (a franja clareia as paredes, como no NEW)
        mk_s = face_s[yi, xi] * dentro_q              # cobertura: só a face sólida (a franja sozinha não cria pixel)
        prof_px = np.hypot(sx - xx, sy - yy)                       # distância até o ponto da face que se projeta aqui
        pos = np.clip((prof_px - 1) * (1 - 0.7 * lateral[yi, xi] ** 2), 0, len(rampa) - 1)
        j = np.minimum(pos.astype(int), len(rampa) - 2)
        fr = (pos - j)[..., None]
        cor = rampa[j] * (1 - fr) + rampa[j + 1] * fr
        sel = mk > 0
        cam[sel, :3] = cor[sel]
        cam[sel, 3] = np.maximum(cam[sel, 3], mk_s[sel] * 255)
    # o eixo central (x≈64) cai no vão entre "O" e "V": nenhum ponto da face se projeta ali e sobrava um fio da roupa no
    # meio do leque → fecha buracos horizontais de até 3 px na extrusão com a média dos vizinhos da linha
    for y_ in range(105, H):
        cob = cam[y_, :, 3] > 127
        for x_ in np.where(~cob)[0]:
            esq = np.where(cob[max(0, x_ - 3):x_])[0]
            dir_ = np.where(cob[x_ + 1:x_ + 4])[0]
            if len(esq) and len(dir_) and leque[y_, x_]:
                xe, xd = x_ - 3 + esq.max() if x_ >= 3 else esq.max(), x_ + 1 + dir_.min()
                tt = (x_ - xe) / (xd - xe)
                cam[y_, x_] = cam[y_, xe] * (1 - tt) + cam[y_, xd] * tt
    # pixels internos do leque com alfa parcial (antisserrilhado da face projetado) deixavam a roupa aparecer em
    # pontinhos numa diagonal → opacos; só a borda externa do leque mantém o antisserrilhado
    tem = cam[..., 3] > 0
    interno = tem.copy()
    interno[1:] &= tem[:-1]; interno[:-1] &= tem[1:]; interno[:, 1:] &= tem[:, :-1]; interno[:, :-1] &= tem[:, 1:]
    # só ABAIXO da face (y ≥ 113): acima, a franja quase transparente da face também tem alfa > 0 e virava pixels
    # amarelos opacos escapando à esquerda do "N" e à direita do último "O" (círculos do Mike, 23/10)
    cam[interno & (np.arange(H)[:, None] >= 113), 3] = 255
    # fitas finas de extrusão vistas pelos vãos das letras (ex.: vão superior direito do "N", 1 px ao longo do traço
    # diagonal): no NEW são amarelo vivo; aqui algumas saíam oliva escuro (pixels soltos — Mike) → até 4 vizinhos
    # cobertos no 3×3, na área das letras (y < 112), recebem o amarelo do início da rampa
    cobre = (cam[..., 3] > 127).astype(np.float32)
    vizinhos = cv2.filter2D(cobre, -1, np.ones((3, 3), np.float32)) - cobre
    fina = (cobre > 0) & (vizinhos <= 4) & (np.arange(H)[:, None] < 112)
    cam[fina, :3] = rampa[1]
    # mediana 3×3 só na cor da extrusão (alfa intacto): tira os pontinhos de amostragem e o fio de 1 px que a ponta do
    # "V" projetava (parede lateral fina demais, parecia um risco)
    cor_u8 = np.clip(cam[..., :3], 0, 255).astype(np.uint8)
    cob = cam[..., 3] > 127
    med = cv2.medianBlur(np.where(cob[..., None], cor_u8, 0).astype(np.uint8), 3)
    viz = cv2.blur(cob.astype(np.float32), (3, 3))
    troca = cob & (viz > 0.99) & (np.arange(H)[:, None] >= 88)        # inclui os miolos dos "O" (pixel oliva solto)
    cam[troca, :3] = med[troca]
    im.alpha_composite(Image.fromarray(cam.astype(np.uint8), "RGBA"))
    fm = Image.fromarray((face * 255).astype(np.uint8))
    fc = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    fc.putalpha(fm)
    im.alpha_composite(fc)
    return im


def _capsula(a, semente):
    """Envoltória convexa da área branca (min ≥ 236) conectada a `semente` (x, y) — plaquinha branca."""
    import cv2
    branco = ((a[..., :3].min(2) >= 236) & (a[..., 3] > 200)).astype(np.uint8)
    _, rot = cv2.connectedComponents(branco)
    comp = (rot == rot[semente[1], semente[0]]).astype(np.uint8)
    pts = cv2.findNonZero(comp)
    hull = cv2.convexHull(pts)
    m = np.zeros(a.shape[:2], np.uint8)
    cv2.fillConvexPoly(m, hull, 1)
    return m.astype(bool)


DEPURAR = False


def amidakuji(k=37):
    """Amidakuji (sorteio de escadinha) ligando 「俺」 ao 「妹・黒猫」 (palavra-chave 妹みたいなモン = "Tipo uma irmã").
    Contexto (CKUR_0102A @88–91): o Akagi fala de irmãos (「妹が無茶してる時、兄貴にできることなんて……」) e diz ao
    Kyousuke 「あのコ……おまえにとって、【妹みたいなモン】なんだろ？」 — a Kuroneko é "tipo uma irmã (mais nova)" para ele.
    O sorteio liga 俺 (o Kyousuke) ao rótulo 妹・黒猫 = o papel 妹 (imōto, irmã mais nova) + o nome 黒猫 (Kuroneko), com o
    「・」 separando papel e nome → "Eu" e "Irmã · Kuroneko" (irmã, como na palavra-chave "Tipo uma irmã" e no GLOSSARIO §1:
    "irmãzinha" só quando 妹 é tema/gênero).
    Composição = MOCKUP DO FIGMA do Mike, 2ª versão (24/10, `Frame_2.svg`: fundo = ícone JP ×4,016/×4,0 em y 287):
      * plaquinha da esquerda = a ORIGINAL do JP, só com o 「俺」 apagado (o Figma cobre o 俺 com branco), e "Eu";
      * plaquinha da direita = cápsula do Figma (pontas em meio-círculo, 15°) ATRÁS da cabeça: o Figma põe a imagem
        limpa da Kuroneko por cima — aqui, a arte JP por cima (todo pixel de arte com a cor exata do JP);
      * o texto vai JUNTO com a cápsula: a 2ª versão do mockup moveu o balão inteiro (+0,6/−0,64 px) e as palavras
        continuam nas mesmas posições relativas — "Irmã" / • / "Kuro" / "neko" nos centros do SVG; nada de recentrar
        palavra por palavra (pedido do Mike: "se algo estiver fora do lugar, reposicione o balão inteiro");
      * mesmo corpo em todas as palavras (altura de maiúscula 5,8 px, a do Figma), giradas 15° no sentido horário;
        Barlow Condensed ExtraBold, a mais próxima das proporções do mockup ("Kuro": 2,41 × 2,27; Noto Sans ≈ 3,1)."""
    import cv2
    ANG = 15.0
    TAM = 8.3
    SX, SY, OY = 514 / 128, 512 / 128, 287.0               # quadro do Frame_2 → ícone
    a = np.array(grande(k))
    rgb = a[..., :3].astype(int)
    H, W = a.shape[:2]
    cap_e, cap_d = _capsula(a, (14, 20)), _capsula(a, (112, 34))
    # arte = pixels não brancos ligados à arte de fora das plaquinhas (cabelo/orelha da Kuroneko, Kyousuke, linha verde)
    zona = at.dilatar_mask(cap_e, 2) | at.dilatar_mask(cap_d, 2)
    candidata = (a[..., 3] >= 40) & (rgb.min(2) < 200)
    _, rot = cv2.connectedComponents(candidata.astype(np.uint8), connectivity=8)
    ids_arte = np.unique(rot[candidata & ~zona & at.dilatar_mask(zona, 2)])
    arte = np.isin(rot, ids_arte[ids_arte > 0]) & candidata
    base = a.copy()
    # esquerda: plaquinha original, 「俺」 apagado (branco), arte intacta
    miolo_e = cap_e & ~at.dilatar_mask(~cap_e, 1) & ~arte
    base[miolo_e & (rgb.min(2) < 250), :3] = 255
    # direita: a plaquinha JP sai inteira (vira transparência); a do Figma entra atrás
    tira = at.dilatar_mask(cap_d, 2) & ~arte
    base[tira] = 0
    K = 4
    yy, xx = (np.mgrid[0:H * K, 0:W * K] + 0.5) / K
    x, y, w, h, rx = 433.598 / SX, (394.212 - OY) / SY, 85.7861 / SX, 318.429 / SY, 42.8931 / SX
    t = np.radians(ANG)
    u_, v_ = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
    lx = (xx - x) * u_[0] + (yy - y) * u_[1]
    ly = (xx - x) * v_[0] + (yy - y) * v_[1]
    qx = np.abs(lx - w / 2) - (w / 2 - rx)
    qy = np.abs(ly - h / 2) - (h / 2 - rx)
    d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - rx
    cob = np.clip(0.5 - d * K, 0, 1)
    tras4 = np.zeros((H * K, W * K, 4), np.uint8)
    tras4[..., :3] = 255
    tras4[..., 3] = (cob * 255 + 0.5).astype(np.uint8)
    tras = Image.fromarray(tras4, "RGBA")
    frente = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0))     # texto da plaquinha esquerda (fica na frente)

    def palavra(camada, txt, centro):
        cam4, mm4 = letreiro(512, 192, txt, "cond_extra", TAM * 4, cor=PRETO)
        ys0, xs0 = np.where(mm4 > 0.3)
        c0 = ((xs0.min() + xs0.max()) / 2, (ys0.min() + ys0.max()) / 2)
        cam4 = cam4.rotate(-ANG, Image.BICUBIC, center=c0)
        ys1, xs1 = np.where(np.array(cam4)[..., 3] > 127)
        dx = int(round(centro[0] * K - (xs1.min() + xs1.max() + 1) / 2))
        dy = int(round(centro[1] * K - (ys1.min() + ys1.max() + 1) / 2))
        camada.alpha_composite(cam4, (max(dx, 0), max(dy, 0)), (max(-dx, 0), max(-dy, 0)))

    # centros das caixas das palavras no Frame_2 (já no ícone)
    palavra(frente, "Eu", (14.29, 33.95))
    for txt, centro in (("Irmã", (112.48, 51.30)), ("Kuro", (105.63, 76.17)), ("neko", (103.03, 86.51))):
        palavra(tras, txt, centro)
    r_ = 6.5 / SX
    cx_, cy_ = 437.25 / SX, (544.788 - OY) / SY
    ImageDraw.Draw(tras).ellipse(((cx_ - r_) * K, (cy_ - r_) * K, (cx_ + r_) * K, (cy_ + r_) * K), fill=PRETO)
    cob1 = cv2.resize(cob.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    im = tras.resize((W, H), Image.LANCZOS)
    # arte JP por cima (balão atrás da cabeça); borda antisserrilhada da arte sobre o balão com a cor do JP, opaca
    borda_arte = arte & (a[..., 3] < 255) & (a[..., 3] >= 40) & (cob1 > 0.02)
    base[borda_arte, 3] = 255
    im.alpha_composite(Image.fromarray(base, "RGBA"))
    im.alpha_composite(frente.resize((W, H), Image.LANCZOS))
    fim = np.array(im)
    pa = arte & (a[..., 3] >= 40)
    fim[pa, :3] = a[pa, :3]                                # garantia: cor exata do JP em todo pixel de arte
    return Image.fromarray(fim, "RGBA")


def _mascara_new(f):
    """Letreiro 「NEW」 (face + extrusão) no ícone ORN29."""
    rgb = f[..., :3].astype(int)
    caixa = np.zeros(f.shape[:2], bool)
    caixa[86:128, 22:108] = True
    # NEW = face branca + extrusão amarelo/oliva saturada (b < 0,45·r, r ≈ g). NÃO a pele bege do braço (b/r ≈ 0,7),
    # que a regra antiga (b < r − 60) também pegava → a arte era apagada e "reconstruída" (borrão sob o N/O — Mike)
    amarelo = (rgb[..., 2] < 0.45 * rgb[..., 0]) & (np.abs(rgb[..., 0] - rgb[..., 1]) < 45) & (rgb[..., 0] > 60)
    # ponta escura da extrusão (oliva quase preto, r ≈ g, b baixo): sobrava como "resto preto" sob o O/V (Mike)
    oliva = (np.abs(rgb[..., 0] - rgb[..., 1]) < 0.15 * rgb[..., 0] + 6) & (rgb[..., 2] < 0.4 * rgb[..., 0]) & \
        (rgb[..., 0] > 15) & (rgb[..., 0] <= 60)
    m = caixa & (amarelo | oliva | (rgb.min(2) > 235))
    return at.dilatar_mask(m, 2) & caixa


def _kirino_limpa():
    """Três ícones com a MESMA arte da Kirino (casamento conferido: erro 8,9 com ORN23 deslocado, 1,3/255 ORN28×ORN29):
    ORN29 (com 「NEW」), ORN28 (foto com carimbo e moldura), ORN23 (na nuvem com 「？」, deslocado −14,−9).
    Devolve [(array RGBA no sistema do ORN28/29, máscara de pixels limpos)] para reconstruir sem inpaint."""
    f29 = np.array(grande(29))
    f28 = np.array(grande(28))
    f23 = np.array(grande(23))
    H, W = f29.shape[:2]
    a23 = np.zeros_like(f23)
    a23[9:, 14:] = f23[:H - 9, :W - 14]
    ok23 = np.zeros((H, W), bool)
    rgb23 = a23[..., :3].astype(int)
    ok23[9:, 14:] = True
    ok23 &= a23[..., 3] >= 250                                    # interior da nuvem é transparente (alfa 254 = opaco)
    ok23 &= ~((rgb23[..., 1] > rgb23[..., 0] + 40) & (rgb23[..., 1] > rgb23[..., 2] + 40))   # borda verde
    # 「？」 do ORN23: vermelho→preto (sem o laranja do cabelo: g baixo e b baixo) à direita, + contorno branco (3 px)
    import cv2
    escuro = ((rgb23[..., 0] - rgb23[..., 1] > 90) & (rgb23[..., 1] < 70)) | (rgb23.max(2) < 60)
    escuro &= (xx_ := np.mgrid[0:H, 0:W][1]) > 80
    n_c, rot = cv2.connectedComponents(escuro.astype(np.uint8))
    grandes = [i for i in range(1, n_c) if (rot == i).sum() > 30]
    interrog = np.isin(rot, grandes)
    # margem mínima, SÓ para pixels de cabelo (laranja/castanho) do ORN23 — a borda branca do 「？」 fica de fora
    ok23_min = ok23 & ~at.dilatar_mask(interrog, 1) & (rgb23[..., 0] - rgb23[..., 2] > 60) & (rgb23[..., 1] > 0.4 * rgb23[..., 0])
    ok23 &= ~at.dilatar_mask(interrog, 4)
    ok23 = ok23 & ~at.dilatar_mask(~ok23, 1)                      # longe das bordas das áreas inválidas
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.hypot(xx - 97, yy - 97)
    r28 = f28[..., :3].astype(int)
    tinta28 = (dist < 23.5) & (r28[..., 0] > 110) & ((r28[..., 1] < 0.48 * r28[..., 0]) |
                                                    ((r28[..., 0] - r28[..., 1] > 30) & (r28[..., 2] - r28[..., 1] > -8) &
                                                     (r28[..., 2] - r28[..., 1] < 25)))
    # ORN28: fora o carimbo inteiro (aro incluso), a moldura (y ≥ 116, bordas) e o FUNDO DA FOTO (branco translúcido,
    # que no ORN29 é o fundo de raios — copiá-lo deixava um bloco branco ao lado do "NOVO")
    d28 = np.hypot(xx - 97, yy - 96.5)
    fundo_foto = (f28[..., 3] < 240) | ((f28[..., :3].min(2) > 228) & (f28[..., :3].max(2) - f28[..., :3].min(2) < 12))
    ok28 = (f28[..., 3] == 255) & ~at.dilatar_mask(tinta28, 1) & (d28 > 23.5) & ~fundo_foto & \
        (yy < 116) & (xx > 8) & (xx < 120)
    # 23/10 (Mike, círculo amarelo no ORIGINAL): a folga de 2 px da máscara do NEW rejeitava o alto do OMBRO (x 96–99,
    # y 88–90, contorno escuro em (96,88)) e ali o ombro saía cortado ("fantasma" branco) → no ORN29 vale tudo que é
    # opaco e está a mais de 1 px das letras (letras = mesma regra de cor, sem dilatação)
    r29 = f29[..., :3].astype(int)
    letras29 = ((r29[..., 2] < 0.45 * r29[..., 0]) & (np.abs(r29[..., 0] - r29[..., 1]) < 45) & (r29[..., 0] > 60)) | \
        ((np.abs(r29[..., 0] - r29[..., 1]) < 0.15 * r29[..., 0] + 6) & (r29[..., 2] < 0.4 * r29[..., 0]) &
         (r29[..., 0] > 15) & (r29[..., 0] <= 60)) | ((r29.min(2) > 235) & (r29.max(2) - r29.min(2) < 12))
    letras29 &= (f29[..., 3] > 128) & (yy >= 86) & (xx >= 20) & (xx < 110)
    ok29 = (f29[..., 3] == 255) & ~at.dilatar_mask(letras29, 1)
    # ORN23 só onde concorda com o ORN28/ORN29 limpos na vizinhança 7×7 (descarta borda do 「？」/nuvem/fundo)
    ref = np.where(ok28[..., None], f28, f29).astype(float)
    ok_ref = (ok28 | ok29).astype(float)
    dif = np.abs(a23[..., :3].astype(float) - ref[..., :3]).mean(2) * ok_ref
    k = np.ones((7, 7), np.float32)
    soma = cv2.filter2D(dif.astype(np.float32), -1, k)
    cnt = cv2.filter2D(ok_ref.astype(np.float32), -1, k)
    ok23 &= ~((cnt >= 4) & (soma / np.maximum(cnt, 1) >= 14))       # sem referência perto: vale a máscara de cor
    return {"29": (f29, ok29), "28": (f28, ok28), "23": (a23, ok23), "23m": (a23, ok23_min)}


def _raios(f29, alvo, ok_bg, cx=64.0, cy=64.0):
    """Fundo de raios do ORN29 (centro medido: (64,64)): cada pixel-alvo recebe a interpolação, AO LONGO DA PRÓPRIA RETA
    RADIAL, entre os pixels de fundo limpos mais próximos para dentro e para fora (mesmo ângulo = mesmo raio de luz)."""
    out = f29.copy().astype(float)
    pm = np.concatenate([f29[..., :3].astype(float) * f29[..., 3:4] / 255, f29[..., 3:4].astype(float)], -1)
    H, W = f29.shape[:2]
    for y, x in zip(*np.where(alvo)):
        dx, dy = x - cx, y - cy
        r = np.hypot(dx, dy)
        if r < 1:
            continue
        ux, uy = dx / r, dy / r
        amostras = []
        for sinal in (1, -1):
            for t in np.arange(0.5, 40, 0.5):
                xs, ys = int(round(x + sinal * ux * t)), int(round(y + sinal * uy * t))
                if not (0 <= xs < W and 0 <= ys < H):
                    break
                if ok_bg[ys, xs]:
                    amostras.append((t, pm[ys, xs]))
                    break
        if not amostras:
            continue
        if len(amostras) == 2:
            (t1, v1), (t2, v2) = amostras
            v = (v1 * t2 + v2 * t1) / (t1 + t2)
        else:
            v = amostras[0][1]
        a = v[3]
        out[y, x, :3] = v[:3] * 255 / a if a > 0 else 0
        out[y, x, 3] = a
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def _reconstruir(a, alvo, ordem, destino="28"):
    """Preenche os pixels `alvo` com a 1ª fonte limpa da ordem; devolve (array, pixels que sobraram).
    Cada ícone tem paleta P8 própria (a mesma blusa é (255,229,247) no ORN28 e (255,236,253) no ORN23): a fonte passa
    antes por uma transformação de cor afim ajustada nos pixels limpos em comum com o ícone `destino` — sem isso o
    pedaço copiado aparece como faixa/bloco de outro tom."""
    fontes = _kirino_limpa()
    dst, okd = fontes[destino]
    falta = alvo.copy()
    for k in ordem:
        arr, ok = fontes[k]
        comum = ok & okd
        X = np.concatenate([arr[comum][:, :3].astype(float), np.ones((comum.sum(), 1))], 1)
        T = np.linalg.lstsq(X, dst[comum][:, :3].astype(float), rcond=None)[0]
        sel = falta & ok
        Xs = np.concatenate([arr[sel][:, :3].astype(float), np.ones((sel.sum(), 1))], 1)
        a[sel, :3] = np.clip(Xs @ T + 0.5, 0, 255).astype(np.uint8)
        a[sel, 3] = arr[sel][:, 3]
        falta &= ~sel
    return a, falta


def _fundo_foto(a, falta, limpo, dist):
    """Pixels de tinta do carimbo sem fonte limpa. A silhueta EXATA da Kirino vem do alfa do ORN29 (o fundo de raios
    é translúcido): fora dela é o fundo cinza-claro liso da foto (plano ajustado aos pixels limpos de fundo do
    ORN28), na borda a cobertura do alfa mistura a cor da borda do ORN29 com esse fundo; dentro dela (só na área do
    「NEW」 do ORN29 sob o 「？」 do ORN23) é a blusa rosa (plano ajustado à blusa limpa vizinha). Nada de reta
    estimada nem de inpaint (23/10: a reta passava sobre o casaco/cabelo e gerava blocos brancos — Mike)."""
    f29 = np.array(grande(29)).astype(float)
    H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    rgb = a[..., :3].astype(float)
    r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    new29 = _mascara_new(np.array(grande(29)))
    al29 = f29[..., 3] / 255
    base = limpo & (dist < 23) & (a[..., 3] > 190)

    def plano(ref, alvo):
        Y, X = yy[ref], xx[ref]
        A = np.stack([np.ones_like(X), X, Y], 1)
        cf = [np.linalg.lstsq(A, rgb[ref][:, k], rcond=None)[0] for k in range(3)]
        Af = np.stack([np.ones_like(xx[alvo]), xx[alvo], yy[alvo]], 1)
        v = np.stack([Af @ c for c in cf], 1)
        return np.clip(v, np.percentile(rgb[ref], 5, 0), np.percentile(rgb[ref], 95, 0))
    perto = at.dilatar_mask(falta, 6)
    fundo_ref = base & perto & (rgb.min(2) > 195) & (rgb.max(2) - rgb.min(2) < 20) & (al29 < 0.99) & ~new29 & \
        ~at.dilatar_mask(falta, 1)
    blusa_ref = base & perto & (r_ > 235) & (b_ - g_ > 8) & (g_ > 195)
    # borda da manga (contorno cinza entre a blusa e o fundo da foto): pixels de contorno visíveis fora da tinta, com
    # fundo cinza-claro logo à direita → curva x(y) de grau 2 (no ORN29 esse trecho fica sob o 「NEW」)
    contorno = base & (rgb.max(2) - rgb.min(2) < 25) & (rgb.max(2) < 200) & (xx > 90) & (xx < 116)
    fundo_dir = np.zeros_like(contorno)
    fundo_dir[:, :-2] = (rgb[:, 2:].min(2) > 195) & (rgb[:, 2:].max(2) - rgb[:, 2:].min(2) < 20)
    pts = contorno & fundo_dir
    ys_, xs_ = np.where(pts)
    # contorno real: quase vertical até y≈88 e dobra no OMBRO (→ x≈102 em y 95): interpolação linear por partes
    # entre os pontos visíveis (uma curva de grau 2 suavizava o canto e cortava o ombro — Mike)
    # âncoras extras: borda da silhueta no alfa do ORN29 onde o 「NEW」 não cobre (y < 86): x da 1ª coluna de fundo
    for y_ in range(70, 86):
        lin = (f29[y_, 88:112, 3] < 250) & ~new29[y_, 88:112]
        if lin.any():
            ys_ = np.append(ys_, y_)
            xs_ = np.append(xs_, 88 + np.argmax(lin) - 0.5)
    # âncoras do PRÓPRIO ORN28 dentro do carimbo: pixels de contorno (escuros, neutros) que não são tinta — ex.: (97,88),
    # o alto do ombro (23/10, círculo amarelo do Mike: sem ela a curva passava ~2 px à esquerda e o ombro virava fundo)
    f28 = np.array(grande(28)).astype(int)
    c28 = (f28[..., :3].max(2) < 200) & (f28[..., :3].max(2) - f28[..., :3].min(2) < 30) & (f28[..., 3] == 255) & \
        (xx >= 95) & (xx < 112) & (yy >= 86) & (yy <= 100) & (dist < 23.5)
    yc, xc = np.where(c28)
    ys_ = np.append(ys_, yc)
    xs_ = np.append(xs_, xc)
    uy = np.unique(ys_)
    ux = np.array([np.median(xs_[ys_ == v]) for v in uy])
    # o contorno do ombro só desce para a DIREITA: âncora que volta para a esquerda é outro traço (ex.: (y 92, x 91),
    # contorno do cabelo/casaco, que puxava a curva e cortava o ombro)
    manter = np.ones(len(uy), bool)
    topo = -1e9
    for i_ in range(len(uy)):
        if ux[i_] < topo - 1:
            manter[i_] = False
        else:
            topo = max(topo, ux[i_])
    uy, ux = uy[manter], ux[manter]
    xl = np.interp(yy, uy, ux)
    cor_contorno = np.median(rgb[pts], 0)
    a = a.copy()
    lado_fundo = xx > xl                               # lado decidido só pela borda da manga
    fora = falta & lado_fundo
    if fora.any():
        # o fundo da foto é BRANCO TRANSLÚCIDO (alfa 223–229, em degradê): cor e alfa vêm do plano ajustado aos
        # pixels de fundo vizinhos (com alfa 255 o trecho refeito aparecia como bloco mais claro — Mike)
        bg = plano(fundo_ref, fora)
        Y, X = yy[fundo_ref], xx[fundo_ref]
        A = np.stack([np.ones_like(X), X, Y], 1)
        ca = np.linalg.lstsq(A, a[fundo_ref][:, 3].astype(float), rcond=None)[0]
        alf = np.stack([np.ones_like(xx[fora]), xx[fora], yy[fora]], 1) @ ca
        alf = np.clip(alf, np.percentile(a[fundo_ref][:, 3], 5), np.percentile(a[fundo_ref][:, 3], 95))
        a[fora, :3] = np.clip(bg + 0.5, 0, 255).astype(np.uint8)
        a[fora, 3] = np.clip(alf + 0.5, 0, 255).astype(np.uint8)
    dentro = falta & ~lado_fundo
    if dentro.any():
        # lado da Kirino sem fonte (cabelo e casaco já vieram do ORN23/ORN29): a blusa nessa arte é lisa → cor da
        # blusa pura do ícone (moda, fora do disco). Testados e descartados: vizinho mais próximo e classes por
        # vizinhança (espalhavam cabelo/halos da tinta em blocos)
        from collections import Counter
        pura = (dist > 24) & (r_ == 255) & (b_ - g_ > 12) & (b_ - g_ < 22) & (g_ > 220) & (a[..., 3] == 255)
        cor_blusa = Counter(map(tuple, rgb[pura].astype(int))).most_common(1)[0][0]
        a[dentro, :3] = cor_blusa
        a[dentro, 3] = 255
        # pixels sem fonte na divisa casaco/cabelo (vizinhos limpos 3×3 quase sem blusa): mediana desses vizinhos, em vez
        # da cor lisa da blusa (sobravam 2–3 pontos rosados no fim do cabelo — Mike)
        import cv2
        validos = ~falta
        blusa_v = validos & (a[..., 0] > 235) & (a[..., 2].astype(int) - a[..., 1] > 8)
        n_c, rot = cv2.connectedComponents(dentro.astype(np.uint8), connectivity=8)
        for i in range(1, n_c):
            comp = rot == i
            # pedaço pequeno de "blusa lisa" que não encosta na blusa de verdade = divisa casaco/cabelo → vizinhos
            if comp.sum() <= 8 and not (at.dilatar_mask(comp, 1) & blusa_v).any():
                for y_, x_ in zip(*np.where(comp)):
                    v = validos[y_ - 1:y_ + 2, x_ - 1:x_ + 2]
                    if v.any():
                        a[y_, x_, :3] = np.median(a[y_ - 1:y_ + 2, x_ - 1:x_ + 2, :3][v], 0).astype(np.uint8)
        # pontos isolados sem nenhuma blusa limpa a ≤ 2 px (divisa casaco/cabelo): média dos vizinhos limpos 3×3
        blusa_limpa = (~falta) & (r_ > 235) & (b_ - g_ > 8) & (g_ > 195)
        isolado = dentro & ~at.dilatar_mask(blusa_limpa | (dentro & ~at.dilatar_mask(~dentro, 2)), 2)
        for y_, x_ in zip(*np.where(isolado)):
            viz = (~falta[y_ - 1:y_ + 2, x_ - 1:x_ + 2]) & (a[y_ - 1:y_ + 2, x_ - 1:x_ + 2, 3] > 200)
            if viz.any():
                a[y_, x_, :3] = a[y_ - 1:y_ + 2, x_ - 1:x_ + 2, :3][viz].mean(0).astype(np.uint8)
    # contorno redesenhado só onde a curva cruza pixels refeitos dentro da área do 「NEW」 (o resto veio das fontes)
    cob = np.clip(1.0 - np.abs(xx - xl), 0, 1) * falta
    sel = cob > 0
    a[sel, :3] = np.clip(a[sel, :3] * (1 - cob[sel, None]) + cor_contorno * cob[sel, None] + 0.5, 0, 255).astype(np.uint8)
    return a


def carimbo(k=28, k_limpo=29, so_limpar=False):
    """Foto emoldurada da Kirino com carimbo vermelho 「本物」 (palavra-chave 本物の桐乃 = "A verdadeira Kirino";
    BKIR: a Kirino sem memória × a Kirino de verdade). 本物 = genuíno, o verdadeiro (oposto de 偽物). SÓ JP → carimbo
    "ORIGINAL" (palavra de carimbo de autenticidade em PT; "VERDADEIRA", 10 letras, não cabe legível no disco de
    34 px), mesma tinta translúcida e o mesmo aro. Por baixo do
    carimbo: a mesma Kirino, na mesma posição, aparece limpa no ORN29 (diferença média 1,3/255 no rosto) — copiada
    de lá; onde o ORN29 tem o 「NEW」 ou fundo diferente, inpaint dos traços."""
    a = np.array(grande(k))
    f = np.array(grande(k_limpo))
    H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    # aro medido: centro (97; 96,5), tinta contínua do raio 19,5 ao 22,5 → limpa-se tudo por dentro da borda interna
    cx, cy = 97, 96.5
    dist = np.hypot(xx - cx, yy - cy)
    rgb = a[..., :3].astype(int)
    tinta = (rgb[..., 0] > 150) & (rgb[..., 0] - rgb[..., 1] > 70) & (rgb[..., 1] - rgb[..., 2] < 35)
    cor_tinta = amostra_cor(a, tinta & (dist >= 19) & (dist <= 22))
    disco = dist < 19.6
    # só os traços (vermelho puro, g/r < 0,48 — o cabelo laranja tem g/r ≈ 0,6) e a suavização em volta
    # tinta semitransparente: sobre o claro vira rosa (g ≈ b, ambos abaixo de r); sobre o cabelo, vermelho puro
    r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    # tinta: vermelho puro (g/r < 0,48) ou rosa de tinta sobre o claro (r−g > 30 e −8 < b−g < 25). O cabelo laranja
    # (b−g ≈ −70) NÃO entra — a regra anterior (b−g < 8) pegava o cabelo inteiro e o "reconstruía" (danos — Mike)
    tinta_toda = (dist < 23.5) & (r_ > 110) & ((g_ < 0.48 * r_) | ((r_ - g_ > 30) & (b_ - g_ > -8) & (b_ - g_ < 25)))
    tr = at.dilatar_mask(tinta_toda, 1) & disco
    a_jp = a.copy()
    a, falta = _reconstruir(a, tr, ("29", "23", "23m"))
    if falta.any():
        a = _fundo_foto(a, falta, disco & ~tr, dist)
    print("carimbo: pixels refeitos por modelo (fundo da foto/blusa + traço da manga):", int(falta.sum()))
    # rebarbas: pontas dos traços que encostavam por dentro do aro (borda interna, raio 19,6–20,6) — é rebarba o
    # pixel de tinta da franja interna (raio 19,6–20,0) cujo vizinho 1,6 px mais para dentro, na mesma reta radial, também era tinta no JP (o traço
    # continuava); recebe a cor já limpa desse vizinho. O resto da borda do aro fica intocado.
    banda = (dist >= 19.6) & (dist < 20.0) & tinta_toda          # o corpo do aro (20,0–22,5) nunca é tocado
    for y_, x_ in zip(*np.where(banda)):
        ux_, uy_ = (x_ - cx) / dist[y_, x_], (y_ - cy) / dist[y_, x_]
        xi, yi = int(round(x_ - 1.6 * ux_)), int(round(y_ - 1.6 * uy_))
        if tinta_toda[yi, xi]:
            a[y_, x_] = a[yi, xi]
    # borda interna do aro: a limpeza (disco < 19,6 + rebarbas) comia o antisserrilhado da própria borda onde um traço
    # encostava → dentes no aro (linha 116 sob a ponta do cabelo: x 93–95 e 99–100 — círculo amarelo do Mike, 23/10;
    # também no topo, y 77–78, e em (86–87, 113)). Só nos pixels ALTERADOS da faixa da borda: tinta do aro (230,2,23)
    # α 0,72 (sobre a blusa dá (236,68,83), como o JP) com cobertura pela distância ao raio interno 19,5 → círculo liso;
    # os pixels originais do aro não são tocados
    alterado = np.abs(a.astype(int) - a_jp.astype(int)).sum(2) > 0
    borda_aro = (dist >= 19.2) & (dist < 20.1) & alterado
    cob = (np.clip(dist - 19.5 + 0.5, 0, 1) * 0.72)[borda_aro][:, None]
    a = a.copy()
    a[borda_aro, :3] = np.clip(a[borda_aro, :3] * (1 - cob) + np.array([230, 2, 23]) * cob + 0.5, 0, 255).astype(np.uint8)
    a[borda_aro, 3] = np.clip(a[borda_aro, 3] * (1 - cob[:, 0]) + 255 * cob[:, 0] + 0.5, 0, 255).astype(np.uint8)
    # 25/10 (Mike, Group_14.svg): a dobra/sombra dentro da manga (sob a tinta do 「物」 no JP: (164,131,154) e
    # (148,115,137) em x 99–106, y 109–112) tinha saído com a tinta — o "rosa de tinta" e esse lilás têm a mesma
    # assinatura. Redesenhada pelo polígono do Mike (quadro dele = ícone ×8 a partir de (72,5; 73)), na cor do JP
    # (#A4839A), antisserrilhada a 8× e só sobre o rosa liso da blusa
    Z = 8
    msk = Image.new("L", (W * Z, H * Z), 0)
    dr_ = ImageDraw.Draw(msk)
    for poly in ([(237.211, 309), (267, 322), (254.5, 309), (241.5, 298.899), (232.628, 307)],
                 [(187, 298.899), (237.211, 309), (232.628, 307), (241.5, 298.899), (228, 296), (213, 296)]):
        dr_.polygon([((72.5 + X / 8) * Z, (73 + Y / 8) * Z) for X, Y in poly], fill=255)
    # (polígono de ~1 px no ícone: a cobertura do antisserrilhado diluía a cor → reforço 1,8×, como o traço do Mike)
    cob_d = np.clip(np.array(msk.resize((W, H), Image.LANCZOS)).astype(float)[..., None] / 255 * 1.8, 0, 1)
    blusa = (a[..., 0] > 235) & (a[..., 2].astype(int) - a[..., 1] > 8) & (a[..., 3] > 200)
    sel_d = blusa & (cob_d[..., 0] > 0.02)
    a[sel_d, :3] = np.clip(a[sel_d, :3] * (1 - cob_d[sel_d]) + np.array([164, 131, 154]) * cob_d[sel_d] + 0.5,
                           0, 255).astype(np.uint8)
    if so_limpar:
        return a, disco
    im = Image.fromarray(a, "RGBA")
    # tinta do carimbo: translúcida e irregular como a do JP (alfa medido 0,2–0,75, média 0,55; cor (230,2,23)),
    # não chapada; textura = ruído suave de semente fixa (reproduzível)
    camada = Image.new("RGBA", im.size, (0, 0, 0, 0))
    est = Estilo("cond_extra", 30, tam_min=6, cor=(230, 2, 23, 255), rotacao=12)
    escrever_ss(camada, (78, 84, 117, 111), "ORIGINAL", est)
    c = np.array(camada).astype(float)
    rng = np.random.default_rng(28)
    ruido = np.array(Image.fromarray((rng.random((64, 64)) * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC)) / 255
    c[..., 3] *= 0.5 + 0.3 * ruido
    im.alpha_composite(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8), "RGBA"))
    return im


def amostra_cor(a, m):
    return tuple(int(v) for v in np.median(a[m][:, :3], 0)) + (255,)


def kyoto(k=19):
    """Meruru de quimono com a legenda vertical 「京都」 (palavra-chave ご当地メルル = "Meruru regional": a edição de
    Kyoto). SÓ JP → "KYOTO" EM PÉ (24/10: o Mike prefere a vertical, como o 「京都」, à horizontal): K / Y / O / T / O
    empilhadas como na referência dele (centro x 94,6), com a pilha na MESMA altura da tinta do 「京都」 (y 80–118), em mincho (Noto Serif CJK Bold — o 「京都」 JP é um mincho de traço de pincel) preto,
    traço engrossado para o peso do JP (~2 px), contorno branco de 1 px como o JP; desenhadas a 4× e reduzidas."""
    a = np.array(grande(k))
    rgb = a[..., :3].astype(int)
    reg = np.zeros(a.shape[:2], bool)
    reg[72:126, 80:114] = True
    neutro = (rgb.max(2) - rgb.min(2) < 40) & (a[..., 3] > 0)
    a[reg & neutro] = 0
    im = Image.fromarray(a, "RGBA")
    H, W = a.shape[:2]
    K = 4
    lay = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 0))
    # corpo que dá maiúscula de 7,2 px
    # 24/10 (Mike, 2ª rodada): a pilha inteira com a MESMA extensão vertical da tinta do 「京都」 (y 80–118, 39 px) — escala
    # proporcional da referência (maiúscula 7,2 → 6,53 px; passo 9 → 8,12 px), mesmo estilo e mesmo centro horizontal
    TOPO, ALT = 80.0, 39.0
    cap = 7.2 * ALT / 43.0
    passo = (ALT - cap) / 4
    _c, mmK = letreiro(512, 256, "K", "mincho", 160, cor=PRETO, negrito=0.5 * K)
    ysK = np.where((mmK > 0.5).any(1))[0]
    tam = 160 * (cap * K) / (ysK.max() - ysK.min() + 1)
    for n_, letra in enumerate("KYOTO"):
        yc = TOPO + cap / 2 + n_ * passo
        # traço engrossado ~0,5 px de cada lado: o mincho a 7 px ficava com ~1 px; o 「京都」 JP tem ~2 px
        cam, mm = letreiro(512, 256, letra, "mincho", tam, cor=PRETO, negrito=0.5 * K, contornos=[(1.0 * K, BRANCO)])
        ys_, xs_ = np.where(mm > 0.5)
        dx = int(round(94.65 * K - (xs_.min() + xs_.max() + 1) / 2))
        dy = int(round(yc * K - (ys_.min() + ys_.max() + 1) / 2))
        lay.alpha_composite(cam, (max(dx, 0), max(dy, 0)), (max(-dx, 0), max(-dy, 0)))
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    return im


# 25/10 (decisão final do Mike): os ícones de palavra-chave (Lista O.R.E. 128×128 e versões pequenas do canto) ficam
# ORIGINAIS na build — exceto o ORN99 (CUIDADO!, 26/10). As versões PT continuam geráveis (True) e arquivadas em
# traducao/disco1/sistema/historico_icones_ptbr/icones_ore/
ICONES_PALAVRA_CHAVE_PT = False


def gerar():
    """{nome do PNG de saída (pasta@NOME.gim = só aquela pasta): imagem}"""
    # ORN99 (aviso da Fuga de emergência): "CUIDADO!" em PT — decisão do Mike (26/10), exceção aos ícones que voltaram ao JP
    out = {"image_main@ORN99.gim": aviso_cuidado()}
    bases = {}
    if ICONES_PALAVRA_CHAVE_PT:
        for fn, k in ((irmao, 22), (vitoria, 8), (torneio, 1), (novo, 29), (amidakuji, 37), (carimbo, 28), (kyoto, 19)):
            g = fn(k)
            out[f"image_ornament@ORN{k:02d}.gim"] = g
            out[f"image_main@ORN{k - 1:02d}.gim"] = pequeno(k, g)
            bases[k] = g
        # ORN66 = o mesmo ícone do torneio que ORN00 (só a barra de cor à direita muda)
        out["image_main@ORN66.gim"] = pequeno(1, out["image_ornament@ORN01.gim"], base=66)
    # 25/10 (decisão final do Mike): os 64 cut-ins de obtenção com "Pegou!" (só a 1ª maiúscula, como o "Get!"), cada um
    # no estilo do seu "Get!". Arte: a do ícone (JP; a PT só se os ícones PT estiverem ligados); no NOVO, a arte limpa SEM
    # letreiro (o CUT_ORN29 JP não tem o NEW — o "Get!" ocupa o lugar)
    limpa29 = novo(so_base=True)
    bases[29] = limpa29
    for k in range(1, 65):
        out[f"CUT_ORN{k:02d}.gim"] = corte(k, bases.get(k, grande(k)), arte=limpa29 if k == 29 else None)
    return out
