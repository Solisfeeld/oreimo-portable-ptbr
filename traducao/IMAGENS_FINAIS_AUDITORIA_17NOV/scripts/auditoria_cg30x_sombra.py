#!/usr/bin/env python3
"""AUDITORIA (20/11, só leitura) de altura, linha de base, antisserrilhado e SOMBRA do texto nas faixas CG302A–CG307A: PT-BR atual ×
texto original (JP; EN quando difere), sempre sobre o MESMO fundo limpo aprovado do arquivo.
Para cada pixel da região do texto: B = fundo limpo, C = imagem.  Modelo do jogo: C = B·(1−s)(1−w) + 255·w (branco w, sombra preta s).
  * w (branco) e u = (1−s)(1−w) por mínimos quadrados nos 3 canais (C = B·u + 255·w); s = 1 − u/(1−w) onde w < 0,9;
  * "pixel de sombra pura" = w < 0,05 e s > 0,10; intensidade = s; deslocamento = (dx, dy) que maximiza a correlação entre w e s;
  * alturas: linhas com w > 0,5; linha de base = última linha com ≥ 35 % do máximo de pixels w > 0,5 (descendentes ficam abaixo);
  * peso visual: soma de w; escurecimento total: soma de s (por pixel de letra);
  * em faixa cinza (CG303A, R≈G≈B) w e u ficam mal separados: lá a sombra é medida só onde C < B nos 3 canais (w ≈ 0).
Saídas: candidatas/_testes_CG30x/auditoria_sombra.json, AUDITORIA_CG30x_SOMBRA.tsv, folhas/CG30x_AUDITORIA_<CG>.png, folhas/CG30x_AUDITORIA_resumo.png
  build/venv/bin/python auditoria_cg30x_sombra.py
"""
import csv, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402

ARQS = ["CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A"]
LINHAS = {"superior": (212, 234, 70, 262, 227), "inferior": (229, 252, 314, 476, 244)}
APROV = {"CG302A": "CG302A_pt_APROVADA_20nov.png", "CG303A": "CG303A_pt_APROVADA_20nov.png", "CG304A": "CG304A_pt_APROVADA_20nov.png",
         "CG305A": "CG305A_pt_APROVADA_20nov.png", "CG306A": "CG306A_pt_APROVADA_20nov.png", "CG307A": "CG307A_pt_manual.png"}
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def fundo(n):
    v2 = C.SAI / f"{n}_fundo_limpo_v2.png"
    return C.rgba(v2 if v2.exists() else C.SAI / f"{n}_fundo_limpo.png").astype(float)


def camadas(img, B, reg):
    y0, y1, x0, x1, _ = reg
    c = img[y0:y1, x0:x1, :3]; b = B[y0:y1, x0:x1, :3]; H, W = c.shape[:2]; w = np.zeros((H, W)); s = np.zeros((H, W))
    cinza = np.ptp(b.reshape(-1, 3).mean(0)) < 6
    for i in range(H):
        for j in range(W):
            bb = b[i, j]; cc = c[i, j]
            if np.abs(cc - bb).max() < 2:
                continue
            if cinza:
                if (cc < bb).all():
                    s[i, j] = float(np.clip(1 - (cc / np.maximum(bb, 1)).mean(), 0, 1))
                else:
                    w[i, j] = float(np.clip(((cc - bb) / np.maximum(255 - bb, 1)).mean(), 0, 1))
                continue
            M = np.c_[bb, np.full(3, 255.0)]; (u, ww), *_ = np.linalg.lstsq(M, cc, rcond=None)
            ww = float(np.clip(ww, 0, 1)); w[i, j] = ww
            if ww < 0.9:
                s[i, j] = float(np.clip(1 - u / (1 - ww), 0, 1))
    return w, s


def medidas(w, s, reg):
    y0, _, x0, _, base = reg
    forte = w > 0.5; linhas = np.where(forte.any(1))[0]; cont = forte.sum(1)
    if not len(linhas):
        return None
    lb = max(i for i in range(len(cont)) if cont[i] >= 0.35 * cont.max())
    pura = (w < 0.05) & (s > 0.10)
    best = (0, 0, -1)
    for dy in range(0, 4):
        for dx in range(0, 4):
            sh = np.zeros_like(w); sh[dy:, dx:] = w[:w.shape[0] - dy, :w.shape[1] - dx]
            cor = float((sh * s).sum())
            if cor > best[2]:
                best = (dx, dy, cor)
    # alcance: distância (Chebyshev) de cada pixel de sombra pura até o pixel de letra (w > 0,5) mais próximo
    from scipy.ndimage import distance_transform_cdt
    dist = distance_transform_cdt(~forte, metric="chessboard")
    alc = dist[pura]
    return dict(topo=int(linhas.min() + y0 - base), base_medida=int(lb + y0 - base), fundo_desc=int(linhas.max() + y0 - base),
                px_letra=int(forte.sum()), peso=round(float(w.sum()), 1), px_sombra_pura=int(pura.sum()),
                sombra_media=round(float(s[pura].mean()), 3) if pura.any() else 0.0, sombra_p90=round(float(np.percentile(s[pura], 90)), 3) if pura.any() else 0.0,
                sombra_max=round(float(s.max()), 3), sombra_por_px_letra=round(float(pura.sum() / max(1, forte.sum())), 3),
                escurecimento_por_px_letra=round(float(s.sum() / max(1, forte.sum())), 3), deslocamento=[best[0], best[1]],
                alcance_max=int(alc.max()) if len(alc) else 0, alcance_medio=round(float(alc.mean()), 2) if len(alc) else 0.0,
                meio_tom_letra=round(float(((w > 0.12) & (w < 0.88)).sum() / max(1, (w > 0.12).sum())), 3))


