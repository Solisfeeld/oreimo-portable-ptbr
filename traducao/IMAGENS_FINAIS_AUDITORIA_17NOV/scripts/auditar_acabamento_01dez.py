#!/usr/bin/env python3
"""Auditoria do acabamento (01/12) dos 90 balões do D2 sobre as saídas de acabamento_contorno_01dez — SÓ LEITURA.
Por balão: contorno intacto ≠ JP (0), anel do texto escurecido (núcleo), resíduo verde, ILHAS amarelas isoladas no branco (componente colorido
≤ 30 px com ≥ 85 % de vizinhos brancos, ausente do JP), FRESTAS entre anéis de letras (corrida vertical ≥ 3 px de pixels α < 0x60 com anel dos
dois lados a ≤ 2 px; corridas de 1–2 px = entalhes naturais), degraus/fios/faixa novos em relação à candidata anterior, ciclo GIM, cores.
Saída: IF/auditoria_acabamento_01dez/{d2.tsv,resumo.txt} (recusa sobrescrever). Uso: build/venv/bin/python auditar_acabamento_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import ultimas_d2_01dez as U  # noqa: E402
import acabamento_contorno_01dez as AC  # noqa: E402
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import auditar_residuo_verde_01dez as V  # noqa: E402
import faixa_branca_baloes_01dez as K  # noqa: E402
import fundo_bordas_baloes_01dez as F  # noqa: E402
import auditar_faixa_branca_01dez as AF  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402
A = Q.A; OUT = U.IF / "auditoria_acabamento_01dez"


def ilhas(a, jp):
    j = jp.astype(int); hb = A.cor_borda(j); cr = a[..., :3].max(-1) - a[..., :3].min(-1); dh = np.abs((A.hue(a) - hb + 180) % 360 - 180)
    cor = (cr >= 20) & (dh <= 40) & (a[..., 3] > 40) & ~(a == j).all(-1)
    branco = (a[..., :3].min(-1) >= 235) & (a[..., 3] >= 100); lab, k = ndi.label(cor, np.ones((3, 3), bool)); r = []
    for i in range(1, k + 1):
        m = lab == i
        if m.sum() <= 30 and branco[ndi.binary_dilation(m, np.ones((3, 3), bool)) & ~m].mean() >= 0.85:
            ys, xs = np.where(m); r.append((int(xs.min()), int(ys.min()), int(m.sum())))
    return r


def frestas(a):
    cr = a[..., :3].max(-1) - a[..., :3].min(-1); anel = (cr >= 40) & (a[..., 3] >= 0xa0); g = np.zeros(cr.shape, bool)
    for y in range(a.shape[0]):
        for x in range(2, a.shape[1] - 2):
            if a[y, x, 3] < 0x60 and ((anel[y, x - 1] and anel[y, x + 1]) or (anel[y, x - 1] and anel[y, x + 2] and a[y, x + 1, 3] < 0x60)):
                g[y, x] = True
    lab, k = ndi.label(g, np.ones((3, 3), bool)); r = []
    for i in range(1, k + 1):
        ys, xs = np.where(lab == i)
        if ys.max() - ys.min() + 1 >= 3:
            r.append((int(xs.min()), int(ys.min()), int(ys.max()), len(ys)))
    return r


def degr(x, texto):
    al = x[..., 3]; m = np.zeros(al.shape, bool)
    m[1:-1] = ((al[1:-1] - np.maximum(al[:-2], al[2:]) >= 8) | (np.minimum(al[:-2], al[2:]) - al[1:-1] >= 8)) & (x[1:-1, :, :3].min(-1) >= 245) & (x[1:-1, ..., 3] >= 100)
    return m & ~texto


def main():
    OUT.mkdir(exist_ok=False); fo = S.folhas((U.R / "build/extraido/disco2_jp/RES.DAT").read_bytes()); u = U.ultimas()
    L = ["balão\tcontorno≠JP\tanel_escurecido\tverde\tilhas\tfrestas(≥3)\tdegraus_novos\tfios\tfaixa_d16\tciclo_gim\tcores"]; tot = {"ilhas": [], "frestas": []}
    for n in sorted(u):
        a0 = np.array(Image.open(u[n][0]).convert("RGBA")).astype(int); p = AC.OUT / f"{n}_contorno_01dez.png"; o = np.array(Image.open(p).convert("RGBA")).astype(int)
        jp = np.array(Image.open(U.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA")); inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int)
        texto, _ = F.area_texto(n); b = AC.banda(n, jp.astype(int), inter)
        il = ilhas(o, jp); fr = frestas(o); o2, z2 = K.aplicar(n, o, inter)
        g, _ = S.encode_to_gim(p.read_bytes(), S.peek_format(S.bruto(fo[f"image_tukkomi/{n}.gim"]))); d = S.gim_rgba(g)
        r = [int((b & (o != jp).any(-1)).sum()), Q.auditar("2", n, p)["escurecidos_px"], int(V.residuos(o.astype(np.uint8), jp)[0].sum()), il, fr,
             int((degr(o, texto) & ~degr(a0, texto)).sum()), int(F.fios(o, None, (texto, inter))[0].sum()), AF.medir(o[..., 3], o2[..., 3], z2)["d16"],
             int(((d != o).any(-1) & ((o[..., 3] > 0) | (d[..., 3] > 0))).sum()), len(np.unique(o.reshape(-1, 4), axis=0))]
        if il: tot["ilhas"].append(f"{n}:{il}")
        if fr: tot["frestas"].append(f"{n}:{fr}")
        L.append("\t".join(map(str, [n] + r)))
    (OUT / "d2.tsv").write_text("\n".join(L) + "\n", encoding="utf-8")
    res = [f"balões: {len(u)}", f"ilhas: {len(tot['ilhas'])}", *tot["ilhas"], f"frestas ≥3: {len(tot['frestas'])}", *tot["frestas"]]
    (OUT / "resumo.txt").write_text("\n".join(res) + "\n", encoding="utf-8"); print("\n".join(res))
    cols = list(zip(*[l.split("\t") for l in L[1:]]))
    for i, nome in enumerate(L[0].split("\t")[1:], 1):
        if nome not in ("ilhas", "frestas(≥3)"):
            print(nome, "≠0 em", sum(1 for v in cols[i] if v not in ("0",) and not nome == "cores"), "| máx", max(int(v) for v in cols[i]))


if __name__ == "__main__":
    main()
