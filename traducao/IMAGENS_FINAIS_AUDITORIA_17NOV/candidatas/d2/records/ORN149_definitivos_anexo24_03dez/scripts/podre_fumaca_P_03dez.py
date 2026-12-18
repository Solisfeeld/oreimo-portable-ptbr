#!/usr/bin/env python3
"""ORN149 PODRE — fumaça acima do P (03/12, pedido do Mike). Três candidatas; só o ícone principal; nada formalizado.
Base = podre_lado_esquerdo_03dez/ORN149_ornament_lado_esquerdo.png (sha256 60848853…; aprovada em tudo, exceto a fumaça acima do P).

Diagnóstico: acima do P o compositor da matriz soma DUAS fumaças:
  (1) a fumaça genérica "acima" de FD.camada_vermelha (ruído inclinado 16°, quantis do ROTTEN, ganho 1,4) ao longo de TODO o topo da
      letra (x ≈ 47–75) — é a faixa horizontal; à esquerda (x 47–55) ela se soma aos fios originais do EN copiados ao lado da costura;
  (2) a pluma do R do ROTTEN (PP.cabinhos_rampa, caixa y 0–9, x 60–75) por cima dela.
  No D e no R essa fumaça genérica já tinha sido trocada (podre_fumaca_DR_02dez.h_composta: acima da letra = só o contorno "resto"
  + pluma limpa); no P ela ficou.
Candidatas (o mesmo compositor; só muda a fumaça acima do P):
  A = candidata atual, byte a byte.
  B = acima do P: só o contorno (perfil "resto", o mesmo das laterais) + a pluma ORIGINAL do R do ROTTEN, isolada do lettering e do
      fundo (camada vermelha do EN separada pela decomposição do ROTTEN, h_en, sem o branco das letras e sem o vórtice), colada coluna
      a coluna no topo do P (mesma posição relativa), limpa como as do D/R (cabinho_limpo: só a pluma presa à borda).
  C = idem com a pluma do T do ROTTEN — a mesma fonte, afunilamento e dissipação dos cabinhos do D e do R (mais discreta).
Região autorizada: px em que a composição muda, y ≤ 9 (acima do topo do P), fora da cópia do EN (máscara de podre_lado_esquerdo_03dez),
fora da junção e fora de qualquer px do branco das letras (cl > 0). Fora dela a saída COPIA a base. Quantização só na região: cores da
base fora da região fixas + vagas (paleta_refinada).
Saída: candidatas/d2/records/podre_fumaca_P_03dez/
  build/venv/bin/python podre_fumaca_P_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lado_esquerdo_pe_P_03dez as LE  # noqa: E402
import podre_derivados_definitivos_02dez as DD  # noqa: E402

EP = LE.EP; LC, PP, FDR, X, MA, RC, FD = EP.LC, EP.PP, EP.FDR, EP.X, EP.MA, EP.RC, EP.FD
REC = LE.REC; IF = LE.IF
BASE = REC / "podre_lado_esquerdo_03dez/ORN149_ornament_lado_esquerdo.png"
SHA_BASE = "608488532671e1fc2d779f07c62cac6379cf62207ad40a46f229055fb21ba0f1"
MASC = REC / "podre_lado_esquerdo_03dez/mascaras.npz"
OUT = REC / "podre_fumaca_P_03dez"
Y_MAX = 9
TC = (255, 255, 255, 0)


def composicoes():
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    nR, compor, bgD, _, _ = EP.letras_e_compor()
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
    nP = dict(nE); nP["P"], _ = LE.pe_P(nE["P"])
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)
    pecas = {k: PP.desce(m) for k, m in nP.items()}
    bg2, _ = MA.suaviza_traços(bgD, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
    g = lambda c: 1 - (1 - c) ** X.GAMA_FUMACA
    cab = g(PP.cabinhos_rampa(h_en, letras_en, pecas)); cabT = g(FDR.cabinho_T(h_en, letras_en, pecas))
    hA, _, _ = FDR.h_composta(pecas, en, info, cab, cabT)
    alvo0, cab0 = FDR.ALVO, dict(LC.CABINHOS)
    try:
        FDR.ALVO = ("D", "R", "P")
        LC.CABINHOS.clear(); LC.CABINHOS.update({"P": "R"}); plumaR = g(PP.cabinhos_rampa(h_en, letras_en, pecas))
        LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
        hB, _, limB = FDR.h_composta(pecas, en, info, cab, np.maximum(cabT, plumaR))
        cabT_C = g(FDR.cabinho_T(h_en, letras_en, pecas))
        hC, _, limC = FDR.h_composta(pecas, en, info, cab, cabT_C)
    finally:
        FDR.ALVO = alvo0; LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
    _, d1 = FDR.zona(pecas)
    out = {k: FDR.compoe2(bg2, pers, cranH, pecas, h) for k, h in (("A", hA), ("B", hB), ("C", hC))}
    return out, dict(bg2=bg2, d1=d1, h_en=h_en, plumaR=plumaR, pers=pers, cranH=cranH)


def camada_rgba(a):
    return RC.de_pm(np.concatenate([FD.VERM * a[..., None], a[..., None] * 255], -1))


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = np.array(Image.open(BASE).convert("RGBA"))
    m = np.load(MASC); Cc, J = m["C"], m["juncao"]
    out, aux = LE.com_vermelho(composicoes)
    xA, hA, clA = out["A"]; Y = np.mgrid[:128, :128][0]
    OUT.mkdir(exist_ok=False)
    for k in "ABC":
        (OUT / k).mkdir()
    pA = OUT / "A/ORN149_ornament_A.png"; shutil.copyfile(BASE, pA); pA.chmod(0o444)
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, regiao=dict(y_max=Y_MAX, nota="muda na composição; y ≤ 9; fora da cópia EN, da junção e de px do branco das letras"),
               A=dict(identica_a_base=True, sha256=SHA_BASE))
    pmf = lambda a: np.concatenate([a[..., :3].astype(float) * a[..., 3:] / 255, a[..., 3:].astype(float)], -1)
    vort = LC.pmf(aux["bg2"])[..., 3] / 255
    for k in "BC":
        x, h, cl = out[k]
        dif = np.abs(x - xA).max(-1) > 0.5
        reg = dif & (Y <= Y_MAX) & ~Cc & ~J & (cl <= 0) & (clA <= 0)
        fora = dif & ~reg
        novo = RC.de_pm(x)
        fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
        q, err, vagas = DD.paleta_refinada(fixas, novo[reg], 256 - len(fixas))
        o = base.copy(); o[reg] = q; o[o[..., 3] == 0] = TC
        p = OUT / k / f"ORN149_ornament_{k}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        # camadas isoladas (visíveis, fora do branco): contorno = até 1,5 px da letra; fumaça = além; vórtice = fundo
        hv = h * (1 - cl); cont = np.where(aux["d1"] <= FDR.RIM, hv, 0); fum = np.where(aux["d1"] > FDR.RIM, hv, 0)
        hvA = hA * (1 - clA); fumA = np.where(aux["d1"] > FDR.RIM, hvA, 0); contA = np.where(aux["d1"] <= FDR.RIM, hvA, 0)
        cam = {f"fumaca_{k}.png": camada_rgba(fum), f"contorno_{k}.png": camada_rgba(cont)}
        if k == "B":
            cam.update({"fumaca_A.png": camada_rgba(fumA), "contorno_A.png": camada_rgba(contA), "vortice.png": RC.de_pm(LC.pmf(aux["bg2"])),
                        "pluma_original_R_EN_isolada.png": camada_rgba(np.where(Y <= 12, aux["h_en"], 0) * (aux["h_en"] > 0))})
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255; alt = (o != base).any(-1); mapa[alt] = (255, 170, 0, 255)
        msk = np.zeros((128, 128, 4), np.uint8); msk[..., 3] = 255; msk[reg] = (255, 255, 255, 255); msk[fora, :3] = (255, 60, 60)
        cam.update({f"px_alterados_{k}.png": mapa, f"mascara_regiao_{k}.png": msk})
        for arq, im in cam.items():
            dst = (OUT / k / arq) if not arq.startswith(("fumaca_A", "contorno_A", "vortice", "pluma")) else (OUT / "A" / arq if "_A" in arq else OUT / arq)
            Image.fromarray(im, "RGBA").save(dst); dst.chmod(0o444)
        b = p.read_bytes(); pal = np.unique(o.reshape(-1, 4), axis=0)
        e = np.abs(pmf(o) - x).max(-1)[reg]
        ys, xs = np.nonzero(reg)
        zona = np.zeros((128, 128), bool); zona[0:12, 44:80] = True
        res[k] = dict(px_na_regiao=int(reg.sum()), px_alterados=int(alt.sum()), caixa=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
                      fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
                      mudancas_da_composicao_fora_da_regiao=dict(px=int(fora.sum()), nota="não aplicadas (y > 9 na lateral do bojo, cópia EN ou junção)",
                                                                yx=np.argwhere(fora).tolist()),
                      branco_das_letras_intacto=bool((o[clA > 0] == base[clA > 0]).all()), copia_EN_intacta=bool((o[Cc] == base[Cc]).all()),
                      juncao_intacta=bool((o[J] == base[J]).all()),
                      personagem_e_caveira_intactas=bool((o[aux["pers"] | aux["cranH"]] == base[aux["pers"] | aux["cranH"]]).all()),
                      quantizacao=dict(vagas_usadas=int(vagas), erro_medio=round(float(e.mean()), 2), erro_max=round(float(e.max()), 1)),
                      massa_fumaca_acima_do_P=dict(A=round(float(fumA[zona].sum()), 2), nova=round(float(fum[zona].sum()), 2)),
                      largura_fumaca_acima_do_P_px=dict(A=int(((fumA > 0.15) & zona).any(0).sum()), nova=int(((fum > 0.15) & zona).any(0).sum())),
                      vermelho_forte_acima_do_P_px=dict(A=int(((hvA > 0.6) & zona & (aux["d1"] > FDR.RIM)).sum()), nova=int(((hv > 0.6) & zona & (aux["d1"] > FDR.RIM)).sum())),
                      vortice_na_regiao_alfa_medio=round(float(vort[reg].mean()), 3),
                      dimensoes=list(o.shape[:2]), cores=int(len(pal)), paleta_ate_256=bool(len(pal) <= 256),
                      transparentes=int((o[..., 3] == 0).sum()), cor_transparente=np.unique(o[o[..., 3] == 0], axis=0).tolist(),
                      ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    # fidelidade ao EN na pluma: o P começa ~1 px à esquerda do R; compara a fumaça acima do topo das duas letras
    en = np.array(Image.open(LE.EN).convert("RGBA")).astype(float)
    zp = np.zeros((128, 128), bool); zp[0:8, 50:78] = True
    for k in "ABC":
        o = np.array(Image.open(OUT / k / f"ORN149_ornament_{k}.png").convert("RGBA")).astype(float)
        res[k]["dif_ao_EN_y0_7_x50_77"] = dict(alfa_media=round(float(np.abs(o[..., 3] - en[..., 3])[zp].mean()), 2),
                                             pre_mult_media=round(float(np.abs(pmf(o) - pmf(en)).max(-1)[zp].mean()), 2))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({k: (v if k not in "BC" else {kk: vv for kk, vv in v.items() if kk != "mudancas_da_composicao_fora_da_regiao"}) for k, v in res.items()}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
