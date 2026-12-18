#!/usr/bin/env python3
"""ORN103 — CANDIDATAS (02/12, pedido do Mike): base = orn103_centro_02dez (marca já clareada no centro); ajuste SÓ da iluminação central do
fundo, em três intensidades. Só o ORN103.
Medida (composição completa, laranja visível a < 30 px do centro, sem brancos/cinzas das letras): percentis 90/99 da luminância — JP 60,9 /
65,3; base 59,5 / 68,7 — numericamente equivalentes (no JP a luz aparece em trechos isolados entre os traços do kanji grande; na PT, atrás da
faixa da marca e das sombras). O pedido é de equivalência VISUAL → reforço radial do fundo acima do perfil do JP, intencional:
  F' = F + b · exp(−(r/30)²), r = distância ao centro da luz (63,5; 63,4); b = +12 (leve), +24 (moderada), +36 (forte) níveis de alfa;
  cor do fundo = a do JP (237/105/65; tom e saturação iguais), forma radial e transição para as bordas preservadas (r = 48: < 1 nível).
Marca: escurecimento ABSOLUTO da base mantido (alfa na letra = F' − D) — não clareia de novo; sombra do texto: mesma cor e parâmetros;
texto branco (cobertura ≥ 0,98) = o da base, byte a byte; px cuja composição muda ≤ 1,5 = os da base; demais quantizados com a paleta dos
mantidos + vagas. Pequeno = records_pequenos.
Saída: candidatas/d2/records/aluna_en/orn103_luz_central_02dez/{leve,moderada,forte}/
  build/venv/bin/python aluna_103_luz_central_02dez.py"""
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

N = M.SAI; BASE = N / "orn103_centro_02dez"; OUT = N / "orn103_luz_central_02dez"; B = M.ROOT / "build/imagens/disco2"; K = 103
CX, CY, S = 63.5, 63.4, 30.0
NIVEIS = {"leve": 12, "moderada": 24, "forte": 36}


def pct(o, r):
    P = o[..., :3] * o[..., 3:] / 255; mx = P.max(-1); sat = (mx - P.min(-1)) / np.maximum(mx, 1e-3); m = (r < 30) & (sat > 0.45) & (o[..., 3] > 0)
    L = P[m] @ np.array([.299, .587, .114])
    return dict(p50=round(float(np.percentile(L, 50)), 1), p90=round(float(np.percentile(L, 90)), 1), p99=round(float(np.percentile(L, 99)), 1),
                saturacao=round(float(sat[m].mean()), 3))


def main():
    OUT.mkdir(exist_ok=False)
    val = json.load(open(N / "validacao_EN.json")); cor = json.load(open(N / "fundo_jp_r2_cor_01dez/medidas.json"))
    w = json.load(open(N / "orn103_final_moderada_02dez/medidas.json"))["w_marca"]; cc = json.load(open(BASE / "medidas.json"))["curva"]
    F, info = FJ.fundo_jp(K); C = info["C_jp"]; Fen = np.load(N / f"spray_EN{K}.npy"); tc = np.load(N / f"camada_texto_{K}.npy")
    mw = np.load(N / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")
    f = val[str(K)]["marca_EN"]["alfa_constante_letras"] / 255; s = cor[str(K)]["sombra"]; Cg = np.array(s["cor_corrigida"]); gl = s["parametros_corrigida"]
    ag0 = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    yy, xx = np.mgrid[0:128, 0:128]; r = np.hypot(xx - CX, yy - CY)
    delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
    D = w * delta * (1 - cc["A"] * np.exp(-(np.hypot(xx - cc["centro"][0], yy - cc["centro"][1]) / cc["S_px"]) ** 2))
    base = np.array(Image.open(BASE / f"ORN{K}_ornament_centro.png").convert("RGBA"))
    out_base = CL.compor(C, Cg, F, F - D, mw, tc, ag0); manter_txt = tc >= 0.98
    jp = np.array(Image.open(B / f"jp/image_ornament__ORN{K}.gim.png").convert("RGBA")).astype(float)
    res = dict(curva=dict(S_px=S, centro=[CX, CY]), laranja_visivel_centro=dict(JP=pct(jp, r), base=pct(base.astype(float), r)), niveis={})
    Image.fromarray(FJ.so_fundo(C, F), "RGBA").save(OUT / "fundo_isolado_atual.png")
    for nome, b in NIVEIS.items():
        Fn = np.clip(F + b / 255 * np.exp(-(r / S) ** 2), 0, 1)
        out = CL.compor(C, Cg, Fn, np.clip(Fn - D, 0, Fn), mw, tc, ag0)
        muda = (np.abs(CL.pre(out.astype(float)) - CL.pre(out_base.astype(float))).max(-1) > 1.5) & ~manter_txt
        fixas = np.unique(base[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[muda], 256 - len(fixas))
        orn = base.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
        d = OUT / nome; d.mkdir()
        p = d / f"ORN{K}_ornament_luz_{nome}.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        bpq = Image.open(B / f"en/image_main__ORN{K}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{K}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = d / f"ORN{K}_main_luz_{nome}.png"; pq.save(p2); p2.chmod(0o444)
        Image.fromarray(FJ.so_fundo(C, Fn), "RGBA").save(d / "fundo_isolado.png")
        res["niveis"][nome] = dict(reforco_centro=b, fundo_alfa=dict(r0=round(float(Fn[63, 63] * 255), 1), r16=round(float(Fn[63, 79] * 255), 1),
                                                                    r32=round(float(Fn[63, 95] * 255), 1), r48=round(float(Fn[63, 111] * 255), 1)),
                                   fundo_alfa_base=dict(r0=round(float(F[63, 63] * 255), 1), r16=round(float(F[63, 79] * 255), 1),
                                                        r32=round(float(F[63, 95] * 255), 1), r48=round(float(F[63, 111] * 255), 1)),
                                   laranja_visivel_centro=pct(orn.astype(float), r), texto_branco_identico=bool((orn[manter_txt] == base[manter_txt]).all()),
                                   escurecimento_marca_absoluto_mantido=True, px_alterados=int(muda.sum()),
                                   erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                                   cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
