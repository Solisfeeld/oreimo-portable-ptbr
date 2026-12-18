#!/usr/bin/env python3
"""Letreiros de missão do minijogo (bd_mstart/bd_mclear/bd_mlost/bd_mcomp), D1 e D2 — CANDIDATAS 01/12 (pedido do Mike). Nada formalizado.

Composição: peça gráfica única (「ミッション開始」 + "Start!" etc. → "Missão" + "Iniciada!" etc.), como nas candidatas atuais
(D1 v1 / D2 v5: RECURSOS_CORRIGIDOS/imagens). Só o lettering muda; o brilho e a paleta saem das MESMAS funções de cada disco
(D1: imagens_texto.halo_jp + na_paleta_jp; D2: o perfil e o degradê de refazer_missao_d2, medidos no JP).

1) "!" = o "!" da linha inglesa do próprio letreiro (EN = a linha inglesa do JP), extraído com o antisserrilhado: D1 1:1 (mesma altura de
   maiúscula); D2 na escala altura-PT / altura-EN (a palavra de baixo do D2 é menor por causa de "Fracassada!").
2) Palavra de baixo: espaçamento = vão médio do inglês do disco (distância horizontal mínima entre letras vizinhas, linha a linha);
   peso = razão traço/altura de maiúscula do inglês do disco (engrossamento do contorno, sem mudar a forma); mesmo corpo nas 4.
   D1 Anton (altura de maiúscula = a do inglês); D2 Bowlby One reta, como a v5 (o maior corpo em que "Fracassada!" cabe).
3) "Missão": D2 = a da v5 (Bowlby One 47,5, referência). D1 = Archivo (grotesca, OFL) peso 900, largura 105, +0,35 px de contorno,
   ajustada para o MESMO tamanho (altura × largura), traço e espaçamento da "Missão" do D2.
4) Margem esquerda x 11 e linhas de base das candidatas atuais. Nada fora do lettering muda (o brilho acompanha as letras).
Saída: candidatas/missao_01dez/d{1,2}/<rec>.png (0444) + medidas.json. Recusa sobrescrever.
  build/venv/bin/python missao_letreiros_01dez.py"""
import contextlib, glob, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = Path(__file__).resolve().parents[1]; E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
OUT = IF / "candidatas/missao_01dez"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(E / "scripts"))
with contextlib.redirect_stdout(io.StringIO()):
    import imagens_texto as it
import refazer_missao_d2 as R2  # noqa: E402

FT = ROOT / "ferramentas/fontes"
ANTON, ARCHIVO, BOWLBY = FT / "anton/Anton-Regular.ttf", FT / "archivo/Archivo[wdth,wght].ttf", E / "fontes_experimentais/BowlbyOne-Regular.ttf"
RECS = (("bd_mstart", "Iniciada"), ("bd_mclear", "Cumprida"), ("bd_mlost", "Fracassada"), ("bd_mcomp", "Completa"))
SS = 4
X0 = 11
CAP_EN_D2 = 26.8          # altura média de maiúscula da linha inglesa do D2 (S, S, F, C), medida por metas_en
# D1: "Missão" (Archivo) topo y 5; palavra de baixo com a linha de base da v1 (y 79)
D1 = dict(W=256, H=88, missao=dict(fonte=ARCHIVO, var=[900, 105], negrito=0.35, corpo=57.0, topo=5), base_baixo=79)
# D2: v5 — "Missão" Bowlby 47,5 linha de base 52; palavra de baixo linha de base 81, reta
D2 = dict(W=256, H=104, missao=dict(fonte=BOWLBY, corpo=47.5, base=52), base_baixo=81, incl=0.0)    # reta, como a v5 e o inglês do D2


# ---------------------------------------------------------------- medição (a mesma régua para EN, PT atual e PT nova)
def letra(a):
    return (a[..., :3].min(-1) > 235) & (a[..., 3] > 230)


def cob(a):
    """cobertura da letra branca numa textura com brilho: min(rgb) entre o tom do brilho junto da letra e 255"""
    a = a.astype(int); m = letra(a); mn = a[..., :3].min(-1).astype(float)
    dt = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5)
    ring = (dt >= 1.5) & (dt <= 2.5) & (a[..., 3] > 150)
    g = np.median(mn[ring]) if ring.any() else 0
    c = np.clip((mn - g) / (255 - g), 0, 1) * (a[..., 3] / 255); c[dt > 2] = 0; c[m] = 1
    return c


