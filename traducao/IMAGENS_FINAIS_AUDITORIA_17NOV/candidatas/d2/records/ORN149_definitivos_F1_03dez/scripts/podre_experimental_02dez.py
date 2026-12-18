#!/usr/bin/env python3
"""ORN149 PODRE — VARIANTES EXPERIMENTAIS de acabamento (02/12, pedido do Mike). Nada aqui substitui a candidata atual.
A (intacta) = candidatas/d2/records/podre_R_perna_02dez/ORN149_ornament_micro_PO_fumaca_perna.png (O −0,5 px, cabinhos D/R, perna do R).
Cada variante parte do MESMO cálculo de A (regressão: sem mudanças, mesma composição); fora da região editada copia A; dentro, só cores
da paleta de A.
  B  tipografia mais orgânica: a "rugosidade" do contorno das letras do ROTTEN (desvio entre o contorno real e o contorno alisado de cada
     letra do EN, medido em 8×, sequência ao longo do contorno) é aplicada ao contorno do D e do E SÓ nas extremidades (cantos convexos:
     pontas dos braços do E, quinas do D), com a amplitude do próprio EN. Média ~0 → peso/área preservados; nada nas outras letras.
  C  fumaça mais presente: os mesmos cabinhos (R→P, T→D, T→R, N→E, plumas do EN) com a opacidade reforçada por 1−(1−a)^1,5
     (base mais encorpada; cauda proporcional, sem alongar além de ~1 px); borda vermelha igual.
  D  pontas do vórtice: só fora do brilho (r ≥ 40 px do centro do brilho; o brilho tem ~29) e longe das letras/personagem, a intensidade
     média por setor (15°) e anel (3 px) é levada à do EN (razão EN/PT, limitada a 0,45–1) e as bordas suaves dos fios caem mais rápido
     (a' = razão · a^(1+0,8·(1−razão))) → fios perdem intensidade e espessura progressivamente. Geometria, centro e braços intactos.
  E  combinação escolhida após a avaliação visual (argumento --E B,C,D).
Saída: candidatas/d2/records/podre_experimental_02dez/
  build/venv/bin/python podre_experimental_02dez.py [--E C,D]"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_R_perna_02dez as PRN  # noqa: E402

FDR, MA, RF, PP = PRN.FDR, PRN.MA, PRN.RF, PRN.PP; LC, M, RC, FD, BE = PP.LC, PP.M, PP.RC, PP.FD, PP.BE
IF = M.IF; OUT = M.C / "podre_experimental_02dez"; BASE = M.C / "podre_R_perna_02dez/ORN149_ornament_micro_PO_fumaca_perna.png"; K = PP.K
CENTRO = (66.4, 63.7)            # centro do brilho no ícone (GLOW_C da arte pelo registro REG)
R0 = 40.0                        # D só fora deste raio (brilho ≈ 29 px)
GAMA_FUMACA = 1.5


# ---------- B: rugosidade do ROTTEN nas extremidades do D e do E ----------
def sdf(m):
    return ndi.distance_transform_edt(m) - ndi.distance_transform_edt(~m)


def rugosidade_en(rt):
    seqs = []
    W = rt.cw >= 0.5; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1))
    for i in [j + 1 for j in range(n) if sz[j] >= 25]:
        m8 = PP.sobe(np.where(lab == i, rt.cw, 0)); liso = ndi.gaussian_filter(m8.astype(np.float32), 12) >= 0.5
        ds = sdf(liso)
        cs, _ = cv2.findContours(m8.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for c in cs:
            pts = c[:, 0, :]
            if len(pts) > 200:
                seqs.append(ds[pts[:, 1], pts[:, 0]])          # >0: contorno real para DENTRO do alisado (entalhe); <0: saliência
    s = np.concatenate(seqs); return s - s.mean()


def organico(m8, seq, sal):
    d = sdf(m8).astype(np.float32)
    disco = (lambda yy, xx: (xx ** 2 + yy ** 2) <= 144)(*np.mgrid[-12:13, -12:13]).astype(np.float32); disco /= disco.sum()
    frac = cv2.filter2D(m8.astype(np.float32), -1, disco)
    cs, _ = cv2.findContours(m8.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    campo = np.zeros(m8.shape, np.float32); marca = np.zeros(m8.shape, bool)
    for c in cs:
        pts = c[:, 0, :]; w = np.clip((0.44 - frac[pts[:, 1], pts[:, 0]]) / 0.12, 0, 1)
        w = ndi.gaussian_filter1d(w, 6, mode="wrap")
        dev = seq[(np.arange(len(pts)) + sal) % len(seq)] * w
        campo[pts[:, 1], pts[:, 0]] = -dev; marca[pts[:, 1], pts[:, 0]] = True
    _, ind = ndi.distance_transform_edt(~marca, return_indices=True); campo = campo[ind[0], ind[1]]
    banda = np.abs(d) <= 24
    return np.where(banda, (d + campo) > 0, m8)


# ---------- D: pontas do vórtice pela dissipação do EN ----------
def razao_en(en, vis_en, info, bgA, letras_pt, prot):
    red = lambda im: np.clip((im[..., 0] - np.maximum(im[..., 1], im[..., 2])) / 255, 0, 1) * im[..., 3] / 255
    Ren = red(en.astype(float)); Rpt = red(bgA)
    Y, X = np.mgrid[0:128, 0:128]; r = np.hypot(Y - CENTRO[0], X - CENTRO[1]); th = np.degrees(np.arctan2(Y - CENTRO[0], X - CENTRO[1]))
    pers = ndi.binary_dilation(info["personagem"] | info["caveira"] | prot, iterations=3)   # prot = máscaras pers|cranH da composição (inclui a camisa)
    okE = vis_en & ~pers; okP = ~ndi.binary_dilation(letras_pt, iterations=4) & ~pers
    rb = np.arange(R0 - 3, 80, 3); tb = np.arange(-180, 181, 15); Rz = np.ones((len(rb), len(tb) - 1))
    for i, r0 in enumerate(rb):
        for j in range(len(tb) - 1):
            m = (r >= r0) & (r < r0 + 3) & (th >= tb[j]) & (th < tb[j + 1])
            e, p = Ren[m & okE], Rpt[m & okP]
            if len(e) >= 12 and len(p) >= 12 and p.mean() > 0.02:
                Rz[i, j] = np.clip((e.mean() + 0.01) / (p.mean() + 0.01), 0.45, 1.0)
    Rz = ndi.gaussian_filter(Rz, (0.8, 0.8), mode=["nearest", "wrap"])
    ii = np.clip((r - rb[0]) / 3 - 0.5, 0, len(rb) - 1); jj = np.mod((th + 180) / 15 - 0.5, len(tb) - 1)
    raz = ndi.map_coordinates(Rz, [ii, jj], order=1, mode="nearest")
    rampa = np.clip((r - R0) / 6, 0, 1)                                                     # entra suave a partir de r = 40
    longe = 1 - np.clip(ndi.gaussian_filter((ndi.binary_dilation(letras_pt, iterations=3) | pers).astype(np.float32), 1.0) * 2, 0, 1)
    return 1 - (1 - raz) * rampa * longe


def pontas(bg, raz):
    a = bg[..., 3] / 255; a2 = raz * a ** (1 + 0.8 * (1 - raz))
    out = bg.copy(); out[..., 3] = a2 * 255; out[a2 <= 0.002] = (255, 255, 255, 0); return out


def main():
    combo = None
    if "--E" in sys.argv:
        combo = sys.argv[sys.argv.index("--E") + 1].split(",")
    baseA = np.array(Image.open(BASE).convert("RGBA")); pal = np.unique(baseA.reshape(-1, 4), axis=0)
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}
    m8["O"] = np.roll(np.roll(m8["O"], MA.DESLOC_O8[0], 0), MA.DESLOC_O8[1], 1); m8["R"] = PRN.nova_perna(m8["R"])
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)

    def compor(mx, fumaca=1.0, bgx=None):
        pecas = {k: PP.desce(m) for k, m in mx.items()}
        b0 = bg if bgx is None else bgx
        bg2, _ = MA.suaviza_traços(b0, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = PP.cabinhos_rampa(h_en, letras_en, pecas); cabT = FDR.cabinho_T(h_en, letras_en, pecas)
        if fumaca != 1.0:
            cab = 1 - (1 - cab) ** fumaca; cabT = 1 - (1 - cabT) ** fumaca
        h, z, cab_l = FDR.h_composta(pecas, en, info, cab, cabT)
        x, h1, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        return x, h1, cl, bg2, pecas

    xA, hA, clA, bgA2, pecasA = compor(m8)
    dA = np.abs(RC.de_pm(xA).astype(int) - baseA.astype(int)).max(-1)
    regress = dict(px_iguais=int((dA == 0).sum()), px_dif_maior_12=int((dA > 12).sum()))      # A recalculado × A (dif. só da paleta)
    OUT.mkdir(exist_ok=False)
    seq = rugosidade_en(rt)
    m8B = dict(m8); m8B["D"] = PP.limpa(organico(m8["D"], seq, 0)); m8B["E"] = PP.limpa(organico(m8["E"], seq, 997))
    letras_pt = np.maximum.reduce(list(pecasA.values())) >= 0.5
    raz = razao_en(en, vis_en, info, bg, letras_pt, pers | cranH); bgD = pontas(bg, raz)
    variantes = {"B": dict(mx=m8B), "C": dict(mx=m8, fumaca=GAMA_FUMACA), "D": dict(mx=m8, bgx=bgD)}
    if combo:
        variantes["E"] = dict(mx=m8B if "B" in combo else m8, fumaca=GAMA_FUMACA if "C" in combo else 1.0, bgx=bgD if "D" in combo else None)
    res = dict(A=str(BASE.relative_to(IF)), rugosidade_en_px=dict(desvio_padrao=round(float(seq.std() / K), 3), p95=round(float(np.percentile(np.abs(seq), 95) / K), 3)),
               E_combina=combo, regressao_A=regress)
    pmf = LC.pmf
    for nome, kw in variantes.items():
        x1, h1, cl1, bg2, pecas = compor(**kw)
        novo = RC.de_pm(x1); velho = RC.de_pm(xA)
        regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
        if regiao.any():
            qn, err = LC.para_paleta(novo[regiao], pal)
        else:
            qn, err = novo[regiao], np.zeros(1)
        o = baseA.copy(); o[regiao] = qn; alt = (o != baseA).any(-1)
        hv = h1 * (1 - cl1)
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; mapa[alt] = (255, 170, 0, 255)
        camadas = {f"ORN149_ornament_{nome}.png": o, f"fundo_{nome}.png": RC.de_pm(pmf(bg2)),
                   f"lettering_{nome}.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl1[..., None], cl1[..., None] * 255], -1)),
                   f"contorno_fumaca_{nome}.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
                   f"px_alterados_{nome}.png": mapa}
        for arq, im in camadas.items():
            p = OUT / arq; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        ys, xs = np.where(alt); fora = ~regiao
        res[nome] = dict(dimensoes=list(o.shape[:2]), px_alterados=int(alt.sum()),
                         caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
                         area_letras={k: [round(float(pecasA[k].sum()), 1), round(float(pecas[k].sum()), 1)] for k in "DE"},
                         fora_da_regiao_identico=bool((o[fora] == baseA[fora]).all()),
                         erro_paleta=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                         transparentes=dict(nova=int((o[..., 3] == 0).sum()), A=int((baseA[..., 3] == 0).sum())),
                         personagem_intacta=bool((o[pers] == baseA[pers]).all()), caveira_intacta=bool((o[cranH] == baseA[cranH]).all()),
                         brilho_intacto_r_menor_36=bool((o[np.hypot(*(np.mgrid[0:128, 0:128] - np.array(CENTRO)[:, None, None])) < 36] ==
                                                         baseA[np.hypot(*(np.mgrid[0:128, 0:128] - np.array(CENTRO)[:, None, None])) < 36]).all()) if nome in ("D",) else None,
                         cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / f"ORN149_ornament_{nome}.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
