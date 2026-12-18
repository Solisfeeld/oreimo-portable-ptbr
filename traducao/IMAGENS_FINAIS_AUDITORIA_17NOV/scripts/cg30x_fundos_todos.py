#!/usr/bin/env python3
"""FAIXAS CG30x (Disco 2, image_event/CG302A–CG311A) — FUNDOS LIMPOS de toda a família (20/11). Nada é integrado.
O CG302A aprovado (candidatas/_fundos_limpos_CG30x/CG302A_fundo_limpo.png) NÃO é regravado; serve de teste do método (o mesmo
algoritmo tem de reproduzi-lo pixel a pixel).

Modelo (medido): cada faixa é uma camada TRANSLÚCIDA (~80 % opaca, alfa por linha praticamente igual em todos os arquivos) sobre a
arte de baixo (fundo branco + silhueta lisa com borda suave). Logo, em cada linha y, a cor observada é afim na arte de baixo U:
c(x,y) = A(y) + β(y)·U(x,y). Consequência usada aqui: a DIFERENÇA horizontal entre duas colunas numa linha é β(y)·ΔU — a mesma em
todas as linhas, a menos do fator β(y), que se mede.

Pegada do texto JP (o que é refeito): faixa superior = união das máscaras de "Changing Perspective" dos arquivos sem silhueta sob o
texto (CG302A, CG305A, CG307A, CG310A — a camada de texto é a mesma em todos), dilatada 1 px; faixa inferior = pixels cuja cor não
aparece na mesma linha fora da caixa do texto, dilatados 1 px.

Reconstrução de cada pixel p=(x,y) da pegada:
  1. âncora = pixel limpo mais próximo na mesma linha (esquerda/direita);
  2. linhas de apoio = a linha limpa mais próxima ACIMA e ABAIXO em que a coluna x e a coluna da âncora estão ambas limpas (dentro da
     faixa); em cada uma mede-se d = c(x,y') − c(âncora,y');
  3. c(p) = c(âncora,y) + média(d·r(y)/r(y')), com r(y) = β(y)/β(linha central) medido por regressão nas colunas limpas do próprio
     arquivo. Se a linha é uniforme (CG302A), d = 0 e o resultado é a cópia EXATA da cor da linha;
  4. o resultado é ajustado para a cor existente mais próxima da própria textura JP (sem cores novas); registra-se o desvio;
  5. "incerteza" do pixel = |d_acima − d_abaixo| (após o fator r). Classes: EXATO (d = 0 dos dois lados e esquerda = direita),
     TRANSFERIDO (incerteza ≤ 6), INCERTO (> 6 ou só um lado) — os INCERTOS são listados à parte, nunca escondidos.
Validação extra na faixa inferior: onde o JP tinha texto e o EN está limpo, compara-se a reconstrução com o EN (paleta própria do EN,
logo ±poucos níveis são esperados).
Saídas: candidatas/_fundos_limpos_CG30x/CGxxxA_fundo_limpo.png (exceto CG302A); candidatas/_testes_CG30x/fundos_todos.json + mapas .npy
  build/venv/bin/python cg30x_fundos_todos.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
JP2, EN2 = ROOT / "build/imagens/disco2/jp", ROOT / "build/imagens/disco2/en"
SAI = OUT / "candidatas/_fundos_limpos_CG30x"; TST = OUT / "candidatas/_testes_CG30x"
ARQS = [f"CG{k}A" for k in range(302, 312)]
SUP = dict(y=(213, 232), caixa=(100, 258)); INF = dict(y=(229, 250), x0=319)
TOL = 6


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(int)


def jp(n):
    return rgba(JP2 / f"image_event__{n}.gim.png")


def en(n):
    return rgba(EN2 / f"image_event__{n}.gim.png")


def pegada_sup():
    m = np.zeros((272, 512), bool)
    for n in ("CG302A", "CG305A", "CG307A", "CG310A"):
        a = jp(n); y0, y1 = 216, 231; x0, x1 = 100, 257
        m[y0:y1 + 1, x0:x1 + 1] |= (a[y0:y1 + 1, x0:x1 + 1] != a[y0:y1 + 1, 40:41]).any(-1)
    return binary_dilation(m)


def pegada_inf(a):
    """texto inferior: pixels perto do texto (≤ 3 px de um núcleo branco) cuja cor não aparece no corpo da faixa à direita do texto
    (x fim+1 … 478) na mesma linha; dilatado 1 px"""
    lum = a[..., :3].mean(-1); wb = lum[233:249, 318:480] > 215; xs = np.where(wb.any(0))[0] + 318; x1 = int(xs.max()) + 3
    m = np.zeros(a.shape[:2], bool)
    for y in range(231, 250):
        cores = set(map(tuple, a[y, x1 + 1:479]))
        for x in range(INF["x0"], x1 + 1):
            if tuple(a[y, x]) not in cores:
                m[y, x] = True
    nucleo = np.zeros_like(m); nucleo[233:249, 318:x1 + 1] = lum[233:249, 318:x1 + 1] > 215
    m &= binary_dilation(nucleo, iterations=3)
    m |= nucleo                                                # branco do texto conta sempre (o brilho da silhueta também é branco)
    m = binary_dilation(m, iterations=2); m[:, :INF["x0"]] = False; m[:, x1 + 2:] = False; m[:229] = False; m[251:] = False
    # linhas em que a faixa é UNIFORME dos dois lados do texto (x 319–320 e x fim+1…fim+4 com o mesmo RGBA): pegada EXATA = todo pixel
    # da linha (x 319…fim+1) diferente dessa cor — o mesmo critério do CG302A aprovado
    for y in range(229, 251):
        ref = np.vstack([a[y, 319:321], a[y, x1 + 1:x1 + 5]])
        if len(np.unique(ref, axis=0)) == 1:
            m[y, 319:x1 + 2] = (a[y, 319:x1 + 2] != ref[0]).any(-1)
    return m, x1


def paridade(a, fp, y, x0, x1):
    """se os pixels limpos da linha y em [x0, x1] seguem um padrão de período 2 (pontilhado de quantização: cor = f(x mod 2)) com
    as DUAS cores presentes, devolve {0: cor_par, 1: cor_ímpar}; senão None"""
    xs = [x for x in range(x0, x1 + 1) if not fp[y, x]]
    cores = {0: set(), 1: set()}
    for x in xs:
        cores[x % 2].add(tuple(a[y, x]))
    if len(cores[0]) == 1 and len(cores[1]) == 1 and cores[0] != cores[1] and len(xs) >= 20:
        return {0: np.array(next(iter(cores[0]))), 1: np.array(next(iter(cores[1])))}
    return None


def razoes(a, fp, y0, y1, x0, x1):
    """r(y) = β(y)/β(y_c) por regressão das diferenças horizontais (colunas limpas nas duas linhas) — por canal médio"""
    yc = (y0 + y1) // 2
    while fp[yc, x0:x1].mean() > 0.5:
        yc += 1
    r = {}
    for y in range(y0, y1 + 1):
        ok = ~fp[y, x0:x1] & ~fp[yc, x0:x1]
        cy = a[y, x0:x1, :3][ok].mean(-1); cc = a[yc, x0:x1, :3][ok].mean(-1)
        dy = cy - cy.mean(); dc = cc - cc.mean()
        r[y] = float((dy * dc).sum() / (dc * dc).sum()) if (dc * dc).sum() > 50 else 1.0
    return r, yc


def reconstruir(a, fp, xlim, yt, yb):
    """modelo da faixa translúcida: arte de baixo U(x,y) = interpolação vertical entre a linha yt (logo acima da faixa) e yb (logo
    abaixo), onde a arte aparece SEM faixa; em cada linha y e canal, c = A + β·U ajustado por mínimos quadrados nos pixels LIMPOS da
    própria linha (corpo da faixa, colunas xlim). O valor previsto de cada pixel da pegada é trocado pela cor mais próxima que JÁ existe
    na mesma linha a até 12 px (mesmo alfa) — em trecho uniforme isso dá exatamente a cor da linha. Linhas com pontilhado de período 2
    seguem a paridade. Classe 1 = EXATO (trecho uniforme: vizinhos esquerdo e direito iguais e vizinhança de 1 cor só), 2 = MODELO
    (resíduo do modelo nos pixels limpos a até 6 px ≤ TOL), 3 = INCERTO (resíduo > TOL)."""
    out = a.copy(); cls = np.zeros(a.shape[:2], np.int8); inc = np.zeros(a.shape[:2], float)
    x0, x1 = xlim; Ut = a[yt, x0:x1, :3].astype(float); Ub = a[yb, x0:x1, :3].astype(float); par = {}
    for y in sorted(set(np.where(fp[:, x0:x1])[0])):
        t = (y - yt) / (yb - yt); U = Ut + (Ub - Ut) * t; ok = ~fp[y, x0:x1]
        pred = np.zeros((x1 - x0, 3))
        for ch in range(3):
            X = np.c_[np.ones(ok.sum()), U[ok, ch]]; coef, *_ = np.linalg.lstsq(X, a[y, x0:x1, ch][ok].astype(float), rcond=None)
            pred[:, ch] = coef[0] + coef[1] * U[:, ch]
        # refinamento local: onde a arte de baixo varia (borda de silhueta), o perfil de cima OU de baixo é deslocado (−10…+10 px)
        # até casar com os pixels limpos da janela (±15 px); vale o deslocamento de menor resíduo
        cols = np.where(fp[y, x0:x1])[0]
        for wc in range(int(cols.min()), int(cols.max()) + 1, 6) if len(cols) else []:
            w0, w1 = max(0, wc - 15), min(x1 - x0, wc + 16); okw = ok[w0:w1]
            if okw.sum() < 8:
                continue
            if max(np.ptp(Ut[max(0, w0 - 10):w1 + 10], 0).max(), np.ptp(Ub[max(0, w0 - 10):w1 + 10], 0).max()) < 12:
                continue                                   # arte de baixo lisa nesta janela: fica o modelo da linha
            best = None
            for P in (Ut, Ub):
                for sft in range(-10, 11):
                    idx = np.clip(np.arange(w0, w1) - sft, 0, x1 - x0 - 1); Uw = P[idx]
                    pw = np.zeros((w1 - w0, 3)); sse = 0.0
                    for ch in range(3):
                        X = np.c_[np.ones(okw.sum()), Uw[okw, ch]]; cf, *_ = np.linalg.lstsq(X, a[y, x0 + w0:x0 + w1, ch][okw].astype(float), rcond=None)
                        pw[:, ch] = cf[0] + cf[1] * Uw[:, ch]; sse += float(((pw[okw, ch] - a[y, x0 + w0:x0 + w1, ch][okw]) ** 2).sum())
                    if best is None or sse < best[0]:
                        best = (sse, pw)
            c0, c1 = max(w0, wc - 3), min(w1, wc + 3)
            pred[c0:c1] = best[1][c0 - w0:c1 - w0]
        resid = np.full(x1 - x0, np.nan); resid[ok] = np.abs(pred[ok] - a[y, x0:x1, :3][ok]).max(-1)
        for x in np.where(fp[y, x0:x1])[0] + x0:
            kk = (y, x // 16)
            if kk not in par:
                par[kk] = paridade(a, fp, y, max(x0, x - 40), min(x1 - 1, x + 40))
            if par[kk] is not None:
                out[y, x] = par[kk][x % 2]; cls[y, x] = 1; continue
            xl = x
            while fp[y, xl]:
                xl -= 1
            xr = x
            while fp[y, xr]:
                xr += 1
            viz = [q for q in range(max(x0, x - 12), min(x1, x + 13)) if not fp[y, q]]
            loc = np.unique(a[y, viz], axis=0) if viz else np.unique(a[y, [xl, xr]], axis=0)
            loc = loc[loc[:, 3] == a[y, xl, 3]] if (loc[:, 3] == a[y, xl, 3]).any() else loc
            alvo = pred[x - x0]; k = int(np.abs(loc[:, :3] - alvo).max(1).argmin()); out[y, x] = loc[k]
            rr = 99.0
            for raio in (6, 15, 30):
                perto = resid[max(0, x - x0 - raio):x - x0 + raio + 1]
                if np.isfinite(perto).any():
                    rr = float(np.nanmax(perto)); break
            uniforme = bool((a[y, xl] == a[y, xr]).all() and (out[y, x] == a[y, xl]).all())
            cls[y, x] = 1 if uniforme else (2 if rr <= TOL else 3); inc[y, x] = 0 if uniforme else rr
    return out, cls, inc


def main():
    SAI.mkdir(parents=True, exist_ok=True); TST.mkdir(parents=True, exist_ok=True)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(); fmt = imagens_pt._formatos(res, {f"{n}.gim" for n in ARQS})
    fps = pegada_sup(); rel = {}
    for n in ARQS:
        a = jp(n); e = en(n); fpi, xfim = pegada_inf(a)
        out = a.copy(); cls = np.zeros(a.shape[:2], np.int8); inc = np.zeros(a.shape[:2], float); info = {}
        for nome, fp, xlim, yt, yb in (("superior", fps, (0, 259), 209, 235), ("inferior", fpi, (319, 479), 224, 255)):
            o, c, u = reconstruir(out, fp, xlim, yt, yb); yc = None
            out[fp] = o[fp]; cls[fp] = c[fp]; inc[fp] = u[fp]
            info[nome] = dict(pegada_px=int(fp.sum()), exatos=int((c[fp] == 1).sum()), modelo=int((c[fp] == 2).sum()), incertos=int((c[fp] == 3).sum()),
                              residuo_max_modelo=float(u[fp][c[fp] == 2].max()) if (c[fp] == 2).any() else 0.0,
                              caixa_x=[int(np.where(fp.any(0))[0].min()), int(np.where(fp.any(0))[0].max())])
        # validação contra o EN (faixa inferior): JP tinha texto, EN limpo (não está na pegada do EN)
        fpe, _ = pegada_inf(e); val = fpi & ~fpe
        dif_en = np.abs(out[val, :3] - e[val, :3]).max(-1) if val.any() else np.array([0])
        # controle: fora das pegadas nada muda
        tudo = fps | fpi
        fora = int(((out != a).any(-1) & ~tudo).sum())
        if n == "CG302A":
            apr = rgba(SAI / "CG302A_fundo_limpo.png"); info["teste_contra_CG302A_aprovado_px_diferentes"] = int((apr != out).any(-1).sum())
        else:
            p = SAI / f"{n}_fundo_limpo.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
            gim, aviso = encode_to_gim(p.read_bytes(), fmt[f"{n}.gim"])
            with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
                dd = np.array(dec.convert("RGBA")).astype(int)
            info.update(saida=str(p.relative_to(OUT)), md5_png=hashlib.md5(p.read_bytes()).hexdigest(), formato_gim=fmt[f"{n}.gim"],
                        ciclo_gim_px=int((dd != out).any(-1).sum()), aviso_gim=bool(aviso))
        info.update(px_alterados=int((out != a).any(-1).sum()), px_fora_das_pegadas_alterados=fora, cores=int(len(np.unique(out.reshape(-1, 4), axis=0))),
                    cores_novas=len(set(map(tuple, out.reshape(-1, 4))) - set(map(tuple, a.reshape(-1, 4)))), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()),
                    validacao_EN_inferior=dict(px=int(val.sum()), dif_media=round(float(dif_en.mean()), 2), dif_max=int(dif_en.max()),
                                               px_dif_maior_que_6=int((dif_en > 6).sum())))
        np.save(TST / f"{n}_classes.npy", cls); np.save(TST / f"{n}_incerteza.npy", inc)
        rel[n] = info
        print(n, json.dumps({k: v for k, v in info.items() if k not in ("saida", "md5_png")}, ensure_ascii=False))
    json.dump(rel, open(TST / "fundos_todos.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
