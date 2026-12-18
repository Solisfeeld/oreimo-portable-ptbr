#!/usr/bin/env python3
"""ORN102 / ORN103 — CLAREAMENTO da tipografia (01/12, pedido do Mike: ainda mais escura que o JP). Base = fundo_jp_r2_cor_01dez (preservada).
Diagnóstico (luminância pré-mult. 0–255 em volta do texto, até 10 px; fundo = fundo reconstruído do JP):
  * marca d'água = principal causa: escurece o fundo (mediana) 24 (102) / 32 (103) contra 17 / 16 do kanji do JP — 1,4× / 2× o JP — e
    passa logo atrás das linhas brancas, escurecendo a faixa central; é a maior parcela do escurecimento em volta do texto (5,2 / 7,5);
  * bordas das letras: a fonte do JP é de pixel (111–170 px de borda); a Saira tem ~1.300 px de antisserrilhado, cinzentos porque a sombra
    escura passa por baixo deles → letras com aspecto mais apagado;
  * sombra geral: parcela pequena (0,7 / 1,4) — já ajustada ao JP na rodada anterior.
Três níveis, cada um clareando progressivamente as três regiões (transições suaves; branco das letras, fundo, fonte, espessura, tamanho,
espaçamento, proporções e posição intactos; FUNDAMENTAL / ENSINO MÉDIO numa linha):
  * marca: escurecimento Δ (= F − alfa na letra) × w; w = 1/3, 2/3 e 3/3 do caminho até o escurecimento do kanji do JP
    (w_JP = 17/24 = 0,70 no 102; 16/32 = 0,51 no 103);
  * sombra sob as bordas (até 2 px da letra, rampa suave): × 0,85 / 0,70 / 0,55;
  * sombra geral: × 0,90 / 0,80 / 0,70.
Px de texto (cobertura ≥ 0,98) e px cuja composição muda ≤ 1,5 = os da base, byte a byte; os demais quantizados com a paleta dos mantidos + vagas.
Saída: candidatas/d2/records/aluna_en/clareamento_01dez/{leve,moderada,forte}/
  build/venv/bin/python aluna_clareamento_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; BASE = N / "fundo_jp_r2_cor_01dez"; OUT = N / "clareamento_01dez"; B = M.ROOT / "build/imagens/disco2"
NIVEIS = {"leve": (1 / 3, 0.85, 0.90), "moderada": (2 / 3, 0.70, 0.80), "forte": (1.0, 0.55, 0.70)}   # (fração até o JP na marca, borda, sombra)
LUM = np.array([.299, .587, .114])


def lum(o):
    return (o[..., :3] * o[..., 3:] / 255) @ LUM


def pre(x):
    return np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)


def compor(C, Cg, F, letra, mw, tc, ag):
    Ab = np.clip(F * (1 - mw) + letra * mw, 0, 1)
    P = C * Ab[..., None]; A = Ab.copy()
    P = Cg * ag[..., None] + (1 - ag[..., None]) * P; A = ag + (1 - ag) * A
    P = 255 * tc[..., None] + (1 - tc[..., None]) * P; A = tc + (1 - tc) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    o = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8); o[o[..., 3] == 0] = (255, 255, 255, 0)
    return o


def main():
    OUT.mkdir(exist_ok=False); val = json.load(open(N / "validacao_EN.json")); cor = json.load(open(BASE / "medidas.json")); res = {}
    mw103 = np.load(N / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")
    for k in (102, 103):
        jp = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
        base = np.array(Image.open(BASE / f"ORN{k}_ornament_fundo_jp_r2_cor.png").convert("RGBA"))
        F, info = FJ.fundo_jp(k); C = info["C_jp"]; Fen = np.load(N / f"spray_EN{k}.npy"); tc = np.load(N / f"camada_texto_{k}.npy")
        mw = np.load(N / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy") if k == 102 else mw103
        f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; s = cor[str(k)]["sombra"]; Cg = np.array(s["cor_corrigida"]); gl = s["parametros_corrigida"]
        delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)           # escurecimento da marca na base (R2)
        ag0 = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
        out_base = compor(C, Cg, F, F - delta, mw, tc, ag0)
        Lbg = lum(np.dstack([np.broadcast_to(C, (128, 128, 3)), F[..., None] * 255]))
        esc_jp = float(np.median((Lbg - lum(jp))[info["marca"] & ~info["txt"]]))
        semG = compor(C, Cg, F, F - delta, mw, tc, ag0 * 0); esc_pt = float(np.median((Lbg - lum(semG.astype(float)))[mw > 0.9]))
        w_jp = esc_jp / esc_pt
        dist = ndi.distance_transform_edt(tc < 0.5); borda = ndi.gaussian_filter(np.clip(1 - dist / 2.0, 0, 1), 0.7)   # rampa suave até ~2 px
        bp = tc > 0.5; Rp = ndi.binary_dilation(bp, iterations=10) & ~bp; manter_txt = tc >= 0.98
        res[str(k)] = dict(escurecimento_marca_mediana=dict(JP=round(esc_jp, 1), base=round(esc_pt, 1)), w_JP=round(w_jp, 3),
                           escurecimento_em_volta_do_texto=dict(JP=round(float((Lbg - lum(jp))[ndi.binary_dilation((jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200), iterations=10) & ~((jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200))].mean()), 2),
                                                                base=round(float((Lbg - lum(base.astype(float)))[Rp].mean()), 2)), niveis={})
        for nome, (frac, kb, ks) in NIVEIS.items():
            w = 1 - frac * (1 - w_jp)
            ag = ag0 * ks * (1 - (1 - kb) * borda)
            out = compor(C, Cg, F, F - w * delta, mw, tc, ag)
            muda = (np.abs(pre(out.astype(float)) - pre(out_base.astype(float))).max(-1) > 1.5) & ~manter_txt
            fixas = np.unique(base[~muda].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[muda], 256 - len(fixas))
            orn = base.copy(); orn[muda] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
            d = OUT / nome; d.mkdir(exist_ok=True)
            p = d / f"ORN{k}_ornament_{nome}.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
            bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
            pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
            p2 = d / f"ORN{k}_main_{nome}.png"; pq.save(p2); p2.chmod(0o444)
            np.save(d / f"escurecimento_marca_{k}.npy", (mw * w * delta).astype(np.float32))
            semG_n = compor(C, Cg, F, F - w * delta, mw, tc, ag0 * 0)
            res[str(k)]["niveis"][nome] = dict(
                marca_w=round(w, 3), borda=kb, sombra=ks, escurecimento_marca_mediana=round(float(np.median((Lbg - lum(semG_n.astype(float)))[mw > 0.9])), 1),
                escurecimento_em_volta_do_texto=round(float((Lbg - lum(orn.astype(float)))[Rp].mean()), 2),
                bordas_AA_lum_media=dict(base=round(float(lum(base.astype(float))[(tc > 0.02) & (tc < 0.98)].mean()), 1),
                                         nivel=round(float(lum(orn.astype(float))[(tc > 0.02) & (tc < 0.98)].mean()), 1)),
                branco_identico=bool((orn[manter_txt] == base[manter_txt]).all()), px_alterados=int(muda.sum()),
                erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)), cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
