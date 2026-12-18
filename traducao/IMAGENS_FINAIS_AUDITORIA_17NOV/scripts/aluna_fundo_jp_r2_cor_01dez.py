#!/usr/bin/env python3
"""ORN102 / ORN103 — rodada 2 com o ACABAMENTO CROMÁTICO da tipografia pelo JP (01/12, pedido do Mike). Base = fundo_jp_r2_01dez (preservada).
Medido no JP de cada ícone (decomposição igual à do EN, M.decompor, aplicada ao JP e à rodada 2 com a cor de fundo do JP):
  * miolo do texto branco: 255/255/255 no JP e na R2 → correto, não muda;
  * marca d'água (kanji do JP): mesma cor do fundo (cromaticidade idêntica à de C), só alfa menor → a marca da R2 já tem a cor do JP; a
    intensidade aprovada na R2 (sombra da PT anterior) é mantida;
  * SOMBRA ESCURA do texto: o TOM já é o do JP (razões entre canais a 2–3 px da letra iguais em ~1%), mas no JP ela é mais escura e menos
    opaca junto da letra (anel de 2 px, 102: G 39 × 47 pré-mult., alfa 122 × 135). Correção: mesma cor/tom e mesma suavidade (r, σ) da R2,
    com a cor da sombra escalada (s) e a intensidade escalada (t), (s, t) ajustados às cores pré-multiplicadas do JP nos anéis de 2 e 3 px
    em volta das letras (onde a sombra domina; mais longe o fundo sob a coluna de kanji do JP difere do nosso e não serve de referência).
    Rascunhos: _RASCUNHO_..._perfil_alfa (perfil de alfa da decomposição: cor e alfa acoplados → sombra clara demais no 103); ajuste livre
    de cor + forma nos anéis 1–8 (scratchpad: confundido pela diferença de fundo longe da letra → sombra cinza no 103).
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
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import aluna_fundo_jp_r2_01dez as R2S  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; R2 = N / "fundo_jp_r2_01dez"; OUT = N / "fundo_jp_r2_cor_01dez"; B = M.ROOT / "build/imagens/disco2"; DIST = np.arange(1, 11)


def pre(x):
    return np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)


def anel(p, dd, r, ex=None):
    m = (dd > r - .5) & (dd <= r + .5)
    return p[m if ex is None else m & ~ex].mean(0)


def distancia_letra(a):
    return ndi.distance_transform_edt(~((a[..., :3].min(-1) > 200) & (a[..., 3] > 200)))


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
        dj = distancia_letra(jp); dp = distancia_letra(r2.astype(float)); pj = pre(jp); alvo = {r: anel(pj, dj, r, info["marca"]) for r in (2, 3)}
        comp = lambda s_, t_: R2S.compor(C, d["Cg"] * s_, F, letra, mw, tc, dict(r=gl["r"], sigma=gl["sigma"], ganho=gl["ganho"] * t_))[0]
        aj = minimize(lambda p_: sum(((anel(pre(comp(*p_).astype(float)), dp, r) - alvo[r]) ** 2).sum() for r in (2, 3)), [1.0, 1.0],
                      method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4))
        s_, t_ = (float(v) for v in aj.x); Cg_n = d["Cg"] * s_; gl_n = dict(r=gl["r"], sigma=gl["sigma"], ganho=gl["ganho"] * t_)
        out_n = comp(s_, t_)                                                         # só a sombra muda
        muda = (np.abs(pre(out_n.astype(float)) - pre(out_r2.astype(float))).max(-1) > 1.5) & (tc < 0.98)
        fixas = np.unique(r2[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out_n[muda], 256 - len(fixas))
        orn = r2.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
        p = OUT / f"ORN{k}_ornament_fundo_jp_r2_cor.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = OUT / f"ORN{k}_main_fundo_jp_r2_cor.png"; pq.save(p2); p2.chmod(0o444)
        # medidas depois
        po = {"JP": (pj, dj, info["marca"]), "R2": (pre(r2.astype(float)), dp, None), "corrigida": (pre(orn.astype(float)), dp, None)}
        aneis = {n: {str(r): (lambda v: dict(RGB_premult=v[:3].round(1).tolist(), A=round(float(v[3]), 1)))(anel(pp, dd, r, ex)) for r in (1, 2, 3, 4, 5, 8)}
                 for n, (pp, dd, ex) in po.items()}
        tom = {n: (lambda v: [round(float(v[1] / max(v[2], 1e-6)), 3), round(float(v[0] / max(v[1], 1e-6)), 3)])(anel(pp, dd, 2, ex)) for n, (pp, dd, ex) in po.items()}
        cor_pond = lambda a, m: (a[m][:, :3].astype(float) * a[m][:, 3:]).sum(0) / a[m][:, 3].astype(float).sum()
        nuc = tc >= 0.98; L = (mw > 0.95) & (tc < 0.02) & (np.clip(gl_n["ganho"] * M.brilho(tc, gl_n["r"], gl_n["sigma"]), 0, 1) < 0.02)
        res[str(k)] = dict(
            texto_miolo=dict(JP=jp[(jp[..., :3].min(-1) > 250) & (jp[..., 3] > 250)][:, :3].mean(0).round(1).tolist(),
                             R2=r2[nuc][:, :3].mean(0).round(1).tolist(), corrigida=orn[nuc][:, :3].mean(0).round(1).tolist(),
                             identico_R2=bool((orn[nuc] == r2[nuc]).all())),
            marca=dict(cor_ponderada_alfa=dict(JP_kanji=cor_pond(jp, info["marca"] & ~info["txt"]).round(1).tolist(), R2=cor_pond(r2, L).round(1).tolist(),
                                               corrigida=cor_pond(orn, L).round(1).tolist()), cor_fundo=C.tolist(),
                       alfa_mediano=dict(JP_kanji=round(float(np.median(jp[info["marca"] & ~info["txt"]][:, 3])), 1), R2=round(float(np.median(r2[L][:, 3])), 1),
                                         corrigida=round(float(np.median(orn[L][:, 3])), 1)),
                       px_iguais_R2=f"{int((orn[L] == r2[L]).all(-1).sum())}/{int(L.sum())}"),
            sombra=dict(cor_R2=d["Cg"].round(1).tolist(), cor_corrigida=Cg_n.round(1).tolist(), escala_cor=round(s_, 3), escala_intensidade=round(t_, 3),
                        parametros_R2={x: round(v, 3) if isinstance(v, float) else v for x, v in gl.items()},
                        parametros_corrigida={x: round(v, 3) if isinstance(v, float) else v for x, v in gl_n.items()},
                        tom_anel_2px_G_B_e_R_G=tom, aneis_premult=aneis),
            px_alterados=int(muda.sum()), px_mantidos_R2=int((~muda).sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
            cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
