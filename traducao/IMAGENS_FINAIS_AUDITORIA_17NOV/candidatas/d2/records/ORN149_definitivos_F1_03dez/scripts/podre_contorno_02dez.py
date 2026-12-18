#!/usr/bin/env python3
"""ORN149 PODRE — CANDIDATA (02/12, pedido do Mike): contorno vermelho proporcionalmente mais grosso que o do ROTTEN do EN → AUMENTAR o
desenho branco das letras (não diminuir a borda), sobre a arte aprovada editada à mão pelo Mike (records/ORN149_ornament.png).
Medida (auréola vermelha = distância da borda das letras ao fundo escuro, nos trechos voltados para o escuro; traço = 2 × mediana do eixo):
  EN ROTTEN auréola p25/p50 = 3,16 / 4,47 px, traço 4,0; PT aprovado 4,47 / 5,83, traço 4,0 (a v3 de 01/12 — curva de brancura — não
  mudava a auréola: 5,83).
Correção: dilatação UNIFORME e suave do branco a 4× de resolução (disco de raio D = 0,75 px, antisserrilhado por redução BOX), só na BORDA e
para FORA (o interior das letras — inclusive os pontos rosados de "desgaste" — fica intacto), sem fechar vãos entre letras (onde a 2ª letra
está a ≤ D + 1,5 px) nem contra-formas (P/O/D/R); a borda externa da auréola (silhueta) não muda; caveira, personagem e raios fora da região.
Descartados (scratchpad): crescimento guiado pela distância ao escuro (calombos e serrilhado: seguia o contorno irregular dos raios).
P8 parcial: só os px alterados são requantizados (paleta dos demais + vagas por ganho). Derivados NÃO regenerados (pedido).
Saída: candidatas/d2/records/podre_contorno_02dez/ORN149_ornament_contorno.png + medidas.json
  build/venv/bin/python podre_contorno_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_alfa_letras as PD  # noqa: E402

IF = Path(__file__).resolve().parents[1]; R = IF / "candidatas/d2/records"; OUT = R / "podre_contorno_02dez"; B = IF.parents[1] / "build/imagens/disco2"
S, D, GAP = 4, 0.75, 1.0


def regiao():
    z = np.zeros((128, 128), bool); z[0:72, 50:128] = True; z[42:64, 58:86] = False; return z


def corrige(a0):
    a = a0.astype(float); A = a[..., 3] / 255; w = np.clip(np.minimum(a[..., 1], a[..., 2]) / 255, 0, 1) * A; Z = regiao()
    W = (w >= 0.5) & Z; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1)); letras = [i + 1 for i, s in enumerate(sz) if s >= 25]
    up = lambda m: np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((128 * S, 128 * S), Image.BICUBIC)).astype(float) / 255
    upn = lambda m: np.kron(m, np.ones((S, S))).astype(bool)
    ws = up(w); Zs = ndi.gaussian_filter(upn(Z).astype(float), S * 0.5)
    furos = np.zeros((128, 128), bool); dl = []; cheio = np.zeros((128, 128), bool)
    for i in letras:
        m = lab == i; f = ndi.binary_fill_holes(m); furos |= f & ~m; cheio |= f; dl.append(ndi.distance_transform_edt(~upn(m)) / S)
    dl = np.sort(np.stack(dl), 0)
    r = int(round(D * S)); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; wd = ndi.grey_dilation(ws, footprint=(xx ** 2 + yy ** 2) <= r * r)
    pv = np.clip((D + GAP + 0.5 - dl[1]) / 1.0, 0, 1)                                     # vão entre letras
    pf = np.clip(ndi.gaussian_filter(upn(furos).astype(float), S * 0.4) * 2, 0, 1)         # contra-formas
    interior = ndi.gaussian_filter(upn(ndi.binary_erosion(cheio, iterations=1) & ~ndi.binary_dilation(furos, iterations=1)).astype(float), S * 0.4)
    peso = Zs * (1 - np.maximum.reduce([pv, pf, np.clip(interior * 1.5, 0, 1)]))
    novo = ws + (np.maximum(wd, ws) - ws) * peso
    wn = np.array(Image.fromarray((novo * 255).clip(0, 255).astype(np.uint8)).resize((128, 128), Image.BOX)).astype(float) / 255
    wn = np.maximum(w, np.where(Z, wn, w))
    k = np.where(w < 1, (wn - w) / np.maximum(1 - w, 1e-3), 0)[..., None]
    o = a.copy(); o[..., :3] = a[..., :3] + (255 - a[..., :3]) * k; o[..., 3] = np.maximum(a[..., 3], wn * 255)
    return o.round().clip(0, 255).astype(np.uint8)


def medidas(o, reg):
    a = o.astype(float); A = a[..., 3] / 255; pre = a[..., :3] * A[..., None]; w = np.minimum(a[..., 1], a[..., 2]) / 255 * A; W = (w >= 0.5) & reg
    escuro = pre[..., 0] < 70; dD = ndi.distance_transform_edt(~escuro); borda = W & ~ndi.binary_erosion(W) & (dD <= 10)
    dist = ndi.distance_transform_edt(W); ridge = W & (dist >= ndi.maximum_filter(dist, 3)) & (dist >= 1)
    lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1)); L = [i + 1 for i, s in enumerate(sz) if s >= 25]; cf = []
    for i in L:
        m = lab == i; f = ndi.binary_fill_holes(m) & ~m; fl, fk = ndi.label(f); cf += [int(s) for s in ndi.sum(f, fl, range(1, fk + 1)) if s >= 2]
    return dict(aureola_p10_p25_p50_p75=np.percentile(dD[borda], [10, 25, 50, 75]).round(2).tolist(), traco=round(float(2 * np.median(dist[ridge])), 2),
                letras=len(L), contraformas=sorted(cf), branco_px=int(W.sum()), escuro_px=int(escuro.sum()))


def main():
    OUT.mkdir(exist_ok=False)
    a0 = np.array(Image.open(R / "ORN149_ornament.png").convert("RGBA")); bruto = corrige(a0)
    mud = (bruto != a0).any(-1); fixas = np.unique(a0[~mud].reshape(-1, 4), axis=0); q, err, us = PD.paleta_gulosa(fixas, bruto[mud], 256 - len(fixas))
    o = a0.copy(); o[mud] = q; o[o[..., 3] == 0] = (221, 0, 0, 0)
    p = OUT / "ORN149_ornament_contorno.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    en = np.array(Image.open(B / "en/image_ornament__ORN149.gim.png").convert("RGBA"))
    en_reg = np.zeros((128, 128), bool); en_reg[0:72, 55:128] = True; en_reg[42:70, 58:90] = False
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); dif = (vis(o) != vis(a0)).any(-1)
    res = dict(D_px=D, EN=medidas(en, en_reg), aprovado=medidas(a0, regiao()), corrigida=medidas(o, regiao()),
               px_alterados=int(dif.sum()), fora_da_regiao=int((dif & ~regiao()).sum()), caveira=int(dif[42:64, 58:86].sum()),
               silhueta_escuro_inalterada=bool(medidas(o, regiao())["escuro_px"] == medidas(a0, regiao())["escuro_px"]),
               erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)), cores=int(len(np.unique(o.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
