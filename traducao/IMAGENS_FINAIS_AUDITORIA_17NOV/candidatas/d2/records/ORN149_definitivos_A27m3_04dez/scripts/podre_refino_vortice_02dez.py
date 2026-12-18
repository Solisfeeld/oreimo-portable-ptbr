#!/usr/bin/env python3
"""ORN149 PODRE — REFINO da PT corrigida (podre_P_O_cabelo_02dez) — 02/12, pedido do Mike. Mesmas letras e geometria (P com a perna do anexo 9,
O na altura do anexo 9, R com a perninha, E aprovado, cabelo do JP/EN); muda:
  1. Fundo: o vórtice da arte definitiva aparece por trás e por dentro das letras (miolo do O, vãos do E, entre as letras, região R–E).
     Na montagem anterior a transparência tornava OPACAS as áreas que eram opacas no JP (o bloco vermelho por trás do kanji) e preenchia como
     opacos os vãos das faixas cercados por vermelho — os traços viravam um bloco chapado atrás de P/O/D. Agora só são opacos a personagem
     (px não vermelhos e opacos no JP/EN: corpo, camisa, olhos), o crânio e furos PEQUENOS (≤ 12 px) dentro deles; todo o resto vem da arte
     (vermelho sobre branco → alfa = 1 − mín(RGB)/255, joelho de branco 0,035).
  2. Contorno: sem o preenchimento das concavidades; nos espaços CONFINADOS (miolos de P/O/D/R, vãos do E, frestas entre letras vizinhas,
     região R–E) só o filete da borda colado à letra (~1 px) — o resto mostra os traços da arte (no miolo do O a arte tem alfa 125–255);
     fora deles, auréola com o perfil do ROTTEN e a fumaça.
  3. Topo do P (x 63–69, y 6–10): o entalhe da borda superior preenchido como no anexo 10 (captura retocada pelo Mike), com antisserrilhado.
P8: imagem inteira (256 cores; transparente canônico). Pequeno e cut-in NÃO gerados.
Saída: candidatas/d2/records/podre_refino_vortice_02dez/ (ORN149_ornament_refino.png, fundo_limpo.png, lettering_isolado.png,
       contorno_fumaca_visivel.png, medidas.json)
  build/venv/bin/python podre_refino_vortice_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_P_O_cabelo_02dez as PO  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = M.IF; REF = IF / "referencias_mike"; ANEXO10 = REF / "ORN149_ref_P_topo_anexo10_02dez.png"; REG10 = (8, 7)
OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_refino_vortice_02dez")); ATUAL = M.C / "podre_P_O_cabelo_02dez/ORN149_ornament_PO.png"
YY, XX = np.mgrid[0:128, 0:128]


def fundo_rgba(C, jp, en, info):
    cr = FD.cranio(C)
    def pers(x):                                                       # px opacos e NÃO vermelhos (corpo, camisa, olhos, crânio)
        x = x.astype(float); return (x[..., 3] >= 250) & ((x[..., 0] - np.maximum(x[..., 1], x[..., 2])) < 100)
    txtJ = ndi.binary_dilation(info["area_substituida"], iterations=1)
    regE = np.zeros((128, 128), bool); regE[0:70, 52:128] = True; regE[42:68, 58:90] = False
    txtE = ndi.binary_dilation((np.minimum(en[..., 1], en[..., 2]) > 150) & (en[..., 3] > 150) & regE, iterations=5)
    opaco = (pers(jp) & ~txtJ) | (pers(en) & ~txtE) | info["personagem"] | ndi.binary_dilation(cr, iterations=1)
    furos = ndi.binary_fill_holes(opaco) & ~opaco; lab, n = ndi.label(furos)
    if n:
        sz = ndi.sum(furos, lab, range(1, n + 1)); opaco |= np.isin(lab, [i + 1 for i in range(n) if sz[i] <= 12])
    a = np.clip((np.clip(1 - C.min(-1) / 255, 0, 1) - FD.T0) / (1 - FD.T0), 0, 1)
    F = np.where(a[..., None] > 1e-3, (C - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 1e-3), 255).clip(0, 255)
    bg = np.dstack([np.where(opaco[..., None], C, F), np.where(opaco, 1.0, a) * 255])
    lum = C @ np.array([.299, .587, .114]); p = opaco & (lum < 120) & ~((C[..., 0] - C[..., 1]) > 120)
    return bg, dict(cranio=cr, opaco=opaco, personagem=ndi.binary_opening(p, iterations=1) | (info["personagem"] & opaco), txtJ=txtJ)


def topo_P(cP):
    r = FD.ler_rgb(ANEXO10); w3 = np.clip((r.min(-1) - 90) / (255 - 90), 0, 1); x0, y0 = REG10
    xa, xb, ya, yb = 63, 70, 6, 11
    W3 = w3[y0 + 3 * ya:y0 + 3 * yb, x0 + 3 * xa:x0 + 3 * xb]
    b = ndi.gaussian_filter(W3, 0.8) > 0.5
    tp = ndi.gaussian_filter(b.astype(float), 0.6).reshape(yb - ya, 3, xb - xa, 3).mean((1, 3))
    pw = np.zeros((128, 128)); pw[ya:yb, xa:xb] = tp
    t = np.clip((XX - (xa - 0.5)) / 1.5, 0, 1) * np.clip(((xb - 0.5) - XX) / 1.5, 0, 1) * np.clip(((yb - 0.5) - YY) / 1.5, 0, 1)
    jan = (YY >= ya) & (YY < yb) & (XX >= xa) & (XX < xb)
    alvo = np.where(YY <= 9, pw, np.maximum(pw, cP))                                   # linhas 6–9: borda do anexo; linha 10: só acrescenta
    return np.where(jan, t * alvo + (1 - t) * cP, cP).astype(np.float32)


def espacos_confinados(h, pecas):
    """miolos, vãos e frestas entre letras: só o filete da borda (~1 px) — o resto mostra os traços do fundo"""
    mk = {k: c >= 0.5 for k, c in pecas.items()}; todas = np.logical_or.reduce(list(mk.values()))
    dk = np.sort(np.stack([ndi.distance_transform_edt(~m) for m in mk.values()]), 0); d1, d2 = dk[0], dk[1]
    disco = (lambda yy, xx: (xx ** 2 + yy ** 2) <= 5)(*np.mgrid[-2:3, -2:3]); conf = np.zeros((128, 128), bool)
    for m in mk.values():
        conf |= ndi.binary_fill_holes(m) & ~m                                                   # miolos (O, P, D, R)
        conf |= ndi.binary_closing(np.pad(m, 3), structure=disco, iterations=2)[3:-3, 3:-3] & ~m  # vãos (E, pernas)
    conf |= (d2 <= 3.5) & (d1 > 0)                                                                 # frestas entre letras vizinhas
    conf &= ~todas
    wc = np.clip(ndi.gaussian_filter(conf.astype(np.float32), 0.7) * 1.6, 0, 1)
    filete = np.clip((1.7 - d1) / 0.7, 0, 1)
    return h * (1 - wc) + np.minimum(h, filete) * wc


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    C = FD.fundo_128(); bg, fi = fundo_rgba(C, jp, en, info)
    bg, ponta, faixa, cab_orig = PO.cabelo(bg, jp, en)
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas["P"] = topo_P(PO.haste_P(pecas["P"])); pecas["O"] = PO.desloca(pecas["O"], *PO.DESLOC_O)
    D, qs, tab, rt = FD.quantis_en(en, info); h = FD.camada_vermelha(pecas, D, qs, tab, concavidades=False)
    h = espacos_confinados(h, pecas)
    pers = (fi["personagem"] & ~ponta & ~faixa) | (faixa & cab_orig)
    livre = ~(pers | ndi.binary_dilation(fi["cranio"], iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pm(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    q, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = q
    hv = h * (1 - cl)
    camadas = {"ORN149_ornament_refino.png": o, "fundo_limpo.png": RC.de_pm(pm(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a, b: round(float(ndi.distance_transform_edt(~mk[a])[mk[b]].min()), 2)
    # o fundo aparece dentro das letras? (miolos/vãos): alfa do fundo e da saída nas contraformas
    furos = np.zeros((128, 128), bool)
    for m in mk.values():
        furos |= ndi.binary_fill_holes(m) & ~m
    at = np.array(Image.open(ATUAL).convert("RGBA")).astype(float)
    res = dict(base=str(ATUAL.relative_to(IF)), anexo10=str(ANEXO10.relative_to(IF)), letras=len(ids),
               folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               miolos=dict(px=int(furos.sum()), desvio_padrao_alfa_novo=round(float(o[..., 3][furos].std()), 1), desvio_padrao_alfa_anterior=round(float(at[..., 3][furos].std()), 1),
                           alfa_medio_novo=round(float(o[..., 3][furos].mean()), 1), alfa_medio_anterior=round(float(at[..., 3][furos].mean()), 1)),
               opacos_fundo=dict(novo=int(fi["opaco"].sum())), transparentes=dict(refino=int((o[..., 3] == 0).sum()), anterior=int((at[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum())),
               personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_refino.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
