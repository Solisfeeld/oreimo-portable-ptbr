#!/usr/bin/env python3
"""Imagens com texto do Disco 2 → PT-BR, sempre a partir dos originais JP do próprio Disco 2 (build/imagens/disco2/jp/).

Métodos do Disco 1 (ornamentos.py), aplicados à arte do Disco 2:
  * Records 「はい」/「いいえ」 (ORN100/ORN101): exceção funcional, como o "CUIDADO!" do Disco 1 — o jogador escolhe a
    resposta da abertura só pelo ícone; o texto branco à mão sai da faixa verde (inpaint) e entra "Sim"/"Não"
    à mão (Kaushan Script), branco, na inclinação e na área do original. Ícone pequeno da tela derivado (pequeno()).
  * Os demais ícones de Record ficam com a arte JP (decisão do Mike no Disco 1, 25/10).
  * Cut-ins CUT_ORN100–155: "Get!" → "Pegou!" (decisão do Mike no Disco 1, 25/10) com a medição do Disco 1 adaptada
    ao "Get!" laranja do Disco 2 (ornamentos.COR_GET = "laranja"); base = ícone PT (Sim/Não) ou o ícone JP.
Saída: build/imagens/disco2/pt_ui/ (nomes "pasta@NOME.gim.png" como no Disco 1); usada por imagens_pt.aplicar(…, "2").
Rodar com build/venv/bin/python (OpenCV).
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import ornamentos  # noqa: E402
import arte_texto as at  # noqa: E402

JP2 = ROOT / "build" / "imagens" / "disco2" / "jp"
SAIDA = ROOT / "build" / "imagens" / "disco2" / "pt_ui"
ornamentos.JP = JP2                      # as funções do Disco 1 passam a ler as texturas JP do Disco 2
ornamentos.COR_GET = "laranja"           # o "Get!" do Disco 2 é laranja
ornamentos.FONTE_GET = {}                # as exceções de fonte do Disco 1 (k=47) não valem aqui
SIM_NAO = {100: "Sim", 101: "Não"}


def camada_get_jp(ks=range(100, 156), y0=70):
    """A camada "Get!" do Disco 2 é a MESMA nos 56 cut-ins (reconstrução com erro mediano ≤ 1,5/255 nas letras): resolve,
    pixel a pixel, cor G e opacidade a de C = G + (1 − a)·B sobre as 56 artes B (ícone JP) → (G, a) em 128×128
    (só y ≥ y0; acima não há letreiro). Mínimos quadrados em forma fechada (equações normais 4×4 por pixel)."""
    C = np.stack([ornamentos._pm(ornamentos._png(f"image_cutin__CUT_ORN{k}.gim.png")) for k in ks])[:, y0:] / 255
    B = np.stack([ornamentos._pm(ornamentos.grande(k)) for k in ks])[:, y0:] / 255
    n = len(C)
    AtA = np.zeros(C.shape[1:3] + (4, 4))
    Atb = np.zeros(C.shape[1:3] + (4,))
    for c in range(3):
        AtA[..., c, c] = n
        AtA[..., c, 3] = AtA[..., 3, c] = -B[..., c].sum(0)
        AtA[..., 3, 3] += (B[..., c] ** 2).sum(0)
        Atb[..., c] = (C[..., c] - B[..., c]).sum(0)
        Atb[..., 3] += (-B[..., c] * (C[..., c] - B[..., c])).sum(0)
    AtA[..., 3, 3] += ((1 - B[..., 3]) ** 2).sum(0)
    Atb[..., 3] += ((1 - B[..., 3]) * (C[..., 3] - B[..., 3])).sum(0)
    u = np.linalg.solve(AtA + np.eye(4) * 1e-6, Atb[..., None])[..., 0]
    G, a = np.zeros((128, 128, 3)), np.zeros((128, 128))
    a[y0:] = np.clip(u[..., 3], 0, 1)
    G[y0:] = np.clip(u[..., :3], 0, a[y0:, :, None])
    return G, a


def perfil_get_jp():
    """Degradê do miolo do "Get!" JP medido na camada resolvida: o preenchimento é opaco e só varia na vertical
    (desvio horizontal ≈ 1/255 no interior das letras), de laranja (≈ 251,167,54) no topo da letra a creme claro
    (≈ 254,225,189) na base. → (y ↦ (G pré-multiplicado, α), (y_topo, y_base), tabela [(y, r, g, b, α)])."""
    import cv2
    G, a = camada_get_jp()
    rgb = G / np.maximum(a[..., None], 1e-6)
    miolo = (a > 0.9) & (rgb[..., 2] < 0.93) & ((rgb[..., 0] - rgb[..., 2]) > 0.15)   # não branco (contorno), não cinza (sombra)
    miolo[:76] = False
    miolo = cv2.morphologyEx(miolo.astype(np.uint8), cv2.MORPH_OPEN,
                             cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))).astype(bool)
    interior = cv2.erode(miolo.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)   # sem a borda misturada
    ys = [y for y in range(128) if interior[y].sum() >= 8]
    med = np.array([np.median(rgb[y][interior[y]], 0) for y in ys])
    al = np.array([np.median(a[y][interior[y]]) for y in ys])
    coef = [np.polyfit(ys, med[:, c], 3) for c in range(3)]          # curva suave (os dados já são suaves)
    ca = np.polyfit(ys, al, 1)
    ytop, ybot = int(np.where(miolo.any(1))[0].min()), int(np.where(miolo.any(1))[0].max())

    def perfil(y):
        yy = float(np.clip(y, ys[0], ys[-1]))                       # fora das linhas medidas: cor da ponta
        c = np.clip([np.polyval(k, yy) for k in coef], 0, 1)
        al_ = float(np.clip(np.polyval(ca, yy), 0, 1))
        return np.array(c) * al_, al_
    tabela = [(y, *(np.round(med[i] * 255).astype(int)), round(float(al[i]), 3)) for i, y in enumerate(ys)]
    return perfil, (ytop, ybot), tabela


def sombra_get_jp():
    """Sombra do "Get!" JP medida na camada resolvida: CINZA (≈ 129) semitransparente, não preta; deslocamento,
    desfoque e intensidade ajustados pelo mesmo método do Disco 1 → (dx, dy, σ, amp, cor_rgb 0–1)."""
    import cv2
    G, a = camada_get_jp()
    rgb = G / np.maximum(a[..., None], 1e-6)
    lum = rgb[..., 0] * .3 + rgb[..., 1] * .59 + rgb[..., 2] * .11
    forma = (a > 0.9) & (lum > 0.6)
    forma[:76] = False
    fora = ~cv2.dilate(forma.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    fora[:76] = False
    melhor = None
    for dx in range(5):
        for dy in range(5):
            base = np.roll(np.roll(forma.astype(np.float32), dy, 0), dx, 1)
            for sg in (0.4, 0.7, 1.0, 1.4):
                m = cv2.GaussianBlur(base, (0, 0), sg) * (1 - forma)
                v, w = m[fora], a[fora]
                amp = float(np.clip((v * w).sum() / max((v * v).sum(), 1e-6), 0, 1))
                err = float(((amp * v - w) ** 2).sum())
                if melhor is None or err < melhor[0]:
                    melhor = (err, dx, dy, sg, amp)
    sombra = fora & (a > 0.05)
    return (*melhor[1:], np.median(rgb[sombra], 0))


def _compor_get_d2(est, cobertura_letra, cobertura_forma, base_pm):
    """ornamentos._compor_get com sombra de cor (est["sombra_cor"]); sem a chave, igual ao do Disco 1 (preta)."""
    import cv2
    cor = np.asarray(est.get("sombra_cor", (0, 0, 0)), float)
    dx, dy, sg, amp = est["sombra"]
    s = cv2.GaussianBlur(np.roll(np.roll(cobertura_forma.astype(np.float32), dy, 0), dx, 1), (0, 0), sg)
    s = amp * s * (1 - cobertura_forma)
    P = base_pm * (1 - s[..., None])
    P[..., :3] += s[..., None] * cor
    P[..., 3] = base_pm[..., 3] * (1 - s) + s
    anel = np.clip(cobertura_forma - cobertura_letra, 0, 1)
    for camada, cob in (("contorno_par", anel), ("miolo_par", cobertura_letra)):
        perfil = est[camada]
        for y in np.where(cob.max(1) > 0)[0]:
            G, al = perfil(y)
            c = cob[y][:, None]
            a = al * c
            P[y, :, :3] = G * c + (1 - a) * P[y, :, :3]
            P[y, :, 3:4] = a + (1 - a) * P[y, :, 3:4]
    return P


ornamentos._compor_get = _compor_get_d2    # só neste módulo (Disco 2)

_PERFIL = None
_REF = None
_estilo_disco1 = ornamentos.estilo_get


def _referencia():
    """Caixa, caixa do miolo, espessura do contorno e sombra do "Get!" comum: mediana dos cut-ins cuja caixa medida é a
    da maioria (nos outros a arte laranja/branca do fundo contamina a medição, ex. ORN117: caixa até x=127)."""
    from collections import Counter
    caixas = {k: tuple(int(v) for v in ornamentos.caixa_get(k)) for k in CUTS}
    comum = Counter(caixas.values()).most_common(1)[0][0]
    ests = [_estilo_disco1(k) for k in CUTS if caixas[k] == comum]
    cm = Counter(tuple(int(v) for v in e["caixa_miolo"]) for e in ests).most_common(1)[0][0]
    dx, dy, sg, amp, cor = sombra_get_jp()
    return {"caixa": comum, "caixa_miolo": cm, "espessura": float(np.median([e["espessura"] for e in ests])),
            "sombra": (int(dx), int(dy), float(sg), float(amp)), "sombra_cor": tuple(float(c) for c in cor),
            "n": len(ests)}


def estilo_get_d2(k, arte=None):
    """Estilo do Disco 1 com o "Get!" COMUM do Disco 2: caixa, contorno e sombra de referência (_referencia) e o miolo
    trocado pelo degradê medido do "Get!" JP — o ajuste do Disco 1 só via os pixels laranja e não alcançava a base
    clara das letras."""
    global _PERFIL, _REF
    if _PERFIL is None:
        _PERFIL = perfil_get_jp()
    if _REF is None:
        _REF = _referencia()
    est = _estilo_disco1(k, arte)
    est.update({c: _REF[c] for c in ("caixa", "caixa_miolo", "espessura", "sombra", "sombra_cor")})
    est["miolo_par"] = _PERFIL[0]
    return est


ornamentos.estilo_get = estilo_get_d2      # só neste módulo (Disco 2); o Disco 1 usa ornamentos sem esta troca
CUTS = range(100, 156)


def _branco(im):
    a = np.array(im).astype(int)
    return (a[..., :3].min(-1) > 170) & (a[..., 3] > 0) & (np.abs(a[..., 0] - a[..., 2]) < 40)


def sim_nao(k, texto):
    import cv2
    jp = ornamentos.grande(k)
    a = np.array(jp)
    m = _branco(jp)
    ys, xs = np.where(m)
    caixa = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    m8 = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1)
    rgb = cv2.inpaint(np.ascontiguousarray(a[..., :3]).astype(np.uint8), m8, 3, cv2.INPAINT_TELEA)
    # a transparência também é reconstruída: traço que passava da borda da faixa (え) vira fundo transparente
    alfa = cv2.inpaint(np.ascontiguousarray(a[..., 3]).astype(np.uint8), m8, 3, cv2.INPAINT_TELEA)
    limpo = a.copy()
    limpo[..., :3] = np.where(m8[..., None] > 0, rgb, a[..., :3])
    limpo[..., 3] = np.where(m8 > 0, np.where(alfa > 128, 255, 0), a[..., 3])
    # inclinação da faixa: reta pelos centros do texto JP (mínimos quadrados) — o texto acompanha a faixa
    incl = np.degrees(np.arctan(np.polyfit(xs, ys, 1)[0]))
    ss = 4
    W, H = 128 * ss, 128 * ss
    alvo_h = (caixa[3] - caixa[1]) * 0.80 * ss
    tam = 10
    f = at._fonte("pincel_fino", tam * ss)
    while True:
        f = at._fonte("pincel_fino", tam * ss)
        bb = ImageDraw.Draw(Image.new("L", (W, H))).textbbox((0, 0), texto, font=f)
        if bb[3] - bb[1] >= alvo_h or bb[2] - bb[0] >= (caixa[2] - caixa[0]) * ss * 0.95:
            break
        tam += 1
    lay = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(lay)
    bb = d.textbbox((0, 0), texto, font=f)
    cx, cy = (caixa[0] + caixa[2]) / 2 * ss, (caixa[1] + caixa[3]) / 2 * ss
    d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), texto, font=f, fill=255)
    lay = lay.rotate(-incl, resample=Image.BICUBIC, center=(cx, cy)).resize((128, 128), Image.LANCZOS)
    al = np.array(lay).astype(float)[..., None] / 255
    out = limpo.astype(float)
    out[..., :3] = out[..., :3] * (1 - al) + 255 * al
    out[..., 3] = np.maximum(out[..., 3], al[..., 0] * 255)
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGBA"), caixa, incl, tam


def cut_com_get_jp(k, pt):
    cut = np.array(ornamentos._png(f"image_cutin__CUT_ORN{k}.gim.png")).astype(int)
    ico = np.array(ornamentos.grande(k)).astype(int)
    import cv2
    d = np.abs(cut - ico).max(-1)
    forte = (d > 40).astype(np.uint8)
    forte[:55] = 0                       # o "Get!" fica na metade de baixo (caixa_get do Disco 1); acima, só ruído
    perto = cv2.dilate(forte, np.ones((5, 5), np.uint8)) > 0
    get = perto & (d > 6)                # borda suave do "Get!" sim; ruído de compressão longe dele, não
    out = np.array(pt).copy()
    out[get] = cut[get]
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def gerar(so=None):
    SAIDA.mkdir(parents=True, exist_ok=True)
    out, rel = {}, {}
    bases = {}
    for k, t in SIM_NAO.items():
        pt, caixa, incl, tam = sim_nao(k, t)
        bases[k] = pt
        out[f"image_ornament@ORN{k}.gim"] = pt
        out[f"image_main@ORN{k}.gim"] = ornamentos.pequeno(k, pt, base=k)
        rel[k] = dict(texto=t, caixa_jp=caixa, inclinacao=round(incl, 1), tamanho=tam)
    # "Get!" → "Pegou!" em todos os cut-ins (decisão do Disco 1) com o "Get!" comum do Disco 2 (estilo_get_d2: degradê,
    # contorno e sombra medidos na camada resolvida); base = o ícone PT nos Records traduzidos (Sim/Não), o JP nos demais
    for k in CUTS:
        if so and k not in so:
            continue
        out[f"CUT_ORN{k}.gim"] = ornamentos.corte(k, bases.get(k, ornamentos.grande(k)))
    if not so:
        out["sg_title_select.gim.gz"] = titulo()
        out.update(imagens_disco1_adaptadas())
        out.update(diversos_d2())
    for nome, im in out.items():
        im.save(SAIDA / f"{nome}.png")
    return out, rel


J1 = ROOT / "build" / "imagens" / "jp"          # originais JP do Disco 1
P1 = ROOT / "build" / "imagens" / "pt_ui"       # PT aprovadas do Disco 1 (só leitura)
# imagens do Disco 2 que são RECOLORAÇÃO pura das do Disco 1 (mesmo layout e desenho; JP D1 × JP D2 lado a lado):
RECOLORIDAS = {
    "bd_tmenu": "image_block/title/bd_tmenu.gim",          # selecionado verde → rosa
    "bd_tbg": "image_block/title/bd_tbg.gim",              # título do minijogo verde → rosa
    "bd_pmenu": "image_block/game_sharing/bd_pmenu.gim",    # selecionado: pincel branco + verde → pincel preto + rosa
    "sg_auto_skip": "image_main/sg_auto_skip.gim",          # faixas verdes → bege
    "os_icon": "image_main/os_icon.gim",                    # pares de ícones: verde ↔ laranja
}


def _pm_f(a):
    a = a.astype(np.float32)
    return np.concatenate([a[..., :3] * a[..., 3:4] / 255, a[..., 3:4]], -1)


def recolorir(nome, k=6):
    """PT do Disco 2 = PT aprovada do Disco 1 com o mapa de cor JP D1 → JP D2 aprendido POR REGIÃO (cada ícone/pincel é
    uma componente ligada; o mesmo verde pode virar rosa num lugar e continuar verde noutro) a partir dos pares de
    pixels (k vizinhos em RGBA pré-multiplicado). → (imagem, métricas): `erro_jp` = p95 da reconstrução do JP D2 a
    partir do JP D1 com o mapa aprendido na metade dos pixels e testado na outra (≈ 0 ⇔ recoloração pura);
    `dist_pt` = p99 da distância das cores PT à cor JP mais próxima (alta ⇔ o mapa extrapola)."""
    from scipy.spatial import cKDTree
    arq = lambda d: next(f for f in d.glob("*") if f.name.endswith("__" + nome + ".gim.png"))
    a1 = np.array(Image.open(arq(J1)).convert("RGBA"))
    a2 = np.array(Image.open(arq(JP2)).convert("RGBA"))
    p1 = np.array(Image.open(P1 / f"{nome}.gim.png").convert("RGBA"))
    s, d, q = _pm_f(a1), _pm_f(a2), _pm_f(p1)
    uniao = ((a1[..., 3] > 0) | (a2[..., 3] > 0) | (p1[..., 3] > 0)).astype(np.uint8)
    n, rot = cv2.connectedComponents(cv2.dilate(uniao, np.ones((5, 5), np.uint8)))
    out = np.zeros_like(q)
    errs, dists = [], []
    for r in range(1, n):
        m = rot == r
        ys, xs = np.where(m)
        S, D, Q = s[m], d[m], q[m]
        par = ((ys + xs) % 2 == 0)
        t = cKDTree(S[par])
        dd, ii = t.query(S[~par], k=k)
        w = 1 / (dd + 1.0)
        w /= w.sum(1, keepdims=True)
        errs.append(np.abs((D[par][ii] * w[..., None]).sum(1) - D[~par]).max(-1))
        t = cKDTree(S)
        dd, ii = t.query(Q, k=k)
        w = 1 / (dd + 1.0)
        w /= w.sum(1, keepdims=True)
        out[m] = (D[ii] * w[..., None]).sum(1)
        dists.append(dd[:, 0][Q[:, 3] > 0])
    al = np.clip(out[..., 3], 0, 255)
    rgb = np.where(al[..., None] > 0, out[..., :3] * 255 / np.maximum(al[..., None], 1e-6), 0)
    res = np.clip(np.concatenate([rgb, al[..., None]], -1), 0, 255).astype(np.uint8)
    # onde o Disco 1 não editou (PT = JP D1), fica o pixel JP do Disco 2 exato; o mapa só vale no texto PT
    editado = cv2.dilate((np.abs(p1.astype(int) - a1.astype(int)).max(-1) > 8).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    res[~editado] = a2[~editado]
    im = Image.fromarray(res, "RGBA")
    e, dist = np.concatenate(errs), np.concatenate(dists) if dists else np.zeros(1)
    return im, {"erro_jp_p95": round(float(np.percentile(e, 95)), 1), "erro_jp_p99": round(float(np.percentile(e, 99)), 1),
                "dist_pt_p99": round(float(np.percentile(dist, 99)), 1), "regioes": n - 1}


ROSA_SELECIONADO = (241, 158, 194)   # texto selecionado de bd_tmenu e bd_pmenu no Disco 2 (mediana JP; Disco 1: verde)


def _gerador_disco1(fn):
    """Roda um gerador aprovado do Disco 1 (imagens_texto.<fn>) lendo os originais JP do Disco 2 → {nome: imagem}."""
    import contextlib
    import io
    import imagens_texto as it
    antes = it.JP
    it.JP = JP2
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return getattr(it, fn)()
    finally:
        it.JP = antes


def _verde_para(a, regiao, cor, verde, fundo=None):
    """Na região (x0, x1), troca o texto verde `verde` (cobertura k medida pelo canal G; o resto da mistura é o fundo
    `fundo`, preto se None) por `cor` sobre o fundo; se `fundo` é dado, o fundo vira preto (pincel do Disco 2)."""
    x0, x1 = regiao
    r = a[:, x0:x1].astype(np.float32)
    if fundo is None:
        k = np.clip(r[..., 1] / verde[1], 0, 1)
        sel = (r[..., 1] - r[..., 0] > 15) & (r[..., 3] > 0)
        novo = np.array(cor, np.float32) * k[..., None]
    else:
        k = np.clip((fundo[0] - r[..., 0]) / (fundo[0] - verde[0]), 0, 1)   # branco → verde pelo canal R
        sel = r[..., 3] > 0
        novo = np.array(cor, np.float32) * k[..., None]                     # pincel preto + texto na cor
    r[..., :3] = np.where(sel[..., None], novo, r[..., :3])
    a[:, x0:x1] = np.clip(r, 0, 255).astype(np.uint8)
    return a


def imagens_disco1_adaptadas():
    """Imagens exclusivas do Disco 2 refeitas com os métodos aprovados do Disco 1 sobre os originais JP do Disco 2
    (EM REVISÃO; registro em traducao/disco2/sistema/imagens_qa.tsv)."""
    import imagens_texto as it
    out = {}
    out.update(_gerador_disco1("missoes"))                 # 4 faixas do minijogo (104 px de altura no Disco 2)
    menus = _gerador_disco1("menus_bloco")
    a = np.array(menus["bd_tmenu.gim"])
    out["bd_tmenu.gim"] = Image.fromarray(_verde_para(a, (128, 256), ROSA_SELECIONADO, it.VERDE), "RGBA")
    a = np.array(menus["bd_pmenu.gim"])
    out["bd_pmenu.gim"] = Image.fromarray(_verde_para(a, (128, 256), ROSA_SELECIONADO, it.VERDE_EN, (255, 255, 255)), "RGBA")
    out["sg_auto_skip.gim"] = _gerador_disco1("indicadores")["sg_auto_skip.gim"]
    out["os_icon.gim"] = recolorir("os_icon")[0]           # recoloração: ESCOLHA laranja, USAR? verde (cores do D2)
    out["bd_tbg.gim"] = recolorir("bd_tbg")[0]             # recoloração pura (erro 0): verde → rosa
    return out


def _na_paleta(arq_jp, im):
    """imagens_texto.na_paleta_jp com o original do Disco 2: só os pixels editados vão para a cor mais próxima da
    paleta JP (a imagem entra sem reconversão, que alteraria a arte inteira)."""
    j = np.array(Image.open(JP2 / arq_jp).convert("RGBA"))
    a = np.array(im).copy()
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(int)
    dif = (a != j).any(2)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    px, pl = pre(a[dif].astype(float)), pre(pal.astype(float))
    a[dif] = pal[((px[:, None, :] - pl[None, :, :]) ** 2).sum(2).argmin(1)]
    return Image.fromarray(a, "RGBA")


def diversos_d2():
    """Aviso de ficção (CG300A), painéis 「インフォメーション」 (fl_info, fl_info2) e cabeçalho dos Extras (et_bg): o mesmo
    texto e método do Disco 1 (imagens_texto.diversos), com as medidas do Disco 2 — aviso LARANJA (Disco 1: verde) nas
    mesmas linhas (y 83/125/167, centro x 239); fl_info2 com o cabeçalho 2 px à esquerda e 1 px acima; o cabeçalho dos
    Extras deslocado (−30, +1) px (correlação com o do Disco 1)."""
    import imagens_texto as it
    from PIL import ImageFont
    out = {}
    jp2 = lambda n: Image.open(JP2 / n).convert("RGBA")
    # aviso de ficção
    a = np.array(jp2("image_event__CG300A.gim.png"))
    rgb = a[..., :3].astype(int)
    laranja = ((rgb[..., 0] - rgb[..., 2]) > 60) & (rgb[..., 0] > 200) & ((rgb[..., 0] - rgb[..., 1]) > 30)
    laranja[:70] = False
    laranja[200:] = False
    cor = it.amostra(a, laranja & (a[..., 3] > 250) & (rgb[..., 0] > 230))
    a = at.remover(a, at.dilatar_mask(laranja, 3), raio=7)
    im = Image.fromarray(a, "RGBA")
    linhas = ["Esta história é uma obra de ficção e não tem", "nenhuma relação com pessoas, organizações",
              "ou quaisquer outros nomes reais."]
    for tam in range(30, 12, -1):            # mesmo critério do Disco 1 (linha mais larga ≤ 420 px)
        mms = [ornamentos.letreiro(512, 64, x, "arred_preto", tam, cor=cor)[1] for x in linhas]
        if max(np.ptp(np.where((m_ > 0.5).any(0))[0]) + 1 for m_ in mms) <= 420:
            break
    for k, x in enumerate(linhas):
        cam, mm = ornamentos.letreiro(512, 64, x, "arred_preto", tam, cor=cor)
        ys_ = np.where((mm > 0.5).any(1))[0]
        ornamentos.colocar_letreiro(im, cam, mm, 239, 83 + 42 * k + (ys_.max() - ys_.min()))
    out["CG300A.gim"] = im
    # painéis de informação do fluxograma
    for nome, arq, (ox, oy) in (("fl_info.gim", "image_main__fl_info.gim.png", (0, 0)),
                                ("fl_info2.gim", "image_main__fl_info2.gim.png", (-2, -1))):
        a = np.array(jp2(arq))
        rgb = a[..., :3].astype(int)
        verde = ((rgb[..., 1] - rgb[..., 0]) > 12) | ((rgb[..., 1] - rgb[..., 2]) > 12)
        m = np.zeros(verde.shape, bool)
        m[3 + oy:21 + oy, 5 + ox:170 + ox] = True
        a[verde & m] = a[30, 100]
        im = Image.fromarray(a, "RGBA")
        fonte = ImageFont.truetype(str(at.FONTES["arred_preto"]), 14)
        d = ImageDraw.Draw(im)
        x = 10.0 + ox
        for c in "Informações":
            d.text((x, 17 + oy), c, font=fonte, anchor="ls", fill=(89, 214, 0, 255))
            x += fonte.getlength(c) + 0.9
        out[nome] = im
    # cabeçalho dos Extras: só 「おまけ」 → "_Extras" (o nome do jogo fica, como no Disco 1)
    for nome, arq in (("et_bg.gim.gz", "image_title__image_title__et_bg.gim.gz.png"),
                      ("et_bg2.gim.gz", "image_title__image_title__et_bg2.gim.gz.png")):
        dx, dy = -30, 1
        a = np.array(jp2(arq))
        b = np.array(Image.open(J1 / "image_title__image_title__et_bg.gim.gz.png").convert("L")).astype(float)
        g = np.array(Image.fromarray(a).convert("L")).astype(float)
        if np.abs(g[160 + dy:177 + dy, 110 + dx:372 + dx] - b[160:177, 110:372]).mean() > 20:
            continue                                          # cabeçalho noutro lugar: não mexe (fica no QA)
        reg = np.zeros(a.shape[:2], bool)
        reg[162 + dy:175 + dy, 342 + dx:372 + dx] = True
        escuro = a[..., :3].astype(int).mean(2) < 200
        a = at.remover(a, at.dilatar_mask(escuro & reg, 1), raio=3)
        im = Image.fromarray(a, "RGBA")
        at.escrever(im, (342 + dx, 163 + dy, 390 + dx, 174 + dy), "_Extras",
                    it.Estilo("gotica_reg", 11, tam_min=8, cor=(126, 107, 113, 255), contornos=[(0, (0, 0, 0, 0))], alinhar="esq"))
        out[nome] = _na_paleta(arq, im)
    return out


LARANJA_TITULO = (229, 132, 38)   # estado destacado do menu do título do Disco 2 (mediana dos pixels JP; o Disco 1 é verde)


def titulo():
    """sg_title_select do Disco 2: mesma grade, pincéis e rótulos do Disco 1 (imagens_texto.tela_titulo, aprovado),
    desenhados sobre o atlas JP do Disco 2; a única diferença de arte é a 3ª coluna (selecionado), laranja em vez de
    verde → o texto verde dessa coluna é repintado no laranja medido, mantendo a cobertura (antisserrilhado) da letra."""
    import contextlib
    import io
    import imagens_texto as it
    antes = it.JP
    it.JP = JP2
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            im = it.tela_titulo()["sg_title_select.gim.gz"]
    finally:
        it.JP = antes
    a = np.array(im).astype(np.float32)
    reg = a[:, 232:354]
    verde = (reg[..., 1] - reg[..., 0] > 15) & (reg[..., 1] - reg[..., 2] > 25)
    cob = np.clip(reg[..., 1] / 195.0, 0, 1)            # texto verde (141,195,86) sobre o pincel preto
    for c in range(3):
        reg[..., c] = np.where(verde, LARANJA_TITULO[c] * cob, reg[..., c])
    a[:, 232:354] = reg
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


if __name__ == "__main__":
    so = {int(x) for x in sys.argv[1:]} or None
    out, rel = gerar(so)
    print(len(out), "imagens ->", SAIDA, rel)
