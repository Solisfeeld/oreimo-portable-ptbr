#!/usr/bin/env python3
"""G-13 (17/12/2026) — CANDIDATA B (proposta para conferência; nada aprovado): pictograma do 7º ícone dos Extras (D2 et_icon2) em PT.

No JP, o pictograma 「人生相談」 reproduz, rearranjada em 2 colunas, a caligrafia do cartaz 「…人生相談室」 (CG312A). A B faz o mesmo com o
lettering PT JÁ APROVADO do cartaz (CG312A v10, 22NOV_ap l.487; lettering do Mike): as palavras "CONSELHOS" e "DE VIDA" são recortadas
do cartaz PT, reduzidas por área na MESMA escala (sem distorção; a largura de "CONSELHOS" = 30 px, a do pictograma JP) e empilhadas,
centradas na área do pictograma JP (x 337–366, y 4–34).
Cor e paleta: a do pictograma JP (RGB 53,44,48; alfa em múltiplos de 17) → nenhuma cor nova (a textura já usa 255/256); os níveis de
alfa que não existem na paleta (68 e 85) vão para o nível disponível mais próximo (1 degrau).
Base: et_icon2 APROVADO no G-11 (15/12; md5 a3dd5fe7, reserva l.369) — só a área x 334–369, y 0–35 muda (o kanji sai; texels
transparentes = 255,255,255,0, como os vizinhos — regra E5); rótulo "CENÁRIOS EXTRAS" e os outros 6 ícones: pixel a pixel.
Saída: AG/G13_JINSEI_SOUDAN_17DEZ/candidata_B/D2_et_icon2_G13B_CONSELHOS_DE_VIDA_17dez.png + medidas_B.json (0444; recusa sobrescrever)."""
import hashlib, json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); A = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
BASE = A / "G11_ET_ICON_ORDEM_15DEZ/candidatas/D2_et_icon2_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png"
CART = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d2_CG312A_v10.png"
OUT = A / "G13_JINSEI_SOUDAN_17DEZ/candidata_B"; SAI = OUT / "D2_et_icon2_G13B_CONSELHOS_DE_VIDA_17dez.png"
PAPEL, LIMIAR = 247.0, 0.35
CAIXAS = {"CONSELHOS": (218, 70, 442, 143), "DE VIDA": (38, 145, 240, 226)}    # x0, y0, x1, y1 no cartaz PT (medido)
AREA_PICTO = (337, 4, 367, 35)          # x0, y0, x1, y1 (exclusivo) do pictograma JP
LIMPA = (slice(0, 36), slice(334, 370))
RGB, K, GAP = (53, 44, 48), 8, 1.5


def cobertura_palavra(cov, cx):
    x0, y0, x1, y1 = cx; c = cov[y0:y1, x0:x1].copy()
    ys, xs = np.where(c > LIMIAR); return c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def main():
    assert not SAI.exists()
    base = np.array(Image.open(BASE).convert("RGBA")); p = np.array(Image.open(CART).convert("RGB")).astype(float)
    cov = np.clip((PAPEL - p.mean(-1)) / PAPEL, 0, 1)
    w1, w2 = (cobertura_palavra(cov, CAIXAS[k]) for k in ("CONSELHOS", "DE VIDA"))
    L = AREA_PICTO[2] - AREA_PICTO[0]; s = L / w1.shape[1]                       # escala única (pela largura de CONSELHOS)
    h1, h2 = w1.shape[0] * s, w2.shape[0] * s; tot = h1 + GAP + h2
    H = AREA_PICTO[3] - AREA_PICTO[1]; assert tot <= H and w2.shape[1] * s <= L
    y1 = AREA_PICTO[1] + (H - tot) / 2; y2 = y1 + h1 + GAP
    x1 = AREA_PICTO[0]; x2 = AREA_PICTO[0] + (L - w2.shape[1] * s) / 2
    can = np.zeros((56 * K, 512 * K))
    for w, x, y in ((w1, x1, y1), (w2, x2, y2)):
        tw, th = int(round(w.shape[1] * s * K)), int(round(w.shape[0] * s * K))
        r = cv2.resize(w.astype(np.float32), (tw, th), interpolation=cv2.INTER_AREA)
        X, Y = int(round(x * K)), int(round(y * K)); can[Y:Y + th, X:X + tw] = np.maximum(can[Y:Y + th, X:X + tw], r)
    c = can.reshape(56, K, 512, K).mean((1, 3))
    alfa = (np.round(np.clip(c, 0, 1) * 15) * 17).astype(np.uint8)
    disp = np.array(sorted({int(t[3]) for t in map(tuple, base.reshape(-1, 4)) if t[:3] == RGB} | {0}))   # níveis de alfa na paleta
    ausentes = sorted(set(np.unique(alfa).tolist()) - set(disp.tolist()))
    alfa = disp[np.abs(alfa[..., None].astype(int) - disp[None, None, :]).argmin(-1)].astype(np.uint8)     # nível disponível mais próximo
    out = base.copy(); out[LIMPA] = (255, 255, 255, 0)
    m = alfa > 0; fora = np.ones(m.shape, bool); fora[LIMPA] = False; assert not (m & fora).any()
    out[m] = np.c_[np.tile(RGB, (int(m.sum()), 1)), alfa[m]]
    cores_base = set(map(tuple, base.reshape(-1, 4))); novas = set(map(tuple, out.reshape(-1, 4))) - cores_base
    assert not novas, novas
    mud = (out != base).any(-1); fora_mud = mud.copy(); fora_mud[LIMPA] = False; assert not fora_mud.any()
    OUT.mkdir(parents=True, exist_ok=True); Image.fromarray(out, "RGBA").save(SAI); SAI.chmod(0o444)
    ys, xs = np.where(m)
    med = dict(arquivo=str(SAI), md5=hashlib.md5(SAI.read_bytes()).hexdigest(), sha256=hashlib.sha256(SAI.read_bytes()).hexdigest(),
               base=str(BASE), base_md5=hashlib.md5(BASE.read_bytes()).hexdigest(), cartaz=str(CART), escala=round(s, 4),
               altura_CONSELHOS_px=round(h1, 2), altura_DE_VIDA_px=round(h2, 2), tinta_bbox=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())],
               niveis_alfa_ausentes_na_paleta_trocados_pelo_mais_proximo=ausentes, px_alterados=int(mud.sum()), px_alterados_fora_da_area=0, cores_novas=0,
               cores_textura=len(np.unique(out.reshape(-1, 4), axis=0)))
    mj = OUT / "medidas_B.json"; assert not mj.exists(); mj.write_text(json.dumps(med, ensure_ascii=False, indent=1)); mj.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