def linhas(c):
    m = c >= 0.999; rows = np.where(m.any(1))[0]          # núcleo branco (o antisserrilhado das duas linhas pode se tocar)
    gaps = [y for y in range(rows.min(), rows.max()) if not m[y].any()]
    if not gaps:          # linhas encostadas (só nas leituras da folha v3): corta na linha com menos núcleo entre 40 % e 70 % da altura
        r0, r1 = rows.min(), rows.max(); lo, hi = int(r0 + 0.4 * (r1 - r0)), int(r0 + 0.7 * (r1 - r0))
        gaps = [lo + int(np.argmin(m.sum(1)[lo:hi + 1]))]
    return (rows.min(), gaps[0]), (gaps[-1] + 1, rows.max() + 1)


def corta(c, y0, y1):
    z = c.copy(); z[:y0] = 0; z[y1:] = 0; return z


def comps(c, minarea=6):
    lab, n = ndi.label(c > 0.5, np.ones((3, 3)))
    out = []
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) >= minarea:
            out.append(dict(i=i, x0=int(xs.min()), x1=int(xs.max()), y0=int(ys.min()), y1=int(ys.max())))
    return lab, sorted(out, key=lambda d: d["x0"])


def traco(c):
    m = (c > 0.5).astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    P = sum(cv2.arcLength(x, True) for x in cs); return round(2 * float(c.sum()) / P, 2) if P else None


def medir(c):
    """c: cobertura de UMA linha. Altura de maiúscula = altura da 1ª letra; vãos = distância horizontal mínima linha a linha entre
    letras vizinhas (componentes principais; pingos e acentos fora); traço = 2·área/perímetro"""
    lab, cp = comps(c); ys, xs = np.where(c > 0.5)
    alt = max(d["y1"] - d["y0"] for d in cp); main = [d for d in cp if d["y1"] - d["y0"] >= 0.45 * alt]
    g = []
    for a, b in zip(main, main[1:]):
        A, B = lab == a["i"], lab == b["i"]; best = 99
        for y in range(c.shape[0]):
            ra, rb = np.where(A[y])[0], np.where(B[y])[0]
            if len(ra) and len(rb):
                best = min(best, rb.min() - ra.max() - 1)
        if best < 99:
            g.append(int(best))
    cap = main[0]["y1"] - main[0]["y0"] + 1; t = traco(c)
    return dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())], largura=int(xs.max() - xs.min() + 1), altura=int(ys.max() - ys.min() + 1),
                altura_maiuscula=int(cap), traco=t, traco_por_altura=round(t / cap, 3), vaos=g, vao_medio=round(float(np.mean(g)), 2) if g else None,
                tinta=round(float(c.sum()), 1))


# ---------------------------------------------------------------- composição
def glifo(ch, fonte, corpo, W, H, base, var=None, incl=0.0):
    f = ImageFont.truetype(str(fonte), int(round(corpo * SS)))
    if var:
        f.set_variation_by_axes(var)
    m = Image.new("L", (W * SS, H * SS), 0); ImageDraw.Draw(m).text((W * SS // 4, base * SS), ch, font=f, fill=255, anchor="ls")
    if incl:
        m = m.transform(m.size, Image.AFFINE, (1, incl, -incl * base * SS, 0, 1, 0), Image.BICUBIC)
    return np.array(m)


def negrito(m, r):
    if not r:
        return m
    d = cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5)
    return np.maximum(m, np.clip((r * SS - d + 0.5) * 255, 0, 255)).astype(np.uint8)


def montar(glifos, gap, x_ink, W, H, tol=0.03):
    """encaixa cada glifo à distância horizontal mínima `gap` px (linha a linha, tolerância vertical tol·altura) do anterior"""
    out = np.zeros((H * SS, W * SS), np.uint8); prev = None; k = None
    for g in glifos:
        b = g > 127; xs = np.where(b.any(0))[0]
        if prev is None:
            dx = int(round(x_ink * SS)) - xs.min()
        else:
            if k is None:
                ys = np.where(b.any(1))[0]; k = max(1, int(tol * (ys.max() - ys.min())))
            rd = np.array([np.where(r)[0].max() if r.any() else -10 ** 6 for r in prev])
            le = np.array([np.where(r)[0].min() if r.any() else 10 ** 6 for r in b])
            rdm = np.array([rd[max(0, i - k):i + k + 1].max() for i in range(len(rd))])
            dx = int(round((rdm - le).max() + 1 + gap * SS))
        g2 = np.zeros_like(g)
        if dx >= 0:
            g2[:, dx:] = g[:, :g.shape[1] - dx]
        else:
            g2[:, :dx] = g[:, -dx:]
        out = np.maximum(out, g2); prev = g2 > 127
    return out


def baixa(m, W, H):
    return cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)


