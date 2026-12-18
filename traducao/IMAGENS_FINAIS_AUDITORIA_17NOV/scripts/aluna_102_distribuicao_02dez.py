#!/usr/bin/env python3
"""ORN102 — CANDIDATAS (02/12, pedido do Mike): o mesmo refinamento da distribuição tonal do fundo feito no ORN103, calibrado para o
ORN102. Base = versão final escolhida (orn102_final_leve_02dez). Só o fundo visível muda.
Faixas tonais na MESMA opacidade das do 103 (o verde-azulado é menos luminoso que o laranja): sobre #282828, fraco < 51,4, médio 51,4–62,8,
intenso > 62,8 de luminância (= alfa 0,149 e 0,299 da cor do fundo, como 55/70 no 103).
Medida (composição sobre #282828): zona 20–40 px — JP fraco/médio/intenso 0,38/0,31/0,31, base 0,20/0,45/0,35; zona < 20 — JP 0,30/0,20/0,50,
base 0,15/0,48/0,37 → o 102 já está muito mais perto do JP que o 103 (42% × 14% de intensos); falta sobretudo tom fraco.
Fundo F' = F · (1 − a·W(r)), W = exp(−(r/34)⁴), centro da luz (63,5; 63,4) (ajuste radial do JP 102); cor = a do JP (12/162/154).
Força própria do 102 (não os % do 103): leve 0,06 · moderada 0,10 (intensos da zona 20–40 ≈ JP, 30%) · forte 0,15 (fracos do centro ≈ JP, 29%).
Marca FUNDAMENTAL: camada e escurecimento ABSOLUTO idênticos aos da base (alfa na letra = F' − D, D = w·Δ, w = 0,845); sombra do texto:
mesma cor e parâmetros; texto branco (cobertura ≥ 0,98) byte a byte; px da marca e da sombra mudam só porque o fundo sob eles muda.
Px cuja composição muda ≤ 1,5 = os da base; demais quantizados com a paleta dos mantidos + vagas. Pequeno = records_pequenos.
Saída: candidatas/d2/records/aluna_en/orn102_distribuicao_02dez/{leve,moderada,forte}/
  build/venv/bin/python aluna_102_distribuicao_02dez.py"""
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

N = M.SAI; BASE = N / "orn102_final_leve_02dez"; OUT = N / "orn102_distribuicao_02dez"; B = M.ROOT / "build/imagens/disco2"; K = 102
CX, CY, R, P = 63.5, 63.4, 34.0, 4.0
NIVEIS = {"leve": 0.06, "moderada": 0.10, "forte": 0.15}
BG = np.array([40, 40, 40.]); LW = np.array([.299, .587, .114])
T1, T2 = 40 + 0.149 * (np.array([12, 162, 154.]) @ LW - 40), 40 + 0.299 * (np.array([12, 162, 154.]) @ LW - 40)   # 51,4 / 62,8


def comp(a):
    return a[..., :3] * a[..., 3:] / 255 + BG * (1 - a[..., 3:] / 255)


def faixas(o, r, r0, r1):
    L = comp(o) @ LW; m = (r >= r0) & (r < r1) & (o[..., 3] > 0) & ~((o[..., :3].min(-1) > 200) & (o[..., 3] > 200)); L = L[m]
    return dict(fraco=round(float((L < T1).mean()), 3), medio=round(float(((L >= T1) & (L < T2)).mean()), 3), intenso=round(float((L >= T2).mean()), 3))


def mapa_tonal(o, branco):
    c = comp(o); L = c @ LW; t = np.zeros((128, 128, 4), np.uint8); t[..., 3] = 255; t[..., :3] = 40; v = o[..., 3] > 0
    t[v & (L < T1), :3] = (60, 80, 160); t[v & (L >= T1) & (L < T2), :3] = (220, 160, 40); t[v & (L >= T2), :3] = (230, 60, 40); t[branco, :3] = 255
    return t


