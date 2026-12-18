#!/usr/bin/env python3
"""ORN149 PODRE — LETTERING RECONSTRUÍDO DO ZERO (02/12, pedido do Mike). Só o ícone 128×128 (pequeno e cut-in depois).
Fundo: a ARTE LIMPA do Mike (referencias_mike/ORN149_arte_limpa_Mike_02dez.png, 1254×1254 RGB sobre branco) alinhada ao ícone (posição/escala
ajustadas contra o JP fora do kanji: x0 70,88, y0 42,07, escala 8,636 × 8,673) e usada SÓ onde o JP tinha o kanji (+ brilho); fora disso, os px
ORIGINAIS do JP (personagem, vórtice, raios). Transparência recuperada da composição sobre branco (cor → alfa), opacidade calibrada contra o vórtice
do JP fora do kanji, vermelho do vórtice = (R, 0, 0); caveira = a do EN (alinhada à da arte limpa, Δ 0,2 px); emenda suave (σ 0,8 px).
Letras: O e E = cobertura branca ORIGINAL do ROTTEN (desenho, peso, irregularidades e desgaste preservados; E deslocado em px inteiros para o lugar
do N); P, D, R = glifos da referência tipográfica do Mike (referencias_mike/ORN149_ref_tipografica_PODRE_02dez.png; a fonte não está instalada —
glifos da própria captura), escalados (P 33 px = R do ROTTEN, D 24, R 21), inclinados (0°, 12°, 18°) e com o traço igualado à proporção do ROTTEN
(0,135 × altura: P 4,5, D 3,2, R 2,8 px). Vãos entre letras 2,0–2,8 px (ROTTEN 2,0–2,8).
Contorno vermelho = perfil de opacidade da auréola do ROTTEN em função da distância à letra (medido sobre fundo escuro: 0,99 / 0,58 / 0,14 / ~0
a 0,5 / 1,5 / 2,5 / 3,5 px), cor (244, 0, 0) → espessura aparente igual à do inglês com a área branca do traço do inglês.
P8 parcial (paleta dos px não alterados + vagas por ganho). Saída: candidatas/d2/records/podre_reconstrucao_02dez/
  build/venv/bin/python podre_reconstrucao_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]; REF = IF / "referencias_mike"; OUT = IF / "candidatas/d2/records/podre_reconstrucao_02dez"
B = ROOT / "build/imagens/disco2"; S = 4
REGISTRO = (70.88, 42.069, 8.636, 8.673)
LAYOUT = {'P': {'h': 33.0, 'c': (65.03, 24.5), 'ang': 0.0}, 'D': {'h': 24.0, 'c': (93.76, 30.0), 'ang': 12.0}, 'R': {'h': 21.0, 'c': (104.65, 44.5), 'ang': 18.0}}
EN_DESLOC = {'O': (0, 0), 'E': (13, -3)}
COR_HALO = np.array([244., 0., 0.]); K_PESO = 0.135


def ler(p):
    return np.array(Image.open(p).convert("RGBA")).astype(np.float32)


def over_branco(a):
    return a[..., :3] * a[..., 3:] / 255 + 255 * (1 - a[..., 3:] / 255)


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def de_pm(x):
    rgb = np.where(x[..., 3:] > 0, x[..., :3] * 255 / np.maximum(x[..., 3:], 1e-6), 255)
    return np.dstack([rgb, x[..., 3]]).round().clip(0, 255).astype(np.uint8)


def limpa_128(L, K=8):
    x0, y0, sx, sy = REGISTRO; M = np.float32([[sx / K, 0, x0 + sx / (2 * K) - 0.5], [0, sy / K, y0 + sy / (2 * K) - 0.5]])
    big = cv2.warpAffine(L, M, (128 * K, 128 * K), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return big.reshape(128, K, 128, K, 3).mean((1, 3))


def fundo_limpo(jp, en):
    L = np.array(Image.open(REF / "ORN149_arte_limpa_Mike_02dez.png").convert("RGB")).astype(np.float32)
    c = limpa_128(L); a = 1 - c.min(-1) / 255
    rec = np.dstack([np.where(a[..., None] > 1e-3, (c - 255 * (1 - a[..., None])) / np.maximum(a[..., None], 1e-3), 255).clip(0, 255), a * 255])
    lum = jp[..., :3] @ np.array([.299, .587, .114]); pers = (lum < 110) & (jp[..., 3] > 200) & (jp[..., 0] < 170)
    zona = np.zeros((128, 128), bool); zona[0:96, 40:128] = True
    branco_jp = (jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200)
    kanji = ((np.abs(c - over_branco(jp)).max(-1) > 45) | ndi.binary_dilation(branco_jp, iterations=3)) & zona & ~pers
    kanji = ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(kanji, iterations=2)), iterations=2) & zona & ~pers
    viz = ~ndi.binary_dilation(kanji, iterations=3) & ~pers & (jp[..., 0] > 150) & (jp[..., 1] < 60)
    ar = rec[..., 3][viz]; aj = jp[..., 3][viz]; xs, ys = [0.0], [0.0]
    for b0, b1 in zip(np.linspace(0, 255, 18)[:-1], np.linspace(0, 255, 18)[1:]):
        s = (ar >= b0) & (ar < b1)
        if s.sum() > 8:
            xs.append(float(np.median(ar[s]))); ys.append(float(np.median(aj[s])))
    xs.append(255.0); ys.append(255.0); ys = list(np.maximum.accumulate(ys))
    novo = rec.copy(); novo[..., 3] = np.interp(rec[..., 3], xs, ys); novo[(rec[..., 0] > 150) & (rec[..., 1] < 90), 1:3] = 0
    peso = np.clip(ndi.gaussian_filter(kanji.astype(float), 0.8), 0, 1) * (~pers)
    out = de_pm(pm(novo) * peso[..., None] + pm(jp) * (1 - peso[..., None]))
    sk = (np.minimum(en[..., 1], en[..., 2]) > 150) & (en[..., 3] > 200); z = np.zeros((128, 128), bool); z[42:68, 58:88] = True
    sk = ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(sk & z, iterations=1)), iterations=1)
    out[sk] = en[sk].round().astype(np.uint8)
    return out, dict(area_substituida=peso > 0.01, caveira=sk, personagem=pers, curva_alfa=[(round(a_), round(b_)) for a_, b_ in zip(xs, ys)])


def en_letras(en):
    w = np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255; reg = np.zeros((128, 128), bool); reg[0:72, 55:128] = True; reg[45:70, 58:90] = False
    lab, _ = ndi.label((w >= 0.5) & reg, np.ones((3, 3))); return w, lab, reg


def perfil_aureola(en, fundo):
    """alfa da auréola vermelha do ROTTEN em função da distância à letra (sobre fundo escuro do fundo limpo)"""
    w, lab, reg = en_letras(en); W = lab > 0; d = ndi.distance_transform_edt(~W)
    A = en[..., 3] / 255; b = fundo[..., 3] / 255; h = np.clip((A - b) / np.maximum(1 - b, 1e-3), 0, 1); ok = (b < 0.35) & reg & ~W
    D, H = [0.0], [1.0]
    for r in np.arange(0.5, 6.5, 1.0):
        m = ok & (d > r - 0.5) & (d <= r + 0.5)
        if m.sum() > 5:
            D.append(float(r)); H.append(float(np.median(h[m])))
    return np.array(D), np.minimum.accumulate(np.array(H))


def glifos_ref():
    ref = 1 - np.array(Image.open(REF / "ORN149_ref_tipografica_PODRE_02dez.png").convert("L")).astype(np.float32) / 255
    ink = ref.sum(0); corte = 44 + int(np.argmin(ink[44:48])) + 1           # P termina no bojo (col. 46); O começa na 47
    out = {}
    for k, (a, b) in {"P": (31, corte), "D": (71, 96), "R": (96, 115)}.items():
        g = ref[:, a:b].copy(); ys = np.where(g.max(1) > 0.1)[0]; out[k] = g[ys.min():ys.max() + 1]
    return out


def traco(cov):
    m = cov >= 0.5; d = ndi.distance_transform_edt(m); r = m & (d >= ndi.maximum_filter(d, 3)) & (d >= 1); return 2 * np.median(d[r]) / S


def poe_glifo(g, altura, cx, cy, ang, peso_alvo):
    s = altura * S / g.shape[0]; G = cv2.resize(g, (max(1, int(round(g.shape[1] * s))), int(round(g.shape[0] * s))), interpolation=cv2.INTER_CUBIC)
    pad = int(altura * S * 0.6); G = np.pad(G, pad); h, w = G.shape
    G = np.clip(cv2.warpAffine(G, cv2.getRotationMatrix2D((w / 2, h / 2), -ang, 1.0), (w, h), flags=cv2.INTER_CUBIC), 0, 1)
    t = traco(G); delta = (peso_alvo - t) / 2 * S
    if abs(delta) > 0.2:
        m = G >= 0.5; sd = ndi.distance_transform_edt(~m) - ndi.distance_transform_edt(m); G = np.clip(0.5 - (sd - delta) / 1.5, 0, 1)
    C = np.zeros((128 * S, 128 * S), np.float32); x0 = int(round(cx * S - w / 2)); y0 = int(round(cy * S - h / 2))
    ys0, xs0 = max(0, -y0), max(0, -x0); yd, xd = max(0, y0), max(0, x0); hh = min(h - ys0, 128 * S - yd); ww = min(w - xs0, 128 * S - xd)
    C[yd:yd + hh, xd:xd + ww] = G[ys0:ys0 + hh, xs0:xs0 + ww]
    return C, t


def reduz(C):
    return C.reshape(128, S, 128, S).mean((1, 3))


def compor(fundo, en, HD, HA):
    g = glifos_ref(); w, lab, _ = en_letras(en); letras = {}; pesos = {}
    for k, p in LAYOUT.items():
        letras[k], t = poe_glifo(g[k], p["h"], *p["c"], p["ang"], K_PESO * p["h"]); pesos[k] = dict(traco_ref_na_altura=round(t, 2), alvo=round(K_PESO * p["h"], 2))
    for k, i in {"O": 3, "E": 6}.items():
        cov = np.where(ndi.binary_dilation(lab == i, iterations=1), w, 0).astype(np.float32); dx, dy = EN_DESLOC[k]
        letras[k] = np.kron(np.roll(np.roll(cov, dy, 0), dx, 1), np.ones((S, S), np.float32))
    U = np.maximum.reduce(list(letras.values())); dist = ndi.distance_transform_edt(U < 0.5) / S
    h = reduz((np.interp(dist, HD, HA) * (U < 0.5) + (U >= 0.5)).astype(np.float32)); cw = reduz(U)
    x = np.concatenate([COR_HALO * h[..., None], h[..., None] * 255], -1) + pm(fundo.astype(float)) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.0) * cw[..., None], cw[..., None] * 255], -1) + x * (1 - cw[..., None])
    isolado = de_pm(np.concatenate([np.full(3, 255.0) * cw[..., None], cw[..., None] * 255], -1)
                    + np.concatenate([COR_HALO * h[..., None], h[..., None] * 255], -1) * (1 - cw[..., None]))
    return de_pm(x), {k: reduz(C) for k, C in letras.items()}, cw, h, isolado, pesos


def revisao(o, letras, jp, info):
    gap = lambda a, b: float(ndi.distance_transform_edt(~a)[b].min()); mm = {k: v >= 0.5 for k, v in letras.items()}; ordem = ["P", "O", "D", "R", "E"]
    cf = {}
    for k, m in mm.items():
        f = ndi.binary_fill_holes(m) & ~m; fl, fk = ndi.label(f); cf[k] = sorted(int(s) for s in ndi.sum(f, fl, range(1, fk + 1)) if s >= 2)
    caixas = {k: [int(v) for v in (np.where(m)[1].min(), np.where(m)[1].max(), np.where(m)[0].min(), np.where(m)[0].max())] for k, m in mm.items()}
    letra_ou_aureola = ndi.binary_dilation(np.maximum.reduce(list(mm.values())), iterations=5)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
    fora = ~info["area_substituida"] & ~info["caveira"] & ~letra_ou_aureola
    branco_jp = (jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200)
    resid = branco_jp & info["area_substituida"] & ~letra_ou_aureola & ~info["caveira"] & ((o[..., :3].min(-1) > 200) & (o[..., 3] > 200))   # só onde o kanji existia
    return dict(vaos_entre_letras={f"{a}-{b}": round(gap(mm[a], mm[b]), 2) for a, b in zip(ordem, ordem[1:])},
                contraformas=cf, caixas_xyxy=caixas, letras_separadas=bool(all(gap(mm[a], mm[b]) > 0.9 for a, b in zip(ordem, ordem[1:]))),
                fora_da_area_trabalhada_identico_ao_JP=bool((vis(o)[fora] == vis(jp.astype(np.uint8))[fora]).all()),
                px_fora_da_area_trabalhada=int(fora.sum()), personagem_intacta=bool((vis(o)[info["personagem"]] == vis(jp.astype(np.uint8))[info["personagem"]]).all()),
                residuo_branco_do_kanji_px=int(resid.sum()))


def main():
    OUT.mkdir(exist_ok=False)
    jp = ler(B / "jp/image_ornament__ORN149.gim.png"); en = ler(B / "en/image_ornament__ORN149.gim.png")
    fundo, info = fundo_limpo(jp, en); HD, HA = perfil_aureola(en, fundo.astype(np.float32))
    bruto, letras, cw, h, isolado, pesos = compor(fundo, en, HD, HA)
    jp8 = jp.astype(np.uint8); mud = (bruto != jp8).any(-1)
    fixas = np.unique(jp8[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, bruto[mud], 256 - len(fixas))
    o = jp8.copy(); o[mud] = q; o[o[..., 3] == 0] = (255, 255, 255, 0)
    for nome, im in (("ORN149_ornament_reconstruido.png", o), ("lettering_isolado.png", isolado), ("fundo_limpo.png", fundo)):
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    res = dict(registro_arte_limpa=REGISTRO, curva_alfa_arte_limpa_para_JP=info["curva_alfa"], perfil_aureola_ROTTEN=dict(dist=HD.round(2).tolist(), alfa=HA.round(3).tolist()),
               layout=LAYOUT, deslocamento_O_E_do_ROTTEN=EN_DESLOC, peso_dos_glifos=pesos, px_area_substituida=int(info["area_substituida"].sum()),
               px_alterados_vs_JP=int(mud.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), revisao=revisao(o, letras, jp, info))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