def jp_png(d, rec):
    return np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__{rec}.gim.png"))[0]).convert("RGBA"))


def atual_png(d, rec):
    return np.array(Image.open(E / f"RECURSOS_CORRIGIDOS/imagens/d{d}_{rec}_v{'1' if d == '1' else '5'}.png").convert("RGBA"))


def exclamacao_en(a):
    """cobertura do '!' da linha inglesa (haste + ponto) com o antisserrilhado; devolve (recorte, altura da maiúscula EN)"""
    c = cob(a); _, (b0, b1) = linhas(c); cb = corta(c, b0, b1)
    lab, cp = comps(cb, 1); alt = max(d["y1"] - d["y0"] for d in cp)
    altos = [d for d in cp if d["y1"] - d["y0"] >= 0.45 * alt]; barra = altos[-1]
    sel = np.isin(lab, [d["i"] for d in cp if d["x0"] >= barra["x0"] - 1])
    outros = (cb > 0.5) & ~sel
    perto = cv2.distanceTransform((~sel).astype(np.uint8), cv2.DIST_L2, 5) <= 1.5
    longe = cv2.distanceTransform((~outros).astype(np.uint8), cv2.DIST_L2, 5)
    dsel = cv2.distanceTransform((~sel).astype(np.uint8), cv2.DIST_L2, 5)
    mascara = perto & (dsel < longe)
    ex = np.where(mascara, cb, 0); ys, xs = np.where(ex > 0)
    return ex[ys.min():ys.max() + 1, xs.min():xs.max() + 1], altos[0]["y1"] - altos[0]["y0"] + 1


def glifo_exclamacao(rec_cov, escala, W, H, base):
    h, w = rec_cov.shape
    g = cv2.resize(rec_cov.astype(np.float32), (max(1, int(round(w * SS * escala))), max(1, int(round(h * SS * escala)))), interpolation=cv2.INTER_CUBIC)
    g = np.clip(g * 255, 0, 255).astype(np.uint8)
    m = np.zeros((H * SS, W * SS), np.uint8); y1 = base * SS; x = W * SS // 4
    m[y1 - g.shape[0]:y1, x:x + g.shape[1]] = g
    return m


def palavra(d, rec, texto, corpo, gap, r):
    P = D1 if d == "1" else D2; W, H = P["W"], P["H"]; base = P["base_baixo"]
    if d == "1":
        gl = [negrito(glifo(ch, ANTON, corpo, W, H, base), r) for ch in texto]
        cap_pt = cap_de(gl[0])
    else:
        gl = [negrito(glifo(ch, BOWLBY, corpo, W, H, base, incl=P["incl"]), r) for ch in texto]
        cap_pt = cap_de(gl[0])
    ex, cap_en = exclamacao_en(jp_png(d, rec))
    # D2: a mesma escala nos 4 — altura de maiúscula do "I" no corpo PT / altura média de maiúscula do inglês do D2 (26,8 px)
    escala = 1.0 if d == "1" else cap_de(glifo("I", BOWLBY, corpo, W, H, base)) / CAP_EN_D2
    gl.append(glifo_exclamacao(ex, escala, W, H, base))
    return montar(gl, gap, X0, W, H), escala


def cap_de(g):
    ys = np.where((g > 127).any(1))[0]; return (ys.max() - ys.min() + 1) / SS


