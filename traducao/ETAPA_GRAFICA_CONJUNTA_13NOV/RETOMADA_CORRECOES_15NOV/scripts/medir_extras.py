#!/usr/bin/env python3
"""Retomada 16/11 — diagnóstico (só leitura) dos rótulos do menu Extras nos dois discos: JP original × PT atual (v4).
Para cada rótulo, medido na textura (cobertura = alfa):
  altura (linhas com tinta ≥ 0,5; e altura das maiúsculas sem acento), espessura média do traço (tinta ÷ cruzamentos na
  faixa das maiúsculas), largura atual (colunas com tinta ≥ 0,25), largura natural (mesma fonte e corpo, sem espaçamento
  nem compressão), espaçamento e escala horizontal aplicados (lógica dos scripts extras_d1/extras_d2), compressão
  total, centro do rótulo × centro do ícone × centro do seletor amarelo (62 px, medido no PPSSPP) e folga dentro do seletor.

  medir_extras.py SAIDA.tsv
"""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import extras_d1 as e1, extras_d2 as e2  # noqa: E402

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"); N = E / "RETOMADA_CORRECOES_15NOV"
K = 8
CASOS = [
    ("D1", "JP", glob.glob(str(E / "_trabalho/png/d1/jp/*__et_icon.gim.gz.png"))[0], 32, e1.CENTROS, ["アルバム", "ミュージック", "シーンリスト", "フローチャート", "O.R.E.リスト"]),
    ("D1", "PT v4", str(N / "recursos/d1_et_icon_v4.png"), 32, e1.CENTROS, e1.ROTULOS),
    ("D2", "JP", glob.glob(str(E / "_trabalho/png/d2/jp/*__et_icon2.gim.gz.png"))[0], 35, e2.BLOCOS,
     ["着せ替え/ブロック崩し", "アルバム", "ミュージック", "シーンリスト", "フローチャート", "O.R.E.リスト", "おまけ/シナリオ"]),
    ("D2", "PT v4", str(N / "recursos/d2_et_icon2_v4.png"), 35, e2.BLOCOS, [" / ".join(r) for r in e2.ROT2]),
]


def params_pt(disco, texto):
    """espaçamento e escala horizontal que o script aplicou (mesma lógica), largura natural (px)"""
    if disco == "D1":
        w0 = e1.linha(texto).width / K
        if w0 <= e1.ALVO:
            return 0.0, 1.0, w0
        trk = max(e1.TRK_MIN, -(w0 - e1.ALVO) / (len(texto) - 1))
        esc = min(1.0, e1.ALVO / (e1.linha(texto, trk).width / K))
        return trk, esc, w0
    linhas = texto.split(" / ")
    w0 = max(e2.linha(t).width for t in linhas) / K
    if linhas[0] == "TROCA-ROUPA":                       # v4: --compacto=-0.6,44
        trk = -0.6
        esc = min(1.0, 44.0 / (max(e2.linha(t, trk).width for t in linhas) / K))
        return trk, esc, w0
    if w0 > 44.0:
        lg = max(linhas, key=lambda t: e2.linha(t).width)
        trk = max(-0.6, -(w0 - 44.0) / max(1, len(lg) - 1))
        esc = min(1.0, 44.0 / (max(e2.linha(t, trk).width for t in linhas) / K))
        return trk, esc, w0
    return 0.0, 1.0, w0


def main():
    linhas_tsv = ["disco\tversao\trotulo\taltura_total\taltura_maiusc\tespessura\tlarg_natural\tlarg_atual\tespacamento\tescala_h\tcompressao_total\t"
                  "centro_rotulo\tcentro_icone\tcentro_seletor\trot-sel\tico-sel\tfolga_esq\tfolga_dir"]
    for disco, ver, arq, y0, centros, rotulos in CASOS:
        a = np.array(Image.open(arq).convert("RGBA")).astype(float)
        al = a[..., 3] / 255
        rgb = a[..., :3]
        marrom = (rgb[..., 0] - rgb[..., 2] > 40)
        tinta = np.where(marrom, al, 0); tinta[:y0] = 0
        ico = al.copy(); ico[y0:] = 0
        for i, (c, rot) in enumerate(zip(centros, rotulos)):
            x0, x1 = int(max(0, c - 28)), int(min(a.shape[1], c + 28))
            t = tinta[:, x0:x1]
            cols = np.where(t.max(0) >= 0.25)[0]
            rows = np.where(t.max(1) >= 0.5)[0]
            if len(cols) == 0:
                continue
            lx0, lx1 = x0 + cols.min(), x0 + cols.max() + 1
            alt_tot = rows.max() + 1 - rows.min()
            # altura das maiúsculas por LINHA de texto (2 linhas no 1º e 7º do D2): faixas de linhas com tinta separadas
            soma = t.sum(1); faixas = []; dentro = False
            for y in range(t.shape[0]):
                if soma[y] > 0.05 and not dentro: ini = y; dentro = True
                if (soma[y] <= 0.05 or y == t.shape[0] - 1) and dentro: faixas.append((ini, y)); dentro = False
            alturas, esp = [], []
            for f0, f1 in faixas:
                s = soma[f0:f1]
                if s.max() < 1: continue
                corpo = np.where(s >= 0.25 * s.max())[0]
                alturas.append(corpo.max() + 1 - corpo.min())
                cruz = 0; tin = 0.0
                for y in range(f0 + corpo.min(), f0 + corpo.max() + 1):
                    lin = (t[y] >= 0.5).astype(int)
                    cruz += int(np.sum(np.diff(np.r_[0, lin]) == 1)); tin += t[y].sum()
                if cruz: esp.append(tin / cruz)
            ic = ico[:, int(max(0, c - 30)):int(min(a.shape[1], c + 30))]
            icols = np.where(ic.max(0) > 0.5)[0]
            ic_c = int(max(0, c - 30)) + (icols.min() + icols.max() + 1) / 2
            lc = (lx0 + lx1) / 2
            if ver.startswith("PT"):
                trk, esc, w0 = params_pt(disco, rot)
                comp = (lx1 - lx0) / w0
                sp = f"{trk:+.2f}"; es = f"{esc:.3f}"; cp = f"{comp:.3f}"; wn = f"{w0:.1f}"
            else:
                sp = es = cp = wn = "—"
            linhas_tsv.append("\t".join(map(str, [disco, ver, rot, alt_tot, "/".join(map(str, alturas)), "/".join(f"{v:.2f}" for v in esp), wn,
                                                  lx1 - lx0, sp, es, cp, f"{lc:.1f}", f"{ic_c:.1f}", c, f"{lc - c:+.1f}", f"{ic_c - c:+.1f}",
                                                  f"{lx0 - (c - 31):.1f}", f"{(c + 31) - lx1:.1f}"])))
    Path(sys.argv[1]).write_text("\n".join(linhas_tsv) + "\n")
    for l in linhas_tsv:
        print(l)


if __name__ == "__main__":
    main()
