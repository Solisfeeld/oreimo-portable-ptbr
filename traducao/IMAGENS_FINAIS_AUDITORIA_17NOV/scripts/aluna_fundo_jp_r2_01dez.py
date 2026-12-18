#!/usr/bin/env python3
"""ORN102 / ORN103 — rodada 2 do fundo JP (01/12, pedido do Mike). Base = candidatas fundo_jp_01dez (fundo JP reconstruído: luz radial,
cantos arredondados — mesmo F).
  * ORN102: marca FUNDAMENTAL (camada da C refinada, intacta).
  * ORN103: marca "ENSINO MÉDIO" numa única linha: mesma tipografia/tamanho de FUNDAMENTAL (Saira wdth 50 / peso 900, versal 22,983 px,
    espaço = regra do EN, compressão 0,90, mesmo topo) — cabe sem reduzir (121,75 de 124 px úteis); M = M corrigido; D e os dois O com o
    ajuste de peso (0,3 px para dentro, contra-forma mínima 0,5 px); centrada em x = 64.
  * "Sombra" das marcas = a da versão PT anterior (fundo EN): em cada pixel as letras escurecem o fundo o MESMO tanto que na anterior
    (Δ = F_EN − min(f, F_EN/2), alfa da letra = clip(F_JP − Δ, 0, F_JP)) — na rodada 1 (min(f, F_JP/2)) a marca ficava mais apagada.
  * Cores: cor do fundo = a do JP de cada ícone (102: igual à do EN; 103: laranja do JP 237/105/65 no lugar do 207/92/57 do EN).
  * Texto branco e sua sombra (brilho escuro): mesmas camadas e cor; px de texto (cobertura ≥ 0,98) copiados byte a byte da rodada 1
    (= PT anterior); o resto quantizado com a paleta deles fixa + vagas por ganho.
Saída: candidatas/d2/records/aluna_en/fundo_jp_r2_01dez/
  build/venv/bin/python aluna_fundo_jp_r2_01dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_102_marca_C_01dez as C0  # noqa: E402
import aluna_102_marca_C_M_01dez as CM  # noqa: E402
import aluna_102_marca_C_peso_01dez as CP  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; R1 = N / "fundo_jp_01dez"; OUT = N / "fundo_jp_r2_01dez"; B = M.ROOT / "build/imagens/disco2"; K = 8; SX = C0.SX
TXT103 = "ENSINO MÉDIO"; LET103 = TXT103.replace(" ", "")
AJUSTE103 = {5: (0.3, 0.5), 8: (0.3, 0.5), 10: (0.3, 0.5)}        # O, D, O (índices em ENSINOMÉDIO)


def linha_T(txt, cap, ytop, tr):
    """= linha da C do ORN102 (tela 256·K, M corrigido), aceitando espaço entre palavras"""
    f = M.fonte(C0.WD, C0.WG, cap, K); W = 256 * K; H = int(cap * 2.4 * K); base = int(round(cap * 1.8 * K)); x = cap * K
    acc = np.zeros((H, W), np.float32)
    for ch in txt:
        if ch != " ":
            so = Image.new("L", (W, H), 0); ImageDraw.Draw(so).text((x, base), ch, font=f, anchor="ls", fill=255); g = np.array(so).astype(np.float32) / 255
            if ch == "M":
                cs = np.where(g.max(0) > 0)[0]; x0, x1 = cs.min(), cs.max() + 1; g[:] = 0
                g[base - int(round(cap * K)):base, x0:x1] = CM.glifo_EN_M(x1 - x0, int(round(cap * K)))
            acc = np.maximum(acc, g)
        x += f.getlength(ch) + tr * K
    l = np.where(acc.max(0) > 0)[0].min(); T = np.zeros((128 * K, 256 * K), np.float32); dy = int(round(ytop * K)) - (base - int(round(cap * K)))
    T[dy:dy + H, :W - l] = acc[:, l:]
    return cv2.resize(T, (int(round(T.shape[1] * SX)), T.shape[0]), interpolation=cv2.INTER_AREA)


def marca_103():
    cap, x102, ytop, tr = CM.parametros_C()
    assert np.abs(CP.para_textura(linha_T("FUNDAMENTAL", cap, ytop, tr), x102) - np.load(N / "linha_unica_C_M_01dez/camada_marca_102_C_M.npy")).max() < 1e-6
    T = linha_T(TXT103, cap, ytop, tr)
    CP.letras = lambda TT: list(zip(LET103, (lambda xs: zip(xs[::2], xs[1::2]))(np.flatnonzero(np.diff(np.r_[0, (TT > 0.004).any(0).astype(int), 0])))))
    assert len(CP.letras(T)) == len(LET103)
    for i, (r, g) in AJUSTE103.items():
        T = CP.engrossa_dentro(T, i, r, g)
    w = (np.where(T.max(0) > 0.004)[0].max() + 1) / K
    return CP.para_textura(T, 64.0 - w / 2), dict(versal_px=cap, largura_px=w, x_esq=round(64.0 - w / 2, 3), topo=ytop,
                                                  letras=[dict(letra=ch, densidade=round(float(T[int(ytop * K):int((ytop + cap) * K), a:b].mean()), 3))
                                                          for ch, (a, b) in CP.letras(T)])


def compor(C, Cg, F, letra, mw, tc, gl):
    Ab = np.clip(F * (1 - mw) + letra * mw, 0, 1)
    ag = np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    P = C * Ab[..., None]; A = Ab.copy()
    P = Cg * ag[..., None] + (1 - ag[..., None]) * P; A = ag + (1 - ag) * A
    P = 255 * tc[..., None] + (1 - tc[..., None]) * P; A = tc + (1 - tc) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    o = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8); o[o[..., 3] == 0] = (255, 255, 255, 0)
    return o, Ab


def main():
    OUT.mkdir(exist_ok=False); val = json.load(open(N / "validacao_EN.json")); res = {}
    mw103, info103 = marca_103(); np.save(OUT / "camada_marca_103_ENSINO_MEDIO.npy", mw103); res["marca_103"] = info103
    for k in (102, 103):
        F, info = FJ.fundo_jp(k); d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); tc = np.load(N / f"camada_texto_{k}.npy")
        mw = np.load(N / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy") if k == 102 else mw103
        f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; gl = val[str(k)]["brilho"]
        delta = Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))                     # escurecimento da letra na PT anterior (fundo EN)
        letra = np.clip(F - delta, 0, F)
        C = info["C_jp"]; out, Ab = compor(C, d["Cg"], F, letra, mw, tc, gl)
        r1 = np.array(Image.open(R1 / f"ORN{k}_ornament_fundo_jp.png").convert("RGBA")); manter = tc >= 0.98
        fixas = np.unique(r1[manter].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[~manter], 256 - len(fixas))
        orn = r1.copy(); orn[~manter] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
        p = OUT / f"ORN{k}_ornament_fundo_jp_r2.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
        bpq = Image.open(B / f"en/image_main__ORN{k}.gim.png").convert("RGBA")
        pq = RP.na_paleta(RP.pequeno(Image.open(B / f"en/image_ornament__ORN{k}.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
        p2 = OUT / f"ORN{k}_main_fundo_jp_r2.png"; pq.save(p2); p2.chmod(0o444)
        Image.fromarray(FJ.so_fundo(C, F), "RGBA").save(OUT / f"fundo_isolado_{k}_nova.png")
        # medidas: escurecimento das letras da marca (alfa do fundo − alfa na letra), nos px 100% letra
        L = (mw > 0.95) & (tc < 0.02)
        ant = Fen - (Fen * (1 - mw) + np.minimum(f, Fen / 2) * mw); r1d = F - (F * (1 - mw) + np.minimum(f, F / 2) * mw); nov = F - Ab
        q8 = lambda x: dict(mediana=round(float(np.median(x[L]) * 255), 1), p10=round(float(np.percentile(x[L], 10) * 255), 1), p90=round(float(np.percentile(x[L], 90) * 255), 1))
        glow = (np.clip(gl["ganho"] * M.brilho(tc, gl["r"], gl["sigma"]), 0, 1) > 0.05) & ~manter
        res[str(k)] = dict(cor_fundo=C.tolist(), cor_fundo_anterior=d["C"].round().tolist(), cor_sombra_texto_mantida=d["Cg"].round(1).tolist(),
                           escurecimento_letras_marca_alfa=dict(PT_anterior_fundo_EN=q8(ant), rodada1_fundo_JP=q8(r1d), nova=q8(nov)),
                           letras_com_alfa_zero_px=int((L & (letra <= 0)).sum()), texto_px_mantidos=int(manter.sum()),
                           texto_identico_byte_a_byte=bool((orn[manter] == r1[manter]).all()),
                           sombra_texto_px_recompostos=int(glow.sum()), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
                           cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
