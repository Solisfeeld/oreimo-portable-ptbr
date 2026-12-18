#!/usr/bin/env python3
"""Círculos 'Disco' dos 6 ícones 144×80 — V1 UNIFICADA ('V1U'), 22/11 (pedido do Mike após REJEITAR a V3).
Medição da V1 aprovada: a palavra desenhada ocupa 3 linhas × 10 colunas logo acima da linha 'ys' (linha que a palavra divide com o número;
nela a V1 manteve os pixels JP = antisserrilhado do número). Nos 3 ícones do D1 a matriz é idêntica; no D2 raiz/save ela é outra e
encosta na borda direita; no D2 INSDIR é uma terceira.
MATRIZ ÚNICA = as 3 linhas da palavra da V1 do D1 (D1_INSDIR_ICON0, linhas 47–49, colunas 131–140, cobertura do branco), reaplicada SEM
redimensionar nos 6 ícones. Linha = deslocamento inteiro do centro do círculo (round(cy−cy0)); coluna = entre as posições com o centro da
palavra a < 1 px do centro do círculo e a tinta toda no interior, a de menor contato com o contorno (resultado: x131–140 nos 6). Se a palavra ficasse
sem 1 linha de separação do topo do número (D2 INSDIR: o centro arredondado desceria 1 linha e a palavra encostaria no '2'), fica
na linha de cima — mesma relação com o número e com o contorno superior que no D1.
--retoque: aprofunda (×0,6) só as colunas que já são vale de tom entre letras nas 2 linhas da altura de x (sem redesenho, sem engrossar,
sem pingo). Base = ícone FINAL aprovado (intacto fora das linhas da palavra); linhas do número e linha 'ys' = base.
Pixel só é regravado se a cobertura mudar (> 1/255): no D1 sem retoque o resultado é a V1 bit a bit.
Saída: candidatas/_ICONES_DISCO_V1U/ (candidata; nada promovido)."""
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion
sys.path.insert(0, str(Path(__file__).parent))
import circulos_disco as CD  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; FIN = OUT / "candidatas/_ICONES_FINAIS_22nov"; SAI = OUT / "candidatas/_ICONES_DISCO_V1U"
MESTRE = ("D1_INSDIR_ICON0", 47, 131, 3, 10)          # ícone, linha, coluna, altura, largura da matriz


def cob(a, cc):
    return np.clip(((a - cc) * (255 - cc)).sum(-1) / ((255 - cc) ** 2).sum(), 0, 1)


def ocorrencias():
    return {f"{d}_{r}": (d, r, bp, jp, jan, de) for d, r, bp, jp, jan, de in CD.OCORR if r != "PIC1"}


def geom(k, occ):
    d, rec, bp, jp_p, jan, dest = occ[k]
    jp = np.array(Image.open(jp_p).convert("RGB")).astype(int); _, disco, cx, cy, Rr = CD.circulo(jp, jan)
    return disco, binary_erosion(disco, iterations=1), cx, cy


def matriz(retoque):
    R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json"))
    k0, ym, xm, h, w = MESTRE; cc0 = np.array(R[k0]["cor_circulo"], float)
    M = cob(np.array(Image.open(FIN / f"{k0}_FINAL_APROVADO_22nov.png").convert("RGB")).astype(float), cc0)[ym:ym + h, xm:xm + w].copy()
    ret = []
    if retoque:
        M0 = M.copy()
        for c in range(1, w - 1):
            if all(M0[r, c] < min(M0[r, c - 1], M0[r, c + 1]) for r in (1, 2)):
                for r in (1, 2):
                    ret.append(dict(linha=r, coluna=c, de=round(float(M0[r, c]), 3), para=round(float(M0[r, c] * 0.6), 3))); M[r, c] = M0[r, c] * 0.6
    return R, M, ret


