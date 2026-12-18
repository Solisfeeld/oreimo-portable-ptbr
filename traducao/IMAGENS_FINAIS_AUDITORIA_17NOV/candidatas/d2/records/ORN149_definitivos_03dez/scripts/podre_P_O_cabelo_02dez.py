#!/usr/bin/env python3
"""ORN149 PODRE — rodada P / O / cabelo (02/12, pedido do Mike) sobre a montagem do fundo definitivo (podre_fundo_definitivo_02dez).
Referência geométrica = edição do Mike no Paint (referencias_mike/ORN149_ref_P_O_cabelo_anexo9_02dez.png; registrada no ícone: escala 3,
origem (10, 2), erro 1,8). Mesmas camadas independentes: fundo (com a personagem)  ←  contorno + fumaça  ←  letras brancas.
  P: haste ("perna") refeita pelo desenho do anexo — borda esquerda raspada ~1 px nas linhas 16–23 e pé afunilado em ponta (x 54–55, linha 40);
     contorno do desenho suavizado na grade 3× do anexo e reduzido por média de área (antisserrilhado natural, sem as marcas do Paint);
     transição de 2 px com o resto do P; bojo e contraforma intactos.
  O: deslocado dy +1,32, dx −0,98 px (ajuste ECC do O do anexo; escala/rotação inalteradas), a 4× com acabamento de nitidez — o deslocamento
     inteiro (1, −1) encostava o topo do O na barriga do P; com o medido a folga P–O fica 2,24 px.
  D, R, E: brancos idênticos aos da montagem atual (mesma origem: híbrida, perna do R e E deslocado).
  Cabelo: a ponta de cabelo do fundo definitivo à direita da cabeça (x 52–55, y ~38) não existe no JP nem no EN; ali a silhueta volta a ser a do
     JP/EN (cabelo = px escuros em JP E EN): os px de cabelo do fundo fora dessa silhueta recebem o vermelho do brilho vizinho do próprio fundo
     (difusão a partir dos px vermelhos opacos); na borda da cabeça junto ao P (x 49–57, y 28–44) a cobertura de cabelo é a do JP/EN
     (antisserrilhado original), com as cores da arte nova (cabelo e brilho vermelho).
  Contorno e fumaça: mesmo modelo do ROTTEN (podre_fundo_definitivo_02dez.camada_vermelha, mesma semente).
P8: imagem inteira (256 cores; transparente canônico). Pequeno e cut-in NÃO gerados.
Saída: candidatas/d2/records/podre_P_O_cabelo_02dez/ (ORN149_ornament_PO.png, fundo_limpo.png, lettering_isolado.png, contorno_fumaca.png,
       contorno_fumaca_visivel.png, medidas.json)
  build/venv/bin/python podre_P_O_cabelo_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_fundo_definitivo_02dez as FD  # noqa: E402
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402

IF = M.IF; REF = IF / "referencias_mike"; ANEXO = REF / "ORN149_ref_P_O_cabelo_anexo9_02dez.png"
OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_P_O_cabelo_02dez")); ATUAL = M.C / "podre_fundo_definitivo_02dez/ORN149_ornament_nova.png"
REG9 = (10, 2); DESLOC_O = (1.32, -0.98); YY, XX = np.mgrid[0:128, 0:128]


def bloco3(img3):
    """grade 3× do anexo → ícone: px (i, j) ↔ bloco [3i+2, 3i+5) × [3j+10, 3j+13) (média de área)"""
    x0, y0 = REG9; a = img3[y0:y0 + 384, x0:x0 + 384]
    if a.shape[0] < 384 or a.shape[1] < 384:
        a = np.pad(a, ((0, 384 - a.shape[0]), (0, 384 - a.shape[1])))
    return a.reshape(128, 3, 128, 3).mean((1, 3))


def haste_P(cP):
    r = FD.ler_rgb(ANEXO); w3 = np.clip((r.min(-1) - 90) / (255 - 90), 0, 1)
    xa, xb, ya, yb = 50, 59, 14, 42; x0, y0 = REG9
    W3 = w3[y0 + 3 * ya:y0 + 3 * yb, x0 + 3 * xa:x0 + 3 * xb]
    b = ndi.gaussian_filter(W3, 0.9) > 0.5; lb, nb = ndi.label(b)
    if nb > 1:
        b = lb == (np.argmax(ndi.sum(b, lb, range(1, nb + 1))) + 1)
    hs = ndi.gaussian_filter(b.astype(float), 0.6).reshape(yb - ya, 3, xb - xa, 3).mean((1, 3))
    pw = np.zeros((128, 128)); pw[ya:yb, xa:xb] = hs
    t = np.clip((YY - (ya - 0.5)) / 2.0, 0, 1) * np.clip(((xb - 0.5) - XX) / 1.5, 0, 1)            # transição no topo e à direita da janela
    jan = (YY >= ya) & (YY < yb) & (XX >= xa) & (XX < xb)
    return np.where(jan, t * pw + (1 - t) * cP, cP).astype(np.float32)


def desloca(c, dy, dx, S=4):
    """deslocamento fracionário a 4× + acabamento de nitidez (transição ~0,8, como as demais letras)"""
    up = cv2.resize(c.astype(np.float32), (128 * S, 128 * S), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    w = cv2.warpAffine(up, np.float32([[1, 0, dx * S], [0, 1, dy * S]]), (128 * S, 128 * S), flags=cv2.INTER_LINEAR)
    return PC.nitidez(PC.reduz(w))[0].astype(np.float32)


def cabelo(bg, jp, en):
    """remove a ponta de cabelo do fundo que não existe no JP/EN (região x 46–60, y 28–46)"""
    sob = lambda x: x[..., :3] * x[..., 3:] / 255 + 40 * (1 - x[..., 3:] / 255)
    escuro = lambda x: (sob(x) @ np.array([.299, .587, .114]) < 70) & (sob(x)[..., 0] < 120)
    reg = (XX >= 46) & (XX <= 60) & (YY >= 28) & (YY <= 46)
    orig = escuro(jp.astype(float)) & escuro(en.astype(float))
    novo = escuro(bg)
    ponta = reg & novo & ~ndi.binary_dilation(orig, iterations=1)
    ponta = ndi.binary_dilation(ponta, iterations=1) & reg & ~orig                     # inclui o antisserrilhado da ponta
    ok = reg & ~ponta & ~novo & (bg[..., 3] >= 240) & (bg[..., 0] > 180)
    B = bg.astype(float).copy(); ws = ndi.gaussian_filter(ok.astype(float), 1.5)
    for k in range(4):
        B[..., k] = np.where(ponta, ndi.gaussian_filter(np.where(ok, bg[..., k], 0), 1.5) / np.maximum(ws, 1e-6), bg[..., k])
    # borda da cabeça junto ao P (x 49–57, y 28–44): cobertura de cabelo do JP/EN (antisserrilhado original) × cores da arte nova
    faixa = (XX >= 49) & (XX <= 57) & (YY >= 28) & (YY <= 44)
    cov = lambda x: np.clip((225 - sob(x.astype(float))[..., 0]) / (225 - 35), 0, 1) * (sob(x.astype(float))[..., 1] < 60)
    cj = 0.5 * (cov(jp) + cov(en))
    cab = faixa & (sob(B) @ np.array([.299, .587, .114]) < 40)
    cor_cab = np.array([np.median(B[..., k][cab]) for k in range(4)]) if cab.any() else np.array([35., 21, 21, 255])
    okv = faixa & (cj < 0.05) & (B[..., 3] >= 240) & (B[..., 0] > 180); wv = ndi.gaussian_filter(okv.astype(float), 1.5)
    verm = np.stack([ndi.gaussian_filter(np.where(okv, B[..., k], 0), 1.5) / np.maximum(wv, 1e-6) for k in range(4)], -1)
    verm = np.where((wv > 0.02)[..., None], verm, np.array([225., 1, 0, 255]))
    B = np.where(faixa[..., None], cj[..., None] * cor_cab + (1 - cj[..., None]) * verm, B)
    return B, ponta, faixa, cj >= 0.5


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); _, info = RC.fundo_limpo(jp, en)
    C = FD.fundo_128(); bg, fi = FD.fundo_rgba(C, jp, en, info)
    bg, ponta, faixa, cab_orig = cabelo(bg, jp, en)
    pecas, _ = FD.letras_hibrida(info)
    pecas["R"] = FD.perna_R(pecas["R"]); pecas["E"] = np.roll(np.roll(pecas["E"], FD.DESLOC_E[0], 0), FD.DESLOC_E[1], 1)
    pecas_atual = {k: v.copy() for k, v in pecas.items()}
    pecas["P"] = haste_P(pecas["P"]); pecas["O"] = desloca(pecas["O"], *DESLOC_O)
    D, qs, tab, rt = FD.quantis_en(en, info); h = FD.camada_vermelha(pecas, D, qs, tab)
    pers = (fi["personagem"] & ~ponta & ~faixa) | (faixa & cab_orig)                       # P atrás da cabeça pela silhueta do JP/EN
    livre = ~(pers | ndi.binary_dilation(fi["cranio"], iterations=1))
    livre_s = np.where(livre, 1 - np.clip(ndi.gaussian_filter((~livre).astype(np.float32), 0.6) * 1.5, 0, 1), 0)
    cl = np.maximum.reduce(list(pecas.values())) * livre_s; h = h * livre_s
    pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    x = np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1) + pm(bg) * (1 - h[..., None])
    x = np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1) + x * (1 - cl[..., None])
    bruto = RC.de_pm(x); vis = bruto[..., 3] > 0
    q, err = PR.refina(np.array([[255, 255, 255, 0]], np.uint8), bruto[vis], 255); o = np.zeros_like(bruto); o[...] = (255, 255, 255, 0); o[vis] = q
    hv = h * (1 - cl)
    camadas = {"ORN149_ornament_PO.png": o, "fundo_limpo.png": RC.de_pm(pm(bg)),
               "lettering_isolado.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
               "contorno_fumaca.png": RC.de_pm(np.concatenate([FD.VERM * h[..., None], h[..., None] * 255], -1)),
               "contorno_fumaca_visivel.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))}
    for nome, im in camadas.items():
        p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
    W = cl >= 0.5; lab, n = ndi.label(W & M.regiao(), np.ones((3, 3))); sz = ndi.sum(W & M.regiao(), lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min()); mk = {k: lab == i for k, i in zip("PODRE", ids)}
    gap = lambda a, b: round(float(ndi.distance_transform_edt(~mk[a])[mk[b]].min()), 2)
    caixa = lambda m: [int(np.where(m.any(0))[0].min()), int(np.where(m.any(0))[0].max()), int(np.where(m.any(1))[0].min()), int(np.where(m.any(1))[0].max())]
    at = np.array(Image.open(ATUAL).convert("RGBA")); vis8 = lambda z: np.where(z[..., 3:] == 0, 0, z.astype(int))
    res = dict(base=str(ATUAL.relative_to(IF)), anexo=str(ANEXO.relative_to(IF)), anexo_sha256=hashlib.sha256(ANEXO.read_bytes()).hexdigest(),
               deslocamento_O_px=DESLOC_O, letras=len(ids), caixas={k: caixa(m) for k, m in mk.items()},
               folgas=dict(P_O=gap("P", "O"), O_D=gap("O", "D"), D_R=gap("D", "R"), R_E=gap("R", "E")),
               D_R_E_branco_identico=bool(all(np.array_equal(pecas[k], pecas_atual[k]) for k in "DRE")),
               cabelo_px_removidos=int(ponta.sum()), personagem_sem_tinta=bool((h[pers] == 0).all() and (cl[pers] == 0).all()),
               transparentes=dict(PO=int((o[..., 3] == 0).sum()), atual=int((at[..., 3] == 0).sum()), JP=int((jp[..., 3] == 0).sum())),
               px_diferentes_da_atual=int((vis8(o) != vis8(at)).any(-1).sum()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(OUT / "ORN149_ornament_PO.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
