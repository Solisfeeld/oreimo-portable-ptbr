#!/usr/bin/env python3
"""ORN103 — CANDIDATA (01/12, pedido do Mike): marca d'água "MÉDIO" no lugar de "ENSINO / MÉDIO", com a mesma pegada da solução do ORN102
(C refinada: linha_unica_C_peso_01dez). SEM aumentar a fonte por a palavra ser menor:
  * mesma tipografia/tamanho da marca do ORN102: Saira wdth 50 (ExtraCondensed) / peso 900, versal 22,983 px, espaço = regra do EN, compressão
    horizontal 0,90, mesmo topo (55,44 — mesma posição vertical do ORN102), centrada em x = 64;
  * "M" = o "M" corrigido do ORN102 (desenho do "M" de MIDDLE do EN na caixa de tinta do M da Saira);
  * peso óptico: D e O com o ajuste do D do ORN102 (engrossar para dentro 0,3 px, contra-forma mínima 0,5 px: a contra-forma de ~1 px caía inteira
    num pixel → fenda preta → letra mais leve); M, É, I sem ajuste;
  * opacidade = a do cartão 103 (alfa constante do EN 103, como na aprovada); texto principal, spray, brilho e fundo = os aprovados (camadas do 103);
    P8 PARCIAL: a aprovada é recomposta (confere byte a byte) e só os px em que a composição muda são requantizados (paleta da aprovada + vagas).
Pequeno 64×48 = algoritmo registrado (records_pequenos, base EN). Saída: candidatas/d2/records/aluna_en/medio_103_01dez/
  build/venv/bin/python aluna_103_marca_medio_01dez.py"""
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
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; OUT = N / "medio_103_01dez"; K = 8; SX = C0.SX; PAL = "MÉDIO"
AJUSTE = {2: (0.3, 0.5), 4: (0.3, 0.5)}          # D, O: (crescimento px, contra-forma mínima px) = ajuste do D do ORN102


def linha_T(txt, cap, ytop, tr):
    """linha comprimida (SX), tinta começando em x = 0; M = M corrigido do ORN102"""
    f = M.fonte(C0.WD, C0.WG, cap, K); W = 128 * K; H = int(cap * 2.4 * K); base = int(round(cap * 1.8 * K)); x = cap * K
    acc = np.zeros((H, W), np.float32)
    for ch in txt:
        so = Image.new("L", (W, H), 0); ImageDraw.Draw(so).text((x, base), ch, font=f, anchor="ls", fill=255); g = np.array(so).astype(np.float32) / 255
        if ch == "M":
            cs = np.where(g.max(0) > 0)[0]; x0, x1 = cs.min(), cs.max() + 1; g[:] = 0
            g[base - int(round(cap * K)):base, x0:x1] = CM.glifo_EN_M(x1 - x0, int(round(cap * K)))
        acc = np.maximum(acc, g); x += f.getlength(ch) + tr * K
    l = np.where(acc.max(0) > 0)[0].min(); T = np.zeros((128 * K, 256 * K), np.float32); dy = int(round(ytop * K)) - (base - int(round(cap * K)))
    T[dy:dy + H, :W - l] = acc[:, l:]
    return cv2.resize(T, (int(round(T.shape[1] * SX)), T.shape[0]), interpolation=cv2.INTER_AREA)


def letras(T):
    cols = (T > 0.004).any(0); xs = np.flatnonzero(np.diff(np.r_[0, cols.astype(int), 0])); return list(zip(PAL, zip(xs[::2], xs[1::2])))


def medidas(T, cap, ytop):
    y0 = int(round(ytop * K)); H = int(round(cap * K)); o = []
    for ch, (a, b) in letras(T):
        s = T[y0:y0 + H, a:b]; o.append(dict(letra=ch, cortes_horizontais_px={f"{h:.2f}": CP.runs(s[int(h * H)]) for h in (.3, .5, .7)},
                                             densidade=round(float(s.mean()), 3)))
    return o