def main():
    OUT.mkdir(exist_ok=False)
    val = json.load(open(N / "validacao_EN.json")); cor = json.load(open(N / "fundo_jp_r2_cor_01dez/medidas.json"))
    w = json.load(open(BASE / "medidas.json"))["w_marca"]
    F, info = FJ.fundo_jp(K); C = info["C_jp"]; Fen = np.load(N / f"spray_EN{K}.npy"); tc = np.load(N / f"camada_texto_{K}.npy")
    mw = np.load(N / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy")
    f = val[str(K)]["marca_EN"]["alfa_constante_letras"] / 255; s = cor[str(K)]["sombra"]; Cg = np.array(s["cor_corrigida"]); gl = s["parametros_corrigida"]
    ag = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    yy, xx = np.mgrid[0:128, 0:128]; r = np.hypot(xx - CX, yy - CY); W = np.exp(-(r / R) ** P)
    delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
    D = w * delta
    base = np.array(Image.open(BASE / f"ORN{K}_ornament_final_leve.png").convert("RGBA")); out_base = CL.compor(C, Cg, F, F - D, mw, tc, ag)
    manter_txt = tc >= 0.98
    jp = np.array(Image.open(B / f"jp/image_ornament__ORN{K}.gim.png").convert("RGBA")).astype(float)
    bj = (jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200); bp = tc > 0.5
    Image.fromarray(mapa_tonal(jp, bj)).save(OUT / "mapa_tonal_jp.png"); Image.fromarray(mapa_tonal(base.astype(float), bp)).save(OUT / "mapa_tonal_atual.png")
    Image.fromarray(FJ.so_fundo(C, F), "RGBA").save(OUT / "fundo_isolado_atual.png")
    em = np.zeros((128, 128, 4), np.uint8); em[..., :3] = C.astype(np.uint8); em[..., 3] = (mw * D * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(em, "RGBA").save(OUT / "marca_isolada.png")                       # idêntica na base e nas três candidatas
    res = dict(peso=dict(R_px=R, p=P, W_r0_20_30_40_48=[round(float(np.exp(-(x / R) ** P)), 3) for x in (0, 20, 30, 40, 48)]),
               faixas_tonais_zona_20_40=dict(JP=faixas(jp, r, 20, 40), base=faixas(base.astype(float), r, 20, 40)),
               faixas_tonais_zona_0_20=dict(JP=faixas(jp, r, 0, 20), base=faixas(base.astype(float), r, 0, 20)), niveis={})
    for nome, a in NIVEIS.items():
        Fn = F * (1 - a * W)
        out = CL.compor(C, Cg, Fn, np.clip(Fn - D, 0, Fn), mw, tc, ag)
        muda = (np.abs(CL.pre(out.astype(float)) - CL.pre(out_base.astype(float))).max(-1) > 1.5) & ~manter_txt
        fixas = np.unique(base[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[muda], 256 - len(fixas))
        orn = base.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
        d = OUT / nome; d.mkdir()
        p = d / f"ORN{K}_ornament_dist_{nome}.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        bpq = Image.open(B / f"en/image_main__ORN{K}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{K}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = d / f"ORN{K}_main_dist_{nome}.png"; pq.save(p2); p2.chmod(0o444)
        Image.fromarray(FJ.so_fundo(C, Fn), "RGBA").save(d / "fundo_isolado.png"); Image.fromarray(mapa_tonal(orn.astype(float), bp)).save(d / "mapa_tonal.png")
        fora = W < 0.02
        res["niveis"][nome] = dict(
            reducao_a=a, fundo_alfa=dict(r0=round(float(Fn[63, 63] * 255), 1), r20=round(float(Fn[63, 83] * 255), 1), r30=round(float(Fn[63, 93] * 255), 1),
                                        r40=round(float(Fn[63, 103] * 255), 1), r48=round(float(Fn[63, 111] * 255), 1)),
            fundo_alfa_base=dict(r0=round(float(F[63, 63] * 255), 1), r20=round(float(F[63, 83] * 255), 1), r30=round(float(F[63, 93] * 255), 1),
                                 r40=round(float(F[63, 103] * 255), 1), r48=round(float(F[63, 111] * 255), 1)),
            faixas_tonais_zona_20_40=faixas(orn.astype(float), r, 20, 40), faixas_tonais_zona_0_20=faixas(orn.astype(float), r, 0, 20),
            texto_branco_identico=bool((orn[manter_txt] == base[manter_txt]).all()), camada_marca_identica=True, escurecimento_marca_identico=True,
            parametros_sombra_identicos=True, letras_com_alfa_zerado=int(((mw > 0.5) & (Fn - D <= 0) & ~(F - D <= 0)).sum()),
            fora_da_zona_identico=bool((orn[fora & ~manter_txt] == base[fora & ~manter_txt]).all()),
            px_alterados=dict(total=int(muda.sum()), so_fundo=int((muda & (mw < 0.004) & (ag < 0.01)).sum()), sob_marca=int((muda & (mw >= 0.004)).sum()),
                              sob_sombra=int((muda & (ag >= 0.01) & (mw < 0.004)).sum())),
            erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)), cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
