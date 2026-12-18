#!/usr/bin/env python3
"""Balões de réplica da Conversa a Dois (image_tukkomi / 003image_tukkomi) em PT-BR.

  python3 ferramentas/tukkomi.py gerar      # traducao/disco1/sistema/tukkomi.tsv -> build/imagens/tukkomi/pt/*.png
  python3 ferramentas/tukkomi.py folha      # folhas de contato JP x PT (build/imagens/tukkomi/folha_*.png)

Cada balão JP (512x128, P8) = forma (oval ou espinhos) + texto preto com contorno branco e halo
verde. Os moldes limpos (build/imagens/tukkomi/molde_{oval,espinho}.png) foram tirados dos balões
de texto mais curto ("ああ" TKC0100D, "おい！" TKB0025D) preenchendo a faixa do texto linha a linha
(o gradiente é vertical). A forma de cada imagem é a do JP (comparação da máscara alfa fora da
faixa do texto). Mapeamento id do bloco 1400 -> imagem: FORMATOS.md §5.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
TSV = ROOT / "traducao" / "disco1" / "sistema" / "tukkomi.tsv"
DIR = ROOT / "build" / "imagens" / "tukkomi"
JP = ROOT / "build" / "imagens" / "jp"
FONTE = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"   # Noto Sans CJK JP Bold (latim + acentos)
PRETO, BRANCO, VERDE = (0, 0, 0, 255), (255, 255, 255, 255), (90, 213, 0, 255)
CX, CY = 256, 61          # centro da faixa do texto no JP
LARG_MAX, ALT_MAX = 262, 44


def carregar():
    with open(TSV, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


_GEMEOS = None


def png_jp(nome):
    """PNG exportado por imagens.py; imagens idênticas (mesmo md5) só foram exportadas uma vez."""
    global _GEMEOS
    p = JP / f"image_tukkomi__{nome}.gim.png"
    if not p.exists():
        if _GEMEOS is None:
            with open(ROOT / "build" / "imagens" / "inventario.tsv", encoding="utf-8") as f:
                inv = [r for r in csv.DictReader(f, delimiter="\t") if r["caminho"].startswith("image_tukkomi/")]
            md5 = {r["caminho"].split("/")[-1][:-4]: r["md5_jp"] for r in inv}
            _GEMEOS = {n: next(o for o in sorted(md5) if md5[o] == m and (JP / f"image_tukkomi__{o}.gim.png").exists())
                       for n, m in md5.items()}
        p = JP / f"image_tukkomi__{_GEMEOS[nome]}.gim.png"
    return Image.open(p).convert("RGBA")


def forma(img):
    """'oval' ou 'espinho', pela máscara alfa fora da faixa do texto (y 30..90)."""
    a = np.array(img)[:, :, 3] > 128
    sel = np.ones(a.shape, bool)
    sel[30:91] = False
    dist = {}
    for nm in ("oval", "espinho"):
        m = np.array(Image.open(DIR / f"molde_{nm}.png"))[:, :, 3] > 128
        dist[nm] = (a[sel] ^ m[sel]).mean()
    return min(dist, key=dist.get)


def _interior(base):
    """Faixa horizontal útil do balão na altura do texto (pixels claros e opacos do molde)."""
    a = np.array(base)
    rgb = a[..., :3].astype(int)
    claro = (a[..., 3] > 150) & (rgb.mean(2) > 140) & ((rgb.max(2) - rgb.min(2)) < 25)   # cinza/branco, sem a borda verde
    linhas = [np.where(claro[y])[0] for y in range(46, 76)]
    x0 = max(int(l.min()) for l in linhas if len(l))
    x1 = min(int(l.max()) for l in linhas if len(l))
    return x0, x1


_MOLDES = None


def _moldes():
    global _MOLDES
    if _MOLDES is None:
        _MOLDES = {nm: Image.open(DIR / f"molde_{nm}.png").convert("RGBA") for nm in ("oval", "espinho")}
    return _MOLDES


def _molde_esticado(m, sx, dx):
    W, H = m.size
    w2 = int(round(W * sx))
    r = m.resize((w2, H), Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(r, (int(round(W / 2 - w2 / 2 + dx)), 0)) if w2 <= W else None
    if w2 > W:
        x0 = int(round(w2 / 2 - W / 2 - dx))
        out = r.crop((x0, 0, x0 + W, H))
    return out


def limpar(img):
    """Remove o texto JP do PRÓPRIO balão. Os balões largos do JP são o mesmo desenho esticado na
    horizontal, e o texto JP pode passar da borda (contorno branco sobre o transparente). Então:
    1) máscara do texto = letras pretas + contorno branco (dilatação), sem o ícone □;
    2) molde limpo (oval/espinhos) esticado (escala x e deslocamento) até coincidir com a silhueta visível;
    3) só os pixels da máscara recebem o molde ajustado (borda verde, degradê e sombra refeitos);
       o resto do balão fica com os pixels originais.  -> (imagem, (x0, x1) do texto JP)"""
    from PIL import ImageFilter
    a = np.array(img)
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(2)
    preto = (lum < 110) & (a[..., 3] > 200)
    preto[:22] = False
    preto[94:] = False
    txt = np.array(Image.fromarray((preto * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(11))) > 0
    txt[95:] = False
    vis = a[..., 3] > 128
    livre = ~txt
    import json
    cache_p = DIR / "ajuste_moldes.json"
    cache = json.loads(cache_p.read_text()) if cache_p.exists() else {}
    chave = str(int(np.array(img, np.uint32).sum()))        # assinatura do PNG JP
    if chave in cache:
        melhor = tuple(cache[chave])
    else:
        melhor = None
        for nm, m in _moldes().items():
            for sx in np.arange(0.86, 1.80, 0.02):
                base_m = np.array(_molde_esticado(m, sx, 0))[..., 3] > 128   # 1 resize por escala
                for dx in range(-24, 25, 2):
                    mm = np.roll(base_m, dx, axis=1)
                    inter = (mm & vis & livre).sum()
                    uni = ((mm | vis) & livre).sum()
                    sc = inter / max(uni, 1)
                    if melhor is None or sc > melhor[0]:
                        melhor = (float(sc), nm, float(sx), int(dx))
        cache[chave] = list(melhor)
        cache_p.write_text(json.dumps(cache))
    _sc, nm, sx, dx = melhor
    aj = np.roll(np.array(_molde_esticado(_moldes()[nm], sx, 0)), dx, axis=1)
    b = a.copy()
    b[txt] = aj[txt]
    # faixa do texto JP: com FAIXA_SO_LETRAS a borda verde escura (lum < 110) dos espinhos laterais não conta; sem ela
    # (padrão = build aprovada) a faixa dos balões de espinhos vai até a ponta dos espinhos (ver FAIXA_SO_LETRAS)
    verde = (rgb[..., 1] > rgb[..., 0] + 40) & (rgb[..., 1] > rgb[..., 2] + 40)
    xs = np.where((preto & ~verde).any(0) if FAIXA_SO_LETRAS else preto.any(0))[0]
    return Image.fromarray(b, "RGBA"), (int(xs.min()), int(xs.max())) if len(xs) else (180, 330)


# margem lateral extra (px) por balão, para frases que em 2 linhas encostariam na borda (o balão estreita embaixo)
MARGEM = {"TKA0020A": 10, "TKA0143D": 10}       # "É um mal-entendido" (26/10)
# 27/10 (auditoria): a faixa "do texto JP" dos balões de espinhos inclui a borda verde dos espinhos laterais, então o PT
# de 1 linha vai até a ponta dos espinhos (como o próprio JP faz nas frases longas, p.ex. TKA0032D). True = só as letras
# JP: o PT fica no corpo do balão, muitas vezes em 2 linhas menores (140 balões mudam). Proposta para o Mike decidir:
# testes/visuais/comparacao_rodada_final/baloes_espinhos_proposta/. Padrão False = build aprovada.
FAIXA_SO_LETRAS = False
# balões em que o JP passa da borda (texto mais largo que o balão) mas o PT em 2 linhas cabe dentro: não herdar a faixa JP
DENTRO = {"TKG0033A"}                            # "......Mesmo você dizendo isso" (27/10)


def desenhar(base, txt, faixa_jp=None, margem=0):
    """Estilo do JP (medido em TKA0020C): gótica preta pesada (~30 px de altura), contorno branco ~3 px
    levemente suave, sem halo verde (o verde é só a borda do balão). 1 linha se couber com ≥ 25 px;
    senão 2 linhas equilibradas, sempre dentro do interior do balão."""
    import arte_texto as at
    im = base.copy()
    x0, x1 = _interior(base)
    if faixa_jp:                       # o JP usa até a largura do próprio texto (pode passar da borda)
        c = (faixa_jp[0] + faixa_jp[1]) / 2
        meia = max((x1 - x0) / 2, (faixa_jp[1] - faixa_jp[0]) / 2)
        x0, x1 = int(max(6, c - meia)), int(min(506, c + meia))
    est = at.Estilo("jp_black", 34, tam_min=12, cor=PRETO, contornos=[(3, BRANCO)],
                    sombra=(0, 0, 1.2, (255, 255, 255, 200)), entrelinha=0.92)
    caixa1 = (x0 + 2, 36, x1 - 2, 88)
    tam1 = at.ajustar(txt, est, caixa1[2] - caixa1[0], caixa1[3] - caixa1[1])
    global ULTIMO_TAM
    if tam1 >= 25 or " " not in txt:
        at.escrever(im, caixa1, txt, est, tam=tam1)
        ULTIMO_TAM = tam1
        return im
    pal = txt.split(" ")
    melhor = None
    for k in range(1, len(pal)):
        t2 = " ".join(pal[:k]) + "\n" + " ".join(pal[k:])
        caixa2 = (x0 + 4 + margem, 24, x1 - 4 - margem, 87)    # no JP o texto termina em y≈82; o ícone □ vem logo abaixo
        tm = at.ajustar(t2, est, caixa2[2] - caixa2[0], caixa2[3] - caixa2[1])
        l1, l2 = t2.split("\n")
        desequilibrio = abs(len(l1) - len(l2))
        chave = (tm - (2 if desequilibrio > max(len(l1), len(l2)) * 0.5 else 0), -desequilibrio)
        if melhor is None or chave > melhor[3]:
            melhor = (tm, t2, caixa2, chave)
    if melhor[0] >= tam1 + 3:
        at.escrever(im, melhor[2], melhor[1], est, tam=melhor[0])
        ULTIMO_TAM = melhor[0]
    else:
        at.escrever(im, caixa1, txt, est, tam=tam1)
        ULTIMO_TAM = tam1
    return im


ULTIMO_TAM = None


# 27/10 (Mike: "no balão branco o PT tem de ter o tamanho visual do JP"): layout v2 — alvo = altura das letras JP
# medida em cada balão (maiúsculas PT a 90 % dela) e teste PIXEL A PIXEL: a letra preta + 1 px tem de cair no branco
# do balão (nunca na borda verde, no transparente ou no ícone □). 1 linha se ficar a ≤ 3 px do tamanho em 2 linhas.
# 27/10 (decisão do Mike): os balões brancos ficam como na entrega; o v2 vale SÓ para "É um mal-entendido" (fonte maior,
# dentro do balão). A aplicação a todos os ovais foi testada e recusada (comparacao_rodada_final/baloes_brancos_tamanho/).
LAYOUT_V2 = True
SO_V2 = {"TKA0020A", "TKA0143D"}
ALVO_MAIUSCULA = 0.90


def desenhar_v2(base, txt, jp_img):
    import arte_texto as at
    import cv2
    im = base.copy()
    a = np.array(base).astype(int)
    rgb = a[..., :3]
    claro = (a[..., 3] > 150) & (rgb.mean(2) > 140) & ((rgb.max(2) - rgb.min(2)) < 25)
    j = np.array(jp_img).astype(int)
    letras_jp = (j[..., :3].mean(2) < 70) & (j[..., 3] > 200) & (np.abs(j - a).sum(-1) > 60)
    letras_jp[95:] = False
    permitido = claro.copy()                            # oval: sempre dentro (sem herdar o vazamento das frases JP longas)
    permitido[91:] = False                              # ícone □ logo abaixo (y ≈ 92–110)
    ys, xs = np.where(letras_jp)
    if len(ys):
        cx_j, cy_j, h_j = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, ys.max() - ys.min() + 1
    else:
        cx_j, cy_j, h_j = CX, CY, 29
    est = at.Estilo("jp_black", 34, tam_min=12, cor=PRETO, contornos=[(3, BRANCO)],
                    sombra=(0, 0, 1.2, (255, 255, 255, 200)), entrelinha=0.92)
    f = at._fonte("jp_black", 100)
    bb = f.getbbox("H")
    cap = (bb[3] - bb[1]) / 100
    alvo = int(round(h_j * ALVO_MAIUSCULA / cap))
    H, W = permitido.shape
    k_dil = np.ones((3, 3), np.uint8)                   # a LETRA preta + 1 px tem de ficar no branco; o contorno branco
                                                        # (3 px) pode cobrir a borda verde, como no JP

    def cabe(texto, t):
        m = np.array(at._bloco_mask(texto, est, t)) > 0
        mh, mw = m.shape
        md = cv2.dilate(np.pad(m, 4).astype(np.uint8), k_dil) > 0
        for dy in (0, -3, 3, -6, 6, -9, 9, -12, -15):
            for dx in (0, -4, 4, -8, 8):
                cx, cy = cx_j + dx, cy_j + dy
                x0, y0 = int(round(cx - mw / 2)) - 4, int(round(cy - mh / 2)) - 4
                if x0 < 0 or y0 < 0 or x0 + md.shape[1] > W or y0 + md.shape[0] > H:
                    continue
                if not (md & ~permitido[y0:y0 + md.shape[0], x0:x0 + md.shape[1]]).any():
                    return cx, cy
        return None

    def melhor_tam(texto):
        for t in range(alvo, 13, -1):
            pos = cabe(texto, t)
            if pos:
                return t, pos
        return None, None

    t1, p1 = melhor_tam(txt)
    escolha = (t1, txt, p1) if t1 else None
    pal = txt.split(" ")
    if len(pal) > 1 and (t1 is None or t1 < alvo):
        cands = []
        for k in range(1, len(pal)):
            t2txt = " ".join(pal[:k]) + "\n" + " ".join(pal[k:])
            t2, p2 = melhor_tam(t2txt)
            if t2:
                l1, l2 = t2txt.split("\n")
                solta = 2 if min(len(l1), len(l2)) <= 3 and max(len(l1), len(l2)) >= 9 else 0
                cands.append((t2 - 0.5 * abs(len(l1) - len(l2)) - solta, t2, t2txt, p2))   # tamanho, sem palavra solta
        if cands:
            c = max(cands)[1:]
            if escolha is None or c[0] > escolha[0] + 3:      # 1 linha se ficar a ≤ 3 px do tamanho em 2 linhas
                escolha = (c[0], c[1], c[2])
    if escolha is None:                                  # não deveria acontecer: cai no layout antigo
        return desenhar(base, txt)
    t, texto, (cx, cy) = escolha
    at.escrever(im, (cx - 250, cy - 60, cx + 250, cy + 60), texto, est, tam=t)
    REGISTRO_V2.append({"pt": txt, "tam": t, "alvo": alvo, "linhas": texto.count("\n") + 1,
                        "maiuscula_sobre_jp": round(t * cap / h_j, 2)})
    return im


REGISTRO_V2 = []


# 28/10 (Mike: "altura das letras PT equivalente à do JP e consistente entre os balões"): v3 — alvo 34 px (maiúscula PT
# ≈ 88 % da altura dos caracteres JP, 29 px; o tamanho mais comum da entrega); 1 linha se couber, senão 2 linhas com
# entrelinha 0,85, até 34 px. Teste pixel a pixel: a letra preta + 1 px fica no branco do balão (ovais) ou na faixa de
# texto que a entrega já usava (espinhos, aprovada); centro = meio do branco do balão na linha do texto JP. PISO: só
# substitui a versão da entrega quando o texto fica ≥ 3 px MAIOR — nenhum balão diminui (os outros ficam idênticos à entrega).
ALVO_V3 = 34
# 30/10 (decisões do Mike): TODOS os balões brancos em 25 px, SEMPRE em 1 linha (pode passar da largura do balão, como o JP
# faz nas frases longas), centralizados no eixo do □ de cada balão, com a mesma linha de base (centro das maiúsculas na
# altura do texto JP, y 61,5). None = layouts anteriores (entrega/v2/v3).
TAM_PADRAO = 25
CY_TEXTO = 61.5                                      # mediana do centro vertical do texto JP nos 242 balões


def centro_botao(jp_img):
    """x do centro do □ deste balão (medido no JP: 256 ou 257, conforme o balão)."""
    a = np.array(jp_img).astype(int)
    z = a[86:120, 232:282]
    cinza = (z[..., :3].max(2) - z[..., :3].min(2) < 14) & (z[..., :3].mean(2) < 215) & (z[..., 3] > 200)
    xs = np.where(cinza.sum(0) >= 2)[0]
    return (xs.min() + xs.max()) / 2 + 232


def desenhar_linha(base, txt, jp_img):
    """1 linha, TAM_PADRAO, centro horizontal = centro do □, linha de base fixa."""
    import arte_texto as at
    est = at.Estilo("jp_black", TAM_PADRAO, tam_min=TAM_PADRAO, cor=PRETO, contornos=[(3, BRANCO)],
                    sombra=(0, 0, 1.2, (255, 255, 255, 200)))
    f = at._fonte("jp_black", TAM_PADRAO)
    h = f.getbbox("H", anchor="ls")
    linha_base = CY_TEXTO - (h[1] + h[3]) / 2
    t = f.getbbox(txt, anchor="ls")
    cy = linha_base + (t[1] + t[3]) / 2                # centro do bloco cortado, com a linha de base fixa
    cx = centro_botao(jp_img)
    m = np.array(at._bloco_mask(txt, est, TAM_PADRAO))
    colunas = np.where((m > 128).any(0))[0]             # centro pela tinta sólida (sem a franja de antialias)
    px = int(round(cx - (colunas.min() + colunas.max()) / 2))
    caixa = (px, cy - 60, px + m.shape[1], cy + 60)
    from dataclasses import replace
    fundo = anel_verde(base, caixa, txt, est)
    im = fundo.copy()
    at.escrever(im, caixa, txt, est, tam=TAM_PADRAO)
    fora = fundo.copy()                                # fora do balão, sem o brilho branco (cobriria o verde)
    at.escrever(fora, caixa, txt, replace(est, sombra=None), tam=TAM_PADRAO)
    a = np.array(im)
    a[np.array(base)[..., 3] < 128] = np.array(fora)[np.array(base)[..., 3] < 128]
    return Image.fromarray(a, "RGBA")


# 30/10 (Mike): quando a letra sai da área do balão, o JP tem um contorno verde além do branco (medido nos 141 balões JP que
# saem: letra preta, branco até ~3 px, verde da borda até ~5 px; sem sombra). O anel vai POR BAIXO do balão: só aparece
# do lado de fora, inclusive em letra metade dentro e metade fora.
R_VERDE = 1.6
# 30/11: anel por cima da sombra dos espinhos (ver anel_verde). OREIMO_ANEL_LEGADO=1 reproduz byte a byte a saída antiga (auditoria).
import os as _os  # noqa: E402
ANEL_LEGADO = _os.environ.get("OREIMO_ANEL_LEGADO") == "1"


def anel_verde(base, caixa, txt, est):
    """Balão sobre o anel verde do texto (contorno branco + R_VERDE px). Fora do texto, igual ao balão."""
    import arte_texto as at
    import cv2
    from dataclasses import replace
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    at.escrever(camada, caixa, txt, replace(est, sombra=None), tam=TAM_PADRAO)
    cheio = np.array(camada)[..., 3] > 128
    d = cv2.distanceTransform((~cheio).astype(np.uint8), cv2.DIST_L2, 5)
    anel = np.zeros(cheio.shape + (4,), np.uint8)
    anel[..., :3] = VERDE[:3]
    anel[..., 3] = (np.clip(R_VERDE - d + 0.5, 0, 1) * 255).astype(np.uint8)
    im = Image.fromarray(anel, "RGBA")
    im.alpha_composite(base)
    # fora do anel e em todo o balão os pixels ficam intactos: o branco do balão não é 100 % opaco (alfa ~247–250) e deixaria
    # o verde vazar, e a composição arredondaria os semitransparentes (borda, sombra, □)
    b = np.array(base)
    saida = np.array(im)
    manter = (anel[..., 3] == 0) | (b[..., 3] >= 128)
    if not ANEL_LEGADO:
        # 30/11 (Mike): a SOMBRA escura semitransparente dos espinhos também tem α ≥ 128 e bloqueava o anel — o branco do texto
        # encostava direto na sombra cinza (falha em 119 balões do D1 e 47 do D2). Como no JP (branco → anel → sombra), o anel
        # passa POR CIMA da sombra; o corpo do balão (branco, borda colorida, □) continua intacto.
        bi = b.astype(int); croma = bi[..., :3].max(-1) - bi[..., :3].min(-1)
        sombra = (bi[..., 3] < 236) & (croma < 24) & (bi[..., :3].mean(-1) < 170) & (anel[..., 3] > 0)
        manter &= ~sombra
        sobre = Image.fromarray(np.where(sombra[..., None], b, 0).astype(np.uint8), "RGBA")
        sobre.alpha_composite(Image.fromarray(np.where(sombra[..., None], anel, 0).astype(np.uint8), "RGBA"))
        saida[sombra] = np.array(sobre)[sombra]
    saida[manter] = b[manter]
    return Image.fromarray(saida, "RGBA")


def layout_v3(base, txt, jp_img):
    """-> (tamanho, texto com \n, cx, cy) do maior layout v3, ou None."""
    import arte_texto as at
    import cv2
    a = np.array(base).astype(int)
    rgb = a[..., :3]
    claro = (a[..., 3] > 150) & (rgb.mean(2) > 140) & ((rgb.max(2) - rgb.min(2)) < 25)
    perm_estrito = claro.copy()
    perm_estrito[91:] = False
    perm = claro.copy()
    if forma(jp_img) == "espinho":
        _b, faixa = limpar(jp_img)
        x0, x1 = _interior(base)
        c = (faixa[0] + faixa[1]) / 2
        meia = max((x1 - x0) / 2, (faixa[1] - faixa[0]) / 2)
        perm[36:89, int(max(6, c - meia)):int(min(506, c + meia))] = True
    perm[91:] = False
    j = np.array(jp_img).astype(int)
    lj = (j[..., :3].mean(2) < 70) & (j[..., 3] > 200) & (np.abs(j - a).sum(-1) > 60)
    lj[95:] = False
    ys, _xs = np.where(lj)
    cy = (ys.min() + ys.max()) / 2 if len(ys) else CY
    row = claro[int(cy)]
    xl = xr = CX
    while xl > 0 and row[xl - 1]:
        xl -= 1
    while xr < row.size - 1 and row[xr + 1]:
        xr += 1
    cx = (xl + xr) / 2
    est = at.Estilo("jp_black", ALVO_V3, tam_min=12, cor=PRETO, contornos=[(3, BRANCO)],
                    sombra=(0, 0, 1.2, (255, 255, 255, 200)), entrelinha=0.85)
    k3 = np.ones((3, 3), np.uint8)
    k11 = np.ones((11, 11), np.uint8)                     # letra + contorno branco 3 px + 2 px de folga
    icone = np.zeros(perm.shape, bool)
    icone[87:118, 240:273] = True                         # □ (medido: x 242–270, y 89–115 nos 242) + 2 px

    def cabe(texto, t, perm=perm):
        m = np.array(at._bloco_mask(texto, est, t)) > 0
        mh, mw = m.shape
        md = cv2.dilate(np.pad(m, 1).astype(np.uint8), k3) > 0
        mt = cv2.dilate(np.pad(m, 5).astype(np.uint8), k11) > 0     # área total do texto (com o contorno branco)
        # posições em ordem de distância ao centro (o mais centralizado que couber)
        for dy, dx in sorted(((dy, dx) for dy in (0, -3, 3, -6, 6, -9, 9, -12, -15) for dx in (0, -4, 4, -8, 8)),
                             key=lambda p: abs(p[0]) + abs(p[1])):
            x0, y0 = int(round(cx + dx - mw / 2)) - 1, int(round(cy + dy - mh / 2)) - 1
            if x0 < 0 or y0 < 0 or x0 + md.shape[1] > perm.shape[1] or y0 + md.shape[0] > perm.shape[0]:
                continue
            if (md & ~perm[y0:y0 + md.shape[0], x0:x0 + md.shape[1]]).any():
                continue
            xt, yt = x0 - 4, y0 - 4                       # o □ nunca coberto nem encostado pelo texto
            sub = icone[max(0, yt):yt + mt.shape[0], max(0, xt):xt + mt.shape[1]]
            mts = mt[max(0, -yt):max(0, -yt) + sub.shape[0], max(0, -xt):max(0, -xt) + sub.shape[1]]
            if (mts & sub).any():
                continue
            return dy, dx
        return None

    def maior(texto, tmax=None):
        for t in range(tmax or ALVO_V3, 13, -1):
            pos = cabe(texto, t)
            if pos is not None:
                return t, pos
        return None, None

    t1, d1 = maior(txt)
    melhor = (t1, t1, txt, d1) if t1 else None          # (pontuação, tamanho, texto, dy)
    pal = txt.split(" ")
    if len(pal) > 1 and (t1 or 0) < ALVO_V3:
        for k in range(1, len(pal)):
            t2txt = " ".join(pal[:k]) + "\n" + " ".join(pal[k:])
            t2, d2 = maior(t2txt)
            if not t2:
                continue
            # quebras ruins (CLAUDE.md): artigo/preposição/conjunção no fim da linha ou expressão partida
            # ("O / que disse?", "Por / que", "Que / intromissão!", "É a / Kuroneko?") e palavra curta sozinha
            fim = pal[k - 1].lower().strip(".,!?")
            pen = 6 if fim in FUNCIONAIS else 0
            if min(len(" ".join(pal[:k])), len(" ".join(pal[k:]))) <= 3:
                pen += 3
            sc = t2 - pen
            if melhor is None or sc > melhor[0] + 2:          # 1 linha se ficar a ≤ 2 px de 2 linhas
                melhor = (sc, t2, t2txt, d2)
    if not melhor:
        return None
    _sc, t, texto, (dy, dx) = melhor
    return t, texto, cx + dx, cy + dy, est


FUNCIONAIS = {"o", "a", "os", "as", "um", "uma", "de", "da", "do", "das", "dos", "em", "no", "na", "nos", "nas", "por",
              "pra", "pro", "para", "com", "e", "que", "se", "me", "te", "é", "ou", "mas", "nem"}


REGISTRO_V3 = []


def gerar():
    out = DIR / "pt"
    out.mkdir(parents=True, exist_ok=True)
    moldes = {nm: Image.open(DIR / f"molde_{nm}.png").convert("RGBA") for nm in ("oval", "espinho")}
    n = 0
    for r in carregar():
        jp_img = png_jp(r["imagem"])
        base, faixa = limpar(jp_img)
        if TAM_PADRAO:
            desenhar_linha(base, r["pt"], jp_img).save(out / f"{r['imagem']}.png")
            n += 1
            continue
        if LAYOUT_V2 and r["imagem"] in SO_V2:
            desenhar_v2(base, r["pt"], jp_img).save(out / f"{r['imagem']}.png")
            n += 1
            continue
        im = desenhar(base, r["pt"], None if r["imagem"] in DENTRO else faixa, MARGEM.get(r["imagem"], 0))
        t_ent = ULTIMO_TAM
        v3 = layout_v3(base, r["pt"], jp_img)
        if v3 and v3[0] >= t_ent + 3:                    # ganho visível (≥ 3 px ≈ 10 %); 1–2 px não justificam mexer
            import arte_texto as at
            t, texto, cx, cy, est = v3
            im = base.copy()
            at.escrever(im, (cx - 250, cy - 60, cx + 250, cy + 60), texto, est, tam=t)
            REGISTRO_V3.append((r["imagem"], r["pt"], t_ent, t, texto.count("\n") + 1))
        im.save(out / f"{r['imagem']}.png")
        n += 1
    print(n, "balões ->", out)


def folha():
    rs = carregar()
    cw, ch = 512, 128
    por = 16
    for p in range(0, len(rs), por):
        sh = Image.new("RGBA", (cw * 2, (ch + 14) * min(por, len(rs) - p)), (70, 70, 70, 255))
        d = ImageDraw.Draw(sh)
        for k, r in enumerate(rs[p:p + por]):
            y = k * (ch + 14)
            d.text((4, y + 1), f"{r['imagem']}  {r['jp']}  ->  {r['pt']}",
                   font=ImageFont.truetype(FONTE, 11, index=0), fill=(255, 255, 0, 255))
            sh.alpha_composite(png_jp(r["imagem"]), (0, y + 14))
            sh.alpha_composite(Image.open(DIR / "pt" / f"{r['imagem']}.png").convert("RGBA"), (cw, y + 14))
        sh.convert("RGB").save(DIR / f"folha_{p // por:02d}.png")
    print("folhas em", DIR)


if __name__ == "__main__":
    {"gerar": gerar, "folha": folha}[sys.argv[1]]()
