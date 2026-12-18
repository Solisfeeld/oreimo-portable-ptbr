#!/usr/bin/env python3
"""Ajuste fino 17/11 (pedido do Mike, item 2): confere a POSIÇÃO do "Pegou!" v12 de cada cut-in contra a v4 (a "versão do meio"
das folhas, referência de posição do Mike). Só leitura. Mesma máscara de letra (medir_png_letreiro) aplicada às duas PNGs:
meio vertical da caixa (y), base (y1), topo (y0) e centro visual horizontal (x; a v12 é mais larga, por isso compara-se o
centro, não a borda). Deslocado = |Δ meio y| > 1,5 px ou |Δ centro x| > 1,5 px.
  build/venv/bin/python conferir_posicao_vs_v4.py DISCO   → validacao/POSICAO_vs_v4_D{n}.tsv
"""
import contextlib, csv, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
disco = sys.argv[1]
with contextlib.redirect_stdout(io.StringIO()):
    if disco == "2":
        import disco2_imagens as d2
    import ornamentos as o
    arte29 = o.novo(so_base=True) if disco == "1" else None


def mascara(img, est, B):
    C = o._pm(img) / 255
    m = np.zeros((128, 128), bool)
    for y in range(60, 128):
        G, al = est["miolo_par"](y)
        Gc, _ = est["contorno_par"](y)
        fill = np.asarray(G)[None, :] + (1 - al) * B[y, :, :3]
        d_f = np.abs(C[y, :, :3] - fill).max(-1)
        d_c = np.abs(C[y, :, :3] - np.asarray(Gc)[None, :]).max(-1)
        d_b = np.abs(C[y, :, :3] - B[y, :, :3]).max(-1)
        m[y] = (d_f < d_c) & (d_f < d_b) & (d_f < 0.22)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))).astype(bool)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    return np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 6])


def med(m):
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return dict(x0=int(x0), x1=int(x1), y0=int(y0), y1=int(y1), meio_y=(y0 + y1) / 2, cvx=float(((x0 + x1) / 2 + xs.mean() + 0.5) / 2))


def main():
    medidas = json.load(open(PG / f"candidatas/medidas_d{disco}.json"))
    out = []
    for k, m in medidas.items():
        k = int(k)
        nome = f"CUT_ORN{k:02d}" if disco == "1" else f"CUT_ORN{k}"
        if disco == "1" and k == 47:
            continue                                              # exceção (oficial preservada)
        art = arte29 if (disco == "1" and k == 29) else None
        est = o.estilo_get(k, art)
        if disco == "2" and k in d2.SIM_NAO:
            base = d2.sim_nao(k, d2.SIM_NAO[k])[0]
        else:
            base = art if art is not None else o.grande(k)
        B = o._pm(base) / 255
        v4p = RC / f"recursos/pegou_v4/d{disco}/{nome}.png"       # 153/154: o pegou_v4 tem o mesmo "Pegou!" do emblema v2
        v12p = PG / "candidatas" / (f"D2/_sem_emblema/{nome}.png" if (disco == "2" and k in (153, 154)) else m["arquivo"])
        a, b = med(mascara(Image.open(v4p).convert("RGBA"), est, B)), med(mascara(Image.open(v12p).convert("RGBA"), est, B))
        jp = m["jp"]
        dy, dx = b["meio_y"] - a["meio_y"], b["cvx"] - a["cvx"]
        desl = abs(dy) > 1.5 or abs(dx) > 1.5
        out.append(dict(disco=disco, recurso=nome, v4_y=f"{a['y0']}–{a['y1']}", v12_y=f"{b['y0']}–{b['y1']}", jp_get_y=f"{jp['y0']}–{jp['y1']}",
                        d_meio_y=round(dy, 2), d_base_y=b["y1"] - a["y1"], v4_cx=round(a["cvx"], 2), v12_cx=round(b["cvx"], 2), d_centro_x=round(dx, 2),
                        situacao="DESLOCADO" if desl else "na posição da v4"))
    with open(PG / f"validacao/POSICAO_vs_v4_D{disco}.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t"); w.writeheader(); w.writerows(out)
    dys = [r["d_meio_y"] for r in out]; dxs = [r["d_centro_x"] for r in out]
    print(f"D{disco}: {len(out)} cut-ins | Δ meio y {min(dys):+.1f}…{max(dys):+.1f} | Δ centro x {min(dxs):+.2f}…{max(dxs):+.2f} | "
          f"deslocados: {[r['recurso'] for r in out if r['situacao'] == 'DESLOCADO']}")


if __name__ == "__main__":
    main()
