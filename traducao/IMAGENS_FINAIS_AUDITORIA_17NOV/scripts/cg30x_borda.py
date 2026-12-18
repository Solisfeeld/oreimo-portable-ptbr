#!/usr/bin/env python3
"""CG30x — reconstrução da BORDA DA SILHUETA sob o texto, por faixa (20/11). Mesmo princípio aprovado no CG303A/CG306A, parametrizado:
  * fração f = (c − c_s)/(c_w − c_s) em cada linha, com c_w (faixa/arte sobre o branco) e c_s (sobre a silhueta) medidos NA PRÓPRIA LINHA
    em colunas fixas fora do texto — f não depende da faixa translúcida, então serve também nas linhas logo acima/abaixo da faixa;
  * posição da borda e(y) = onde f cruza 0,5 (subpixel, no degrau mais forte), reta ajustada nas linhas visíveis indicadas;
  * perfil das linhas visíveis de cima e de baixo (só pixels limpos), cada um deslocado para e(y), média por grupo, combinação pela
    distância (a forma da borda pode mudar de cima para baixo — ex.: borda dura em cima, degradê largo embaixo);
  * cor = c_s(y) + f·(c_w(y) − c_s(y)), ajustada para a cor mais próxima já existente na textura (mesmo alfa);
  * validação: cada linha visível DA FAIXA reconstruída sem ela mesma.
Só os pixels da pegada do texto dentro da zona mudam; o resto é o fundo anterior (v1). Saída: <CG>_fundo_limpo_v2.png
  build/venv/bin/python cg30x_borda.py CG308A
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

CONF = {
    # CG309A: só a faixa superior tem borda de silhueta sob o texto (degradê largo, sem degrau duro); a inferior é exata
    "CG309A": [
        dict(nome="superior", X0=236, X1=263, XW=40, XS=262, cima=list(range(204, 219)), baixo=list(range(229, 236)),
             reta=list(range(200, 219)) + list(range(229, 236)), faixa=(213, 232), pegada="sup"),
    ],
    "CG308A": [
        dict(nome="superior", X0=224, X1=259, XW=40, XS=259, cima=list(range(206, 219)), baixo=list(range(230, 235)),
             reta=list(range(200, 219)) + list(range(230, 235)), faixa=(213, 232), pegada="sup"),
        dict(nome="inferior", X0=354, X1=394, XW=420, XS=319, cima=list(range(222, 231)), baixo=list(range(247, 256)),
             reta=list(range(220, 231)) + list(range(247, 256)), faixa=(229, 251), pegada="inf"),
    ],
}


# trechos (linhas y0–y1, colunas xa–xb) de cor única por linha, onde restos do texto JP fora da pegada são corrigidos
RESIDUOS = {"CG308A": [(229, 249, 320, 360), (214, 231, 80, 222)], "CG309A": [(229, 249, 320, 400), (214, 231, 80, 232)]}


def deslocar(perfil, d):
    n = perfil.shape[0]; x = np.arange(n) - d; x0 = np.clip(np.floor(x).astype(int), 0, n - 1); x1 = np.clip(x0 + 1, 0, n - 1); t = (x - np.floor(x))[:, None]
    return perfil[x0] * (1 - t) + perfil[x1] * t


def reconstruir(a, base, fp, k):
    X0, X1, XW, XS = k["X0"], k["X1"], k["XW"], k["XS"]
    def fracao(y):
        cw = a[y, XW, :3].astype(float); cs = a[y, XS, :3].astype(float)
        return (a[y, X0:X1, :3].astype(float) - cs) / np.where(np.abs(cw - cs) < 1, 1, cw - cs), cw, cs
    F, OK, E = {}, {}, {}
    for y in sorted(set(k["cima"]) | set(k["baixo"]) | set(k["reta"])):
        F[y], _, _ = fracao(y); OK[y] = ~fp[y, X0:X1]; m = F[y].mean(-1); best = None
        for i in range(len(m) - 1):
            if OK[y][i] and OK[y][i + 1] and (m[i] - 0.5) * (m[i + 1] - 0.5) <= 0 and m[i] != m[i + 1]:
                salto = abs(m[i + 1] - m[i])
                if best is None or salto > best[0]:
                    best = (salto, X0 + i + (0.5 - m[i]) / (m[i + 1] - m[i]))
        E[y] = best[1] if best else None
    pts = [(y, E[y]) for y in k["reta"] if E[y] is not None]
    b, c0 = np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1); reta = lambda y: b * y + c0
    vis = [y for y in sorted(set(k["cima"]) | set(k["baixo"])) if E[y] is not None and OK[y].mean() >= 0.6]   # linhas de referência
    def e(y, excluir=()):
        """borda na linha y: a MEDIDA, se a linha é visível; senão interpolada entre as linhas visíveis mais próximas de cada lado"""
        if y in E and E[y] is not None and y not in excluir and OK[y].mean() >= 0.6:
            return E[y]
        ac = [q for q in vis if q < y and q not in excluir]; ab = [q for q in vis if q > y and q not in excluir]
        if ac and ab:
            ya, yb = ac[-1], ab[0]; t = (y - ya) / (yb - ya); return E[ya] * (1 - t) + E[yb] * t
        return reta(y)
    def prever(y, excluir=()):
        ac = [q for q in vis if q < y and q not in excluir][-3:]; ab = [q for q in vis if q > y and q not in excluir][:3]
        ey = e(y, excluir)
        def grupo(rows):
            soma = np.zeros((X1 - X0, 3)); peso = np.zeros(X1 - X0)
            for q in rows:
                d = ey - E[q]; pr = deslocar(F[q], d); mk = deslocar(np.repeat(OK[q][:, None].astype(float), 3, 1), d)[:, 0] > 0.999
                soma[mk] += pr[mk]; peso[mk] += 1
            return soma / np.maximum(peso, 1)[:, None], peso > 0
        pa, ma = grupo(ac) if ac else (np.zeros((X1 - X0, 3)), np.zeros(X1 - X0, bool))
        pb, mb = grupo(ab) if ab else (np.zeros((X1 - X0, 3)), np.zeros(X1 - X0, bool))
        if ac and ab:
            ya, yb = np.mean(ac), np.mean(ab); wa = float(np.clip((yb - y) / (yb - ya), 0, 1))
        else:
            wa = 1.0 if ac else 0.0
        w1 = np.where(ma & mb, wa, np.where(ma, 1.0, 0.0)); return np.clip(pa * w1[:, None] + pb * (1 - w1)[:, None], -0.05, 1.05)
    val = {}
    for y in k["cima"] + k["baixo"]:
        if not (k["faixa"][0] <= y <= k["faixa"][1]):
            continue
        fr = prever(y, excluir=(y,)); _, cw, cs = fracao(y); dif = np.abs(cs + fr * (cw - cs) - a[y, X0:X1, :3]).max(-1)[OK[y]]
        if len(dif):
            val[int(y)] = dict(max=round(float(dif.max()), 1), media=round(float(dif.mean()), 2))
    out = base.copy(); pal = np.unique(a.reshape(-1, 4), axis=0); mud = 0
    for y in range(k["faixa"][0], k["faixa"][1] + 1):
        zona = fp[y, X0:X1]
        if not zona.any():
            continue
        fr = prever(y); _, cw, cs = fracao(y); cor = cs + fr * (cw - cs)
        for i in np.where(zona)[0]:
            x = X0 + i; cand = pal[pal[:, 3] == a[y, x, 3]]; novo = cand[int(np.abs(cand - np.r_[cor[i], a[y, x, 3]]).max(1).argmin())]
            mud += int((novo != out[y, x]).any()); out[y, x] = novo
    info = dict(borda=dict(medida_por_linha={int(y): round(float(E[y]), 2) for y in vis}, reta_inclinacao=round(float(b), 3),
                           interpolada_nas_linhas_cobertas={int(y): round(float(e(y)), 2) for y in range(k["faixa"][0], k["faixa"][1] + 1) if y not in vis}),
                validacao=val, px_alterados=int(mud), zona_x=[X0, X1 - 1])
    return out, info


def main(N):
    a = C.jp(N); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int)
    fps = C.pegada_sup(); fpi, _ = C.pegada_inf(a); out = v1.copy(); rel = {}
    for k in CONF[N]:
        out, rel[k["nome"]] = reconstruir(a, out, fps if k["pegada"] == "sup" else fpi, k)
    # resíduos do texto JP que escaparam da pegada (ex.: pixel de sombra de kanji): nas linhas em que o trecho indicado é de cor ÚNICA
    # comprovada (≥ 90 % dos pixels iguais), pixel diferente vira a cor da própria linha; coordenadas registradas
    residuos = []
    for y0, y1, xa, xb in RESIDUOS.get(N, []):
        for y in range(y0, y1 + 1):
            seg = out[y, xa:xb + 1]; u, cnt = np.unique(seg.reshape(-1, 4), axis=0, return_counts=True)
            if len(u) > 1 and cnt.max() >= 0.9 * cnt.sum():
                moda = u[cnt.argmax()]
                for x in range(xa, xb + 1):
                    if (out[y, x] != moda).any():
                        residuos.append(dict(x=x, y=y, antes=[int(v) for v in out[y, x]], depois=[int(v) for v in moda])); out[y, x] = moda
    rel["residuos_corrigidos"] = residuos
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    zonas = np.zeros(a.shape[:2], bool)
    for k in CONF[N]:
        zonas[k["faixa"][0]:k["faixa"][1] + 1, k["X0"]:k["X1"]] = True
    for r_ in rel.get("residuos_corrigidos", []):
        zonas[r_["y"], r_["x"]] = True
    rel.update(fora_das_zonas_igual_ao_v1=bool((out[~zonas] == v1[~zonas]).all()), cores=int(len(np.unique(out.reshape(-1, 4), axis=0))),
               alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()), md5=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(rel, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(rel, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
