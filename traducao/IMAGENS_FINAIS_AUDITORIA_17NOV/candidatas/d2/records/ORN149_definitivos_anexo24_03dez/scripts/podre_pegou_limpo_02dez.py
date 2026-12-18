#!/usr/bin/env python3
"""ORN149 — cut-in com o "Pegou!" LIMPO (02/12, pedido do Mike após a folha do "Pegou!" isolado). Nada formalizado.

Antes (podre_derivados_definitivos_02dez): a camada do "Pegou!" era ESTIMADA px a px a partir do cut aprovado composto sobre o ícone
ANTIGO (mínimos quadrados) — o ruído de quantização e o fundo antigo deixavam pontos rosados/avermelhados, cinzas soltos e sombra
irregular. Agora a camada é construída sem olhar o fundo antigo:
  * px opacos da forma (camadas polidas: forma ≥ 0,999 — miolo laranja e contorno branco) = bytes do cut aprovado (tipografia, degradê,
    tamanho, posição e espaçamento intactos);
  * contorno parcial + sombra = o compositor do disco (ferramentas/disco2_imagens._compor_get_d2) com os parâmetros EXATOS de
    _referencia(): sombra deslocada (2, 2), σ 0,4, intensidade 0,51228, cor (128,8; 126,6; 126,1); contorno (255,254,254):
        s = amp·blur(forma deslocada)·(1 − forma);  Pegou_pm = forma·C + (1 − forma)·s·S;  alfa = forma + (1 − forma)·s
    (conferido contra os 56 cut-ins do D2, que têm a mesma camada: o mínimo pré-mult. entre fundos diferentes = o Pegou; mediana da dif.
    ao modelo 0,3);
  * contraformas estreitas (fenda do "u", olho do "e"): o modelo não as descreve (o mestre em alta resolução as fecha em cinza); valor =
    mediana px a px dos 56 cut-ins (opaco ali, então o fundo não entra), com o tom neutralizado (no ORN149 aprovado estavam rosadas,
    158,143,141).
Composição: cut = Pegou + (1 − alfa)·matriz (pré-mult.), quantização = paleta_refinada (cores dos px opacos fixas).
Saída: candidatas/d2/records/podre_pegou_limpo_02dez/
  build/venv/bin/python podre_pegou_limpo_02dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402
import podre_derivados_definitivos_02dez as DD  # noqa: E402

pm, ld = DF.pm, DF.ld
REC = DF.REC; OUT = REC / "podre_pegou_limpo_02dez"; DEF = REC / "podre_derivados_definitivos_02dez"
MATRIZ = REC / "podre_R_retoque_02dez/ORN149_ornament_R_retoque.png"
CUTS_D2 = DF.LOTE / "lote_final_c_30nov/D2"
SOMBRA = (2, 2, 0.4, 0.5122782125511791); SOMBRA_COR = np.array([0.5050271071263425, 0.4965859751146962, 0.49447819329614323]) * 255
CONTORNO = np.array([255.0, 254.0, 254.0])


def camada():
    z = np.load(DF.CAMADAS); fo = z["forma"].astype(np.float32); le = z["letra"].astype(np.float32)
    dx, dy, sg, amp = SOMBRA
    s = amp * cv2.GaussianBlur(np.roll(np.roll(fo, dy, 0), dx, 1), (0, 0), sg) * (1 - fo)
    f = fo[..., None].astype(float)
    mod = np.dstack([f * CONTORNO + (1 - f) * s[..., None] * SOMBRA_COR, (fo + (1 - fo) * s) * 255])
    A = np.stack([ld(p) for p in sorted(CUTS_D2.glob("CUT_*.png"))]); Ap = pm(A)
    amin = A[..., 3].min(0); sel = A[..., 3] <= amin[None] + 3
    lim_sup = (Ap * sel[..., None]).sum(0) / sel.sum(0)[..., None]      # Pegou ≤ cut (pré-mult.) em qualquer fundo
    op = fo >= 0.999; parc = ~op
    # contraformas: modelo bem acima do limite (> 25) em grupos ≥ 3 px e opacas na mediana dos cortes
    forte = parc & ((mod - lim_sup) > 25).any(-1); lab, nl = ndi.label(forte, np.ones((3, 3)))
    med = np.median(A, axis=0); contra = np.zeros(fo.shape, bool)
    for k in range(1, nl + 1):
        r = lab == k
        if r.sum() >= 3 and np.median(med[r][:, 3]) >= 250:
            contra |= r
    g = med[..., :3].mean(-1)
    cont = np.dstack([np.repeat(g[..., None], 3, -1) * med[..., 3:] / 255, med[..., 3]])
    cut = ld(DF.CUT_APROVADO)
    L = np.where(contra[..., None], cont, mod); L[op] = pm(cut)[op]
    info = dict(sombra=dict(dx=dx, dy=dy, sigma=sg, intensidade=amp, cor=np.round(SOMBRA_COR, 1).tolist()), contorno=CONTORNO.tolist(),
                px_opacos_do_cut_aprovado=int(op.sum()), px_contraformas=int(contra.sum()),
                contraformas_yx=[np.argwhere(lab == k)[0].tolist() for k in range(1, nl + 1) if (contra & (lab == k)).any()],
                px_modelo=int((parc & ~contra & (L[..., 3] > 0)).sum()),
                modelo_x_56_cortes_mediana=round(float(np.median(np.abs(mod - lim_sup).max(-1)[parc & (mod[..., 3] > 1)])), 2))
    return L, op, contra, info


def auditoria(L, op):
    """camada isolada: tom do contorno/sombra, px soltos, transparência"""
    a = L[..., 3]; rgb = np.where(a[..., None] > 0, L[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0)
    parc = (~op) & (a > 2)
    tom = (rgb[..., 0] - rgb[..., 1:3].mean(-1))[parc]
    vis = a > 2; lab, nl = ndi.label(vis, np.ones((3, 3))); tam = ndi.sum(vis, lab, range(1, nl + 1))
    return dict(px_parciais=int(parc.sum()), tom_R_menos_GB=dict(min=round(float(tom.min()), 1), max=round(float(tom.max()), 1)),
                componentes_visiveis=int(nl), componentes_pequenos=[int(t) for t in tam if t < 20],
                rosados_ou_vermelhos=int((parc & (rgb[..., 0] - rgb[..., 1] > 8)).sum()))


def main():
    OUT.mkdir(exist_ok=False)
    ic = np.array(Image.open(MATRIZ).convert("RGBA")); L, op, contra, info = camada()
    p_ic = OUT / "ORN149_ornament.png"; shutil.copyfile(MATRIZ, p_ic); p_ic.chmod(0o444)
    cut = ld(DF.CUT_APROVADO).astype(np.uint8)
    rec_pm = L + (1 - L[..., 3:] / 255) * pm(ic.astype(float))
    rgb = np.where(rec_pm[..., 3:] > 0, rec_pm[..., :3] * 255 / np.maximum(rec_pm[..., 3:], 1e-6), 255)
    alvo = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(rec_pm[..., 3]), 0, 255)]).astype(np.uint8)
    alvo[op] = cut[op]
    troca = ~op; fixas = np.unique(cut[op].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[troca], 256 - len(fixas))
    nc = alvo.copy(); nc[troca] = q
    tc = np.array([221, 0, 0, 0], np.uint8); nc[nc[..., 3] == 0] = tc
    p_ct = OUT / "CUT_ORN149.png"; Image.fromarray(nc, "RGBA").save(p_ct); p_ct.chmod(0o444)
    # Pegou isolado (camada usada)
    a = L[..., 3]; rgbL = np.where(a[..., None] > 0, L[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0)
    Image.fromarray(np.dstack([np.clip(np.round(rgbL), 0, 255), np.clip(np.round(a), 0, 255)]).astype(np.uint8), "RGBA").save(OUT / "pegou_isolado.png")
    np.savez_compressed(OUT / "camada_pegou.npz", L=L, op=op, contra=contra)
    # medidas
    ncf = nc.astype(float); e = np.abs(pm(ncf) - rec_pm).max(-1)
    z = np.load(DF.CAMADAS); zona = ndi.binary_dilation((z["forma"] > 0.002) | (z["letra"] > 0.002), iterations=5)
    old = ld(DF.ANTIGO); vermelho = lambda x: (lambda q: q[..., 0] - q[..., 1:3].mean(-1))(pm(x.astype(float)))
    rv = (z["forma"] < 0.05) & (vermelho(nc) - vermelho(ic) > 30) & (vermelho(old) - vermelho(ic) > 60)
    pal = np.unique(nc.reshape(-1, 4), axis=0)
    res = dict(matriz_sha256=hashlib.sha256(MATRIZ.read_bytes()).hexdigest(), camada=info, auditoria_camada=auditoria(L, op),
               ORN149_ornament=dict(igual_a_matriz=hashlib.sha256(p_ic.read_bytes()).hexdigest() == hashlib.sha256(MATRIZ.read_bytes()).hexdigest()),
               CUT_ORN149=dict(dimensoes=list(nc.shape[1::-1]), cores=int(len(pal)), vagas=int(vagas),
                               opacos_do_pegou_identicos=bool((nc[op] == cut[op]).all()),
                               transparentes=int((nc[..., 3] == 0).sum()), cor_transparente=tc.tolist(),
                               erro_quant=dict(medio=round(float(e[troca].mean()), 2), p99=round(float(np.percentile(e[troca], 99)), 1), max=round(float(e.max()), 1)),
                               fora_da_zona_dif_a_matriz_max=round(float(np.abs(pm(ncf) - pm(ic.astype(float))).max(-1)[~zona].max()), 1),
                               vermelho_do_fundo_antigo_px=int(rv.sum()),
                               ciclo_gim=DF.ciclo_gim(p_ct, "image_cutin/CUT_ORN149.gim")))
    linhas = []
    for p in (p_ic, DEF / "ORN149_main.png", p_ct):
        h = hashlib.sha256(p.read_bytes()).hexdigest(); linhas.append(f"{h}  {p.name}")
        res.setdefault("hashes", {})[str(p.relative_to(REC))] = dict(sha256=h, md5=hashlib.md5(p.read_bytes()).hexdigest(), bytes=p.stat().st_size)
    (OUT / "SHA256SUMS").write_text("\n".join(linhas) + "\n")
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
