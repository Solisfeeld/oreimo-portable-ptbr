#!/usr/bin/env python3
"""ORN103 — CANDIDATA (02/12, opção 1 do Mike): base = PT nova final (orn103_final_moderada_02dez); clarear SÓ a marca ENSINO MÉDIO na
região central da luz radial, gradualmente.
Medida na base: o escurecimento da marca (alfa) tem pico no centro da luz (51 níveis em x 60–67, contra 15–18 nas pontas) — o Δ vem da faixa
do EN, que tem o pico no meio; em proporção ao fundo ele já é menor no centro (0,41 × 0,58 nas pontas; kanji do JP: 0,53–0,57 quase uniforme),
mas é o escurecimento ABSOLUTO sobre a parte mais clara da luz que apaga o laranja.
Correção: escurecimento × g, g = 1 − A·exp(−(r/S)²), r = distância ao centro da luz (63,5; 63,4 — ajuste radial do JP), S = 26 px,
A = 1 − 40/51 (o centro passa a escurecer como a marca a ~30 px do centro) → curva contínua, sem degrau entre letras, pontas ≈ intactas.
Fundo, cor, texto branco, sombra (cor e parâmetros), tipografia, tamanho, espaçamento, posição: os da base. Px de texto (cobertura ≥ 0,98)
e px cuja composição muda ≤ 1,5 = os da base, byte a byte; demais quantizados com a paleta dos mantidos + vagas. Pequeno = records_pequenos.
Saída: candidatas/d2/records/aluna_en/orn103_centro_02dez/
  build/venv/bin/python aluna_103_centro_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import aluna_clareamento_01dez as CL  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; BASE = N / "orn103_final_moderada_02dez"; OUT = N / "orn103_centro_02dez"; B = M.ROOT / "build/imagens/disco2"; K = 103
CX, CY, S = 63.5, 63.4, 26.0


def main():
    OUT.mkdir(exist_ok=False)
    val = json.load(open(N / "validacao_EN.json")); cor = json.load(open(N / "fundo_jp_r2_cor_01dez/medidas.json")); mb = json.load(open(BASE / "medidas.json"))
    F, info = FJ.fundo_jp(K); C = info["C_jp"]; Fen = np.load(N / f"spray_EN{K}.npy"); tc = np.load(N / f"camada_texto_{K}.npy")
    mw = np.load(N / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")
    f = val[str(K)]["marca_EN"]["alfa_constante_letras"] / 255; s = cor[str(K)]["sombra"]; Cg = np.array(s["cor_corrigida"]); gl = s["parametros_corrigida"]
    delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F); w = mb["w_marca"]; D0 = w * delta
    ag0 = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    L = mw > 0.9; yy, xx = np.mgrid[0:128, 0:128]; r = np.hypot(xx - CX, yy - CY)
    pico = float(np.percentile(D0[L & (r < 4)], 50)); alvo = float(np.median(D0[L & (np.abs(r - 30) < 2)]))
    A = 1 - alvo / pico; g = 1 - A * np.exp(-(r / S) ** 2); D = D0 * g
    base = np.array(Image.open(BASE / f"ORN{K}_ornament_final_moderada.png").convert("RGBA"))
    out = CL.compor(C, Cg, F, F - D, mw, tc, ag0); out_base = CL.compor(C, Cg, F, F - D0, mw, tc, ag0)
    manter_txt = tc >= 0.98
    muda = (np.abs(CL.pre(out.astype(float)) - CL.pre(out_base.astype(float))).max(-1) > 1.5) & ~manter_txt
    fixas = np.unique(base[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[muda], 256 - len(fixas))
    orn = base.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / f"ORN{K}_ornament_centro.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    bpq = Image.open(B / f"en/image_main__ORN{K}.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{K}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / f"ORN{K}_main_centro.png"; pq.save(p2); p2.chmod(0o444)
    np.save(OUT / f"escurecimento_marca_{K}.npy", (mw * D).astype(np.float32))
    xs = np.where(L.any(0))[0]; perfil = []
    for x0 in range(int(xs.min()), int(xs.max()) + 1, 8):
        m = L.copy(); m[:, :x0] = False; m[:, x0 + 8:] = False
        perfil.append(dict(x=f"{x0}-{x0 + 7}", fundo=round(float(F[m].mean() * 255), 1), antes=round(float(D0[m].mean() * 255), 1),
                           depois=round(float(D[m].mean() * 255), 1), relativo_depois=round(float(np.mean(D[m] / F[m])), 3)))
    sombra = (ag0 > 0.02) & ~manter_txt & (mw < 0.004)
    res = dict(curva=dict(A=round(A, 3), S_px=S, centro=[CX, CY], escurec_centro_antes=round(pico * 255, 1), alvo=round(alvo * 255, 1)),
               perfil_ao_longo_da_palavra=perfil, texto_branco_identico=bool((orn[manter_txt] == base[manter_txt]).all()),
               sombra_fora_da_marca_identica=bool((orn[sombra] == base[sombra]).all()), fundo_fora_da_marca_identico=bool((orn[(mw < 0.004) & ~manter_txt] == base[(mw < 0.004) & ~manter_txt]).all()),
               px_alterados=int(muda.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
