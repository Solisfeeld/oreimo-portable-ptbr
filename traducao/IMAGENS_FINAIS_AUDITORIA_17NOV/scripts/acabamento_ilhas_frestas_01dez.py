#!/usr/bin/env python3
"""Acabamento, 2ª etapa (01/12) — sobre candidatas/d2/contorno_jp_01dez/: só os defeitos comprovados pela auditoria (auditar_acabamento_01dez):
 * ILHAS — fragmento de anel colorido (≤ 30 px) isolado dentro do branco das letras, ausente do JP (resto do anel/borda sob o lettering)
   → cada pixel recebe o branco vizinho mais frequente (a etapa repete até não sobrar ilha);
 * FUROS — pixel quase transparente cercado de branco (aparece cinza) → branco vizinho;
 * FRESTAS — fio paralelo de fundo (altura ≥ 7 px, maioria das linhas com vão de 1 px; ver sem_frestas) entre os anéis de duas letras/palavras → regra aprovada no CKUR_0016TC/GSEN_0001TC
   (abertura ≤ 2 px entre anéis, sem branco nem letra → cor dos anéis opacos que ladeiam a fresta; na falta deles, núcleo JP do balão;
   rascunhos _RASCUNHO_nucleo_fixo/_mediana/_jp), só na caixa da fresta (± 2 px em x, ± 1 px em y).
Entalhes de 1–2 px (junções naturais) não são tocados. Saída: candidatas/d2/acabamento_01dez/<NOME>_acab_01dez.png (0444) só para os balões
com ilha ou fresta. Uso: build/venv/bin/python acabamento_ilhas_frestas_01dez.py"""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ultimas_d2_01dez as U  # noqa: E402
import acabamento_contorno_01dez as AC  # noqa: E402
import auditar_acabamento_01dez as AA  # noqa: E402
OUT = U.C / "acabamento_01dez"


