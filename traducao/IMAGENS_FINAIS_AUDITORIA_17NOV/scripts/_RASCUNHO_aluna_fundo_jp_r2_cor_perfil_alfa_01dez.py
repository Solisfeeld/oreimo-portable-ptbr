#!/usr/bin/env python3
"""ORN102 / ORN103 — rodada 2 com o ACABAMENTO CROMÁTICO da tipografia pelo JP (01/12, pedido do Mike). Base = fundo_jp_r2_01dez (preservada).
Medido no JP de cada ícone (decomposição igual à do EN, M.decompor, aplicada ao JP e à rodada 2 com a cor de fundo do JP):
  * miolo do texto branco: 255/255/255 no JP e na R2 → correto, não muda;
  * marca d'água (kanji do JP): mesma cor do fundo (cromaticidade idêntica à de C), só alfa menor → a marca da R2 já tem a cor do JP; a
    intensidade aprovada na R2 (sombra da PT anterior) é mantida;
  * SOMBRA ESCURA do texto: no JP é mais escura e mais curta — cor Cg do JP (102: 4/40/39 × EN 6/58/56; 103: 65/29/18 × EN 76/34/21) e
    perfil de alfa por distância à letra do JP → nova sombra = Cg do JP + parâmetros (r, σ, ganho) ajustados ao perfil do JP (d = 1…10 px).
Recomposição com o modelo da R2 (aluna_fundo_jp_r2_01dez.compor; fundo, marca, letras, texto = os mesmos); px cuja composição muda
≤ 1,5 (pré-mult., 0–255) e px de texto (cobertura ≥ 0,98) = os da R2, byte a byte; os demais quantizados com a paleta dos mantidos + vagas.
Saída: candidatas/d2/records/aluna_en/fundo_jp_r2_cor_01dez/
  build/venv/bin/python aluna_fundo_jp_r2_cor_01dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import aluna_fundo_jp_r2_01dez as R2S  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; R2 = N / "fundo_jp_r2_01dez"; OUT = N / "fundo_jp_r2_cor_01dez"; B = M.ROOT / "build/imagens/disco2"; DIST = np.arange(1, 11)


def decompor_img(a, C):
    """= M.decompor para qualquer imagem, com a cor de fundo C dada → Cg (cor da sombra), ag (alfa da sombra), distância à letra branca"""
    A = a[..., 3] / 255; P = a[..., :3] * A[..., None]; branco = (a[..., :3].min(-1) > 200) & (a[..., 3] > 200)
    D = P - C * A[..., None]; longe = ~cv2.dilate(branco.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    cand = longe & (np.linalg.norm(D, axis=-1) > 20)
    _, _, vt = np.linalg.svd(D[cand], full_matrices=False); dirv = vt[0] * np.sign(-vt[0].sum())
    lam = float(np.percentile(((D * dirv).sum(-1) / np.maximum(A, 1e-3))[cand & (A > 0.2)], 99.5)); Cg = C + dirv * lam
    g = Cg - C; ag = np.clip((D * g).sum(-1) / (g * g).sum(), 0, 1)
    return Cg, ag, ndi.distance_transform_edt(~branco), branco


def perfil(ag, d, excluir=None):
    ok = np.ones(ag.shape, bool) if excluir is None else ~excluir
    return np.array([ag[(d > r - .5) & (d <= r + .5) & ok].mean() for r in DIST])


def ajusta_sombra(tc, d_pt, alvo):
    melhor = None
    for r in (0, 1, 2):
        for sig in np.arange(1.0, 5.01, 0.05):
            b = perfil(M.brilho(tc, r, sig), d_pt); g = float((b * alvo).sum() / (b * b).sum())
            for gg in (g * 0.95, g, g * 1.05):
                e = float(((np.clip(gg * b, 0, 1) - alvo) ** 2).mean())
                if melhor is None or e < melhor[0]:
                    melhor = (e, r, float(sig), gg)
    e, r, sig, g = melhor
    return dict(r=r, sigma=round(sig, 3), ganho=round(g, 4), erro_rms_perfil=round(float(np.sqrt(e)), 4))


def main():
    OUT.mkdir(exist_ok=False); val = json.load(open(N / "validacao_EN.json")); res = {}
    mw103 = np.load(R2 / "camada_marca_103_ENSINO_MEDIO.npy")
    for k in (102, 103):
        jp = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
        r2 = np.array(Image.open(R2 / f"ORN{k}_ornament_fundo_jp_r2.png").convert("RGBA"))
        F, info = FJ.fundo_jp(k); C = info["C_jp"]; d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); tc = np.load(N / f"camada_texto_{k}.npy")
        mw = np.load(N / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy") if k == 102 else mw103
        f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; gl = val[str(k)]["brilho"]
        letra = np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
        out_r2, _ = R2S.compor(C, d["Cg"], F, letra, mw, tc, gl)
        Cj, agj, dj, _ = decompor_img(jp, C); alvo = perfil(agj, dj, info["marca"])
        _, _, d_pt, _ = decompor_img(r2.astype(float), C)
        gl_n = ajusta_sombra(tc, d_pt, alvo)
        out_n, _ = R2S.compor(C, Cj, F, letra, mw, tc, gl_n)                       # só a sombra muda: cor Cg do JP + perfil do JP
        pre = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
        muda = (np.abs(pre(out_n.astype(float)) - pre(out_r2.astype(float))).max(-1) > 1.5) & (tc < 0.98)
        fixas = np.unique(r2[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out_n[muda], 256 - len(fixas))
        orn = r2.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
        p = OUT / f"ORN{k}_ornament_fundo_jp_r2_cor.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = OUT / f"ORN{k}_main_fundo_jp_r2_cor.png"; pq.save(p2); p2.chmod(0o444)
        # medidas depois: mesma decomposição na corrigida
        Cc, agc, dc, _ = decompor_img(orn.astype(float), C); _, agr, dr, _ = decompor_img(r2.astype(float), C)
        def aneis(a, dd, ex=None):
            o = {}
            for r in (1, 2, 3, 5, 8):
                m = (dd > r - .5) & (dd <= r + .5) & (np.ones(dd.shape, bool) if ex is None else ~ex)
                o[str(r)] = dict(RGB=a[m][:, :3].mean(0).round(1).tolist(), A=round(float(a[m][:, 3].mean()), 1))
            return o
        nuc = tc >= 0.98; L = (mw > 0.95) & (tc < 0.02) & (np.clip(gl_n["ganho"] * M.brilho(tc, gl_n["r"], gl_n["sigma"]), 0, 1) < 0.02)
        res[str(k)] = dict(
            texto_miolo=dict(JP=jp[(jp[..., :3].min(-1) > 250) & (jp[..., 3] > 250)][:, :3].mean(0).round(1).tolist(),
                             R2=r2[nuc][:, :3].mean(0).round(1).tolist(), corrigida=orn[nuc][:, :3].mean(0).round(1).tolist(),
                             identico_R2=bool((orn[nuc] == r2[nuc]).all())),
            marca=dict(cor_JP_kanji=jp[info["marca"] & ~info["txt"]][:, :3].mean(0).round(1).tolist(),
                       cor_R2=r2[L][:, :3].astype(float).mean(0).round(1).tolist(), cor_corrigida=orn[L][:, :3].astype(float).mean(0).round(1).tolist(),
                       identica_R2=bool((orn[L] == r2[L]).all())),
            sombra=dict(cor_JP=Cj.round(1).tolist(), cor_R2=d["Cg"].round(1).tolist(), cor_corrigida_medida=Cc.round(1).tolist(),
                        parametros_R2=gl, parametros_corrigida=gl_n,
                        perfil_alfa_JP=alvo.round(3).tolist(), perfil_alfa_R2=perfil(agr, dr).round(3).tolist(), perfil_alfa_corrigida=perfil(agc, dc).round(3).tolist(),
                        aneis_JP=aneis(jp, dj, info["marca"]), aneis_R2=aneis(r2.astype(float), dr), aneis_corrigida=aneis(orn.astype(float), dc)),
            px_alterados=int(muda.sum()), px_mantidos_R2=int((~muda).sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
            cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
