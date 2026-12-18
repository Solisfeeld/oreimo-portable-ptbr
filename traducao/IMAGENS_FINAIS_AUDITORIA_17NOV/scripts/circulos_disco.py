#!/usr/bin/env python3
"""CÍRCULOS "Disc 1/2" → "Disco 1/2" nos ícones (ICON0 raiz, INSDIR/ICON0 = save/ICON1, save/ICON0) e no PIC1 (22/11, pedido do Mike).
Candidatas, nada aprovado. Só os pixels DENTRO do círculo, nas linhas da palavra, mudam; número, círculo, logotipo, legendas e o resto = base.
Método (o letreiro pequeno É o 'Disc' do selo EN reduzido — medido por ajuste):
  1. círculo: cor dominante saturada da janela → componente conectado com os furos preenchidos → centro e raio;
  2. ajuste: o 'Disc' EN do selo (contorno em alta resolução de disco_reduzido.py) escalado/posicionado para reproduzir o 'Disc' do
     círculo (correlação no JSON) → escala s0, posição, linha de base e eixo;
  3. 'Disco' = o MESMO contorno com o 'o' (o da V4), escala s0·k, na MESMA base e no MESMO eixo; fase sub-pixel mais nítida;
     REGRA DO MIKE (complemento 22/11): 'Disco' MENOR e DENTRO da área ocupada pelo 'Disc' original (colunas e linhas da tinta), mesma base e eixo;
     variante 1 = maior escala que cabe nessa área; variante 2 = maior escala com 1 px de folga na largura;
  4. linha que encosta no número: o antisserrilhado do número é preservado (resíduo original − modelo do 'Disc').
Saídas: candidatas/_DISCO_CIRCULOS/<disco>_<recurso>_Disco_{1,2}_22nov.png, circulos.json
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import label, binary_fill_holes, binary_erosion
sys.path.insert(0, str(Path(__file__).parent))
import disco_reduzido as DR  # noqa: E402
import disco_en_o as DV  # noqa: E402
import icones_sistema_pt as I  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
CI = OUT / "candidatas/_ICONES_SISTEMA"; SAI = OUT / "candidatas/_DISCO_CIRCULOS"; HR = 16
CONTRASTE = 1.7   # reforço de contraste da cobertura do Disco (testado 22/11: separa s/c/o no PIC1 sem mudar o desenho)
OCORR = [  # (disco, recurso, base PT a modificar, original JP p/ ajuste, janela, destinos)
    ("D1", "raiz_ICON0", PX / "e9ea4e48d10653a32ab26813d94ea56d.png", PX / "e9ea4e48d10653a32ab26813d94ea56d.png", (125, 46, 144, 72), "ISO:PSP_GAME/ICON0.PNG"),
    ("D1", "INSDIR_ICON0", OUT / "candidatas/d1/ICON0.PNG", PX / "5ffe7693d7b4e632af450d8595813320.png", (125, 38, 144, 64), "ISO:PSP_GAME/INSDIR/ICON0.PNG + first.dat save/ICON1.PNG"),
    ("D1", "save_ICON0", CI / "D1_save_ICON0_DADOS_DE_SALVAMENTO_ESCOLHIDA_VB_22nov.png", PX / "b8c4e6396f12217237e0f3f902fb1fb8.png", (125, 38, 144, 64), "first.dat save/ICON0.PNG"),
    ("D1", "PIC1", OUT / "candidatas/d1/PIC1.PNG", PX / "079e57953937bd55b90571fe9fd52107.png", (176, 238, 214, 272), "ISO:PSP_GAME/PIC1.PNG + INSDIR/PIC1.PNG + first.dat save/PIC1.PNG"),
    ("D2", "raiz_ICON0", PX / "30d253a27e7e79e991dab5cce7462c16.png", PX / "30d253a27e7e79e991dab5cce7462c16.png", (125, 46, 144, 72), "ISO:PSP_GAME/ICON0.PNG"),
    ("D2", "INSDIR_ICON0", CI / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png", PX / "4435481647245a4cc554642b91453ee9.png", (125, 38, 144, 64), "ISO:PSP_GAME/INSDIR/ICON0.PNG + first.dat save/ICON1.PNG"),
    ("D2", "save_ICON0", CI / "D2_save_ICON0_DADOS_DE_SALVAMENTO_ESCOLHIDA_VB_22nov.png", PX / "6f70cb0b8099f42e86cbacfe03381bae.png", (125, 38, 144, 64), "first.dat save/ICON0.PNG"),
    ("D2", "PIC1", OUT / "candidatas/d2/PIC1.PNG", PX / "8c6c132db2fddb162245fc8ecb998590.png", (178, 241, 212, 272), "ISO:PSP_GAME/PIC1.PNG + INSDIR/PIC1.PNG + first.dat save/PIC1.PNG"),
]


def contornos(d):
    a, _ = DV.textura(d[1]); cor = DV.COR[d[1]].astype(float)
    en = DV.cobertura(a, cor) * (a[..., 3] == 255); en[:6] = 0; en[17:] = 0; en[:, 45:] = 0
    return DR.alta(en), DR.alta(DR.palavra(a, cor))


def rast(H, s, ox, oy, shape):
    M = np.float32([[s, 0, ox * HR], [0, s, oy * HR]])
    out = cv2.warpAffine(H, M, (shape[1] * HR, shape[0] * HR), flags=cv2.INTER_AREA, borderValue=0)
    return out.reshape(shape[0], HR, shape[1], HR).mean((1, 3))


def circulo(rgb, jan):
    """disco = pixels na rampa cor-do-círculo → branco com cobertura de branco < 0,9 (círculo + antisserrilhado), maior componente,
    furos preenchidos (o texto e o número, cercados pelo círculo); centro = centroide; raio = √(área/π)"""
    x0, y0, x1, y1 = jan; reg = rgb[y0:y1, x0:x1].reshape(-1, 3).astype(int)
    sat = reg[(reg.max(1) - reg.min(1)) > 60]; vals, cnt = np.unique(sat, axis=0, return_counts=True); cc = vals[cnt.argmax()].astype(float)
    f = rgb.astype(float); w = np.clip(((f - cc) * (255 - cc)).sum(-1) / ((255 - cc) ** 2).sum(), 0, 1)
    res = np.abs(f - (cc + w[..., None] * (255 - cc))).max(-1)
    m = np.zeros(rgb.shape[:2], bool); m[y0:y1, x0:x1] = (res[y0:y1, x0:x1] < 30) & (w[y0:y1, x0:x1] < 0.9)
    lab, n = label(m); k = np.bincount(lab.ravel())[1:].argmax() + 1; disco = binary_fill_holes(lab == k)
    ys, xs = np.where(disco); cx, cy = xs.mean() + 0.5, ys.mean() + 0.5; R = np.sqrt(disco.sum() / np.pi)
    return cc, disco, cx, cy, R


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    so = set(sys.argv[1:]); RES = json.load(open(SAI / "circulos.json")) if so and (SAI / "circulos.json").exists() else {}
    H = {d: contornos(d) for d in ("D1", "D2")}
    for d, rec, base_p, jp_p, jan, dest in OCORR:
        if so and f"{d}_{rec}" not in so:
            continue
        jp = np.array(Image.open(jp_p).convert("RGB")).astype(float); base = np.array(Image.open(base_p).convert("RGB")).astype(float)
        cc, disco, cx, cy, R = circulo(jp.astype(int), jan)
        w = np.clip(((jp - cc) * (255 - cc)).sum(-1) / ((255 - cc) ** 2).sum(), 0, 1)
        Y, X = np.mgrid[0:jp.shape[0], 0:jp.shape[1]]; dist = R - np.sqrt((X + 0.5 - cx) ** 2 + (Y + 0.5 - cy) ** 2)
        inter = binary_erosion(disco, iterations=max(1, int(round(R / 7))))     # PIC1 (círculo grande, com contorno claro): 2 px; ícones: 1 px
        # linha de separação palavra / número = a de menor cobertura entre cy−0,4R e cy+0,2R
        rows = range(int(cy - 0.5 * R), int(cy + 0.3 * R) + 1); soma = {y: float((w[y] * inter[y]).sum()) for y in rows}; ysplit = min(soma, key=soma.get)
        alvo = np.where(inter, w, 0); alvo[ysplit:] = 0
        alvo[:, np.abs(np.arange(w.shape[1]) + 0.5 - cx) > 0.85 * R] = 0      # fora do bico do balão (o 'Disc' fica na faixa central do círculo)
        x0, y0, x1, y1 = jan; sl = (slice(y0, y1), slice(x0, x1)); shp = jp.shape[:2]
        Hd, Ho = H[d]
        X0w, Y0w = jan[0], jan[1]; shw = (jan[3] - jan[1], jan[2] - jan[0])
        def rw(Hx, s, ox, oy):
            return rast(Hx, s, ox - X0w, oy - Y0w, shw)
        aw = alvo[sl]; ys_t, xs_t = np.where(aw > 0.3)
        s_est = (xs_t.max() - xs_t.min() + 1) / 28.0; best = None
        for s in np.arange(0.85 * s_est, 1.15 * s_est, 0.01):
            for ox in np.arange(xs_t.min() + X0w - 5 * s - 2, xs_t.min() + X0w - 5 * s + 2, 0.25):
                for oy in np.arange(ys_t.min() + Y0w - 3 * s - 2, ys_t.min() + Y0w - 3 * s + 2, 0.25):
                    g = rw(Hd, s, ox, oy)
                    if g.std() == 0:
                        continue
                    c = float(np.corrcoef(g.ravel(), aw.ravel())[0, 1])
                    if best is None or c > best[0]:
                        best = (c, s, ox, oy)
        c, s0, ox0, oy0 = best
        for s in np.arange(s0 - 0.01, s0 + 0.011, 0.0025):
            for ox in np.arange(ox0 - 0.25, ox0 + 0.26, 0.0625):
                for oy in np.arange(oy0 - 0.25, oy0 + 0.26, 0.0625):
                    g = rw(Hd, s, ox, oy)
                    cc_ = float(np.corrcoef(g.ravel(), aw.ravel())[0, 1]) if g.std() else -1
                    if cc_ > best[0]:
                        best = (cc_, s, ox, oy)
        c, s0, ox0, oy0 = best; mod = np.zeros(shp); mod[sl] = rw(Hd, s0, ox0, oy0)
        def margens(g):
            m = (g > 0.1) & inter; ys_, xs_ = np.where(m)
            if not len(xs_):
                return None, None
            esq = float(dist[m & (np.arange(shp[1])[None, :] < cx)].min()) if (xs_ < cx).any() else None
            dir_ = float(dist[m & (np.arange(shp[1])[None, :] >= cx)].min()) if (xs_ >= cx).any() else None
            return esq, dir_
        marg0 = margens(mod)
        mi = mod > 0.1; mys, mxs = np.where(mi); bb0 = (int(mxs.min()), int(mxs.max()), int(mys.min()), int(mys.max()))
        eixo = (mxs.min() + mxs.max() + 1) / 2; base_y = oy0 + 13 * s0
        cols = np.where(Ho.any(0))[0]; c0, c1 = cols.min() / HR, (cols.max() + 1) / HR
        cand = []
        for k in np.arange(1.0, 0.59, -0.01):
            s = s0 * k; ok = []
            for fx in range(-8, 9):
                for fy in range(-4, 5):
                    ox = eixo - (c0 + c1) / 2 * s + fx / HR; oy = base_y - 13 * s + fy / HR
                    g = np.zeros(shp); g[sl] = rw(Ho, s, ox, oy); gi = g > 0.1
                    if not gi.any():
                        continue
                    ys_, xs_ = np.where(gi)
                    # REGRA DO MIKE: 'Disco' inteiro DENTRO da área ocupada por 'Disc' (colunas e linhas da tinta do original), nada abaixo da linha da palavra
                    if xs_.min() < bb0[0] or xs_.max() > bb0[1] or ys_.min() < bb0[2] or ys_.max() > bb0[3] or (g[ysplit + 1:] > 0.04).any():
                        continue
                    t = g[g > 0.04]; ok.append((float(np.mean(np.abs(2 * t - 1))), g, fx, fy, (int(xs_.min()), int(xs_.max()), int(ys_.min()), int(ys_.max()))))
            if ok:
                nit, g, fx, fy, bb = max(ok, key=lambda x: x[0]); cand.append((round(float(k), 2), round(float(s), 4), margens(g), g, fx, fy, bb))
        largura0 = bb0[1] - bb0[0] + 1
        V1 = cand[0] if cand else None
        V2 = next((x for x in cand if (x[6][1] - x[6][0] + 1) <= largura0 - 1), None)
        variantes = {}
        if V1:
            variantes["1"] = V1
        if V2 and (not V1 or V2[0] < V1[0]):
            variantes["2"] = V2
        # número: resíduo do original na linha de separação (o que não é do 'Disc')
        num = np.zeros_like(w); r = ysplit; num[r] = np.clip((w[r] - mod[r]) / np.maximum(1e-6, 1 - mod[r]), 0, 1) * inter[r]
        limpar = inter.copy(); limpar[ysplit + 1:] = False; limpar[:int(cy - R) - 1] = False
        info = dict(disco=d, recurso=rec, destinos=dest, base=str(base_p.relative_to(base_p.parents[2]) if "candidatas" in str(base_p) else base_p.name),
                    cor_circulo=cc.tolist(), circulo=dict(cx=round(cx, 2), cy=round(cy, 2), raio=round(R, 2)), linha_palavra_numero=int(ysplit),
                    ajuste_Disc_EN=dict(correlacao=round(c, 4), escala=round(float(s0), 3), ox=round(float(ox0), 3), oy=round(float(oy0), 3)),
                    tinta_Disc_original=dict(x=[bb0[0], bb0[1]], y=[bb0[2], bb0[3]], largura=largura0),
                    margens_Disc_original=dict(esq=round(marg0[0], 2), dir=round(marg0[1], 2)), variantes={})
        for v, (k, s, m, g, fx, fy, bb) in variantes.items():
            o = base.copy(); o[limpar] = cc
            # CORREÇÃO MANUAL de cobertura (nativa): reforço de contraste SÓ no 'Disco' novo (a redução amacia s/c/o); o número não é tocado
            gc = np.clip((g - 0.5) * CONTRASTE + 0.5, 0, 1)
            wt = 1 - (1 - gc) * (1 - num); wt[~limpar] = 0; msk = wt > 0.01
            o[msk] = cc + wt[msk][:, None] * (255 - cc)
            o = np.clip(np.round(o), 0, 255).astype(np.uint8)
            p = SAI / f"{d}_{rec}_Disco_{v}_22nov.png"; Image.fromarray(o, "RGB").save(p)
            dif = (o.astype(int) != base.astype(int)).any(-1); ys_, xs_ = np.where(dif)
            info["variantes"][v] = dict(arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), k=k, escala=s, reducao_vs_Disc_pct=round(100 * (1 - k), 1),
                                        tinta=dict(x=[bb[0], bb[1]], y=[bb[2], bb[3]], largura=bb[1] - bb[0] + 1), margens=dict(esq=round(m[0], 2), dir=round(m[1], 2)),
                                        reforco_contraste=CONTRASTE, dentro_da_area_do_Disc=bool(bb[0] >= bb0[0] and bb[1] <= bb0[1] and bb[2] >= bb0[2] and bb[3] <= bb0[3]), px_alterados=int(dif.sum()), area_alterada=[int(xs_.min()), int(xs_.max()), int(ys_.min()), int(ys_.max())] if dif.any() else None,
                                        fora_do_circulo=int((dif & ~limpar).sum()))
        RES[f"{d}_{rec}"] = info
        print(d, rec, "ajuste", info["ajuste_Disc_EN"], "Disc", info["tinta_Disc_original"], info["margens_Disc_original"], {v: (x["k"], x["escala"], x["tinta"], x["margens"], x["px_alterados"], x["fora_do_circulo"]) for v, x in info["variantes"].items()}, flush=True)
    json.dump(RES, open(SAI / "circulos.json", "w"), ensure_ascii=False, indent=1, default=float)


if __name__ == "__main__":
    main()
