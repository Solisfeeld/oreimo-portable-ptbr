#!/usr/bin/env python3
"""G-3, ajuste fino da CAND4 (pedido do Mike de 15/12/2026): o "?" do USAR? 1 px para a esquerda; nada mais muda.

- Mesmo motor e mesmos parâmetros da CAND4 (`g3_cand4_15dez.PARAM`), com a posição do "?" de 21,0 para 20,0. O deslocamento é de
  1 px inteiro, então o "?" tem exatamente a mesma rasterização (mesma fase sub-pixel, mesmos meios-tons), só uma coluna antes.
  A caixa da palavra fica com a largura mínima de 26 px da CAND4, para U-S-A-R não saírem do lugar (sem isso a centragem moveria a
  palavra inteira 1 px para a direita).
- Base = a CAND4 de cada disco, byte a byte. Só os pixels do USAR? cujo conteúdo muda (e 1 px em volta) são recompostos; a placa e a sombra dessa zona
  seguem a mesma regra (derivam da tinta), e o sangramento E5 B da zona usa a mesma fórmula, dentro do limite de 256 cores
  (`g3_cand4_15dez.sangrar_zona`). ESCOLHER, círculos e USOU!! ficam idênticos à CAND4.

  g3_cand4_ajuste_15dez.py SAIDA
"""
import hashlib
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import g3_cand4_15dez as G  # noqa: E402
import folha_lettering_v2 as FL  # noqa: E402
from e5_transparencias_07dez import verificar_a3  # noqa: E402

ROOT = G.ROOT
CAND4 = {1: G.AG / "G3_LETTERING_CAND4_15DEZ/candidatas/d1_os_icon_CAND4_N2refinada_ESCOLHER_USAR_E5B.png",
         2: G.AG / "G3_LETTERING_CAND4_15DEZ/candidatas/d2_os_icon_CAND4_N2refinada_ESCOLHER_USAR_circuloJP_E5B.png"}
MD5_CAND4 = {1: "b1e15a2f5e0984b08ea722381303343d", 2: "48738cd30bd4570868f043e522825b34"}


def param_ajuste():
    p = list(G.PARAM)
    i = p.index("--pos-usar")
    pos = p[i + 1].split(","); assert pos[-1] == "21.0", pos
    pos[-1] = "20.0"; p[i + 1] = ",".join(pos)
    return p + ["--larg-min-usar", "26"]


