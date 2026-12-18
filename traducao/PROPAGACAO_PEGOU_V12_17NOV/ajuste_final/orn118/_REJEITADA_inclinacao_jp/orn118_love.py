#!/usr/bin/env python3
"""Ajuste fino 17/11 — D2 ORN118 (cartão dos dois abraçados): versão INGLESA com "LOVE" = APROVADA (decisão do Mike).
Só correção técnica/visual da versão EN (texto continua "Love"/"LOVE", EXATAMENTE o desenho de letra do EN):
  * cartão (recorte, borda, transparência, cores fora do texto) = o JP original — o EN reamostrou o ícone com menos níveis
    de alfa (43 × 73: 487 px de borda diferentes, até 35 níveis) e trocou a cor de 1.227 px fora do texto;
  * inclinação: o "Love" EN está 5,9° mais deitado que o 大好き JP (13,4° × 19,3°) e o "LOVE" 3,8° (30,2° × 34,0°) → cada
    palavra EN é girada em torno do próprio centroide até a inclinação do texto JP;
  * posição: centroide de cada palavra = centroide do texto JP que ela substitui (diferença era ≤ 1 px);
  * o texto EN é separado do fundo pixel a pixel (desmistura: px = fundo·(1 − a − h) + cor da caneta·a + branco·h, mínimos
    quadrados nos 3 canais) → camadas suaves "tinta" e "aro claro" exatamente como o EN as desenhou (mesma espessura, borda e
    aro); cada uma é girada/transladada a 8× (bicúbico) e reduzida por área, e recomposta sobre o fundo limpo;
  * fundo sob o kana JP: pixel EN onde o EN está limpo; inpaint (TELEA, raio 2) só onde kana JP e texto EN se sobrepõem;
  * paleta = cores da textura JP, escolhidas só entre as de MESMO alfa do pixel JP (alfa = JP em 100 %, ≤ 256 cores, o
    encoder não requantiza); borda do cartão sem tinta = pixel JP exato.
Ícone pequeno (64×48): ornamentos.pequeno a partir do ícone corrigido (mesmo caminho dos emblemas), paleta e alfa do JP.
Saída: ajuste_final/orn118/d2_ORN118_{ornament,main}_love.png + medidas_love.json
  build/venv/bin/python orn118_love.py
"""
import contextlib, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"; RC = E / "RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(RC / "scripts"))
import emblema_d2 as emb  # noqa: E402  (na_paleta)
EN = E / "_trabalho/png/d2/en"
SS = 8
ARO = 0.25
NIT = 0.5


def mascaras(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r > 180) & (g < 110) & (b < 110)
    pink = (r > 180) & (b > 160) & (g < 160) & (r - g > 60)
    zr = np.zeros(red.shape, bool); zr[38:66, 78:122] = True
    zp = np.zeros(red.shape, bool); zp[54:92, 10:56] = True
    return red & zr, pink & zp


def eixo(m):
    ys, xs = np.where(m)
    w, v = np.linalg.eigh(np.cov(np.vstack([xs, ys])))
    ang = np.degrees(np.arctan2(v[1, 1], v[0, 1])) % 180
    return (ang if ang < 90 else ang - 180), xs.mean(), ys.mean()


def desmistura(px, bg, cor, reg):
    """por pixel (na região do texto EN): px = bg·(1 − a − h) + cor·a + branco·h → (a, h) por mínimos quadrados nos 3 canais
    (a = tinta da caneta, h = aro claro); limitado a [0, 1] e a + h ≤ 1"""
    u = (np.array(cor, np.float32) - bg) / 255; v = (255 - bg) / 255; r = (px - bg) / 255
    uu, uv, vv = (u * u).sum(-1), (u * v).sum(-1), (v * v).sum(-1)
    ur, vr = (u * r).sum(-1), (v * r).sum(-1)
    det = uu * vv - uv * uv
    ok = reg & (det > 1e-4)
    a = np.where(ok, (vv * ur - uv * vr) / np.where(ok, det, 1), 0)
    h = np.where(ok, (uu * vr - uv * ur) / np.where(ok, det, 1), 0)
    a, h = np.clip(a, 0, 1), np.clip(h, 0, 1)
    s_ = a + h; f = np.where(s_ > 1, 1 / np.maximum(s_, 1e-6), 1)
    return a * f, h * f


