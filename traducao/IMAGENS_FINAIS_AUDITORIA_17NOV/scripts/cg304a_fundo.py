#!/usr/bin/env python3
"""CG304A — CORREÇÃO MANUAL do fundo da faixa superior sob o cabelo (20/11). Nada é integrado; o fundo v1 fica preservado.
Medido no JP: a faixa translúcida passa sobre a mecha do cabelo da Kirino (silhueta lisa B = 177; branco 255). Dentro da faixa, cabelo
inteiro = B 112, branco = 128 (linhas 214–218). Sob as letras (linhas 219–228) estão a borda INFERIOR SUAVE da mecha e, perto de x 250,
dois fios finos em diagonal — visíveis só nas frestas entre as letras e depois do texto.
Reconstrução v2 (só nos pixels da pegada do texto superior):
  * em cada linha y, c_w(y) = cor EXATA da faixa sobre o branco (x 40, a própria linha);
  * sinal da silhueta r(x,y) = c(x,y) − c_w(y) (≈ 0 no branco, ≈ −16 em B no cabelo inteiro): nos pixels da pegada, r é a solução de
    Laplace (campo mais suave possível) com TODOS os pixels visíveis da faixa (linhas 213–232, x 88–262: acima, abaixo, entre as letras
    e depois do texto) como condição de contorno — nenhum pixel visível é alterado, nada é desfocado;
  * cor = c_w(y) + r, ajustada para a cor mais próxima que já existe na textura (mesmo alfa);
  * validação por retenção: 15 % dos pixels visíveis da zona do texto (sorteio fixo) são escondidos, reconstruídos e comparados.
Saída: candidatas/_fundos_limpos_CG30x/CG304A_fundo_limpo_v2.png + candidatas/_testes_CG30x/CG304A_fundo_v2.json
  build/venv/bin/python cg304a_fundo.py
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG304A"; Y0, Y1, X0, X1 = 213, 232, 88, 262; XW = 40


def laplace(r, desconhecido):
    """resolve Δr = 0 nos pixels 'desconhecido' (máscara dentro da janela), contorno = pixels conhecidos"""
    H, W = desconhecido.shape; idx = -np.ones((H, W), int); pts = list(zip(*np.where(desconhecido)))
    for k, (y, x) in enumerate(pts):
        idx[y, x] = k
    A = lil_matrix((len(pts), len(pts))); b = np.zeros((len(pts), r.shape[2]))
    for k, (y, x) in enumerate(pts):
        viz = [(y + dy, x + dx) for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)) if 0 <= y + dy < H and 0 <= x + dx < W]
        A[k, k] = len(viz)
        for yy, xx in viz:
            if desconhecido[yy, xx]:
                A[k, idx[yy, xx]] = -1
            else:
                b[k] += r[yy, xx]
    sol = spsolve(A.tocsr(), b)
    out = r.copy()
    for k, (y, x) in enumerate(pts):
        out[y, x] = sol[k]
    return out


def main():
    a = C.jp(N); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); fp = C.pegada_sup()
    jan = a[Y0:Y1 + 1, X0:X1 + 1, :3].astype(float); cw = a[Y0:Y1 + 1, XW, :3].astype(float)[:, None, :]
    r = jan - cw; m = fp[Y0:Y1 + 1, X0:X1 + 1]
    # validação por retenção
    rng = np.random.default_rng(304); zona = np.zeros_like(m); zona[219 - Y0:229 - Y0, :] = True
    vis = zona & ~m; ys, xs = np.where(vis); sel = rng.random(len(ys)) < 0.15
    oculto = m.copy(); oculto[ys[sel], xs[sel]] = True
    rv = laplace(r, oculto); err = np.abs(rv[ys[sel], xs[sel]] - r[ys[sel], xs[sel]]).max(-1)
    # reconstrução
    rr = laplace(r, m); cor = cw + rr
    pal = np.unique(a.reshape(-1, 4), axis=0); out = v1.copy(); mud = 0
    for y, x in zip(*np.where(m)):
        Y, X = y + Y0, x + X0; cand = pal[pal[:, 3] == a[Y, X, 3]]; alvo = np.r_[cor[y, x], a[Y, X, 3]]
        novo = cand[int(np.abs(cand - alvo).max(1).argmin())]; mud += int((novo != out[Y, X]).any()); out[Y, X] = novo
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    fora = np.ones(a.shape[:2], bool); fora[Y0:Y1 + 1, X0:X1 + 1] = ~m
    info = dict(validacao_retencao=dict(pixels=int(sel.sum()), erro_medio=round(float(err.mean()), 2), erro_max=round(float(err.max()), 1),
                                        acima_de_4_niveis=int((err > 4).sum())),
                px_alterados_em_relacao_ao_v1=int(mud), fora_da_pegada_igual_ao_v1=bool((out[fora] == v1[fora]).all()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()),
                md5=hashlib.md5(p.read_bytes()).hexdigest())
    json.dump(info, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