def mapa(w, s, esc=12):
    """branco = letra (w), vermelho = sombra (s), sobre cinza neutro"""
    H, W = w.shape; m = np.full((H, W, 3), 128.0)
    m = m * (1 - s[..., None]) + np.array([220, 0, 0]) * s[..., None]
    m = m * (1 - w[..., None]) + 255 * w[..., None]
    return Image.fromarray(m.clip(0, 255).astype(np.uint8)).resize((W * esc, H * esc), Image.NEAREST)


def main():
    res = {}; tab = []
    for n in ARQS:
        B = fundo(n); pt = C.rgba(C.OUT / "candidatas/_pt_CG30x" / APROV[n]).astype(float)
        jp = C.jp(n).astype(float); en = C.en(n).astype(float)
        res[n] = {}; blocos = [rot(f"{n} — AUDITORIA de altura, base e sombra (só leitura) — PT-BR {'APROVADA' if 'APROV' in APROV[n] else 'candidata'} × JP × EN", 2900, FL.FB, 30)]
        for nome, reg in LINHAS.items():
            y0, y1, x0, x1, base = reg; r = {}
            for rot_, im in (("JP", jp), ("EN", en), ("PT", pt)):
                w, s = camadas(im, B, reg); r[rot_] = medidas(w, s, reg); r[rot_ + "_mapa"] = (w, s)
            res[n][nome] = {k: v for k, v in r.items() if not k.endswith("_mapa")}
            def ims(rotulo, im):
                return pilha([rot(f"{rotulo} — {nome} 12×", (x1 - x0) * 12), Image.fromarray(im[y0:y1, x0:x1, :3].astype(np.uint8)).resize(((x1 - x0) * 12, (y1 - y0) * 12), Image.NEAREST)], 0)
            blocos += [ims("JP ORIGINAL", jp), ims("EN ORIGINAL", en), ims("PT-BR", pt)]
            blocos.append(lado([pilha([rot(f"{k}: letra (branco) e sombra (vermelho) separadas — {nome} 6×", (x1 - x0) * 6), mapa(*r[k + "_mapa"], esc=6)], 0) for k in ("JP", "PT")], 20))
            jpm, ptm, enm = r["JP"], r["PT"], r["EN"]
            ok_alt = ptm["topo"] >= -10 and ptm["base_medida"] == jpm["base_medida"]
            ok_som = (abs(ptm["sombra_media"] - jpm["sombra_media"]) <= 0.04 and ptm["deslocamento"] == jpm["deslocamento"] and ptm["alcance_max"] <= jpm["alcance_max"])
            tab.append([n, nome, f"{ptm['topo']}…{ptm['base_medida']} (JP {jpm['topo']}…{jpm['base_medida']})", ptm["deslocamento"], jpm["deslocamento"],
                        ptm["sombra_media"], jpm["sombra_media"], enm["sombra_media"], ptm["sombra_p90"], jpm["sombra_p90"], ptm["sombra_por_px_letra"], jpm["sombra_por_px_letra"],
                        ptm["escurecimento_por_px_letra"], jpm["escurecimento_por_px_letra"], ptm["alcance_max"], jpm["alcance_max"], ptm["meio_tom_letra"], jpm["meio_tom_letra"],
                        "sim" if ok_alt else "VER", "sim" if ok_som else "VER"])
        pilha(blocos, 10).save(FL.F / f"CG30x_AUDITORIA_{n}.png")
    cab = ["arquivo", "linha", "corpo topo…base PT (JP)", "desloc. sombra PT", "desloc. JP", "sombra média PT", "JP", "EN", "sombra p90 PT", "JP",
           "px sombra/px letra PT", "JP", "escurecimento/px letra PT", "JP", "alcance máx PT", "JP", "meio-tom da letra PT", "JP", "altura/base ok", "sombra ok"]
    with open(C.OUT / "AUDITORIA_CG30x_SOMBRA.tsv", "w", newline="") as fh:
        wr = csv.writer(fh, delimiter="\t"); wr.writerow(cab); wr.writerows(tab)
    json.dump(res, open(C.TST / "auditoria_sombra.json", "w"), indent=1, ensure_ascii=False)
    for L in tab:
        print(" | ".join(str(v) for v in L))


if __name__ == "__main__":
    main()
