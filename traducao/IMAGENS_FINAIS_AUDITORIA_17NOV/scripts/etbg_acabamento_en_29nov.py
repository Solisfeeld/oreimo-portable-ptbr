#!/usr/bin/env python3
"""et_bg D1 + et_bg D2 + et_bg2 D2 — ACABAMENTO DO LETTERING com o tratamento visual do EN (pedido do Mike, 29/11; reabertura autorizada
só do acabamento cromático). Geometria = glifos do padrão aprovado de 20/11 (d1_extras_lettering.ALFABETO, variante A), mesmas posições,
espaçamentos, linha de base e textos de cada recurso; base = a mesma placa limpa de cada script aprovado (coração, placa, fundo e arte = JP).
Tratamento medido no EN do D2 (et_bg e et_bg2, iguais entre si; o EN do D1 tem uma faixa escura atrás do texto — defeito registrado em 20/11 —
e não serve de modelo; o padrão comum é o do EN do D2, como o núcleo/sombra já aprovados):
  * núcleo rosado-acinzentado (100,93,97) em vez do cinza neutro (98,96,93), com cobertura cc < 1 (a placa transparece: tom varia com a
    cor de cada linha, como no EN);
  * transição da borda: meio-tom w4 nos vizinhos laterais e wd nos diagonais (o EN tem só ~25 % de tinta cheia);
  * sombra creme (249,231,225) GRADUADA pelo kernel do EN em torno de cada pixel de tinta cheia: (+1,+1) 0,66 · (0,+1) 0,44 · (+1,0) 0,36 ·
    (−1,+1) 0,34 · (+1,+2) 0,31 · (+2,+1) 0,31 — no lugar da sombra chapada a +1,+1;
  * cc, w4/wd e a escala da sombra calibrados para que a massa de tinta e de sombra da frase seja a do EN do D2 (et_bg 779/412; et_bg2 809/451).
Sem desfoque genérico: cada pixel recebe a cobertura do kernel medido. Saídas novas (aprovados preservados):
  candidatas/d1/et_bg_acabamentoEN_v3_29nov.png · candidatas/d2/et_bg_acabamentoEN_v3_29nov.png · candidatas/d2/et_bg2_acabamentoEN_v3_29nov.png
Paleta controlada (v2): o JP usa 255 das 256 cores fora da faixa do texto; liberam-se ORC vagas fundindo os pares de cores da arte mais
próximos entre si (alteração mínima da arte) e as vagas recebem os tons do acabamento (k-médias). v3: ORC = 8 e custo da fusão = distância³ × pixels afetados
(arte alterada em no máximo 2 níveis no D1 e no et_bg do D2, como nos aprovados; 6 no et_bg2, faixa translúcida). A v2 (32 vagas, fusão
sem peso) alterava dezenas de milhares de pixels da arte — descartada; arquivo mantido. (A 1ª tentativa, com a paleta gulosa dos
scripts antigos, alterava a arte fora do texto em até 11 níveis no D1 — descartada; arquivo mantido.)
  build/venv/bin/python etbg_acabamento_en_29nov.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402
import d1_extras_lettering as D1  # noqa: E402
import d2_extras_lettering as D2  # noqa: E402
ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; B = ROOT / "build/imagens"
CORE = np.array([100., 93, 97]); CREAM = np.array([249., 231, 225])
KSH = {(1, 1): 0.66, (0, 1): 0.44, (1, 0): 0.36, (-1, 1): 0.34, (1, 2): 0.31, (2, 1): 0.31}
EN_MASSA = {"et_bg": (779.0, 412.0), "et_bg2": (808.6, 451.2)}
W4, WD = 0.15, 0.07


def compor(frase, x_ini, vao_l, vao_p):
    nuc = np.zeros((272, 512), bool); x = x_ini; ant = None; pos = []
    for c in frase:
        if c == " ":
            x += vao_p - vao_l; ant = " "; continue
        if ant not in (None, " "): x += vao_l + D1.KERN.get((ant, c), 0)
        g = D1.ALFABETO[c]
        for i, lin in enumerate(g):
            for k, ch in enumerate(lin):
                if ch == "#": nuc[D1.Y_TOPO + i, x + k] = True
        pos.append((c, x, x + len(g[0]) - 1)); x += len(g[0]); ant = c
    return nuc, pos


def base_d1():
    j = np.array(Image.open(D1.JP).convert("RGBA")).astype(float); out, *_ = D1.placa_e_linha172(j)
    nuc, pos = compor(D1.FRASE, D1.X_INI, D1.VAO_LETRA, D1.VAO_PALAVRA); reg = np.zeros((272, 512), bool); reg[164:173, D1.XA:D1.XB + 1] = True
    return j, out, nuc, pos, reg


def base_d2_etbg2():                                    # = d2_extras_lettering.main até antes das letras
    j = np.array(Image.open(D2.JP).convert("RGBA")).astype(float); jf = j[..., :3]; out = j.copy()
    placa = {y: jf[y, D2.X_PLACA].copy() for y in range(164, 173)}; lilas = {y: np.median(jf[y, D2.XREF[0]:D2.XREF[1] + 1], 0) for y in range(164, 173)}
    for y in range(164, 172): out[y, D2.XA:D2.XZ, :3] = placa[y]; out[y, D2.XZ:D2.XB + 1, :3] = lilas[y]
    for x in range(D2.XA, D2.XB + 1):
        p = jf[172, x]
        if (p[0] - p[1]) < 35 or p.mean() < 185: out[172, x, :3] = placa[172] if x < D2.XZ else lilas[172]
    nuc, pos = compor(D2.FRASE, D2.X_INI, D2.VAO_LETRA, D2.VAO_PALAVRA); reg = np.zeros((272, 512), bool); reg[164:173, D2.XA:D2.XB + 1] = True
    return j, out, nuc, pos, reg


def base_d2_etbg():                                     # = d2_et_bg_lettering_29nov.main até antes das letras
    j = np.array(Image.open(B / "disco2/jp/image_title__image_title__et_bg.gim.gz.png").convert("RGBA")).astype(float); jf = j[..., :3]; out = j.copy()
    for y in range(163, 173):
        u, c = np.unique(jf[y, 345:406].astype(int), axis=0, return_counts=True); out[y, 78:342, :3] = u[c.argmax()]
    nuc, pos = compor(D2.FRASE, 78, D2.VAO_LETRA, D2.VAO_PALAVRA); reg = np.zeros((272, 512), bool); reg[163:173, 78:342] = True
    return j, out, nuc, pos, reg


def tratar(out, nuc, massa):
    n = nuc.astype(float); H, W = nuc.shape
    def viz(offs):
        m = np.zeros_like(nuc)
        for dx, dy in offs: m |= np.roll(np.roll(nuc, dy, 0), dx, 1)
        return m & ~nuc
    v4 = viz([(1, 0), (-1, 0), (0, 1), (0, -1)]); vd = viz([(1, 1), (-1, 1), (1, -1), (-1, -1)]) & ~v4
    cc = float(np.clip((massa[0] - W4 * v4.sum() - WD * vd.sum()) / nuc.sum(), 0.75, 1.0))
    A = cc * n + W4 * v4 + WD * vd
    S = np.zeros((H, W))
    for (dx, dy), w in KSH.items(): S = np.maximum(S, w * np.roll(np.roll(n, dy, 0), dx, 1))
    S[nuc] = 0; k = float(np.clip(massa[1] / max(S.sum(), 1), 0.5, 1.5)); S = np.clip(S * k, 0, 1)
    o = out.copy(); rgb = o[..., :3]
    rgb = rgb * (1 - S[..., None]) + CREAM * S[..., None]
    rgb = rgb * (1 - A[..., None]) + CORE * A[..., None]
    o[..., :3] = rgb
    return o, dict(cobertura_nucleo=round(cc, 3), w4=W4, wd=WD, massa_tinta=round(float(A.sum()), 1), massa_sombra=round(float(S.sum()), 1), escala_sombra=round(k, 3))


ORC = 8
EXP = 6


def paleta_controlada(o, j, texto, orc=ORC):
    """fora do texto: paleta do JP com os `orc` pares de cores mais próximos fundidos (cada pixel vai para a cor par); texto: k-médias dos
    tons do acabamento nas vagas liberadas + as cores restantes do JP. Devolve (imagem, nº de cores, maior distância de fusão na arte)."""
    oi = np.clip(np.round(o), 0, 255).astype(int)
    P, cnt = np.unique(j[~texto].reshape(-1, 4), axis=0, return_counts=True); P = P.astype(float)
    ativo = np.ones(len(P), bool); mapa = np.arange(len(P)); dmax = 0.0
    D = ((P[:, None, :3] - P[None, :, :3]) ** 2).sum(-1) + ((P[:, None, 3] - P[None, :, 3]) ** 2); np.fill_diagonal(D, np.inf)
    alvo = max(0, len(P) + orc - 256)
    for _ in range(alvo):
        Dm = (np.sqrt(np.maximum(D, 1)) ** EXP) * np.minimum(cnt[:, None], cnt[None]).astype(float); Dm[~ativo] = np.inf; Dm[:, ~ativo] = np.inf
        i, k = np.unravel_index(np.argmin(Dm), Dm.shape)
        lo, hi = (i, k) if cnt[i] <= cnt[k] else (k, i)                     # a cor menos usada vai para a mais usada
        ativo[lo] = False; mapa[mapa == lo] = hi; dmax = max(dmax, float(np.sqrt(D[i, k]))); cnt[hi] += cnt[lo]
    Pf = P[ativo]
    tx = oi[texto]; novos = np.unique(tx, axis=0).astype(float)
    vagas = 256 - len(Pf)
    rng = np.random.default_rng(0); C = novos[rng.choice(len(novos), min(vagas, len(novos)), replace=False)].copy()
    for _ in range(20):
        lab = (((novos[:, None] - C[None]) ** 2).sum(-1)).argmin(1)
        for c in range(len(C)):
            if (lab == c).any(): C[c] = novos[lab == c].mean(0)
    pal = np.vstack([Pf, np.round(C)])
    r = oi.copy()
    idx_fora = np.array([np.where((P == px).all(1))[0][0] for px in []]) if False else None
    lut = {tuple(P[i].astype(int)): P[mapa[i]].astype(int) for i in range(len(P))}
    for y, x in zip(*np.where(~texto)):
        r[y, x] = lut[tuple(j[y, x])]
    tu, inv = np.unique(tx, axis=0, return_inverse=True)
    near = (((tu[:, None].astype(float) - pal[None]) ** 2).sum(-1)).argmin(1)
    r[texto] = pal[near][inv.ravel()].astype(int)
    return r.astype(np.uint8), int(len(np.unique(r.reshape(-1, 4), axis=0))), round(dmax, 1)


def main():
    alvos = [("D1 et_bg", base_d1, EN_MASSA["et_bg"], OUT / "candidatas/d1/et_bg_acabamentoEN_v3_29nov.png", OUT / "candidatas/d1/et_bg.gim.gz.png"),
             ("D2 et_bg", base_d2_etbg, EN_MASSA["et_bg"], OUT / "candidatas/d2/et_bg_acabamentoEN_v3_29nov.png", OUT / "candidatas/d2/et_bg_D2_padrao20nov_29nov.png"),
             ("D2 et_bg2", base_d2_etbg2, EN_MASSA["et_bg2"], OUT / "candidatas/d2/et_bg2_acabamentoEN_v3_29nov.png", OUT / "candidatas/d2/et_bg2.gim.gz.png")]
    rel = {}
    for nome, fb, massa, saida, atual in alvos:
        j, out, nuc, pos, reg = fb()
        # conferência: os pixels de núcleo são exatamente os da candidata/aprovado atual (mesma geometria)
        a = np.array(Image.open(atual).convert("RGB")).astype(int); nuc_atual = (np.abs(a - D1.NUCLEO).sum(-1) == 0)
        jan = np.zeros_like(nuc); jan[164:173, pos[0][1]:pos[-1][2] + 1] = True          # linhas e extensão do texto (a arte fora disso não conta)
        assert (nuc_atual[nuc]).all() and nuc_atual[jan].sum() == nuc.sum(), f"{nome}: geometria ≠ atual"
        o, inf = tratar(out, nuc, massa)
        tocado = np.abs(o - out).max(-1) > 0.5
        r, ncores, delta_arte = paleta_controlada(o, j.astype(int), reg | tocado)
        if saida.exists():
            assert np.array_equal(np.array(Image.open(saida).convert("RGBA")), r), f"{saida} já existe com outro conteúdo"
        else:
            Image.fromarray(r, "RGBA").save(saida); saida.chmod(0o444)
        rr = r.astype(int); L = rr[..., :3].mean(-1); Lb = out[..., :3].mean(-1); ink = tocado & (L < Lb - 6)
        dif = np.abs(rr - j.astype(int)).max(-1); fora = dif.copy(); fora[reg | tocado] = 0
        inf.update(px_nucleo=int(nuc.sum()), px_tocados=int(tocado.sum()), L_tinta_p10_p50_p90=[int(np.percentile(L[ink], q)) for q in (10, 50, 90)],
                   cores=ncores, delta_max_fusao_arte=delta_arte, fora_px_alterados=int((fora > 0).sum()), fora_dif_max=int(fora.max()), alfa_igual_JP=bool((rr[..., 3] == j[..., 3]).all()),
                   x_texto=[pos[0][1], pos[-1][2]])
        rel[nome] = inf; print(nome, saida.name, inf)
    json.dump(rel, open(OUT / "candidatas/medidas_etbg_acabamentoEN_29nov.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