def missao(d):
    P = D1 if d == "1" else D2; W, H = P["W"], P["H"]; M = P["missao"]
    if d == "2":
        f = ImageFont.truetype(str(BOWLBY), int(round(M["corpo"] * SS)))
        m = Image.new("L", (W * SS, H * SS), 0); ImageDraw.Draw(m).text((0, M["base"] * SS), "Missão", font=f, fill=255, anchor="ls"); m = np.array(m)
        xs = np.where((m > 127).any(0))[0]; return np.roll(m, X0 * SS - xs.min(), 1)
    gl = [negrito(glifo(ch, M["fonte"], M["corpo"], W, H, 60, var=M["var"]), M["negrito"]) for ch in "Missão"]
    m = montar(gl, P["gap_missao"], X0, W, H)
    ys = np.where((m > 127).any(1))[0]; return np.roll(m, M["topo"] * SS - ys.min(), 0)


# ---------------------------------------------------------------- brilho de cada disco
def compor_d1(rec, m):
    W, H = D1["W"], D1["H"]; alfa = (baixa(m, W, H) * 255).round().astype(np.uint8)
    camada = np.zeros((H, W, 4), np.uint8); camada[..., :3] = 255; camada[..., 3] = alfa
    xs = np.where((alfa > 127).any(0))[0]
    return np.array(it.na_paleta_jp(rec + ".gim", it.halo_jp(Image.fromarray(camada, "RGBA"), np.array(it.jp(rec + ".gim")), xs.min(), xs.max())))


def compor_d2(rec, m):
    """= refazer_missao_d2.main a partir da máscara (perfil do JP inteiro, sem deslocamento — o mesmo da v5)"""
    jp = jp_png("2", rec); H, W = jp.shape[:2]; R2.LINHA_INGLESA = False; tab = R2.perfil(jp)
    cobm = cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
    d4 = cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5) / SS
    dist = cv2.resize(d4, (W, H), interpolation=cv2.INTER_AREA)
    halo = np.stack([np.interp(dist, tab[:, 0], tab[:, k]) for k in range(1, 5)], -1)
    halo[..., 3] = np.where(dist > 11.5, 0, halo[..., 3])
    let_j = (jp[..., :3].min(2) > 235) & (jp[..., 3] > 230)
    dj = cv2.distanceTransform((~let_j).astype(np.uint8), cv2.DIST_L2, 5)
    perto = (dj >= 1.5) & (dj <= 4) & ~let_j & (jp[..., 3] > 100)
    cent, cols = [], []
    for x0 in range(0, W, 16):
        mm = perto.copy(); mm[:, :x0] = False; mm[:, x0 + 16:] = False
        if mm.sum() >= 10:
            cent.append(x0 + 8); cols.append(np.median(jp[mm][:, :3].astype(float), 0))
    cols = np.array(cols); media = cols.mean(0)
    desvio = np.stack([np.interp(np.arange(W), cent, cols[:, k] - media[k]) for k in range(3)], -1)
    peso = np.clip((8 - dist) / 4, 0, 1)[..., None]
    halo[..., :3] = np.clip(halo[..., :3] + desvio[None] * peso, 0, 255)
    out = np.zeros((H, W, 4)); c = cobm[..., None]
    out[..., :3] = 255 * c + halo[..., :3] * (1 - c); out[..., 3] = 255 * cobm + halo[..., 3] * (1 - cobm)
    o = out.round().clip(0, 255).astype(np.uint8)
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(o.reshape(-1, 4).astype(float), axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8); o[o[..., 3] == 0] = 0
    return o


# ---------------------------------------------------------------- ajuste dos parâmetros pelas metas
def media(xs):
    return float(np.mean([x for x in xs if x is not None]))


def metas_en(d):
    ms = []
    for rec, _ in RECS:
        c = cob(jp_png(d, rec)); _, (b0, b1) = linhas(c); ms.append(medir(corta(c, b0, b1)))
    return dict(vao=media([m["vao_medio"] for m in ms]), razao=media([m["traco_por_altura"] for m in ms]),
                cap=media([m["altura_maiuscula"] for m in ms if True]), por_recurso=ms)