def aplicar(retoque=False, gravar=True):
    occ = ocorrencias(); R, M, ret = matriz(retoque); k0, ym, xm, h, w = MESTRE; _, _, cx0, cy0 = geom(k0, occ)
    suf = "V1Ur" if retoque else "V1U"; res = dict(mestre=dict(icone=k0, linhas=[ym, ym + h - 1], colunas=[xm, xm + w - 1]),
                                                 matriz=M.round(4).tolist(), retoques=ret, icones={}); saidas = {}
    for k in occ:
        info = R[k]; cc = np.array(info["cor_circulo"], float); ys = info["linha_palavra_numero"]; disco, inter, cx, cy = geom(k, occ)
        base = np.array(Image.open(FIN / f"{k}_FINAL_APROVADO_22nov.png").convert("RGB")); wb = cob(base.astype(float), cc)
        dx, dy = int(round(cx - cx0)), int(round(cy - cy0)); y0 = ym + dy; subiu = False
        # topo do número = 1ª linha abaixo da palavra-mestra com tinta ≥ 0,5 nas colunas centrais (D1/D2 save/INSDIR: 51; raízes: 58/59)
        ntop = next(y for y in range(ym + dy + h, wb.shape[0]) if (wb[y, xm + dx + 2:xm + dx + 8] >= 0.5).any())
        if y0 + h > ntop - 1:                  # sem 1 linha de separação entre palavra e número (como no D1) → sobe
            subiu = True; y0 = ntop - 1 - h
        # coluna: posições inteiras com |centro da palavra − cx| < 1 e tinta toda no interior; vence a de MENOR contato com o contorno
        # (maior cobertura de branco entre os pixels do contorno vizinhos à tinta > 0,1); empate (< 0,05) → a mais perto do centro
        opc = []
        for xx in range(int(np.floor(cx - w / 2 - 1)), int(np.ceil(cx - w / 2 + 1)) + 1):
            if abs(xx + (w - 1) / 2 - cx) >= 1:
                continue
            Wt = np.zeros(wb.shape); Wt[y0:y0 + h, xx:xx + w] = M
            if ((Wt > 0.004) & ~inter).any():
                continue
            t = Wt > 0.1; vz = np.zeros_like(t); vz[1:] |= t[:-1]; vz[:-1] |= t[1:]; vz[:, 1:] |= t[:, :-1]; vz[:, :-1] |= t[:, 1:]
            opc.append((float(wb[vz & ~inter].max()) if (vz & ~inter).any() else 0.0, abs(xx + (w - 1) / 2 - cx), xx))
        opc.sort(); x0 = min((o_ for o_ in opc if o_[0] - opc[0][0] < 0.05), key=lambda o_: o_[1])[2]
        # região regravada: só as 3 linhas da palavra, dentro do interior do círculo (linha de separação e número = base)
        reg = np.zeros(wb.shape, bool); reg[y0:y0 + h] = inter[y0:y0 + h]
        W = np.zeros(wb.shape); W[y0:y0 + h, x0:x0 + w] = M
        assert not (W > 0.004)[~reg].any(), f"{k}: matriz sai do interior"
        alvo = wb.copy(); alvo[reg] = W[reg]; mud = reg & (np.abs(alvo - wb) > 1 / 255)
        o = base.copy(); o[mud] = np.clip(np.round(cc + alvo[mud][:, None] * (255 - cc)), 0, 255).astype(np.uint8)
        dif = (o.astype(int) != base.astype(int)).any(-1)
        t = W > 0.1; viz = np.zeros_like(t); viz[1:] |= t[:-1]; viz[:-1] |= t[1:]; viz[:, 1:] |= t[:, :-1]; viz[:, :-1] |= t[:, 1:]
        enc = [[int(x), int(y)] for y, x in zip(*np.where(viz & ~inter))]
        rec = cob(o.astype(float), cc)[y0:y0 + h, x0:x0 + w]
        r = dict(desloc_centro=[round(cx - cx0, 2), round(cy - cy0, 2)], opcoes_coluna=[dict(x=o_[2], contato_max=round(o_[0], 2), desvio_centro=round(o_[1], 2)) for o_ in opc], centro_palavra_menos_cx=round(x0 + (w - 1) / 2 - cx, 2), palavra=dict(x=[x0, x0 + w - 1], y=[y0, y0 + h - 1]), linha_ys=ys, topo_numero=ntop,
                 subiu_1_linha=subiu, px_vizinhos_ao_contorno=enc, px_alterados_vs_V1=int(dif.sum()), fora_da_regiao=int((dif & ~reg).sum()),
                 erro_max_matriz_reconstruida=round(float(np.abs(rec - M).max()), 4))
        saidas[k] = (o, (x0, y0))
        if gravar:
            p = SAI / f"{k}_Disco_{suf}_22nov.png"
            if p.exists():
                assert np.array_equal(np.array(Image.open(p).convert("RGB")), o), f"{p} já existe com outro conteúdo"
            else:
                Image.fromarray(o, "RGB").save(p)
            r.update(arquivo=str(p.relative_to(OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest(), destinos=occ[k][5])
        res["icones"][k] = r
    if gravar:
        json.dump(res, open(SAI / f"{suf.lower()}.json", "w"), ensure_ascii=False, indent=1)
    return res, saidas


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--retoque", action="store_true"); ap.add_argument("--simular", action="store_true"); a = ap.parse_args()
    if not a.simular:
        SAI.mkdir(exist_ok=True)
    res, _ = aplicar(a.retoque, not a.simular)
    print("matriz (×99):"); [print("   " + " ".join("%2d" % round(v * 99) for v in row)) for row in res["matriz"]]; print("retoques:", res["retoques"])
    for k, r in res["icones"].items():
        print(k, {x: r[x] for x in r if x not in ("destinos", "sha256")})


if __name__ == "__main__":
    main()
