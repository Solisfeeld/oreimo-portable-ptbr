#!/usr/bin/env python3
"""ORN102 — CANDIDATA C refinada: peso do "D" e do "A" (01/12, pedido do Mike). Base = C com o "M" corrigido (linha_unica_C_M_01dez, M intacto).
Diagnóstico (camada da marca em alta-res, após a compressão 0,90): hastes F/U/E/T/L 3,9–4,0 px; D: hastes 3,88 px (= U), mas a contra-forma
(~1,1 px) cai inteira num pixel da textura → fenda preta nítida que separa as hastes (no U/N a contra-forma fica cinza) → D parece fino;
A: pernas 3,4–3,6 px (mais finas que as hastes) e contra-forma alta e escura até a barra → A claro (densidade 0,71 × U 0,83).
Correção (equilíbrio óptico, padrão do EN = todas as letras com o mesmo peso): engrossar SÓ PARA DENTRO (casco convexo da letra: contorno
externo, largura, vãos entre letras, altura e posição intactos), com a contra-forma mantida aberta (mínimo D 0,5 px, A 0,4 px):
D +0,3 px por lado → hastes 4,1 px; A +0,4 px → pernas 3,9–4,0 px (= hastes). Testes descartados (scratchpad): engrossar o A para FORA ao
longo da inclinação (quase sem efeito: 3,62 → 3,75 px) e mínimo de 1 px nas contra-formas (sem efeito: as contra-formas já têm ~1 px).
Cor, opacidade, texto principal, fundo: os da C; P8: base = a C com o M corrigido, requantizados só os px que mudam.
Saída: candidatas/d2/records/aluna_en/linha_unica_C_peso_01dez/
  build/venv/bin/python aluna_102_marca_C_peso_01dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_102_marca_C_01dez as C0  # noqa: E402
import aluna_102_marca_C_M_01dez as CM  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; BASE = N / "linha_unica_C_M_01dez"; OUT = N / "linha_unica_C_peso_01dez"; K = 8; SX = C0.SX
AJUSTE = {3: (0.3, 0.5), 4: (0.4, 0.4), 9: (0.4, 0.4)}     # índice em FUNDAMENTAL: (crescimento px, contra-forma mínima px) — D, A, A


def linha_T(cap, ytop, tr):
    """linha com o M corrigido, comprimida (SX), tinta começando em x = 0 (= CM.camada)"""
    a, _, base = CM.linha_alta(cap, tr, True)
    l = np.where(a.max(0) > 0)[0].min(); T = np.zeros((128 * K, 256 * K), np.float32); dy = int(round(ytop * K)) - (base - int(round(cap * K)))
    T[dy:dy + a.shape[0], :a.shape[1] - l] = a[:, l:]
    return cv2.resize(T, (int(round(T.shape[1] * SX)), T.shape[0]), interpolation=cv2.INTER_AREA)


def letras(T):
    cols = (T > 0.004).any(0); xs = np.flatnonzero(np.diff(np.r_[0, cols.astype(int), 0])); return list(zip(C0.PAL, zip(xs[::2], xs[1::2])))


def engrossa_dentro(T, i, r, gmin):
    T = T.copy(); _, (a, b) = letras(T)[i]; R = r * K; sl = (slice(None), slice(a - 2, b + 2)); g = T[sl]; ink = g > 0.5
    pts = np.argwhere(ink)[:, ::-1].astype(np.int32); hull = np.zeros(g.shape, np.uint8); cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
    hull = cv2.erode(hull, np.ones((3, 3), np.uint8)) > 0
    bg = hull & ~ink; d = ndi.distance_transform_edt(~ink)
    hw = ndi.grey_dilation(np.where(bg, d, 0), size=(int(2 * R) + 3, int(2 * R) + 3))            # meia-largura local da contra-forma
    reff = np.clip(np.minimum(R, hw - np.minimum(gmin * K, 2 * hw) / 2), 0, None)
    T[sl] = np.maximum(g, np.clip(reff - d + 0.5, 0, 1) * bg); return T


def para_textura(T, x_esq):
    Mk = np.zeros((128 * K, 128 * K), np.float32); dx = int(round(x_esq * K)); w = min(T.shape[1], 128 * K - dx)
    assert (T[:, w:] < 1e-6).all(); Mk[:, dx:dx + w] = T[:, :w]; return M.reduz(Mk, K)


def runs(row):
    xs = np.flatnonzero(np.diff(np.r_[0, (row > 0.5).astype(int), 0])); return [round((b - a) / K, 2) for a, b in zip(xs[::2], xs[1::2])]


def medidas(T):
    ys = np.where(T.max(1) > 0.5)[0]; y0, y1 = ys.min(), ys.max(); H = y1 - y0; o = []
    for ch, (a, b) in letras(T):
        s = T[y0:y1 + 1, a:b]; o.append(dict(letra=ch, cortes_horizontais_px={f"{h:.2f}": runs(s[int(h * H)]) for h in (.3, .5, .7)},
                                             densidade=round(float(s.mean()), 3)))
    return o


def vaos(T):
    c = (T > 0).any(0); xs = np.where(c)[0]; c = c[xs.min():xs.max() + 1]; g = []; i = 0
    while i < len(c):
        if not c[i]:
            j = i
            while j < len(c) and not c[j]:
                j += 1
            g.append(round((j - i) / K, 2)); i = j
        else:
            i += 1
    return g


def main():
    OUT.mkdir(exist_ok=False)
    cap, x_esq, ytop, tr = CM.parametros_C()
    T0 = linha_T(cap, ytop, tr); mw_CM = np.load(BASE / "camada_marca_102_C_M.npy")
    assert np.abs(para_textura(T0, x_esq) - mw_CM).max() < 1e-6, "reconstrução da C com M corrigido não confere"
    T = T0
    for i, (r, g) in AJUSTE.items():
        T = engrossa_dentro(T, i, r, g)
    mw = para_textura(T, x_esq)
    lt = dict(letras(T0)); mud_cols = np.where(np.abs(mw - mw_CM).max(0) > 1e-6)[0]
    val = json.load(open(N / "validacao_EN.json")); d = M.decompor(102); F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy")
    fa = val["102"]["marca_EN"]["alfa_constante_letras"] / 255

    def comp(m):
        o = M.compor(d, F, fa, m, tc, val["102"]["brilho"], vazada=True); o[d["a"][..., 3] == 0] = (255, 255, 255, 0); return o
    out = comp(mw); out_CM = comp(mw_CM); outA = comp(np.load(N / "entrelinha/camada_marca_102_A.npy"))
    apr = np.array(Image.open(M.OUT / "candidatas/d2/records/ORN102_ornament.png").convert("RGBA"))
    orn_CM = np.array(Image.open(BASE / "ORN102_ornament_C_M.png").convert("RGBA"))
    mud = (out != out_CM).any(-1); mudA = (out != outA).any(-1)
    fixas = np.unique(orn_CM[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[mud], 256 - len(fixas))
    orn = orn_CM.copy(); orn[mud] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / "ORN102_ornament_C_peso.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444); np.save(OUT / "camada_marca_102_C_peso.npy", mw)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN102.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN102.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN102_main_C_peso.png"; pq.save(p2); p2.chmod(0o444)
    dif = (orn != orn_CM).any(-1); xs = np.where(dif.any(0))[0]
    yA = np.where(mw.max(1) > 0.5)[0]; yB = np.where(mw_CM.max(1) > 0.5)[0]
    res = dict(ajuste={C0.PAL[i]: dict(crescimento_px=r, contra_forma_min_px=g) for i, (r, g) in AJUSTE.items()},
               colunas_da_marca_alteradas=[int(mud_cols.min()), int(mud_cols.max())] if len(mud_cols) else None,
               px_alterados_vs_C_M=int(dif.sum()), colunas_alteradas=[int(xs.min()), int(xs.max())] if len(xs) else None,
               M_intacto=bool(np.abs(mw - mw_CM)[:, int(lt["M"][0] / K + x_esq) - 1:int(lt["M"][1] / K + x_esq) + 1].max() < 1e-6),
               altura_linhas=dict(C_M=[int(yB.min()), int(yB.max())], refinada=[int(yA.min()), int(yA.max())]),
               extensao_x=dict(C_M=[int(np.where(mw_CM.max(0) > 0.004)[0].min()), int(np.where(mw_CM.max(0) > 0.004)[0].max())],
                               refinada=[int(np.where(mw.max(0) > 0.004)[0].min()), int(np.where(mw.max(0) > 0.004)[0].max())]),
               vaos_reais_px=dict(C_M=vaos(T0), refinada=vaos(T), ordem="F-U U-N N-D D-A A-M M-E E-N N-T T-A A-L"),
               fora_da_marca_identico_aprovada=bool((orn[~mudA] == apr[~mudA]).all()), cores=int(len(np.unique(orn.reshape(-1, 4), axis=0))),
               erro_quant_max=round(float(err.max()), 1) if mud.any() else 0, letras=dict(C_M=medidas(T0), refinada=medidas(T)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "letras"}, ensure_ascii=False))
    for a_, b_ in zip(res["letras"]["C_M"], res["letras"]["refinada"]):
        print(a_["letra"], a_["densidade"], "→", b_["densidade"], "| 0,50:", a_["cortes_horizontais_px"]["0.50"], "→", b_["cortes_horizontais_px"]["0.50"])


if __name__ == "__main__":
    main()