def ajustar_baixo(d, meta):
    P = D1 if d == "1" else D2; W, H = P["W"], P["H"]
    # corpo: D1 = altura de maiúscula do inglês; D2 = o maior em que "Fracassada!" cabe até x 243 (brilho dentro da textura)
    if d == "1":
        corpo = min(np.arange(26, 36, 0.25), key=lambda c: abs(cap_de(glifo("I", ANTON, c, W, H, P["base_baixo"])) - round(meta["cap"])))
    gap, r = meta["vao"], 0.0
    for _ in range(5):
        if d == "2":
            corpo = 33.0
            while True:
                mm, _e = palavra("2", "bd_mlost", "Fracassada", corpo, gap, r)
                if np.where((baixa(mm, W, H) > 0.5).any(0))[0].max() <= 243:      # brilho (~10 px) inteiro dentro da textura, como na v5
                    break
                corpo -= 0.25
        res = []
        mis = missao(d)
        for rec, txt in RECS:
            # medido com a MESMA régua do inglês: cobertura das letras lida na textura final (com o brilho do disco)
            mm, _e = palavra(d, rec, txt, corpo, gap, r)
            o = compor_d1(rec, np.maximum(mis, mm)) if d == "1" else compor_d2(rec, np.maximum(mis, mm))
            c = cob(o); _, (b0, b1) = linhas(c); res.append(medir(corta(c, b0, b1)))
        vm = media([x["vao_medio"] for x in res]); rz = media([x["traco_por_altura"] for x in res])
        gap += meta["vao"] - vm
        cap = media([x["altura_maiuscula"] for x in res]); r = max(0.0, r + (meta["razao"] - rz) * cap / 2)
    return corpo, gap, r


def main():
    assert not OUT.exists(), OUT
    # "Missão" do D1: espaçamento calibrado para o vão médio da "Missão" do D2
    ref = medir(baixa(missao("2"), D2["W"], D2["H"]))
    D1["gap_missao"] = ref["vao_medio"]
    for _ in range(3):
        m1 = medir(baixa(missao("1"), D1["W"], D1["H"]))
        D1["gap_missao"] += ref["vao_medio"] - m1["vao_medio"]
    params, med = {}, dict(missao_ref_D2=ref)
    for d in ("1", "2"):
        meta = metas_en(d); corpo, gap, r = ajustar_baixo(d, meta)
        params[d] = dict(corpo_baixo=round(float(corpo), 2), vao_param=round(gap, 3), negrito_px=round(r, 3))
        med[f"D{d}"] = dict(metas_ingles=dict(vao_medio=round(meta["vao"], 2), traco_por_altura=round(meta["razao"], 3), altura_maiuscula=round(meta["cap"], 1)),
                            parametros=params[d], letreiros={})
        P = D1 if d == "1" else D2; W, H = P["W"], P["H"]
        mis = missao(d)
        (OUT / f"d{d}").mkdir(parents=True)
        for rec, txt in RECS:
            baixo, esc = palavra(d, rec, txt, corpo, gap, r)
            m = np.maximum(mis, baixo)
            o = compor_d1(rec, m) if d == "1" else compor_d2(rec, m)
            p = OUT / f"d{d}/{rec}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
            jp = jp_png(d, rec); fora = (o != jp).any(-1) & (o[..., 3] == 0) & (jp[..., 3] == 0)
            med[f"D{d}"]["letreiros"][rec] = dict(png=str(p), escala_exclamacao=round(float(esc), 3), cores=int(len(np.unique(o.reshape(-1, 4), axis=0))),
                                                   missao_exata=medir(baixa(mis, W, H)), baixo_exato=medir(baixa(baixo, W, H)))
    med["D1"]["parametros"]["missao"] = dict(fonte="Archivo", peso=900, largura=105, negrito_px=0.35, corpo=57.0, vao_param=round(D1["gap_missao"], 3))
    j = OUT / "medidas.json"; j.write_text(json.dumps(med, ensure_ascii=False, indent=1, default=int)); j.chmod(0o444)
    print(json.dumps({k: (v if k == "missao_ref_D2" else {"metas": v["metas_ingles"], "par": v["parametros"]}) for k, v in med.items()}, ensure_ascii=False, default=int))


if __name__ == "__main__":
    main()
