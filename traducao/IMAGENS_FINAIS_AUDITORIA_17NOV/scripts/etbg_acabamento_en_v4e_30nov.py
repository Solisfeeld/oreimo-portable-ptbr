#!/usr/bin/env python3
"""v4e (30/11) — como a v4d, mas o NÚCLEO só copia pixels de tinta FORTE do EN (≥ 60 abaixo do fundo local); a tinta fraca
(antisserrilhado das curvas do EN, 40–60 abaixo do fundo) deixava hastes inteiras claras (L≈176) nos nossos glifos de 1 px.
O alinhamento (DTW) continua com a máscara de tinta da v4d. v4d (30/11) — mapeamento LETRA A LETRA: cada glifo PT ↔ trecho do glifo EN casado (colunas do DTW), pixel na posição
relativa equivalente; só sem tinta ali busca a mais próxima DENTRO da mesma letra (a v4b/v4c reaproveitava um mesmo pixel claro
em vários pixels seguidos de uma haste). v4c (30/11) — = v4b com a família do núcleo sem tons azulados (B − R ≤ 12). v4b — = v4 com 2 correções (a v4 saiu manchada e foi descartada antes de apresentar, arquivos mantidos):
  (1) o núcleo só recebe tons de TINTA do EN (≥ 40 níveis mais escura que o fundo), não o antisserrilhado claro → letras inteiras;
  (2) paleta por família: núcleo → tons cinza-rosados já existentes na imagem; sombra → cremes/rosados claros existentes (+ as vagas livres).
et_bg D1 + et_bg D2 + et_bg2 D2 — acabamento das letras TRANSFERIDO do EN, pixel a pixel (30/11; a V3 foi REJEITADA pelo Mike).
Base = as versões ANTERIORES à V3 (D1 aprovado de 20/11; D2 et_bg candidata de 29/11; D2 et_bg2 com a tipografia aprovada de 20/11).
Só mudam os pixels do LETTERING: núcleo dos glifos do padrão de 20/11 e a sombra deles (+1,+1). Todo o resto = base, byte a byte.
Transferência: para cada pixel de letra, a posição correspondente na MESMA palavra do EN (mapeamento proporcional dentro da palavra, mesma
linha); núcleo ← o pixel de tinta do EN mais próximo; sombra ← o pixel creme (brilho/sombra) do EN mais próximo. Aplica-se a DIFERENÇA do pixel
do EN para o fundo local do EN (mediana da linha ao redor, sem letra), somada ao fundo da nossa base no mesmo lugar → o tom, as variações
escuro/médio/claro e o brilho do EN, sobre o nosso fundo. Sem cor média, sem desfoque.
Referência: D2 et_bg ← EN D2 et_bg; D2 et_bg2 ← EN D2 et_bg2; D1 et_bg ← EN D2 et_bg (mesma frase; o EN do D1 tem a faixa escura atrás do texto,
defeito registrado em 20/11, e daria letras claras sobre a placa rosa).
Paleta: as cores fora das letras ficam EXATAS; as letras usam as cores já existentes na imagem + as vagas livres (2 no D1 e no D2 et_bg; 0 no
et_bg2), escolhidas por k-médias → zero pixel alterado fora do lettering. Saídas: *_acabamentoEN_v4_30nov.png (bases e aprovados preservados).
  build/venv/bin/python etbg_acabamento_en_v4_30nov.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import etbg_acabamento_en_29nov as V3  # noqa: E402  (compor() e as bases limpas; nada é reescrito)
import d1_extras_lettering as D1  # noqa: E402
import d2_extras_lettering as D2  # noqa: E402
R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas"; B = R / "build/imagens"
EN_D2_ETBG = B / "disco2/en/image_title__image_title__et_bg.gim.gz.png"; EN_D2_ETBG2 = B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png"
ALVOS = [("D1 et_bg", C / "d1/et_bg.gim.gz.png", EN_D2_ETBG, (D1.FRASE, D1.X_INI, D1.VAO_LETRA, D1.VAO_PALAVRA), C / "d1/et_bg_acabamentoEN_v4e_30nov.png"),
         ("D2 et_bg", C / "d2/et_bg_D2_padrao20nov_29nov.png", EN_D2_ETBG, (D2.FRASE, 78, D2.VAO_LETRA, D2.VAO_PALAVRA), C / "d2/et_bg_acabamentoEN_v4e_30nov.png"),
         ("D2 et_bg2", C / "d2/et_bg2.gim.gz.png", EN_D2_ETBG2, (D2.FRASE, D2.X_INI, D2.VAO_LETRA, D2.VAO_PALAVRA), C / "d2/et_bg2_acabamentoEN_v4e_30nov.png")]
Y0, Y1 = 164, 173                                     # linhas dos glifos (topo da ascendente → descendente)


def lum(a): return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def fundo_local(img, y, x, raio=7):
    seg = img[y, max(0, x - raio):x + raio + 1].astype(float); L = lum(seg); m = np.abs(L - np.median(L)) < 12
    return np.median(seg[m], 0) if m.sum() >= 3 else np.median(seg, 0)


def palavras_en(en, x0, x1, alvo=None):
    """tinta do EN = mais escura que o fundo local e não vermelha saturada (o coração fica de fora); creme = mais clara que o fundo.
    Blocos de colunas com tinta separados por vãos ≥ 2; os blocos são agrupados nas palavras da frase por programação dinâmica, comparando
    as larguras relativas com as das palavras PT (alvo = larguras PT)."""
    Lf = lum(en.astype(float)); tinta = np.zeros(en.shape[:2], bool); creme = np.zeros(en.shape[:2], bool)
    for y in range(Y0, Y1):
        for x in range(x0, x1):
            bg = fundo_local(en, y, x); b_ = lum(bg[None])[0]
            if Lf[y, x] < b_ - 22 and (en[y, x, 0] - en[y, x, 1]) < 60: tinta[y, x] = True
            elif Lf[y, x] > b_ + 6: creme[y, x] = True
    col = tinta[Y0:Y1].any(0); xs = np.where(col)[0]; blocos = []; ini = xs[0]; ant = xs[0]
    for x in xs[1:]:
        if x - ant > 2: blocos.append((ini, ant)); ini = x
        ant = x
    blocos.append((ini, ant))
    if alvo is None: return blocos, tinta, creme
    n, m = len(alvo), len(blocos); tot_pt = sum(alvo); tot_en = blocos[-1][1] - blocos[0][0] + 1
    INF = 1e18; dp = np.full((n + 1, m + 1), INF); dp[0, 0] = 0; arg = {}
    for i in range(1, n + 1):
        for j in range(i, m + 1):
            for k in range(i - 1, j):
                if dp[i - 1, k] >= INF: continue
                w = blocos[j - 1][1] - blocos[k][0] + 1; c = (w / tot_en - alvo[i - 1] / tot_pt) ** 2
                if dp[i - 1, k] + c < dp[i, j]: dp[i, j] = dp[i - 1, k] + c; arg[(i, j)] = k
    pal = []; j = m
    for i in range(n, 0, -1):
        k = arg[(i, j)]; pal.append((blocos[k][0], blocos[j - 1][1])); j = k
    return pal[::-1], tinta, creme


def mascaras_en(en, x0, x1, lim=40):
    """tinta (mais escura que o fundo local, não vermelha saturada) e creme (mais clara) do EN nas linhas dos glifos, a partir do fim do coração"""
    Lf = lum(en.astype(float)); tinta = np.zeros(en.shape[:2], bool); creme = np.zeros(en.shape[:2], bool)
    cor = (en[..., 0] > 180) & (en[..., 1] < 120); cor[:Y0] = False; cor[Y1:] = False; cor[:, 120:] = False
    ini = max(x0, int(np.where(cor.any(0))[0].max()) + 2) if cor.any() else x0
    for y in range(Y0, Y1):
        for x in range(ini, x1):
            b_ = lum(fundo_local(en, y, x)[None])[0]
            if Lf[y, x] < b_ - lim and (en[y, x, 0] - en[y, x, 1]) < 60: tinta[y, x] = True
            elif Lf[y, x] > b_ + 6: creme[y, x] = True
    return tinta, creme


def alinha_colunas(pt, en):
    """DTW entre os perfis de tinta por coluna (PT e EN): devolve, para cada coluna PT, a coluna EN casada (mediana)"""
    n, m = len(pt), len(en); D = np.full((n + 1, m + 1), np.inf); D[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = abs(pt[i - 1] - en[j - 1]); D[i, j] = c + min(D[i - 1, j], D[i, j - 1], D[i - 1, j - 1])
    i, j = n, m; casa = {}
    while i > 0 and j > 0:
        casa.setdefault(i - 1, []).append(j - 1)
        k = np.argmin([D[i - 1, j - 1], D[i - 1, j], D[i, j - 1]])
        if k == 0: i, j = i - 1, j - 1
        elif k == 1: i -= 1
        else: j -= 1
    return {i_: int(np.median(v)) for i_, v in casa.items()}


def nossas_palavras(pos, frase):
    pal = []; i = 0
    for w in frase.split(" "):
        ch = pos[i:i + len(w)]; pal.append((ch[0][1], ch[-1][2])); i += len(w)
    return pal


def main():
    rel = {}
    for nome, base_p, en_p, (frase, xini, vl, vp), saida in ALVOS:
        base = np.array(Image.open(base_p).convert("RGBA")).astype(int); en = np.array(Image.open(en_p).convert("RGB")).astype(int)
        nuc, pos = V3.compor(frase, xini, vl, vp)
        assert (base[nuc][:, :3] == D1.NUCLEO).all(), f"{nome}: núcleo da base ≠ glifos do padrão"
        som = np.zeros_like(nuc); som[1:, 1:] = nuc[:-1, :-1]; som &= ~nuc
        assert (base[som][:, :3] == D1.SOMBRA).all(), f"{nome}: sombra da base ≠ esperada"
        letra = nuc | som
        tinta, creme = mascaras_en(en, 30, 400)
        tinta_n = mascaras_en(en, 30, 400, lim=60)[0]
        exs = np.where(tinta[Y0:Y1].any(0))[0]; ex0, ex1 = int(exs.min()), int(exs.max())
        px0, px1 = pos[0][1], pos[-1][2]
        mapa = alinha_colunas(nuc[Y0:Y1, px0:px1 + 1].sum(0).astype(float), tinta[Y0:Y1, ex0:ex1 + 1].sum(0).astype(float))
        ti = np.argwhere(tinta); cr = np.argwhere(creme)
        fb = {"D1 et_bg": V3.base_d1, "D2 et_bg": V3.base_d2_etbg, "D2 et_bg2": V3.base_d2_etbg2}[nome]()[1]
        novo = base.astype(float).copy(); usados = {"tinta": 0, "creme": 0, "mantido": 0}; nos = [1]
        glifo = {}
        for ch, a_, b_ in pos:
            cols = [ex0 + mapa.get(xx - px0, 0) for xx in range(a_, b_ + 1)]; ea, eb = min(cols), max(cols)
            for xx in range(a_, b_ + 1): glifo[xx] = (a_, b_, ea, eb)
        def ex_de(x):
            a_, b_, ea, eb = glifo[x]; return ea + round((x - a_) * (eb - ea) / max(b_ - a_, 1)), ea, eb
        for y, x in np.argwhere(letra):
            if nuc[y, x]:
                xe, ea, eb = ex_de(x); M = tinta_n
            else:                                            # sombra: segue a letra que a projeta (pixel núcleo em y−1, x−1)
                if (x - 1) not in glifo: usados["mantido"] += 1; continue
                xe, ea, eb = ex_de(x - 1); xe += 1; ea += 1; eb += 1; M = creme
            if M[y, xe]: ye, xq = y, xe
            else:
                cand = np.argwhere(M[max(Y0, y - 2):y + 3, max(0, ea - 1):eb + 2]); 
                if not len(cand): usados["mantido"] += 1; continue
                cand[:, 0] += max(Y0, y - 2); cand[:, 1] += max(0, ea - 1)
                d2 = (cand[:, 0] - y) ** 2 * 2.0 + (cand[:, 1] - xe) ** 2; j = int(np.argmin(d2))
                if d2[j] > 5: usados["mantido"] += 1; continue
                ye, xq = cand[j]
            delta = en[ye, xq] - fundo_local(en, ye, xq)
            novo[y, x, :3] = np.clip(fb[y, x, :3] + delta, 0, 255); usados["tinta" if nuc[y, x] else "creme"] += 1
        # paleta: cores fora das letras exatas; letras → cores existentes + vagas livres (k-médias)
        fora_cores = np.unique(base[~letra].reshape(-1, 4), axis=0).astype(float); vagas = 256 - len(fora_cores)
        L_px = novo[letra].copy(); un = np.unique(np.round(L_px).astype(int), axis=0).astype(float)
        extra = np.zeros((0, 4))
        if vagas > 0:
            rng = np.random.default_rng(0); Cc = un[rng.choice(len(un), min(vagas, len(un)), replace=False)].copy()
            for _ in range(20):
                lab = (((un[:, None] - Cc[None]) ** 2).sum(-1)).argmin(1)
                for c in range(len(Cc)):
                    if (lab == c).any(): Cc[c] = un[lab == c].mean(0)
            extra = np.round(Cc)
        pal = np.vstack([fora_cores, extra]); Lp = lum(pal); op = pal[:, 3] == 255
        fam_nuc = op & (pal[:, 0] - pal[:, 2] < 45) & (pal[:, 2] - pal[:, 0] <= 12) & (pal[:, 0] - pal[:, 1] >= -5) & (pal[:, 0] - pal[:, 1] < 60) & (Lp > 40) & (Lp < 225)
        fam_som = op & (pal[:, 0] >= pal[:, 1] - 3) & (pal[:, 1] >= pal[:, 2] - 25) & (Lp > 170)
        fam_nuc[len(fora_cores):] = True; fam_som[len(fora_cores):] = True                       # as vagas livres valem para os dois
        eh_nuc = nuc[letra]; idx = np.zeros(len(L_px), int)
        for sel, fam in ((eh_nuc, fam_nuc), (~eh_nuc, fam_som)):
            cand = np.where(fam)[0]; dd = ((L_px[sel][:, None, :3] - pal[cand][None, :, :3]) ** 2).sum(-1); idx[sel] = cand[dd.argmin(1)]
        err = np.sqrt(((L_px[:, :3] - pal[idx, :3]) ** 2).sum(-1))
        out = base.copy(); out[letra] = pal[idx].astype(int)
        assert (out[~letra] == base[~letra]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
        if saida.exists():
            assert np.array_equal(np.array(Image.open(saida).convert("RGBA")), out), f"{saida} já existe com outro conteúdo"
        else:
            Image.fromarray(out.astype(np.uint8), "RGBA").save(saida); saida.chmod(0o444)
        mud = (out != base).any(-1)
        rel[nome] = dict(px_letra=int(letra.sum()), px_mudados=int(mud.sum()), px_mudados_fora_do_lettering=int((mud & ~letra).sum()), vagas_livres=int(vagas),
                         origem=usados, erro_paleta_rgb_medio=round(float(err.mean()), 1), erro_paleta_rgb_p95=round(float(np.percentile(err, 95)), 1),
                         erro_paleta_rgb_max=round(float(err.max()), 1), palavras=len(nos))
        print(nome, saida.name, rel[nome])
    json.dump(rel, open(C / "medidas_etbg_acabamentoEN_v4e_30nov.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