def paleta_alfa_jp(img, jp):
    """cada pixel → a cor mais próxima (espaço pré-multiplicado) ENTRE AS CORES DA PALETA JP QUE TÊM O MESMO ALFA do pixel JP
    nessa posição: resultado só com cores da paleta JP (≤ 256, sem requantização no encoder) e alfa = JP em 100 % dos pixels"""
    o_ = np.array(img).astype(float); j_ = np.array(jp)
    pal = np.unique(j_.reshape(-1, 4), axis=0)
    out = np.zeros_like(j_)
    pre = lambda q: q[..., :3] * q[..., 3:] / 255
    for al in np.unique(j_[..., 3]):
        m = j_[..., 3] == al
        cand = pal[pal[:, 3] == al].astype(float)
        alvo = o_[m].copy(); alvo[:, 3] = al
        idx = ((pre(alvo)[:, None] - pre(cand)[None]) ** 2).sum(2).argmin(1)
        out[m] = cand[idx].astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def gira(mapa, ang, cx, cy, cx_alvo, cy_alvo):
    """mapa 1× → 8× (bicúbico) → giro horário 'ang' graus em torno de (cx, cy) e translação ao alvo → 1× (média de área)"""
    hi = cv2.resize(mapa.astype(np.float32), (128 * SS, 128 * SS), interpolation=cv2.INTER_CUBIC)
    c8 = ((cx + 0.5) * SS - 0.5, (cy + 0.5) * SS - 0.5)
    M = cv2.getRotationMatrix2D(c8, -ang, 1.0)                    # ângulo positivo do cv2 = anti-horário na tela
    M[0, 2] += (cx_alvo - cx) * SS; M[1, 2] += (cy_alvo - cy) * SS
    hi = cv2.warpAffine(hi, M, (128 * SS, 128 * SS), flags=cv2.INTER_CUBIC)
    return np.clip(cv2.resize(hi, (128, 128), interpolation=cv2.INTER_AREA), 0, 1)


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401
        import ornamentos as o
    from textura_jp import textura
    sai = PG / "ajuste_final/orn118"; sai.mkdir(parents=True, exist_ok=True)
    jp_im = textura(2, "image_ornament/ORN118.gim")
    jp = np.array(jp_im).astype(np.float32); en = np.array(Image.open(EN / "image_ornament__ORN118.gim.png").convert("RGBA")).astype(np.float32)
    rj, pj = mascaras(jp.astype(int)); re_, pe = mascaras(en.astype(int))
    k3 = np.ones((3, 3), np.uint8)
    Rj = cv2.dilate((rj | pj).astype(np.uint8), k3, iterations=2).astype(bool)
    Re = cv2.dilate((re_ | pe).astype(np.uint8), k3, iterations=2).astype(bool)
    C = jp.copy()
    usa_en = Rj & ~Re
    C[usa_en, :3] = en[usa_en, :3]
    buraco = Rj & Re
    rgb = cv2.inpaint(np.clip(C[..., :3], 0, 255).astype(np.uint8), buraco.astype(np.uint8), 2, cv2.INPAINT_TELEA).astype(np.float32)
    C[buraco, :3] = rgb[buraco]
    info, cams = {}, []
    for nome, m_en, m_jp in (("Love (vermelho)", re_, rj), ("LOVE (rosa)", pe, pj)):
        ang_jp, cxj, cyj = eixo(m_jp)
        ang_en, cxe, cye = eixo(m_en)
        cor = tuple(int(v) for v in np.median(en[m_en][:, :3], 0))
        reg = cv2.dilate(m_en.astype(np.uint8), k3, iterations=2).astype(bool)
        a, h = desmistura(en[..., :3], C[..., :3], cor, reg)       # a camada do texto EN como ela é (tinta + aro), sem o fundo
        # posição: centroide da tinta forte da candidata = centroide do texto JP (1 iteração de correção medida no resultado)
        tx, ty = cxj, cyj
        for _ in range(3):
            a1 = gira(a, ang_jp - ang_en, cxe, cye, tx, ty)
            yy, xx = np.where(a1 >= 0.5)
            ex, ey = cxj - xx.mean(), cyj - yy.mean()
            if abs(ex) < 0.15 and abs(ey) < 0.15:
                break
            tx, ty = tx + ex, ty + ey
        h1 = gira(h, ang_jp - ang_en, cxe, cye, tx, ty)
        # o giro por reamostragem espalha a tinta (traço mais pálido): contraste leve na camada de tinta, calibrado para o
        # nº de pixels de tinta forte (≥ 0,75) igual ao do EN — devolve a borda nítida da caneta sem mudar a forma
        alvo = int((a >= 0.75).sum())
        for k in np.linspace(0, 0.3, 31):
            t = np.clip((a1 - k / 2) / (1 - k), 0, 1)
            if (t >= 0.75).sum() >= alvo:
                break
        a1 = t
        cams.append((a1, h1, cor))
        info[nome] = dict(inclinacao_en=round(ang_en, 1), inclinacao_jp=round(ang_jp, 1), giro=round(ang_jp - ang_en, 1),
                          centroide_en=[round(cxe, 1), round(cye, 1)], centroide_jp=[round(cxj, 1), round(cyj, 1)], cor=cor,
                          tinta_en=round(float(a.sum()), 1), tinta_candidata=round(float(a1.sum()), 1),
                          aro_en=round(float(h.sum()), 1), aro_candidata=round(float(h1.sum()), 1))
    for a1, h1, cor in cams:
        t = np.clip(a1 + h1, 0, 1)[..., None]
        mix = (a1[..., None] * np.array(cor, np.float32) + h1[..., None] * 255) / np.maximum(t, 1e-6)
        C[..., :3] = C[..., :3] * (1 - t) + mix * t
    ja = np.array(jp_im)
    tinta = np.zeros((128, 128), np.float32)
    for a1, h1, _ in cams:
        tinta = np.maximum(tinta, a1 + h1)
    g = paleta_alfa_jp(Image.fromarray(np.clip(C + 0.5, 0, 255).astype(np.uint8), "RGBA"), jp_im)
    ga = np.array(g)
    borda = (ja[..., 3] < 255) & (tinta < 0.05)
    ga[borda] = ja[borda]                    # borda do cartão sem tinta = pixel JP exato (já é cor da paleta JP)
    g = Image.fromarray(ga, "RGBA")
    g.save(sai / "d2_ORN118_ornament_love.png")
    # conferência: inclinação/centroide medidos na candidata
    r2, p2 = mascaras(ga.astype(int))
    for nome, m in (("Love (vermelho)", r2), ("LOVE (rosa)", p2)):
        a_, x_, y_ = eixo(m); info[nome].update(inclinacao_candidata=round(a_, 1), centroide_candidata=[round(x_, 1), round(y_, 1)])
    # ícone pequeno
    jm = textura(2, "image_main/ORN118.gim")
    with contextlib.redirect_stdout(io.StringIO()):
        p = o.pequeno(118, g, base=118)
    p = paleta_alfa_jp(p, jm)
    pa, jma = np.array(p), np.array(jm)
    Image.fromarray(pa, "RGBA").save(sai / "d2_ORN118_main_love.png")
    dif = np.abs(ga.astype(int) - ja.astype(int)).max(-1) > 0
    area = cv2.dilate((Rj | Re).astype(np.uint8), k3, iterations=3).astype(bool) | (tinta > 0)
    info["cartao"] = dict(alfa_diferente_do_jp=int((ga[..., 3] != ja[..., 3]).sum()), px_mudados_fora_da_area_do_texto=int((dif & ~area).sum()),
                          px_mudados=int(dif.sum()), reconstrucao_px_do_en=int(usa_en.sum()), reconstrucao_inpaint=int(buraco.sum()))
    info["icone_pequeno"] = dict(alfa_diferente_do_jp=int((pa[..., 3] != jma[..., 3]).sum()),
                                 cores=len(np.unique(pa.reshape(-1, 4), axis=0)))
    info["cartao"]["cores"] = len(np.unique(ga.reshape(-1, 4), axis=0))
    json.dump(info, open(sai / "medidas_love.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
