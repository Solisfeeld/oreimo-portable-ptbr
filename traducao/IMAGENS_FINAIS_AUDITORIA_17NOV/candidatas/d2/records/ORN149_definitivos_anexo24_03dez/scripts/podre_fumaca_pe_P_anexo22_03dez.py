#!/usr/bin/env python3
"""ORN149 PODRE — fumaça acima do P e pé do P pelo retoque do Mike no Paint (anexo 22, 03/12). Só o ícone principal; nada formalizado.
Base = podre_fumaca_P_03dez/B/ORN149_ornament_B.png (sha256 09128248…).

Anexo 22 (referencias_mike/ORN149_ref_fumaca_P_e_pe_anexo22_03dez.png, 151×153, opaco sobre preto): recorte 3× (escala 3,000) do
ícone, origem (29,04; 1,54) px — ajuste afim por eixo na imagem inteira (rms 4,2; só as duas edições fogem).
Identificação das intervenções: anexo − (B renderizada do MESMO jeito: B sobre preto, reamostrada bilinear na grade do anexo, depois
média de área 3×3 de volta à grade 128). Componentes > 25 níveis: fumaça (y 2–8, x 59–72) e pé do P (y 30–38, x 57–58); o resto é
ruído de 1 px. Nada mais muda.

1) FUMAÇA — alfa novo = alfa da B + ΔR/241 (sobre preto R = 241·α no vermelho do contorno/fumaça), só nos px sem branco de letra
   (cobertura do lettering < 0,02), fora da cópia do EN, y 2–9, x 56–74, onde |ΔR| > 12 (acima do ruído do anexo); componentes de 1 px
   descartados; anel de 1 px com metade da mudança (transição). Cor reta = a da própria B (vermelho do contorno). Linhas 0–1 (fora do
   anexo) ficam como na B. As letras não mudam (o branco do topo do P fica idêntico).
2) PÉ DO P — borda direita da haste medida na isolinha G = 128 do anexo (mesma régua da B, conferida nas linhas y 26–29: ±0,1 px):
   a haste afina de 58,1 (y 30) para 57,2 (y 35,7–36,2) e abre num pé de 57,7 (y 37,8–38,3); base plana em y 39,36; canto esquerdo
   quase reto. Os degraus de 1/3 px do Paint viram uma curva contínua (polígono 8×, gaussiana σ 1/8 px, limiar 0,5 — a técnica da perna
   do R). Só muda a máscara do P na borda direita da haste (y ≥ 30, x ≥ 55,5) e na base (y ≥ 38); topo, bojo, contraforma e borda
   esquerda da haste ficam idênticos.
   Contorno vermelho e vórtice recalculados pelo compositor da B (mesma fumaça acima do P, vermelho 239).
3) PALETA — quantização só dos px alterados, nas cores da base fora deles (paleta_refinada; vagas só se faltar cor).
Saída: candidatas/d2/records/podre_fumaca_pe_P_anexo22_03dez/
  build/venv/bin/python podre_fumaca_pe_P_anexo22_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lado_esquerdo_pe_P_03dez as LE  # noqa: E402
import podre_derivados_definitivos_02dez as DD  # noqa: E402

EP = LE.EP; LC, PP, FDR, X, MA, RC, FD = EP.LC, EP.PP, EP.FDR, EP.X, EP.MA, EP.RC, EP.FD
REC = LE.REC; IF = LE.IF; K = LE.K
BASE = REC / "podre_fumaca_P_03dez/B/ORN149_ornament_B.png"
SHA_BASE = "09128248ffdb793c27b7a4d7949c2ba4cc1a938ca5f0c8ac9d4b7c1edd86680a"
MASC = REC / "podre_lado_esquerdo_03dez/mascaras.npz"
ANEXO = IF / "referencias_mike/ORN149_ref_fumaca_P_e_pe_anexo22_03dez.png"
REG22 = (3.000411, 2.999416, -87.132457, -4.623026)          # sx, sy, tx, ty: u = (x + 0,5)·sx − 0,5 + tx
OUT = REC / "podre_fumaca_pe_P_anexo22_03dez"
FUMACA = dict(y=(2, 9), x=(56, 74), limiar_R=12.0, R_por_alfa=241.0)
ZONA_PE = dict(borda_direita=dict(y_min=30.0, x_min=55.5, x_max=59.5), base=dict(y_min=38.0, x_min=52.5, x_max=59.5))
PE_P = [(53.5, 29.6), (53.5, 38.8), (53.55, 39.1), (53.7, 39.3), (54.0, 39.36),                      # haste esq. e canto (quase reto)
        (57.2, 39.36), (57.45, 39.06), (57.6, 38.66), (57.72, 38.25), (57.72, 37.8), (57.62, 37.2),  # base e pé (projeção à direita)
        (57.45, 36.6), (57.24, 36.2), (57.22, 35.7), (57.36, 35.0), (57.52, 34.0), (57.66, 33.1),     # cintura acima do pé
        (57.8, 32.0), (57.95, 31.1), (58.1, 30.6), (58.12, 29.6)]
TC = (255, 255, 255, 0)


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def pmf(a):
    a = a.astype(float); return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def pe_novo(P8):
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    zd, zb = ZONA_PE["borda_direita"], ZONA_PE["base"]
    zona = ((cy >= zd["y_min"]) & (cx >= zd["x_min"]) & (cx <= zd["x_max"])) | ((cy >= zb["y_min"]) & (cx >= zb["x_min"]) & (cx <= zb["x_max"]))
    pts = np.array([[(x + 0.5) * K - 0.5, (y + 0.5) * K - 0.5] for x, y in PE_P], np.float32)
    pol = np.zeros(P8.shape, np.uint8); cv2.fillPoly(pol, [np.round(pts * 16).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5
    m = np.where(zona, pol, P8)
    emenda = (np.abs(cy - zd["y_min"]) <= 1.0) & (cx >= zd["x_min"]) & (cx <= zd["x_max"])
    fech = ndi.binary_closing(np.pad(m, 4), structure=np.ones((3, 3)), iterations=2)[4:-4, 4:-4]
    return np.where(emenda, fech, m), zona


def composicoes():
    """= podre_fumaca_P_03dez.composicoes, variante B (pluma original do R no P), com o P antigo e com o pé novo"""
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    nR, compor, bgD, _, _ = EP.letras_e_compor()
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
    P_ant, _ = LE.pe_P(nE["P"]); P_novo, zona8 = pe_novo(nE["P"])
    proibido = ndi.binary_dilation(pers | cranH, iterations=1); g = lambda c: 1 - (1 - c) ** X.GAMA_FUMACA
    res = {}
    for nome, Pm in (("antes", P_ant), ("novo", P_novo)):
        mx = dict(nE); mx["P"] = Pm; pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, _ = MA.suaviza_traços(bgD, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = g(PP.cabinhos_rampa(h_en, letras_en, pecas)); cabT = g(FDR.cabinho_T(h_en, letras_en, pecas))
        alvo0, cab0 = FDR.ALVO, dict(LC.CABINHOS)
        try:
            FDR.ALVO = ("D", "R", "P")
            LC.CABINHOS.clear(); LC.CABINHOS.update({"P": "R"}); plumaR = g(PP.cabinhos_rampa(h_en, letras_en, pecas))
            LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
            h, _, _ = FDR.h_composta(pecas, en, info, cab, np.maximum(cabT, plumaR))
        finally:
            FDR.ALVO = alvo0; LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
        x, hv, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        res[nome] = dict(x=x, h=hv, cl=cl, P8=Pm)
    return res, zona8, pers, cranH


def delta_anexo(base):
    """anexo − B (mesma renderização) na grade 128: B sobre preto → bilinear na grade do anexo → média de área 3×3 de volta"""
    sx, sy, tx, ty = REG22
    a = np.array(Image.open(ANEXO).convert("RGB")).astype(np.float32); H, W = a.shape[:2]
    comp = (base[..., :3].astype(np.float32) * base[..., 3:] / 255)
    v, u = np.mgrid[:H, :W].astype(np.float32); Xa = (u + 0.5 - tx) / sx - 0.5; Ya = (v + 0.5 - ty) / sy - 0.5
    Br = np.stack([ndi.map_coordinates(comp[..., k], [Ya, Xa], order=1, mode="nearest") for k in range(3)], -1)

    def ao_icone(img):
        Y, Xg = np.mgrid[:128, :128]; acc = np.zeros((128, 128, 3)); n = np.zeros((128, 128))
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                uu = (Xg + 0.5) * sx - 0.5 + tx + dx; vv = (Y + 0.5) * sy - 0.5 + ty + dy
                ok = (uu >= 0) & (uu <= W - 1) & (vv >= 0) & (vv <= H - 1)
                for k in range(3):
                    acc[..., k] += np.where(ok, ndi.map_coordinates(img[..., k], [vv, uu], order=1), 0)
                n += ok
        return acc / np.maximum(n[..., None], 1), n == 9
    A1, val = ao_icone(a); B1, _ = ao_icone(Br)
    return np.where(val[..., None], A1 - B1, 0), val, A1


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = ld(BASE); m = np.load(MASC); Cc, J = m["C"], m["juncao"]
    comps, zona8, pers, cranH = LE.com_vermelho(composicoes)
    A, N = comps["antes"], comps["novo"]
    Y, Xg = np.mgrid[:128, :128]
    # ---- 1) fumaça
    D, val, A1 = delta_anexo(base)
    dR = D[..., 0]
    y0, y1 = FUMACA["y"]; x0, x1 = FUMACA["x"]
    caixa = (Y >= y0) & (Y <= y1) & (Xg >= x0) & (Xg <= x1) & val
    livre = caixa & (A["cl"] < 0.02) & ~Cc & ~J
    nucleo = livre & (np.abs(dR) > FUMACA["limiar_R"])
    lab, n = ndi.label(nucleo, np.ones((3, 3))); tam = ndi.sum(nucleo, lab, range(1, n + 1))
    nucleo = np.isin(lab, [i + 1 for i, t in enumerate(tam) if t >= 2])
    anel = ndi.binary_dilation(nucleo) & ~nucleo & livre
    peso = np.where(nucleo, 1.0, np.where(anel, 0.5, 0.0))
    regF = peso > 0
    a0 = base[..., 3].astype(float) / 255
    a_novo = np.clip(a0 + peso * dR / FUMACA["R_por_alfa"], 0, 1)
    cor = np.where(base[..., 3:] > 0, base[..., :3].astype(float), np.array([239.0, 0, 0]))
    alvoF = np.dstack([cor, a_novo * 255]).round().clip(0, 255).astype(np.uint8)
    # ---- 2) pé do P
    velho = RC.de_pm(A["x"]); novo = RC.de_pm(N["x"])
    # só onde a letra mudou (máscara 8× agrupada na grade 128) + 1 px de adaptação do contorno;
    # o vermelho em volta não pode perder alfa (a haste recua, o contorno recalculado recuaria junto e abriria furos)
    mudouP = (A["P8"] != N["P8"]).reshape(128, K, 128, K).any((1, 3))
    regP = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ndi.binary_dilation(mudouP, np.ones((3, 3))) & ~(pers | cranH) & (Y >= 26)
    assert not (regP & regF).any() and not (regP & Cc).any()
    pN = pmf(novo); aN = pN[..., 3] / 255; aF = np.maximum(aN, base[..., 3] / 255)
    rgbF = (pN[..., :3] + (aF - aN)[..., None] * np.array([239.0, 0, 0])) / np.maximum(aF, 1e-6)[..., None]
    novo = np.where(regP[..., None], np.dstack([rgbF, aF * 255]).round().clip(0, 255), novo).astype(np.uint8)
    letras_fora_do_pe = (A["cl"] > 0) & ~regP
    # ---- 3) paleta
    reg = regF | regP
    alvo = base.copy(); alvo[regF] = alvoF[regF]; alvo[regP] = novo[regP]
    fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[reg], 256 - len(fixas))
    o = base.copy(); o[reg] = q; o[o[..., 3] == 0] = TC
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_anexo22.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    # ---- camadas
    alt = (o != base).any(-1)
    def mapa(mk, c):
        im = np.zeros((128, 128, 4), np.uint8); im[..., 3] = 255; im[mk] = c + (255,); return im
    hv_b = A["h"] * (1 - A["cl"]); hv_n = N["h"] * (1 - N["cl"])
    camadas = {"px_alterados_fumaca.png": mapa(alt & regF, (255, 170, 0)), "px_alterados_pe_P.png": mapa(alt & regP, (60, 160, 255)),
               "mascara_regiao_fumaca.png": mapa(regF, (255, 255, 255)), "mascara_regiao_pe_P.png": mapa(regP, (255, 255, 255)),
               "lettering_P_novo.png": RC.de_pm(np.concatenate([np.full(3, 255.) * N["cl"][..., None], N["cl"][..., None] * 255], -1)),
               "contorno_fumaca_novo.png": RC.de_pm(np.concatenate([FD.VERM * hv_n[..., None], hv_n[..., None] * 255], -1)),
               "contorno_fumaca_B.png": RC.de_pm(np.concatenate([FD.VERM * hv_b[..., None], hv_b[..., None] * 255], -1)),
               "anexo22_na_grade_128.png": np.dstack([np.clip(np.round(A1), 0, 255), np.where(val, 255, 0)]).astype(np.uint8)}
    for arq, im in camadas.items():
        q_ = OUT / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
    P8v = np.dstack([N["P8"] * 255] * 3).astype(np.uint8); P8v[A["P8"] & ~N["P8"]] = (255, 60, 60); P8v[N["P8"] & ~A["P8"]] = (60, 160, 255)
    q_ = OUT / "P_8x_pe.png"; Image.fromarray(P8v[24 * K:44 * K, 48 * K:64 * K]).save(q_); q_.chmod(0o444)
    np.savez_compressed(OUT / "mascaras.npz", regiao_fumaca=regF, regiao_pe=regP, peso_fumaca=peso, delta_anexo=D, P8_antes=A["P8"], P8_novo=N["P8"])
    # ---- medidas
    def bordas(m8):
        r = {}
        for yi in (30.0, 31.0, 32.0, 33.0, 34.0, 35.0, 35.5, 36.0, 36.5, 37.0, 37.5, 38.0, 38.5, 39.0):
            row = int(round((yi + 0.5) * K - 0.5)); xs = np.nonzero(m8[row, 48 * K:64 * K])[0]
            r[str(yi)] = [round((xs[0] + 48 * K + 0.5) / K - 0.5 - 1 / (2 * K), 3), round((xs[-1] + 48 * K + 0.5) / K - 0.5 + 1 / (2 * K), 3)] if len(xs) else None
        col = np.nonzero(m8[:, int(round(55.5 * K))])[0]; r["base_y"] = round((col[col < 45 * K].max() + 0.5) / K - 0.5 + 1 / (2 * K), 3)
        return r
    PO, PB = pmf(o), pmf(base)
    eF = np.abs(PO - pmf(alvoF)).max(-1)[regF]; eP = np.abs(PO - pmf(novo)).max(-1)[regP]
    A1v = np.where(val[..., None], A1, np.nan)
    zf = caixa & (A["cl"] < 0.02)
    comp_o = PO[..., :3]; difA_B = np.nanmean(np.abs(A1v[..., 0] - pmf(base)[..., 0])[zf]); difA_O = np.nanmean(np.abs(A1v[..., 0] - comp_o[..., 0])[zf])
    pal = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, anexo=str(ANEXO.relative_to(IF)),
               registro_anexo=dict(sx=REG22[0], sy=REG22[1], tx=REG22[2], ty=REG22[3], origem_px=[round(-REG22[2] / REG22[0], 3), round(-REG22[3] / REG22[1], 3)]),
               parametros=dict(FUMACA=FUMACA, ZONA_PE=ZONA_PE, PE_P=PE_P),
               fumaca=dict(px_regiao=int(regF.sum()), px_nucleo=int((peso == 1).sum()), px_anel=int((peso == 0.5).sum()), px_alterados=int((alt & regF).sum()),
                           caixa=[int(Y[regF].min()), int(Y[regF].max()), int(Xg[regF].min()), int(Xg[regF].max())],
                           alfa_soma=dict(B=round(float(a0[regF].sum()), 2), nova=round(float(o[..., 3][regF].sum() / 255), 2)),
                           dif_ao_anexo_R_media_zona=dict(B=round(float(difA_B), 2), nova=round(float(difA_O), 2)),
                           quantizacao=dict(medio=round(float(eF.mean()), 2), max=round(float(eF.max()), 1)),
                           nenhum_px_com_branco_de_letra=bool(not (regF & (A["cl"] >= 0.02)).any())),
               pe_P=dict(px_alterados=int((alt & regP).sum()), caixa=[int(Y[regP].min()), int(Y[regP].max()), int(Xg[regP].min()), int(Xg[regP].max())],
                         bordas_antes=bordas(A["P8"]), bordas_novo=bordas(N["P8"]),
                         mascara_P_fora_da_zona_identica=bool(np.array_equal(N["P8"][~zona8], A["P8"][~zona8])),
                         area_8x=[int(A["P8"].sum()), int(N["P8"].sum())], quantizacao=dict(medio=round(float(eP.mean()), 2), max=round(float(eP.max()), 1))),
               paleta=dict(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), cores=int(len(pal)), paleta_ate_256=bool(len(pal) <= 256)),
               fora_das_duas_regioes_identico=bool((o[~reg] == base[~reg]).all()), letras_fora_do_pe_identicas=bool((o[letras_fora_do_pe] == base[letras_fora_do_pe]).all()), px_alterados_total=int(alt.sum()),
               copia_EN_intacta=bool((o[Cc] == base[Cc]).all()), juncao_intacta=bool((o[J] == base[J]).all()),
               personagem_e_caveira_intactas=bool((o[pers | cranH] == base[pers | cranH]).all()),
               dimensoes=list(o.shape[:2]), transparentes=int((o[..., 3] == 0).sum()), cor_transparente=np.unique(o[o[..., 3] == 0], axis=0).tolist(),
               ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
