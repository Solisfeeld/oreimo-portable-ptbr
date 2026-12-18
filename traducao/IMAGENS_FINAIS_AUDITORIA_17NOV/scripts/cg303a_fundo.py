#!/usr/bin/env python3
"""CG303A — CORREÇÃO MANUAL do fundo da faixa superior na borda da silhueta (20/11). Nada é integrado.
Medido no JP: a silhueta do Kyousuke tem uma BORDA DURA reta (inclinação ≈ −0,19 px/linha: x 256 acima da faixa → x 250 abaixo; dentro
da faixa x ≈ 256 nas linhas 214–218 e ≈ 253,5 nas 229–231) e, à esquerda dela, um BRILHO em degradê de ~10 px. Sob as letras (linhas
219–228) nada disso é visível. O fundo v1 (modelo genérico) cortou a borda em degraus ("dentes").
Reconstrução v2, só na zona x 236–258 das linhas da pegada do texto:
  * em cada linha y, fração f(x,y) = (c − c_s)/(c_w − c_s) entre a cor da faixa sobre o branco (c_w, x 40) e sobre a silhueta
    (c_s, x 262) — as duas medidas na própria linha (exatas);
  * posição da borda e(y) = reta ajustada nas linhas VISÍVEIS da faixa (subpixel: pixel de transição da borda dura);
  * perfil f das linhas visíveis mais próximas acima (218) e abaixo (229), deslocado por e(y) − e(linha) (deslocamento fracionário
    = interpolação linear entre colunas vizinhas do PERFIL medido) e combinado pela distância; cor = c_s + f·(c_w − c_s), ajustada para
    a cor mais próxima que já existe na textura com o mesmo alfa;
  * validação: as linhas visíveis 214–218 e 229–231 são reconstruídas do mesmo jeito sem usar a própria linha (erro informado).
Fora da zona, o fundo v1 (exato) é mantido. Saída: candidatas/_fundos_limpos_CG30x/CG303A_fundo_limpo_v2.png (o v1 fica preservado).
  build/venv/bin/python cg303a_fundo.py
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG303A"; X0, X1 = 236, 259; XW, XS = 40, 262
VIS_CIMA, VIS_BAIXO = [214, 215, 216, 217, 218], [229, 230, 231]


def fracao(a, y):
    cw = a[y, XW, :3].astype(float); cs = a[y, XS, :3].astype(float)
    return (a[y, X0:X1, :3].astype(float) - cs) / np.where(np.abs(cw - cs) < 1, 1, cw - cs), cw, cs


def borda(fr):
    """posição subpixel da borda dura: onde f (média dos canais) cai abaixo de 0,5 do último patamar do brilho"""
    f = fr.mean(-1); i = int(np.argmax(f < 0.12))                   # 1º pixel já sobre a silhueta (f ≈ 0)
    alto = f[i - 2]                                                  # patamar do brilho logo antes
    return X0 + i - 1 + (f[i - 1] / alto if alto > 0 else 0)         # pixel de transição com cobertura parcial


def deslocar(perfil, d):
    """perfil (n×3) deslocado d px para a direita, interpolação linear entre colunas vizinhas do perfil medido"""
    n = perfil.shape[0]; x = np.arange(n) - d; x0 = np.clip(np.floor(x).astype(int), 0, n - 1); x1 = np.clip(x0 + 1, 0, n - 1); t = (x - np.floor(x))[:, None]
    return perfil[x0] * (1 - t) + perfil[x1] * t


def main():
    a = C.jp(N); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); fp = C.pegada_sup()
    vis = VIS_CIMA + VIS_BAIXO; E = {}; F = {}
    for y in vis:
        fr, _, _ = fracao(a, y); F[y] = fr; E[y] = borda(fr)
    ys = np.array(vis); es = np.array([E[y] for y in vis]); b, c0 = np.polyfit(ys, es, 1); e = lambda y: b * y + c0
    M = {y: ~fp[y, X0:X1] for y in vis}                                # só pixels LIMPOS entram nos perfis
    def grupo(rows, y):
        """perfis das linhas do grupo, cada um deslocado para a borda da linha y; média só dos pixels limpos"""
        soma = np.zeros((X1 - X0, 3)); peso = np.zeros(X1 - X0)
        for q in rows:
            d = e(y) - e(q); pr = deslocar(F[q], d); mk = deslocar(np.repeat(M[q][:, None].astype(float), 3, 1), d)[:, 0] > 0.999
            soma[mk] += pr[mk]; peso[mk] += 1
        return soma / np.maximum(peso, 1)[:, None], peso > 0
    def prever(y, excluir=()):
        cima = [q for q in VIS_CIMA if q not in excluir]; baixo = [q for q in VIS_BAIXO if q not in excluir]
        pa, ma = grupo(cima, y); pb, mb = grupo(baixo, y)
        ya, yb = np.mean(cima), np.mean(baixo); wa = float(np.clip((yb - y) / (yb - ya), 0, 1))
        w1 = np.where(ma & mb, wa, np.where(ma, 1.0, 0.0))
        return np.clip(pa * w1[:, None] + pb * (1 - w1)[:, None], -0.05, 1.05)
    val = {}
    for y in vis:
        fr = prever(y, excluir=(y,)); _, cw, cs = fracao(a, y); cor = cs + fr * (cw - cs)
        dif = np.abs(cor - a[y, X0:X1, :3]).max(-1)[M[y]]
        val[y] = dict(max=round(float(dif.max()), 1), media=round(float(dif.mean()), 2))
    out = v1.copy(); pal = np.unique(a.reshape(-1, 4), axis=0); mud = 0
    for y in range(min(vis), max(vis) + 1):
        zona = fp[y, X0:X1]
        if not zona.any():
            continue
        fr = prever(y); _, cw, cs = fracao(a, y); cor = cs + fr * (cw - cs)
        for k in np.where(zona)[0]:
            x = X0 + k; alvo = np.r_[cor[k], a[y, x, 3]]; cand = pal[pal[:, 3] == a[y, x, 3]]
            novo = cand[int(np.abs(cand - alvo).max(1).argmin())]
            if (novo != out[y, x]).any():
                mud += 1
            out[y, x] = novo
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    info = dict(borda_reta=dict(inclinacao_px_por_linha=round(float(b), 3), x_na_linha_214=round(float(e(214)), 2), x_na_linha_231=round(float(e(231)), 2),
                                residuos_px={int(y): round(float(E[y] - e(y)), 2) for y in vis}),
                validacao_linhas_visiveis_dif_max_niveis=val, px_alterados_em_relacao_ao_v1=int(mud),
                fora_da_zona_igual_ao_v1=bool((out[:, :X0] == v1[:, :X0]).all() and (out[:, X1:] == v1[:, X1:]).all()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()),
                md5=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