def main():
    sai = Path(sys.argv[1]).resolve()
    for sub in ("candidatas", "folhas", "isolados", "_tmp"):
        (sai / sub).mkdir(parents=True, exist_ok=True)
    linhas, rel = [], []
    for d in (1, 2):
        assert hashlib.md5(CAND4[d].read_bytes()).hexdigest() == MD5_CAND4[d], "CAND4 alterada"
        base = G.rgba(CAND4[d])
        bruto = sai / f"_tmp/d{d}.png"
        cmd = [G.PY, str(Path(__file__).resolve().parent / "lettering_os_icon_v3.py"), str(d), str(bruto)] + param_ajuste() + \
              (["--circulo-jp"] if d == 2 else [])
        log = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        B = G.rgba(bruto)
        faixa = np.zeros(B.shape[:2], bool)
        for cel in (2, 3):
            faixa[cel * 40 + 28:cel * 40 + 40, :45] = True
        # zona mínima: só os pixels cujo conteúdo visível ou alfa mudou, mais 1 px em volta (os transparentes vizinhos, cujo
        # sangramento depende deles); todo o resto fica byte a byte igual à CAND4
        mudou = faixa & ((B[..., 3] != base[..., 3]) | ((B != base).any(-1) & (B[..., 3] > 0)))
        zona = binary_dilation(mudou, np.ones((3, 3), bool)) & binary_dilation(faixa, np.ones((3, 3), bool))
        zona[160:] = False; zona[:80] = False
        # fora da zona, a textura gerada tem de ter os mesmos visíveis e alfa da CAND4 (sanidade do motor)
        fora_vis = bool(((B[..., 3] == base[..., 3]) | zona).all() and
                        (((B == base).all(-1)) | zona | (base[..., 3] == 0)).all())
        C = G.sangrar_zona(base, B, zona)
        cores = len(np.unique(C.reshape(-1, 4), axis=0))
        igual_fora = bool((C[~zona] == base[~zona]).all())
        vis_zona = bool((C[zona][..., 3] == B[zona][..., 3]).all() and
                        (C[zona & (B[..., 3] > 0)] == B[zona & (B[..., 3] > 0)]).all())
        dif = (C != base).any(-1); ys, xs = np.where(dif)
        _, _, _, a3_ok = verificar_a3(C, C)
        dest = sai / f"candidatas/d{d}_os_icon_CAND4b_interrogacao_1px_esq{'_circuloJP' if d == 2 else ''}_E5B.png"
        b = io.BytesIO(); Image.fromarray(C, "RGBA").save(b, format="PNG"); dest.write_bytes(b.getvalue())
        rel.append(dict(d=d, dest=dest, md5=hashlib.md5(dest.read_bytes()).hexdigest(), sha=hashlib.sha256(dest.read_bytes()).hexdigest(),
                        fora_vis=fora_vis, igual_fora=igual_fora, vis_zona=vis_zona, cores=cores, a3=a3_ok, px=int(dif.sum()),
                        caixa=(int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())) if dif.any() else None,
                        usou=bool((C[160:] == base[160:]).all()), log=log))
        vig = G.rgba(G.REF[d]["v6"])
        cand4 = [("CAND4 (15/12)", base), ("CAND4b (? 1 px à esquerda)", C)]
        geral = [("JP", G.rgba(G.REF[d]["JP"])), ("EN", G.rgba(G.REF[d]["EN"])), ("v6 vigente (E5 B)", vig),
                 ("CAND4b (? 1 px à esquerda)", C)]
        for modo, nome in (("1x", "1x_nativa"), ("zoom", "x10_sem_suavizacao"), ("bilinear", "sim2x_bilinear")):
            G.folha(sai / f"folhas/D{d}_CAND4_x_CAND4b_{nome}.png", f"D{d} os_icon — {nome.replace('_', ' ')} — CAND4 × CAND4b", cand4, modo)
            G.folha(sai / f"folhas/D{d}_JP_EN_v6_CAND4b_{nome}.png", f"D{d} os_icon — {nome.replace('_', ' ')} — JP × EN × v6 × CAND4b",
                    geral, modo)
        Image.fromarray(C, "RGBA").save(sai / f"isolados/d{d}_CAND4b_1x.png")
        Image.fromarray(C, "RGBA").resize((640, 2400), Image.NEAREST).save(sai / f"isolados/d{d}_CAND4b_10x.png")
        for rot, a, arq in (("CAND4", base, CAND4[d]), ("CAND4b", C, dest)):
            for cel in (0, 2):
                m = FL.metricas(a[cel * 40:(cel + 1) * 40])
                linhas.append([f"D{d}", str(cel), rot, str(Path(arq).relative_to(ROOT))] + [str(v) for v in m.values()])
                cab = list(m.keys())
    with open(sai / "METRICAS_CAND4b.tsv", "w", encoding="utf-8") as f:
        f.write("disco\tcelula\tversao\tarquivo\t" + "\t".join(cab) + "\n")
        for l in linhas:
            f.write("\t".join(l) + "\n")
    for f in (sai / "_tmp").iterdir(): f.unlink()
    (sai / "_tmp").rmdir()
    for r in rel:
        print(f"D{r['d']}: {r['dest'].relative_to(ROOT)}\n   md5 {r['md5']}  sha256 {r['sha']}")
        print(f"   motor: fora da zona do USAR? visíveis/alfa = CAND4: {r['fora_vis']}; textura: fora da zona = CAND4 byte a byte: {r['igual_fora']}; "
              f"USOU!! = CAND4: {r['usou']}; zona: visíveis/alfa = gerados: {r['vis_zona']}; px ≠ CAND4: {r['px']} (caixa {r['caixa']}); "
              f"cores {r['cores']}; A3 P8 idêntico: {r['a3']}")
        for l in r["log"].splitlines():
            if "cél.2" in l: print("  ", l.strip())


if __name__ == "__main__":
    main()