def sem_ilhas(o, jp):
    from scipy import ndimage as ndi
    for _ in range(3):
        il = AA.ilhas(o, jp)
        if not il:
            break
        j = jp.astype(int); hb = AA.A.cor_borda(j); cr = o[..., :3].max(-1) - o[..., :3].min(-1); dh = np.abs((AA.A.hue(o) - hb + 180) % 360 - 180)
        cor = (cr >= 20) & (dh <= 40) & (o[..., 3] > 40) & ~(o == j).all(-1); lab, _ = ndi.label(cor, np.ones((3, 3), bool))
        branco = (o[..., :3].min(-1) >= 235) & (o[..., 3] >= 100)
        for x0, y0, _ in il:
            m = lab == lab[y0, np.where(lab[y0] > 0)[0][np.argmin(np.abs(np.where(lab[y0] > 0)[0] - x0))]]
            for y, x in zip(*np.where(m)):
                viz = [tuple(o[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if branco[yy, xx] and not m[yy, xx]]
                if viz:
                    o[y, x] = Counter(viz).most_common(1)[0][0]
    return o


def nucleo_jp(jp):
    """Cor do núcleo do anel do PRÓPRIO balão no JP (a mais frequente entre os 5 % mais escuros do núcleo opaco), α 255 — como em anel_continuo_baloes_01dez."""
    j = jp.astype(int); hb = AA.A.cor_borda(j); _, _, col, croma = AA.A.classes(j)
    nuc = col & (j[..., 3] >= 250) & (croma >= 120) & (np.abs((AA.A.hue(j) - hb + 180) % 360 - 180) <= 30)
    vs = j[nuc][:, :3]; cor = vs[np.argsort(vs.max(-1))[: max(1, len(vs) // 20)]]
    return Counter(tuple(int(c) for c in v) for v in cor).most_common(1)[0][0] + (255,)   # cor REAL do JP (já presente na paleta restaurada)


# Frestas a preencher: fio paralelo de fundo entre dois anéis, altura ≥ 7 px. As de 3–6 px são pontas em V de junções naturais (conferido
# visualmente em 01/12: BKIR_0013TA, BKIR_0030TA, DSAO_0003TB, EMAN_0015TA, EMAN_0018TC, FAYA_0017TA, FAYA_0025TB (358,70), GSEN_0001TC (é/que),
# GSEN_0013TC, GSEN_0017TB, IYAM_0003TB) e ficam; exceção conferida: GSEN_0017TC (84,57–62) é fio paralelo de 6 px → preencher.
ALTURA_MIN = 7; EXTRA = {("GSEN_0017TC", 84, 57)}


def a_preencher(nome, o):
    return [f for f in AA.frestas(o) if (f[2] - f[1] + 1) >= ALTURA_MIN or (nome, f[0], f[1]) in EXTRA]


def linhas_vao(o, x0, y0, y1):
    """Largura do vão (pixels α < 0x60 entre dois anéis) em cada linha da fresta; 0 = sem vão nessa linha."""
    c2 = o[..., :3].max(-1) - o[..., :3].min(-1); anel = (c2 >= 40) & (o[..., 3] >= 0xa0); r = {}
    for y in range(y0, y1 + 1):
        xs = [x for x in range(x0 - 3, x0 + 4) if o[y, x, 3] < 0x60]
        r[y] = (min(xs), max(xs)) if xs and anel[y, min(xs) - 1] and anel[y, max(xs) + 1] and max(xs) - min(xs) <= 1 else None
    return r


def sem_frestas(o, NUCLEO, nome=""):
    """Fio = maioria das linhas com vão de 1 px (como CKUR_0016TC/GSEN_0001TC aprovados): preenche as linhas de 1 px e até 2 linhas de 2 px
    contíguas em cada ponta (fecha a ponta do V); parede resultante ≈ 3 px (anel 1 + vão 1 + anel 1). Maioria de 2 px = espaçamento natural
    (pelo modelo do anel, raio 1,6, fica um vão quase transparente) → não preenche (rascunho _RASCUNHO_paredes_largas: preenchia tudo, 4–5 px)."""
    for x0, y0, y1, _ in a_preencher(nome, o):
        lv = linhas_vao(o, x0, y0, y1); w = {y: (v[1] - v[0] + 1) if v else 0 for y, v in lv.items()}
        if sum(1 for v in w.values() if v == 1) <= sum(1 for v in w.values() if v == 2):
            continue
        ys1 = [y for y in w if w[y] == 1]; ok = set(ys1)
        for lado in (-1, 1):
            y = (min(ys1) if lado < 0 else max(ys1)) + lado; k = 0
            while k < 2 and y in w and w[y] == 2:
                ok.add(y); y += lado; k += 1
        c2 = o[..., :3].max(-1) - o[..., :3].min(-1); viz = o[y0 - 2:y1 + 3, x0 - 4:x0 + 5]
        opaco = ((c2 >= 120) & (o[..., 3] >= 0xf0))[y0 - 2:y1 + 3, x0 - 4:x0 + 5]
        cor = Counter(tuple(int(c) for c in v) for v in viz[opaco]).most_common(1)[0][0] if opaco.any() else NUCLEO
        for y in sorted(ok):
            l, r = lv[y]; o[y, l:r + 1] = cor
    return o


def sem_furos(o, jp):
    """Furo = pixel quase transparente (α ≤ 0x80) cercado de branco opaco (≥ 6 de 8), ausente do JP → aparece cinza (fundo) → branco vizinho."""
    from scipy import ndimage as ndi
    j = jp.astype(int)
    for _ in range(2):
        br = (o[..., :3].min(-1) >= 235) & (o[..., 3] >= 0xc0); viz = ndi.convolve(br.astype(int), np.ones((3, 3), int), mode="constant") - br
        jb = (j[..., :3].min(-1) >= 235) & (j[..., 3] >= 0xc0); jv = ndi.convolve(jb.astype(int), np.ones((3, 3), int), mode="constant") - jb
        f = (o[..., 3] <= 0x80) & (viz >= 6) & ~((j[..., 3] <= 0x80) & (jv >= 6)) & ~(o == j).all(-1)
        if not f.any():
            break
        for y, x in zip(*np.where(f)):
            v = [tuple(o[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if br[yy, xx]]
            o[y, x] = Counter(v).most_common(1)[0][0]
    return o


def furos(o, jp):
    from scipy import ndimage as ndi
    j = jp.astype(int); br = (o[..., :3].min(-1) >= 235) & (o[..., 3] >= 0xc0); viz = ndi.convolve(br.astype(int), np.ones((3, 3), int), mode="constant") - br
    jb = (j[..., :3].min(-1) >= 235) & (j[..., 3] >= 0xc0); jv = ndi.convolve(jb.astype(int), np.ones((3, 3), int), mode="constant") - jb
    return (o[..., 3] <= 0x80) & (viz >= 6) & ~((j[..., 3] <= 0x80) & (jv >= 6)) & ~(o == j).all(-1)


def fios_abertos(nome, o):
    """Frestas-fio (maioria das linhas com vão de 1 px) que ainda existem."""
    r = []
    for x0, y0, y1, k in a_preencher(nome, o):
        w = [(v[1] - v[0] + 1) if v else 0 for v in linhas_vao(o, x0, y0, y1).values()]
        if w.count(1) > w.count(2):
            r.append((x0, y0, y1, k))
    return r


def aplicar(nome, o, jp):
    """2ª etapa sobre um array (usada também pela cadeia): ilhas → furos → fios."""
    return sem_frestas(sem_furos(sem_ilhas(o, jp), jp), nucleo_jp(jp), nome)


def main():
    OUT.mkdir(exist_ok=True); u = U.ultimas()
    for n in sorted(u):
        p = AC.OUT / f"{n}_contorno_01dez.png"; a = np.array(Image.open(p).convert("RGBA")).astype(int)
        jp = np.array(Image.open(U.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA"))
        if not AA.ilhas(a, jp) and not fios_abertos(n, a) and not furos(a, jp).any():
            continue
        o = aplicar(n, a.copy(), jp); mud = (o != a).any(-1)
        dst = OUT / f"{n}_acab_01dez.png"; assert not dst.exists(), dst
        Image.fromarray(o.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
        print(n, "alterados", int(mud.sum()), "| ilhas restantes", len(AA.ilhas(o, jp)), "| fios restantes", len(fios_abertos(n, o)), "| furos", int(furos(o, jp).sum()), "| vãos naturais", len(AA.frestas(o)), "| cores", len(np.unique(o.reshape(-1, 4), axis=0)))


if __name__ == "__main__":
    main()
