#!/usr/bin/env python3
"""CG306A — CORREÇÃO MANUAL do fundo da faixa superior na borda direita da silhueta da Saori (20/11). Nada é integrado; v1 preservado.
Medido no JP: borda dura quase vertical (x 206 acima da faixa, x 208–209 abaixo; ≈ 207 dentro da faixa nas linhas visíveis) com
brilho em degradê de ~8 px à direita; sob as letras (linhas 219–229) nada é visível.
Princípio: em cada linha, a fração f = (c − c_s)/(c_w − c_s) entre a cor sobre a silhueta (c_s, x 70) e sobre o branco (c_w, x 40),
medidas NA PRÓPRIA LINHA, não depende da faixa translúcida (f = (U − S)/(W − S)). Então o perfil da borda pode ser medido também nas
linhas logo acima/abaixo da faixa, onde aparece com contraste total.
  * posição da borda e(y): onde f cruza 0,5 (subpixel), ajustada por uma reta nas linhas visíveis 200–218 e 230–245 (pixels limpos);
  * perfil das linhas visíveis mais próximas acima (210–218) e abaixo (230–236), só pixels limpos, cada um deslocado para e(y)
    (interpolação linear entre colunas vizinhas DO PERFIL medido), média por grupo, combinação pela distância;
  * cor = c_s(y) + f·(c_w(y) − c_s(y)), ajustada para a cor mais próxima já existente na textura (mesmo alfa);
  * validação: cada linha visível da faixa reconstruída sem ela mesma.
Zona: x 194–223 nos pixels da pegada do texto superior. Saída: candidatas/_fundos_limpos_CG30x/CG306A_fundo_limpo_v2.png
  build/venv/bin/python cg306a_fundo.py
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG306A"; X0, X1, XW, XS = 194, 224, 40, 70
VIS_CIMA, VIS_BAIXO = list(range(210, 219)), list(range(230, 237))
LINHAS_RETA = list(range(200, 219)) + list(range(230, 246))


def fracao(a, y):
    cw = a[y, XW, :3].astype(float); cs = a[y, XS, :3].astype(float)
    return (a[y, X0:X1, :3].astype(float) - cs) / np.where(np.abs(cw - cs) < 1, 1, cw - cs), cw, cs


def cruza(f, ok):
    """posição subpixel onde f (média dos canais) cruza 0,5 subindo, usando só pixels limpos"""
    m = f.mean(-1)
    for k in range(len(m) - 1):
        if ok[k] and ok[k + 1] and m[k] < 0.5 <= m[k + 1]:
            return X0 + k + (0.5 - m[k]) / (m[k + 1] - m[k])
    return None


def deslocar(perfil, d):
    n = perfil.shape[0]; x = np.arange(n) - d; x0 = np.clip(np.floor(x).astype(int), 0, n - 1); x1 = np.clip(x0 + 1, 0, n - 1); t = (x - np.floor(x))[:, None]
    return perfil[x0] * (1 - t) + perfil[x1] * t


def main():
    a = C.jp(N); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); fp = C.pegada_sup()
    F = {}; OK = {}; E = {}
    for y in sorted(set(LINHAS_RETA) | set(VIS_CIMA) | set(VIS_BAIXO)):
        F[y], _, _ = fracao(a, y); OK[y] = ~fp[y, X0:X1]; E[y] = cruza(F[y], OK[y])
    pts = [(y, E[y]) for y in LINHAS_RETA if E[y] is not None]
    b, c0 = np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1); e = lambda y: b * y + c0
    def grupo(rows, y):
        soma = np.zeros((X1 - X0, 3)); peso = np.zeros(X1 - X0)
        for q in rows:
            d = e(y) - e(q); pr = deslocar(F[q], d); mk = deslocar(np.repeat(OK[q][:, None].astype(float), 3, 1), d)[:, 0] > 0.999
            soma[mk] += pr[mk]; peso[mk] += 1
        return soma / np.maximum(peso, 1)[:, None], peso > 0
    def prever(y, excluir=()):
        ca = [q for q in VIS_CIMA if q not in excluir]; cb = [q for q in VIS_BAIXO if q not in excluir]
        pa, ma = grupo(ca, y); pb, mb = grupo(cb, y); ya, yb = np.mean(ca), np.mean(cb); wa = float(np.clip((yb - y) / (yb - ya), 0, 1))
        w1 = np.where(ma & mb, wa, np.where(ma, 1.0, 0.0)); return np.clip(pa * w1[:, None] + pb * (1 - w1)[:, None], -0.05, 1.05)
    val = {}
    for y in VIS_CIMA + VIS_BAIXO:
        if not (213 <= y <= 231):
            continue
        fr = prever(y, excluir=(y,)); _, cw, cs = fracao(a, y); cor = cs + fr * (cw - cs)
        dif = np.abs(cor - a[y, X0:X1, :3]).max(-1)[OK[y]]
        if len(dif):
            val[y] = dict(max=round(float(dif.max()), 1), media=round(float(dif.mean()), 2))
    out = v1.copy(); pal = np.unique(a.reshape(-1, 4), axis=0); mud = 0
    for y in range(213, 233):
        zona = fp[y, X0:X1]
        if not zona.any():
            continue
        fr = prever(y); _, cw, cs = fracao(a, y); cor = cs + fr * (cw - cs)
        for k in np.where(zona)[0]:
            x = X0 + k; cand = pal[pal[:, 3] == a[y, x, 3]]; novo = cand[int(np.abs(cand - np.r_[cor[k], a[y, x, 3]]).max(1).argmin())]
            mud += int((novo != out[y, x]).any()); out[y, x] = novo
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    info = dict(borda_reta=dict(inclinacao_px_por_linha=round(float(b), 3), x_linha_214=round(float(e(214)), 2), x_linha_231=round(float(e(231)), 2),
                                residuos_px={int(y): round(float(x - e(y)), 2) for y, x in pts}),
                validacao_linhas_visiveis_da_faixa=val, px_alterados_em_relacao_ao_v1=int(mud),
                fora_da_zona_igual_ao_v1=bool((out[:, :X0] == v1[:, :X0]).all() and (out[:, X1:] == v1[:, X1:]).all()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()), md5=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
