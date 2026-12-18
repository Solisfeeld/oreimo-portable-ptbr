#!/usr/bin/env python3
"""ORN102 / ORN103 — CANDIDATAS com o FUNDO no acabamento do JP (01/12, pedido do Mike): iluminação/sombra arredondadas do JP no lugar da faixa
horizontal do EN. Só o fundo muda.
Modelo (o mesmo da peça aprovada): fundo = camada de cor única C (a do ícone atual: 102 verde-azulado, 103 laranja do EN) com alfa F;
marca d'água = letras vazadas com alfa min(f, F/2) (regra aprovada); brilho escuro e texto branco = camadas aprovadas, intocados.
F (novo) = alfa do PRÓPRIO JP de cada ícone (formato, extensão, intensidade, suavidade, bordas e cantos arredondados): usado tal como está
onde o JP mostra só o fundo; onde há texto JP + brilho (máscara dilatada 9 px) e o kanji grande da marca JP (中/高: px com alfa abaixo do
ajuste suave do fundo − 6/255, iterado), F = ajuste polinomial (grau 8) + resíduo do entorno interpolado por convolução normalizada
(σ 2→16) — nada do kanji nem do texto JP sobra. Marcas: FUNDAMENTAL (C refinada, linha_unica_C_peso_01dez) e MÉDIO (medio_103_01dez),
mesmas camadas, mesmos alfas (EN 102: 63,4; EN 103: 65,1). TEXTO BRANCO: os px com cobertura de texto ≥ 0,98 são copiados da versão atual
(byte a byte); o resto é quantizado com a paleta deles fixa + vagas por ganho (rascunho _RASCUNHO_..._p8_global: a P8 global remapeava
2–6 px quase brancos do miolo do texto). Pequeno 64×48 = records_pequenos.
Rascunho (scratchpad): cv2.inpaint no resíduo gerava padrão xadrez → convolução normalizada.
Saída: candidatas/d2/records/aluna_en/fundo_jp_01dez/
  build/venv/bin/python aluna_fundo_jp_01dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; OUT = N / "fundo_jp_01dez"; B = M.ROOT / "build/imagens/disco2"
ATUAL = {102: (N / "linha_unica_C_peso_01dez", "camada_marca_102_C_peso.npy", "ORN102_ornament_C_peso.png", "ORN102_main_C_peso.png"),
         103: (N / "medio_103_01dez", "camada_marca_103_MEDIO.npy", "ORN103_ornament_MEDIO.png", "ORN103_main_MEDIO.png")}


def fundo_jp(k, thr=6 / 255, it=8, r_txt=9):
    a = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    A = a[..., 3] / 255; branco = (a[..., :3].min(-1) > 200) & (a[..., 3] > 200)
    txt = cv2.dilate(branco.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_txt + 1, 2 * r_txt + 1))).astype(bool)
    borda = A == 0; ok = ~txt; marca = np.zeros_like(ok)
    for _ in range(it):
        sel = ok & ~marca & ~borda
        c, *_ = np.linalg.lstsq(M.X[sel], A[sel], rcond=None); fit = M.X @ c
        marca = ndi.binary_dilation((A < fit - thr) & ok & ~borda, iterations=1)
    valid = ok & ~marca
    res = np.where(valid, A - fit, 0).astype(np.float32); inp = np.zeros_like(res); peso = valid.astype(np.float32)
    for sig in (2, 4, 8, 16):
        num = ndi.gaussian_filter(res * peso, sig); den = ndi.gaussian_filter(peso, sig)
        inp = np.where((den > 1e-3) & (inp == 0) & ~valid, num / np.maximum(den, 1e-6), inp)
    F = np.where(valid, A, np.clip(fit + inp, 0, 1))
    cols, cnt = np.unique(a.reshape(-1, 4)[:, :3].astype(int), axis=0, return_counts=True)
    return F, dict(A=A, txt=txt, marca=marca, valid=valid, C_jp=cols[cnt.argmax()].astype(float))


def so_fundo(C, F):
    o = np.zeros((128, 128, 4), np.uint8); o[..., :3] = np.round(C).astype(np.uint8); o[..., 3] = np.round(np.clip(F, 0, 1) * 255).astype(np.uint8)
    o[o[..., 3] == 0] = (255, 255, 255, 0); return o


def main():
    OUT.mkdir(exist_ok=False); val = json.load(open(N / "validacao_EN.json")); res = {}
    for k in (102, 103):
        F, info = fundo_jp(k); d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); tc = np.load(N / f"camada_texto_{k}.npy")
        pasta, cam, orn_at, main_at = ATUAL[k]; mw = np.load(pasta / cam); f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; gl = val[str(k)]["brilho"]
        out = M.compor(d, F, f, mw, tc, gl, vazada=True); out[out[..., 3] == 0] = (255, 255, 255, 0)
        at = np.array(Image.open(pasta / orn_at).convert("RGBA")); manter = tc >= 0.98
        fixas = np.unique(at[manter].reshape(-1, 4), axis=0); q, _, _ = PD.paleta_gulosa(fixas, out[~manter], 256 - len(fixas))
        orn = at.copy(); orn[~manter] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0); p = OUT / f"ORN{k}_ornament_fundo_jp.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        np.save(OUT / f"fundo_alfa_jp_{k}.npy", F)
        bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = OUT / f"ORN{k}_main_fundo_jp.png"; pq.save(p2); p2.chmod(0o444)
        for nome, im in (("jp", so_fundo(info["C_jp"], F)), ("en", so_fundo(d["C"], Fen)), ("atual", so_fundo(d["C"], Fen)), ("nova", so_fundo(d["C"], F))):
            Image.fromarray(im, "RGBA").save(OUT / f"fundo_isolado_{k}_{nome}.png")
        nucleo = tc >= 0.999                                                        # miolo do texto branco (pixels 100% texto)
        pre = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
        err = np.abs(pre(orn.astype(float)) - pre(out.astype(float))).max(-1)[~manter]
        hp = F - ndi.gaussian_filter(F, 3)                                           # resíduo do kanji JP: alta frequência dentro x fora da máscara
        dentro = info["marca"] & ~info["txt"]; fora = info["valid"] & (info["A"] > 0) & ~ndi.binary_dilation(info["A"] == 0, iterations=3)
        letras = mw > 0.5; Fl = F[letras]; Fel = Fen[letras]
        res[str(k)] = dict(cor_fundo_mantida=d["C"].round().tolist(), cor_fundo_JP=info["C_jp"].tolist(),
                           texto_nucleo_identico=bool((orn[nucleo] == at[nucleo]).all()), texto_nucleo_px=int(nucleo.sum()),
                           texto_mantido_px=int(manter.sum()), texto_mantido_identico=bool((orn[manter] == at[manter]).all()),
                           px_kanji_JP_reconstruidos=int(info["marca"].sum()), px_texto_JP_reconstruidos=int(info["txt"].sum()),
                           residuo_kanji_altafreq=dict(dentro_max=round(float(np.abs(hp[dentro]).max() * 255), 2), fora_p99=round(float(np.percentile(np.abs(hp[fora]), 99) * 255), 2)),
                           alfa_fundo_sob_as_letras_da_marca=dict(EN_mediana=round(float(np.median(Fel) * 255), 1), JP_mediana=round(float(np.median(Fl) * 255), 1),
                                                                   JP_min=round(float(Fl.min() * 255), 1)),
                           alfa_letras_da_marca=round(f * 255, 1), cantos_alfa0_px=int((orn[..., 3] == 0).sum()),
                           erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                           cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
