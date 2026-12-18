#!/usr/bin/env python3
"""ORN149 PODRE — candidata: pé do P pelo retoque do Mike + lado esquerdo copiado do original (anexo 21, 03/12). Só o ícone principal.
Base = podre_vermelho_03dez/ORN149_ornament_vermelho.png (sha256 9147d7e1…; vermelho corrigido). Nada formalizado.

Anexo 21 (referencias_mike/ORN149_ref_P_pe_e_lado_esquerdo_anexo21_03dez.png, 391×391, ~3× com perda): registro afim por eixo
ajustado na imagem inteira (u = (x + 0,5)·3,0244 − 0,5 + 1,104; v = (y + 0,5)·3,0234 − 0,5 + 3,317). Linha azul: x = 0,0182·y + 49,06.

1) PÉ DO P — a máscara 8× do P só muda na zona y ≥ 36, x 52,5–59,5 (o resto do P, com o topo irregular, a barriga e a contraforma,
   fica idêntico). Novo pé = polígono medido na isolinha 0,5 da brancura do anexo (mesma técnica da perna do R: fillPoly 8×, gaussiana
   σ 1/8 px, limiar 0,5): haste reta até y ≈ 38,4, base plana em y ≈ 39,17, cantos levemente arredondados, largura 53,5–57,9 (a do
   retoque), sem a ponta afinada antiga; imperfeições do Paint (degraus de 1/3 px, serrilhado) não reproduzidas. Contorno vermelho,
   fumaça e vórtice recalculados pelo MESMO compositor da matriz, com o vermelho (239, 0, 0) da candidata do vermelho.
2) LADO ESQUERDO — cópia DIRETA dos px RGBA do EN (image_ornament ORN149 em inglês), sem reamostrar, filtrar ou ajustar cor.
   Máscara de cópia: tudo à esquerda de uma costura que acompanha a linha azul (programação dinâmica numa faixa −14/+8 px da linha,
   custo = salto de cor criado na costura acima do degrau natural, + penalidade por recuar da linha) e a personagem inteira
   (corpo, braço e mão, com 2 px de franja), conectada. Nunca copiados: letras/contorno/fumaça do PT (+1 px), caveira (+2 px),
   vizinhança do ROTTEN no EN (< 4,5 px do branco das letras), encaixe do P na cabeça (cabeça do PT a ≤ 4 px do P, y < 40).
3) JUNÇÃO — só fora da personagem e só onde EN e PT diferem (> 12, pré-mult.): faixa de 3 px do lado PT com mistura 75/50/25 %
   do EN (fim dos traços do vórtice sob o braço, auréola sobre a cabeça). Nada além disso.
4) PALETA ≤ 256 — conjunto exato (cores do EN copiado + cores do PT que ficam) reduzido por fusão gulosa de menor custo
   (nº de px × distância pré-mult.; personagem copiada com peso 3; cores das letras, contorno, fumaça e caveira do PT nunca
   removidas; fusões só com |Δα| ≤ 8); px novos (pé e junção) quantizados nessa paleta com até 6 vagas. Diferenças relatadas separadamente por categoria.
Saída: candidatas/d2/records/podre_lado_esquerdo_03dez/
  build/venv/bin/python podre_lado_esquerdo_pe_P_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_E_posicao_03dez as EP  # noqa: E402
import podre_derivados_final_02dez as DF  # noqa: E402

REC = EP.M.C; IF = EP.IF; K = EP.K; RC = EP.RC
BASE = REC / "podre_vermelho_03dez/ORN149_ornament_vermelho.png"
SHA_BASE = "9147d7e1d7d662c0ae812e703331cfcf637a202cbeae2c0c42d7f374d3620d00"
EN = DF.B / "en/image_ornament__ORN149.gim.png"; JP = DF.B / "jp/image_ornament__ORN149.gim.png"
ANEXO = IF / "referencias_mike/ORN149_ref_P_pe_e_lado_esquerdo_anexo21_03dez.png"
REG21 = (3.024381, 3.023417, 1.104385, 3.316995)          # sx, sy, tx, ty
LINHA = (0.018166, 49.056512)                              # x = a·y + b (linha azul na grade do ícone)
OUT = REC / "podre_lado_esquerdo_03dez"
VERMELHO = (239, 0, 0)
ZONA_PE = dict(y_min=36.0, x_min=52.5, x_max=59.5)
PE_P = [(53.5, 35.4), (53.5, 38.4), (53.56, 38.72), (53.72, 38.98), (53.98, 39.14), (54.35, 39.18),        # haste esq. e canto
        (57.15, 39.18), (57.5, 39.08), (57.74, 38.86), (57.88, 38.55), (57.88, 38.0),                       # base plana e canto dir.
        (57.83, 37.0), (57.8, 36.0), (57.86, 35.4)]                                                         # haste dir. (sobe)
R_ROTTEN, PEN_RECUO, FRANJA, ENCAIXE, JUNCAO = 4.5, 3.0, 2, 4, 3
LIM_JUNCAO, PESO_PRIOR, DALFA_MAX, VAGAS = 12.0, 3.0, 8, 6


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def pmf(a):
    a = a.astype(float); return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def com_vermelho(f):
    """roda f com o vórtice na cor (239, 0, 0) (= podre_cor_vermelho_03dez.recomposicao)"""
    AC = EP.LC.AC; orig = AC.vortice

    def vort(*a, **k):
        alfa, c, info = orig(*a, **k); return alfa, np.array(VERMELHO, float), info
    AC.vortice = vort
    try:
        return f()
    finally:
        AC.vortice = orig


def pe_P(P8):
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    zona = (cy >= ZONA_PE["y_min"]) & (cx >= ZONA_PE["x_min"]) & (cx <= ZONA_PE["x_max"])
    pts = np.array([[(x + 0.5) * K - 0.5, (y + 0.5) * K - 0.5] for x, y in PE_P], np.float32)
    pol = np.zeros(P8.shape, np.uint8); cv2.fillPoly(pol, [np.round(pts * 16).astype(np.int32)], 1, lineType=cv2.LINE_8, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5
    m = np.where(zona, pol, P8)
    emenda = (np.abs(cy - ZONA_PE["y_min"]) <= 1.0) & (cx >= ZONA_PE["x_min"]) & (cx <= ZONA_PE["x_max"])
    fech = ndi.binary_closing(np.pad(m, 4), structure=np.ones((3, 3)), iterations=2)[4:-4, 4:-4]
    return np.where(emenda, fech, m), zona


def anexo_branco_8x():
    """brancura min(G,B) do anexo na grade 8× (isolinha 0,5 = borda da letra no retoque)"""
    sx, sy, tx, ty = REG21
    a = np.array(Image.open(ANEXO).convert("RGB")).astype(float); w = np.clip(np.minimum(a[..., 1], a[..., 2]) / 255, 0, 1)
    Y8, X8 = np.mgrid[0:128 * K, 0:128 * K]; cy = (Y8 + 0.5) / K - 0.5; cx = (X8 + 0.5) / K - 0.5
    return ndi.map_coordinates(ndi.gaussian_filter(w, 0.5), [(cy + 0.5) * sy - 0.5 + ty, (cx + 0.5) * sx - 0.5 + tx], order=1, mode="nearest")


def anexo_128():
    """anexo na grade do ícone (média de área ~3×3) — só para a folha"""
    sx, sy, tx, ty = REG21
    a = np.array(Image.open(ANEXO).convert("RGB")).astype(np.float32); ab = cv2.GaussianBlur(a, (0, 0), 0.9)
    Y, X = np.mgrid[:128, :128]; u = (X + 0.5) * sx - 0.5 + tx; v = (Y + 0.5) * sy - 0.5 + ty
    o = np.stack([ndi.map_coordinates(ab[..., k], [v, u], order=1, mode="nearest") for k in range(3)], -1)
    return np.dstack([np.clip(np.round(o), 0, 255), np.full((128, 128), 255)]).astype(np.uint8)


def personagem(a):
    a = a.astype(float); return (a[..., 3] >= 128) & (np.minimum(a[..., 1], a[..., 2]) >= 0.4 * a[..., 0])


def mascara_copia(en, jp, pt, pers, cranH, cl, hh):
    Y, X = np.mgrid[:128, :128]; xl = LINHA[0] * np.arange(128) + LINHA[1]
    PE, PP = pmf(en), pmf(pt)
    zJE = np.abs(pmf(jp) - PE).max(-1) > 20
    bEN = (en[..., 3] == 255) & (en[..., 1:3].min(-1) >= 230) & ~pers & ~cranH & zJE        # branco do ROTTEN no EN
    F_rot = ndi.distance_transform_edt(~bEN) < R_ROTTEN
    F_pt = ndi.binary_dilation((cl > 0.02) | (hh > 0.02), iterations=1)
    F_cav = ndi.binary_dilation(cranH, iterations=2)
    F_enc = ndi.binary_dilation(cl > 0.02, iterations=ENCAIXE) & ndi.binary_dilation(pers, iterations=1) & (Y < 40)
    F = F_rot | F_pt | F_cav | F_enc
    CH = ndi.binary_opening(personagem(en) | personagem(pt) | pers, iterations=1) | pers
    ext = ndi.binary_dilation(CH, iterations=FRANJA) & ~F
    lo = np.floor(xl - 14).astype(int); n = int((np.ceil(xl + 8).astype(int) - lo).max()) + 1
    cost = np.full((128, n), 1e9)
    for y in range(128):
        f = np.nonzero(F[y, lo[y]:] & ~ext[y, lo[y]:])[0]; lim = lo[y] + (f[0] if len(f) else 999)
        for j in range(n):
            c = lo[y] + j
            if c > lim or c < 1 or c > 127:
                continue
            pen = PEN_RECUO * max(0.0, xl[y] - c)
            if ext[y, c] or ext[y, c - 1]:
                cost[y, j] = pen; continue
            J = np.abs(PE[y, c - 1] - PP[y, c]).max(); N = min(np.abs(PE[y, c - 1] - PE[y, c]).max(), np.abs(PP[y, c - 1] - PP[y, c]).max())
            cost[y, j] = max(0.0, J - N) + 0.25 * np.abs(PE[y, c] - PP[y, c]).max() + pen
    acc = cost.copy(); back = np.zeros((128, n), int)
    for y in range(1, 128):
        for j in range(n):
            a, b = max(j - 1, 0), min(j + 2, n); i = a + int(np.argmin(acc[y - 1, a:b])); back[y, j] = i; acc[y, j] = cost[y, j] + acc[y - 1, i]
    s = np.zeros(128, int); j = int(np.argmin(acc[-1]))
    for y in range(127, -1, -1):
        s[y] = lo[y] + j; j = back[y, j]
    esq = X < s[:, None]
    lab, _ = ndi.label(ext); ids = np.unique(lab[esq & ext]); ids = ids[ids > 0]
    C = (esq | np.isin(lab, ids)) & ~F
    return C, s, dict(F_rot=F_rot, F_pt=F_pt, F_cav=F_cav, F_enc=F_enc, F=F, CH=CH)


def reduz_paleta(cores, cnt, peso, alvo):
    """fusão gulosa: remove a cor de menor custo (px × peso × distância pré-mult. à vizinha mais próxima com |Δα| ≤ DALFA_MAX)"""
    P = pmf(cores.astype(float)); vivo = np.ones(len(cores), bool); dest = np.arange(len(cores))
    cnt = cnt.astype(float).copy(); w = peso.astype(float).copy()
    D = np.abs(P[:, None] - P[None]).max(-1); D[np.abs(cores[:, None, 3].astype(int) - cores[None, :, 3].astype(int)) > DALFA_MAX] = np.inf
    np.fill_diagonal(D, np.inf)
    transp = cores[:, 3] == 0
    while vivo.sum() > alvo:
        Dv = np.where(vivo[None], D, np.inf); viz = Dv.argmin(1); dv = Dv[np.arange(len(cores)), viz]
        custo = np.where(vivo & ~transp, cnt * w * dv, np.inf); i = int(custo.argmin())
        if not np.isfinite(custo[i]):
            raise RuntimeError("sem fusão possível")
        j = int(viz[i]); vivo[i] = False; cnt[j] += cnt[i]; w[j] = max(w[j], w[i]); dest[dest == i] = j
    return dest


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = ld(BASE); en = ld(EN); jp = ld(JP)
    # ---- 1) pé do P
    def compoe():
        nR, compor, bgD, pers, cranH = EP.letras_e_compor()
        nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
        nP = dict(nE); nP["P"], zona8 = pe_P(nE["P"])
        return nE, nP, zona8, compor(nE, bgD), compor(nP, bgD), pers, cranH
    nE, nP, zona8, cA, cN, pers, cranH = com_vermelho(compoe)
    velho = RC.de_pm(cA["x"]); novo = RC.de_pm(cN["x"])
    regP = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    W8 = anexo_branco_8x()
    cl = np.maximum(cA["cl"], cN["cl"]); hh = np.maximum(cA["h"] * (1 - cA["cl"]), cN["h"] * (1 - cN["cl"]))
    # ---- 2) máscara de cópia
    pt0 = base.copy(); pt0[regP] = novo[regP]                       # base com o pé (valores ideais) para medir a junção
    C, s, Fs = mascara_copia(en, jp, pt0, pers, cranH, cl, hh)
    assert not (C & regP).any()
    # ---- 3) junção
    dC = ndi.distance_transform_edt(~C)
    PE, P0 = pmf(en), pmf(pt0)
    J = (dC <= JUNCAO) & ~C & ~Fs["F"] & ~ndi.binary_dilation(Fs["CH"], iterations=1) & (np.abs(PE - P0).max(-1) > LIM_JUNCAO) & ~regP
    wJ = np.where(J, (JUNCAO + 1 - np.round(dC)) / (JUNCAO + 1), 0)[..., None]
    alvoJ = RC.de_pm(wJ * PE + (1 - wJ) * P0)
    # ---- imagem-alvo (sem quantizar)
    alvo = base.copy(); alvo[regP] = novo[regP]; alvo[C] = en[C]; alvo[J] = alvoJ[J]
    alvo[alvo[..., 3] == 0] = (255, 255, 255, 0)
    exato = ~(regP | J)                                              # px que deveriam sair sem mudança (EN copiado ou PT que fica)
    # ---- 4) paleta
    cores, inv, cnt = np.unique(alvo[exato].reshape(-1, 4), axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
    prior = (C & ndi.binary_dilation(Fs["CH"], iterations=1)) | (~C & ((cl > 0.02) | (hh > 0.02)))
    protegido = ~C & ((cl > 0.02) | (hh > 0.02) | ndi.binary_dilation(cranH, iterations=1))     # letras, contorno, fumaça e caveira do PT
    peso = np.ones(len(cores)); np.maximum.at(peso, inv[prior[exato]], PESO_PRIOR); np.maximum.at(peso, inv[protegido[exato]], 1e6)
    dest = reduz_paleta(cores, cnt, peso, 256 - VAGAS)
    fixas = np.unique(cores[dest], axis=0)
    o = alvo.copy(); o[exato] = cores[dest][inv]
    novos = regP | J
    qn, errn, vagas = EP.PD.paleta_gulosa(fixas, alvo[novos], 256 - len(fixas)); o[novos] = qn
    o[o[..., 3] == 0] = (255, 255, 255, 0)
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_lado_esquerdo.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    # ---- camadas para a folha
    mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255
    cat = dict(copia=C, pe=regP, juncao=J, paleta_PT=exato & ~C & (o != base).any(-1))
    cor_cat = dict(copia=(40, 120, 255), pe=(255, 170, 0), juncao=(0, 220, 120), paleta_PT=(255, 0, 200))
    for k, m in cat.items():
        mapa[m, :3] = cor_cat[k]
    mapa[C & (o != en).any(-1)] = (255, 255, 255, 255)               # copiados que mudaram na paleta
    msk = np.zeros((128, 128, 4), np.uint8); msk[..., 3] = 255; msk[C] = (255, 255, 255, 255)
    for k, c in (("F_pt", (255, 60, 60)), ("F_rot", (255, 200, 0)), ("F_cav", (160, 80, 255)), ("F_enc", (0, 200, 255))):
        msk[Fs[k] & ~C, :3] = c
    P8v = np.dstack([nP["P"] * 255] * 3).astype(np.uint8); P8v[nE["P"] & ~nP["P"]] = (255, 60, 60); P8v[nP["P"] & ~nE["P"]] = (60, 160, 255)
    iso = (W8 >= 0.5) & ~ndi.binary_erosion(W8 >= 0.5); P8v[iso] = (0, 220, 0)
    camadas = {"mapa_categorias.png": mapa, "mascara_copia_EN.png": msk, "anexo21_na_grade_128.png": anexo_128(),
               "P_pe_8x.png": P8v[28 * K:44 * K, 48 * K:64 * K]}
    for arq, im in camadas.items():
        q = OUT / arq; Image.fromarray(im, "RGBA" if im.shape[-1] == 4 else "RGB").save(q); q.chmod(0o444)
    np.savez_compressed(OUT / "mascaras.npz", C=C, costura=s, pe=regP, juncao=J, **Fs)
    # ---- medidas
    PO, PB, PEN = pmf(o), pmf(base), pmf(en)
    dmax = lambda a, b: np.abs(a - b).max(-1)
    e_cop = dmax(PO, PEN)[C]; e_pe = dmax(PO, pmf(novo))[regP]; e_j = dmax(PO, pmf(alvoJ))[J]
    fica = exato & ~C; e_pal = dmax(PO, PB)[fica]
    letras = (cl > 0.02) | (hh > 0.02)
    medP = lambda m: dict(px=int(m.sum()))
    Y, X = np.mgrid[:128, :128]
    pares = []
    for dy, dx in ((0, 1), (1, 0)):
        a = C[:128 - dy, :128 - dx]; b = C[dy:, dx:]; e = a != b
        d = dmax(PO[:128 - dy, :128 - dx], PO[dy:, dx:]); de = dmax(PEN[:128 - dy, :128 - dx], PEN[dy:, dx:]); dp = dmax(PB[:128 - dy, :128 - dx], PB[dy:, dx:])
        pares += list((d - np.minimum(de, dp))[e])
    pares = np.array(pares)
    pal = np.unique(o.reshape(-1, 4), axis=0)
    Y8 = (np.arange(128 * K)[:, None] + 0.5) / K - 0.5; zi = zona8 & (Y8 <= 41.0); A8 = W8 >= 0.5
    iou = lambda m: round(float((A8 & m & zi).sum() / max(((A8 | m) & zi).sum(), 1)), 4)

    def perfil(m8):
        r = {}
        for yi in (36.0, 37.0, 38.0, 38.5, 39.0):
            row = int(round((yi + 0.5) * K - 0.5)); xs = np.nonzero(m8[row, 48 * K:64 * K])[0]
            r[str(yi)] = [round((xs[0] + 48 * K + 0.5) / K - 0.5, 3), round((xs[-1] + 48 * K + 0.5) / K - 0.5, 3)] if len(xs) else None
        col = np.nonzero(m8[:, int(round(55.5 * K))])[0]; r["base_y"] = round((col[col < 45 * K].max() + 0.5) / K - 0.5, 3)
        return r
    def cor_media(img, m):
        v = img[m].astype(float); a = v[:, 3:] / 255
        return [round(float(x), 1) for x in (v[:, :3] * a).sum(0) / max(a.sum(), 1e-6)]
    regs_cor = {"rosto/cabeça (y 10–40, x 15–45)": (slice(10, 40), slice(15, 45)), "tronco (y 50–95, x 20–50)": (slice(50, 95), slice(20, 50)),
                "braço/mão (y 55–95, x 55–95)": (slice(55, 95), slice(55, 95)), "camisa (y 95–128, x 15–50)": (slice(95, 128), slice(15, 50))}
    comp_cor = {}
    for nome, (sy_, sx_) in regs_cor.items():
        m = np.zeros((128, 128), bool); m[sy_, sx_] = True; m &= Fs["CH"] & (o[..., 3] > 200)
        comp_cor[nome] = dict(px=int(m.sum()), EN=cor_media(en, m), JP=cor_media(jp, m), PT_vermelho=cor_media(base, m), nova=cor_media(o, m))
    b = p.read_bytes()
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, anexo=str(ANEXO.relative_to(IF)),
               registro_anexo=dict(sx=REG21[0], sy=REG21[1], tx=REG21[2], ty=REG21[3]), linha_azul=dict(a=LINHA[0], b=LINHA[1]),
               original_copiado="EN (build/imagens/disco2/en/image_ornament__ORN149.gim.png)",
               parametros=dict(ZONA_PE=ZONA_PE, PE_P=PE_P, R_ROTTEN=R_ROTTEN, PEN_RECUO=PEN_RECUO, FRANJA=FRANJA, ENCAIXE=ENCAIXE,
                               JUNCAO=JUNCAO, LIM_JUNCAO=LIM_JUNCAO, PESO_PRIOR=PESO_PRIOR, DALFA_MAX=DALFA_MAX, VAGAS=VAGAS),
               pe_P=dict(px_alterados=int(regP.sum()), caixa=[int(Y[regP].min()), int(Y[regP].max()), int(X[regP].min()), int(X[regP].max())],
                         perfil_antes=perfil(nE["P"]), perfil_novo=perfil(nP["P"]), perfil_anexo=perfil(W8 >= 0.5),
                         mascara_P_fora_da_zona_identica=bool(np.array_equal(nP["P"][~zona8], nE["P"][~zona8])),
                         outras_letras_identicas=all(np.array_equal(nP[k], nE[k]) for k in "ODRE"),
                         area_8x=[int(nE["P"].sum()), int(nP["P"].sum())],
                         iou_com_anexo_na_zona=iou(nP["P"]),
                         iou_antigo_com_anexo_na_zona=iou(nE["P"])),
               copia=dict(px_copiados=int(C.sum()), ja_iguais_ao_PT=int((C & (base == en).all(-1)).sum()),
                          copiados_sem_alteracao=int((C & (o == en).all(-1)).sum()),
                          alterados_pela_paleta=int((C & (o != en).any(-1)).sum()),
                          dif_pre_mult=dict(media=round(float(e_cop.mean()), 3), max=round(float(e_cop.max()), 1),
                                            na_personagem_max=round(float(dmax(PO, PEN)[C & Fs["CH"]].max()), 1)),
                          alfa_igual_ao_EN=bool((o[C][:, 3] == en[C][:, 3]).all()),
                          alfa_max_dif=int(np.abs(o[C][:, 3].astype(int) - en[C][:, 3].astype(int)).max()),
                          personagem_px=int((C & Fs["CH"]).sum()), costura_x_por_8_linhas=s[::8].tolist(),
                          excluidos=dict(letras_PT=int((Fs["F_pt"] & (X < s[:, None])).sum()), rotten=int((Fs["F_rot"] & (X < s[:, None])).sum()),
                                         caveira=int(Fs["F_cav"].sum()), encaixe_P_cabeca=int(Fs["F_enc"].sum()))),
               juncao=dict(px=int(J.sum()), dif_ao_alvo_max=round(float(e_j.max()), 1) if J.any() else 0,
                           saltos_na_costura=dict(pares=int(len(pares)), excesso_sobre_degrau_natural_media=round(float(pares.mean()), 2),
                                                  p90=round(float(np.percentile(pares, 90)), 1), max=round(float(pares.max()), 1),
                                                  maior_que_30=int((pares > 30).sum()))),
               pe_quantizacao=dict(dif_ao_compositor_media=round(float(e_pe.mean()), 2), max=round(float(e_pe.max()), 1)),
               paleta=dict(cores_exatas_necessarias=int(len(cores)), apos_fusao=int(len(fixas)), vagas_px_novos=int(vagas), cores_final=int(len(pal)),
                           PT_que_fica=dict(px=int(fica.sum()), alterados=int((fica & (o != base).any(-1)).sum()),
                                            alterados_nas_letras_contorno=int((fica & letras & (o != base).any(-1)).sum()),
                                            dif_pre_mult_media=round(float(e_pal.mean()), 3), max=round(float(e_pal.max()), 1))),
               cores_personagem=comp_cor,
               lado_direito=dict(caveira_intacta=bool((o[cranH] == base[cranH]).all()),
                                 letras_E_intactas=bool((o[(X > 60) & letras] == base[(X > 60) & letras]).all()),
                                 fora_de_copia_pe_juncao_px_alterados=int((fica & (o != base).any(-1)).sum())),
               dimensoes=list(o.shape[:2]), cores=int(len(pal)), paleta_ate_256=bool(len(pal) <= 256),
               transparentes=int((o[..., 3] == 0).sum()), cor_transparente=np.unique(o[o[..., 3] == 0], axis=0).tolist(),
               ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
