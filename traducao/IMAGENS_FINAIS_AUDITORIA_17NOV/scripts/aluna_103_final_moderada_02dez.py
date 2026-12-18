#!/usr/bin/env python3
"""ORN103 — CANDIDATA final (02/12, pedido do Mike): base = PT mais recente do ORN103 (fundo_jp_r2_cor_01dez: fundo JP reconstruído, laranja
do JP, cor da tipografia pelo JP, marca "ENSINO MÉDIO" numa linha com a tipografia de FUNDAMENTAL); referência visual = clareamento
MODERADO (clareamento_01dez/moderada). Só o ORN103 (o ORN102 final aprovado visualmente fica intocado).
O moderado clareava a marca (w 0,672), a sombra geral (×0,80) e a sombra sob as bordas (×0,70); aqui a SOMBRA DO TEXTO PRINCIPAL é
preservada, então o equilíbrio do moderado é obtido só pela marca: w PRÓPRIO do 103 (não o do 102) tal que o escurecimento médio em volta
do texto (luminância pré-mult., até 10 px das letras) = o do moderado.
Marca = mesma camada ENSINO MÉDIO (fundo_jp_r2_01dez), mesma cor (= laranja do JP), escurecimento Δ × w; fundo, texto branco, sombra,
tipografia, posição: intactos. Px de texto (cobertura ≥ 0,98) e px cuja composição muda ≤ 1,5 = os da base, byte a byte; demais
quantizados com a paleta dos mantidos + vagas. Pequeno 64×48 = records_pequenos.
Saída: candidatas/d2/records/aluna_en/orn103_final_moderada_02dez/
  build/venv/bin/python aluna_103_final_moderada_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import aluna_clareamento_01dez as CL  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; BASE = N / "fundo_jp_r2_cor_01dez"; REF = N / "clareamento_01dez/moderada"; OUT = N / "orn103_final_moderada_02dez"; B = M.ROOT / "build/imagens/disco2"; K = 103


def main():
    OUT.mkdir(exist_ok=False)
    val = json.load(open(N / "validacao_EN.json")); cor = json.load(open(BASE / "medidas.json"))
    F, info = FJ.fundo_jp(K); C = info["C_jp"]; Fen = np.load(N / f"spray_EN{K}.npy"); tc = np.load(N / f"camada_texto_{K}.npy")
    mw = np.load(N / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")
    f = val[str(K)]["marca_EN"]["alfa_constante_letras"] / 255; s = cor[str(K)]["sombra"]; Cg = np.array(s["cor_corrigida"]); gl = s["parametros_corrigida"]
    delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
    ag0 = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    base = np.array(Image.open(BASE / f"ORN{K}_ornament_fundo_jp_r2_cor.png").convert("RGBA"))
    ref = np.array(Image.open(REF / f"ORN{K}_ornament_moderada.png").convert("RGBA")).astype(float)
    jp = np.array(Image.open(B / f"jp/image_ornament__ORN{K}.gim.png").convert("RGBA")).astype(float)
    Lbg = CL.lum(np.dstack([np.broadcast_to(C, (128, 128, 3)), F[..., None] * 255])); bp = tc > 0.5; Rp = ndi.binary_dilation(bp, iterations=10) & ~bp
    esc = lambda o: float((Lbg - CL.lum(o.astype(float)))[Rp].mean())
    alvo = esc(ref); lo, hi = 0.3, 1.0
    for _ in range(30):
        m = (lo + hi) / 2; lo, hi = (m, hi) if esc(CL.compor(C, Cg, F, F - m * delta, mw, tc, ag0)) < alvo else (lo, m)
    w = round(lo, 4)
    out = CL.compor(C, Cg, F, F - w * delta, mw, tc, ag0); out_base = CL.compor(C, Cg, F, F - delta, mw, tc, ag0)
    manter_txt = tc >= 0.98
    muda = (np.abs(CL.pre(out.astype(float)) - CL.pre(out_base.astype(float))).max(-1) > 1.5) & ~manter_txt
    fixas = np.unique(base[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[muda], 256 - len(fixas))
    orn = base.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / f"ORN{K}_ornament_final_moderada.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    bpq = Image.open(B / f"en/image_main__ORN{K}.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{K}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / f"ORN{K}_main_final_moderada.png"; pq.save(p2); p2.chmod(0o444)
    np.save(OUT / f"escurecimento_marca_{K}.npy", (mw * w * delta).astype(np.float32))
    sombra = (ag0 > 0.02) & ~manter_txt & (mw < 0.004)                  # sombra do texto fora da marca: tem de ser idêntica à base
    semG = lambda ww: CL.compor(C, Cg, F, F - ww * delta, mw, tc, ag0 * 0)
    med_marca = lambda o: round(float(np.median((Lbg - CL.lum(o.astype(float)))[mw > 0.9])), 1)
    mref = json.load(open(N / "clareamento_01dez/medidas.json"))["103"]
    res = dict(w_marca=w, w_moderada=mref["niveis"]["moderada"]["marca_w"], w_JP=mref["w_JP"], escurecimento_em_volta_do_texto=dict(base=round(esc(base), 2),
               moderada=round(alvo, 2), final=round(esc(orn), 2)),
               escurecimento_marca_mediana=dict(JP=mref["escurecimento_marca_mediana"]["JP"], base=med_marca(semG(1.0)), moderada=med_marca(semG(mref["niveis"]["moderada"]["marca_w"])), final=med_marca(semG(w))),
               texto_branco_identico=bool((orn[manter_txt] == base[manter_txt]).all()), texto_px=int(manter_txt.sum()),
               sombra_texto_fora_da_marca_identica=bool((orn[sombra] == base[sombra]).all()), sombra_px_verificados=int(sombra.sum()),
               fundo_fora_da_marca_identico=bool((orn[(mw < 0.004) & ~manter_txt] == base[(mw < 0.004) & ~manter_txt]).all()),
               px_alterados=int(muda.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
