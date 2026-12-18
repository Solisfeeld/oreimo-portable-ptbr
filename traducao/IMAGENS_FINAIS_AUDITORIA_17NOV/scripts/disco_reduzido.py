#!/usr/bin/env python3
"""SELO "Disco 1/2" — V4: 'Disc' do EN + o 'o' já construído (metade do 'c' + espelho), REDUZIDO PROPORCIONALMENTE para caber no lugar de
'Disc' (autorização do Mike, 22/11). Candidata, nada aprovado.
  1. cobertura do branco da palavra "Disco" na grade nativa (D i s c = pixels do EN; o = 'c' espelhado), por disco;
  2. contorno em alta resolução (16×/px): reamostragem cúbica da cobertura + limiar 0,5 (o desenho das letras do EN, sem fonte externa);
     VALIDAÇÃO: re-rasterizar em escala 1,0 reproduz o 'Disc' original (correlação no JSON);
  3. escala UNIFORME s (mesma nos 2 eixos) em torno da LINHA DE BASE e do EIXO HORIZONTAL de 'Disc' no EN (mesma posição vertical; vão até
     o número = o original), s = a MAIOR que deixa margens até a borda do círculo ≥ às do EN (esq. 1 px, dir. 2 px), A MESMA nos 2 discos;
  4. fase sub-pixel (≤ ±0,5 px no x, ≤ ±0,25 px no y) = a mais nítida (hastes no pixel), A MESMA nos 2 discos;
  5. cada pixel recebe a cor da RAMPA ORIGINAL do selo mais próxima (nenhuma cor nova); número, círculo, rabicho, bordas e alfa = EN.
  build/venv/bin/python disco_reduzido.py
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import distance_transform_cdt
sys.path.insert(0, str(Path(__file__).parent))
import disco_en_o as DV  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_DISCO"
HR = 16; Y0, Y1, X0, X1 = 4, 19, 10, 58          # janela da palavra (linhas 4–18, colunas 10–57)


def palavra(a, cor):
    """cobertura de 'Disco' na grade nativa, na posição do EN (o 'o' logo depois do 'c', como no V3, sem translação)"""
    w = DV.cobertura(a, cor) * (a[..., 3] == 255); w[:6] = 0; w[17:] = 0; w[:, 45:] = 0
    L = w[:, 36:40]; o = np.hstack([L, L[:, ::-1]]); W = w.copy(); W[:, 44:52] = np.maximum(W[:, 44:52], o)
    return W


def alta(W):
    sub = W[Y0:Y1, X0:X1]
    up = cv2.resize(sub, (sub.shape[1] * HR, sub.shape[0] * HR), interpolation=cv2.INTER_CUBIC)
    return (up >= 0.5).astype(np.float32)


def rasterizar(H, s, bx, by, cx, cy):
    """H (alta, janela) escalado por s em torno de (cx, cy) [px da janela] e posto com o mesmo ponto em (cx + bx, cy + by)"""
    h, w = H.shape; M = np.float32([[s, 0, (1 - s) * cx * HR + bx * HR], [0, s, (1 - s) * cy * HR + by * HR]])
    Hs = cv2.warpAffine(H, M, (w, h), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR, borderValue=0)
    return Hs.reshape(h // HR, HR, w // HR, HR).mean((1, 3))


def nitidez(n):
    t = n[n > 0.04]; return float(np.mean(np.abs(2 * t - 1))) if len(t) else 0


def margens(full, op, dist):
    ink = full > 0.04
    ys, xs = np.where(ink); esq = dir_ = 99
    for y in set(ys.tolist()):
        row = np.where(ink[y])[0]; opr = np.where(op[y])[0]
        # pixels opacos livres entre a tinta e a borda, na mesma linha
        l = row.min(); r = row.max(); L = l; R = r
        while L - 1 >= 0 and op[y, L - 1]: L -= 1
        while R + 1 < op.shape[1] and op[y, R + 1]: R += 1
        esq = min(esq, l - L); dir_ = min(dir_, R - r)
    return esq, dir_


MARG = (1, 2)      # margens mínimas (esq., dir.) = as do EN do D1 (o D2 tem 1/3)


def preparar(d):
    a, h = DV.textura(d); cor = DV.COR[d].astype(float); op = a[..., 3] == 255
    W = palavra(a, cor); H = alta(W); en = DV.cobertura(a, cor) * op; en[:6] = 0; en[17:] = 0
    v1 = rasterizar(H, 1.0, 0, 0, 0, 0); full = np.zeros_like(W); full[Y0:Y1, X0:X1] = v1
    val = (float(np.corrcoef(full[6:17, 14:45].ravel(), en[6:17, 14:45].ravel())[0, 1]), float(np.abs(full[6:17, 14:45] - en[6:17, 14:45]).mean()))
    cols = np.where((en[6:17] > 0.04).any(0))[0]; eixo = (cols.min() + cols.max() + 1) / 2
    base = 16 + float(en[16, 16:44].max())
    wc = np.where((W[6:17] > 0.04).any(0))[0]; cxw = (wc.min() + wc.max() + 1) / 2 - X0; cyw = base - Y0
    return dict(a=a, h=h, cor=cor, op=op, W=W, H=H, en=en, val=val, eixo=eixo, base=base, cxw=cxw, cyw=cyw, bx=eixo - (cxw + X0), marg_en=margens(en, op, None))


def tentar(P, s, fx, fy):
    n = rasterizar(P["H"], s, P["bx"] + fx / HR, fy / HR, P["cxw"], P["cyw"]); full = np.zeros_like(P["W"]); full[Y0:Y1, X0:X1] = n
    if not P["op"][full > 0.04].all() or (full[17:] > 0.04).any():
        return None
    e, dd = margens(full, P["op"], None)
    return (n, full, e, dd) if (e >= MARG[0] and dd >= MARG[1]) else None


def main():
    Ps = {d: preparar(d) for d in "12"}; esc = None
    # MESMO posicionamento nos 2 discos: o eixo do D1 (o do D2 sairia ½ px à esquerda por causa de um resíduo de 6 % do 'c' do D1 em x 44,
    # deixando TODAS as letras do D2 em meio-pixel, mais suaves)
    for k in ("bx", "cxw", "cyw"):
        Ps["2"][k] = Ps["1"][k]
    for s100 in range(100, 69, -1):
        s = s100 / 100; ok = []
        for fx in range(-8, 9):
            for fy in range(-4, 5):
                t = [tentar(Ps[d], s, fx, fy) for d in "12"]
                if all(t):
                    ok.append((sum(nitidez(x[0]) for x in t), fx, fy, t))
        if ok:
            esc = (s, max(ok, key=lambda c: c[0])); break
    s, (nit, fx, fy, ts) = esc; res = dict(escala_comum=s, reducao_pct=round(100 * (1 - s), 1), fase_subpx=dict(x=fx, y=fy), margens_minimas_exigidas=MARG)
    for d, (n, full, e, dd) in zip("12", ts):
        P = Ps[d]; a, cor, op, en = P["a"], P["cor"], P["op"], P["en"]
        rampa = sorted({tuple(q) for q in a[op][:, :3].tolist()})
        rampa = np.array([q for q in rampa if abs(DV.cobertura(np.array([[list(q) + [255]]]), cor)[0, 0] * (255 - cor) + cor - np.array(q)).max() <= 3])
        rc = DV.cobertura(np.concatenate([rampa, np.full((len(rampa), 1), 255)], 1)[None], cor)[0]
        # CORREÇÃO MANUAL na grade nativa: vão entre o pingo e a haste do 'i' (a redução deixa 0,2–0,25 na linha entre eles → o 'i' lê como 'I')
        # (mesmo posicionamento nos 2 discos → o 'i' é x 23–24: pingo nas linhas 8–9, haste 11–16; o vão é a linha 10)
        assert full[9, 23:25].min() >= 0.8 and full[11, 23:25].min() >= 0.8, "posição do 'i' mudou: rever a correção manual"
        correcoes = []
        for y in (10,):
            for x in range(22, 26):
                if full[y, x] > 0:
                    correcoes.append((y, x, round(float(full[y, x]), 2))); full[y, x] = 0.0
        o = a.copy(); area = np.zeros(op.shape, bool); area[5:18, :] = True; area &= op; o[area, :3] = cor.astype(int)
        for y, x in zip(*np.where(full > 0.02)):
            o[y, x, :3] = rampa[int(np.argmin(np.abs(rc - full[y, x])))]
        p = SAI / f"D{d}_sg_title_disc_V4_reduzido_s{int(round(s * 100))}_22nov.png"; Image.fromarray(o.astype(np.uint8), "RGBA").save(p)
        cn = len({tuple(q) for q in o[op][:, :3].tolist()} - {tuple(q) for q in a[op][:, :3].tolist()})
        ys, xs = np.where(full > 0.04); ye, xe = np.where(en > 0.04)
        res[f"D{d}"] = dict(arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), validacao_escala1=dict(correlacao=round(P["val"][0], 4), dif_media=round(P["val"][1], 4)),
                            nitidez=round(nitidez(n), 3), margens_EN=dict(esq=P["marg_en"][0], dir=P["marg_en"][1]), margens_V4=dict(esq=e, dir=dd),
                            tinta_EN=dict(x=[int(xe.min()), int(xe.max())], y=[int(ye.min()), int(ye.max())]), tinta_V4=dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())]),
                            eixo_EN=P["eixo"], eixo_V4=round(float((xs.min() + xs.max() + 1) / 2), 2), linha_de_base_EN=round(P["base"], 2),
                            vao_palavra_numero_linhas=int(np.where((P["a"][17:, :, :3] != P["cor"]).any(-1) & op[17:])[0].min() + 17 - ys.max() - 1),
                            numero_identico=bool((o[18:] == a[18:]).all()), alfa_identico=bool((o[..., 3] == a[..., 3]).all()), cores_novas=cn,
                            pixels_alterados=int((o != a).any(-1).sum()), correcao_manual_vao_do_i=correcoes)
        np.save(SAI / f"D{d}_V4_cobertura.npy", full)
    json.dump(res, open(SAI / "V4_reduzido.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(res, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