def main():
    OUT.mkdir(exist_ok=False)
    cap, _, ytop, tr = CM.parametros_C()
    T0 = linha_T(PAL, cap, ytop, tr); assert len(letras(T0)) == 5
    CP.letras = letras                                                   # engrossa_dentro do ORN102 usa letras(T): aqui, as de MÉDIO
    T = T0
    for i, (r, g) in AJUSTE.items():
        T = CP.engrossa_dentro(T, i, r, g)
    w = np.where(T.max(0) > 0.004)[0].max() + 1; x_esq = 64.0 - w / K / 2
    mw = CP.para_textura(T, x_esq); mw0 = CP.para_textura(T0, x_esq)
    val = json.load(open(N / "validacao_EN.json")); d = M.decompor(103); F = np.load(N / "spray_EN103.npy"); tc = np.load(N / "camada_texto_103.npy")
    fa = val["103"]["marca_EN"]["alfa_constante_letras"] / 255

    def comp(m):
        o = M.compor(d, F, fa, m, tc, val["103"]["brilho"], vazada=True); o[d["a"][..., 3] == 0] = (255, 255, 255, 0); return o
    out = comp(mw); outA = comp(np.load(N / "entrelinha/camada_marca_103_A.npy"))
    apr = np.array(Image.open(M.OUT / "candidatas/d2/records/ORN103_ornament.png").convert("RGBA"))
    assert (M.p8(outA) == apr).all(), "recomposição da ORN103 aprovada não confere"
    mud = (out != outA).any(-1)
    fixas = np.unique(apr[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[mud], 256 - len(fixas))
    orn = apr.copy(); orn[mud] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / "ORN103_ornament_MEDIO.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    np.save(OUT / "camada_marca_103_MEDIO.npy", mw); np.save(OUT / "camada_marca_103_MEDIO_sem_ajuste_peso.npy", mw0)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN103.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN103.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN103_main_MEDIO.png"; pq.save(p2); p2.chmod(0o444)
    mw102 = np.load(N / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy")
    xs = np.where(mw.max(0) > 0.004)[0]; ys = np.where(mw.max(1) > 0.5)[0]; ys102 = np.where(mw102.max(1) > 0.5)[0]
    erro = np.abs(PD.pre(orn.astype(float)) - PD.pre(out.astype(float))).max(-1)
    res = dict(marca="MÉDIO (1 linha)", fonte="Saira wdth 50 / peso 900 (= marca C do ORN102)", versal_px=cap, compressao_h=SX,
               espaco_track_px=round(tr, 2), x=[int(xs.min()), int(xs.max())], largura_px=round(w / K, 2), centro_x=round((xs.min() + xs.max() + 1) / 2, 2),
               linhas_y_tinta=[int(ys.min()), int(ys.max())], linhas_y_tinta_ORN102_C=[int(ys102.min()), int(ys102.max())],
               ajuste_peso={PAL[i]: dict(crescimento_px=r, contra_forma_min_px=g) for i, (r, g) in AJUSTE.items()},
               alfa_letras_EN103=val["103"]["marca_EN"]["alfa_constante_letras"], px_alterados_vs_aprovada=int(mud.sum()),
               fora_da_marca_identico_aprovada=bool((orn[~mud] == apr[~mud]).all()), erro_quant_pre_mult=dict(medio=round(float(erro[mud].mean()), 2),
               max=round(float(erro[mud].max()), 1)), cores_ornamento=int(len(np.unique(orn.reshape(-1, 4), axis=0))),
               cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))),
               letras=dict(sem_ajuste=medidas(T0, cap, ytop), com_ajuste=medidas(T, cap, ytop)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "letras"}, ensure_ascii=False))
    for a_, b_ in zip(res["letras"]["sem_ajuste"], res["letras"]["com_ajuste"]):
        print(a_["letra"], a_["densidade"], "→", b_["densidade"], "| 0,50:", a_["cortes_horizontais_px"]["0.50"], "→", b_["cortes_horizontais_px"]["0.50"])


if __name__ == "__main__":
    main()
