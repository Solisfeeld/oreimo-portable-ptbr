#!/usr/bin/env python3
"""T-8 — levantamento dos TÍTULOS efetivamente exibidos nas Dicas da Lista O.R.E., D1 e D2 (16/12/2026). Só leitura.

Estrutura (envpsp.dat JP, medida em 16/12): cabeçalho (100, N) e N entradas [palavra-chave, n, n strings de página]. O título de TODAS
as páginas de uma entrada é a palavra-chave (confirmado nas capturas reais do D1: No. 06 páginas 1–3). D1 N = 64 (tokens 2516–2730),
D2 N = 56 (tokens 2584–2773). Entradas com n = 0 (ex.: D2 "はい") não têm página de Dica.

Métricas (as mesmas da folha T-8 / E4): título desenhado com a fonte calibrada (e4_simulacao_dicas: escala 0,81, x 55, base y 56,
contorno). Ícone = image_ornament ORN da entrada, 128×128, no canto (296, 40) — posição medida por correlação nas 6 capturas reais do
D1 (16/12). Área reservada ao ícone = x ≥ 296 (com 3 px de folga para o contorno: último x livre = 292; largura disponível 238 px,
x 55–292). Saídas: largura ocupada, pixels excedentes (x além de 292), sobreposição real com a arte do ícone (px de tinta do título
sobre texels com alfa > 0) e os problemas de DESCRIÇÃO da mesma entrada (auditoria AG06, separados).
Uso: t8_levantamento_titulos_16dez.py SAIDA
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(ROOT / "ferramentas"))
import e4_simulacao_dicas as S  # noqa: E402
import envpsp  # noqa: E402

X0, YT, ESC = 55, 56.0, 0.81
ICX, ICY = 296, 40
ULT_X = 292
DISP = ULT_X - X0 + 1
AG06 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone/AUDITORIA_dicas_icone_D1_D2.tsv"
ICONES = {1: lambda no: ROOT / f"build/imagens/jp/image_ornament__ORN{no:02d}.gim.png",
          2: lambda no: ROOT / f"build/imagens/disco2/jp/image_ornament__ORN{no + 99}.gim.png"}


def entradas(disco, lingua="jp"):
    # EN: lido do envpsp.dat do EN PELO NÚMERO DA ENTRADA. A coluna "en" do envpsp.tsv está desalinhada dentro da lista O.R.E. do D1
    # (o EN tem outras contagens de páginas, e os tokens se deslocam; ex.: token 2542 = "School Trip").
    h, t = envpsp.tokenize((ROOT / f"build/extraido/disco{disco}_{lingua}/envpsp.dat").read_bytes())
    ini = {1: 2516, 2: 2584}[disco]
    assert t[ini - 1] == ("n", {1: 64, 2: 56}[disco]) and t[ini - 2] == ("n", 100), (disco, t[ini - 2:ini])
    out, i = [], ini
    for no in range(1, {1: 64, 2: 56}[disco] + 1):
        n = t[i + 1][1]
        assert t[i][0] == "s" and t[i + 1][0] == "n", (disco, lingua, no)
        out.append(dict(no=no, token=i, paginas=list(range(i + 2, i + 2 + n)), jp=t[i][1]))
        i += 2 + n
    return out


# D1: modelo ajustado (16/12) às 5 larguras REAIS medidas na entrega (máscara entrega × sem texto da sessão 4 do teste em memória):
# glifo a glifo, escala 0,82, avanço do espaço 1,8 px menor que o da PGF -> erro de −1,3 a +1,4 px nos 5 títulos. O simulador da E4
# (linha inteira a 0,81) superestimava 7–16 px no D1. D2: calibração da E4 (0,81), conferida na captura real do No. 50 (x 192 = 192).
D1_ESC, D1_ESPACO = 0.82, -1.8
INCERTEZA = 5   # px: |fim − 292| ≤ 5 = LIMÍTROFE (o modelo não foi validado fora dos 5 títulos medidos; nas descrições erra até ±4 px)


def mascara_titulo(txt, disco=2):
    im = Image.new("RGB", (480, 272), (0, 0, 0))
    if disco == 2:
        S.desenhar_texto(im, txt, X0, YT, ESC, cor=(255, 255, 255), contorno=(255, 255, 255))
        return np.asarray(im.convert("L")) > 0
    a = np.zeros((272, 480), np.float32); pen = float(X0)
    for ch in txt:
        g = S.G[ord(ch)]
        if g.w and g.h:
            px = Image.fromarray((np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w) * 17).astype(np.uint8), "L")
            w, h = max(1, round(g.w * D1_ESC)), max(1, round(g.h * D1_ESC))
            px = np.asarray(px.resize((w, h), Image.LANCZOS), np.float32)
            x, y = int(round(pen + g.left * D1_ESC)), int(round(YT - g.top * D1_ESC))
            reg = a[y:y + h, x:x + w]; np.maximum(reg, px[:reg.shape[0], :reg.shape[1]], out=reg)
        pen += g.avanco[0] / 64 * D1_ESC + (D1_ESPACO if ch == " " else 0)
    m = a > 0
    c = m.copy()   # contorno de 1 px (como no jogo/simulador)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            c |= np.roll(np.roll(m, dy, 0), dx, 1)
    return c


def main():
    sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True)
    desc = {}
    for r in csv.DictReader(open(AG06, encoding="utf-8"), delimiter="\t"):
        desc[(int(r["disco"]), int(r["token"]))] = int(r["pt_1a4_acima_lim"] or 0)
    linhas = []
    for disco in (1, 2):
        env = {int(r["token"]): r for r in csv.DictReader(open(ROOT / f"traducao/disco{disco}/sistema/envpsp.tsv", encoding="utf-8"),
                                                          delimiter="\t") if r["token"].isdigit()}
        en_por_no = {e["no"]: e["jp"] for e in entradas(disco, "en")}
        for e in entradas(disco):
            r = env[e["token"]]
            assert r["jp"] == e["jp"], (disco, e["token"])
            pt, en = r["pt"], en_por_no[e["no"]]
            linha = dict(disco=disco, no=e["no"], token=e["token"], n_paginas=len(e["paginas"]), jp=e["jp"], en=en, pt=pt)
            if pt:
                m = mascara_titulo(pt, disco)
                xs = np.where(m.any(0))[0]
                fim = int(xs.max())
                ic = Path(ICONES[disco](e["no"]))
                sob = None
                if ic.exists():
                    a = np.asarray(Image.open(ic).convert("RGBA"))[..., 3] > 0
                    A = np.zeros((272, 480), bool); A[ICY:ICY + 128, ICX:ICX + 128] = a
                    sob = int((m & A).sum())
                linha.update(fim_x=fim, classe=('INVADE' if fim > ULT_X + INCERTEZA else 'LIMITROFE' if fim >= ULT_X - INCERTEZA else 'OK'), largura_ocupada=fim - X0 + 1, largura_disponivel=DISP, excedente_px=max(0, fim - ULT_X),
                             tinta_na_area_reservada=int(m[:, ICX:].sum()), sobreposicao_arte_icone=sob, icone=ic.name if ic.exists() else "")
            linha["paginas_tokens"] = ",".join(map(str, e["paginas"]))
            linha["paginas_com_descricao_invadindo"] = sum(1 for p in e["paginas"] if desc.get((disco, p), 0) > 0)
            linha["linhas_descricao_invadindo"] = sum(desc.get((disco, p), 0) for p in e["paginas"])
            linhas.append(linha)
    campos = ["disco", "no", "token", "n_paginas", "jp", "en", "pt", "classe", "fim_x", "largura_disponivel", "largura_ocupada", "excedente_px",
              "tinta_na_area_reservada", "sobreposicao_arte_icone", "icone", "paginas_tokens", "paginas_com_descricao_invadindo",
              "linhas_descricao_invadindo"]
    with open(sai / "LEVANTAMENTO_TITULOS_DICAS_D1_D2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, campos, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(linhas)
    json.dump(linhas, open(sai / "levantamento.json", "w"), ensure_ascii=False, indent=1)
    for d in (1, 2):
        L = [l for l in linhas if l["disco"] == d]
        af = [l for l in L if l.get("classe") in ("INVADE", "LIMITROFE")]
        print(f"D{d}: maior fim_x {max(l.get('fim_x', 0) for l in L)}")
        print(f"D{d}: {len(L)} entradas; com página {sum(1 for l in L if l['n_paginas'])}; títulos além de x 292: {len(af)}; "
              f"com sobreposição real na arte: {sum(1 for l in af if (l.get('sobreposicao_arte_icone') or 0) > 0)}; "
              f"entradas com descrição invadindo: {sum(1 for l in L if l['paginas_com_descricao_invadindo'])}")
        for l in af:
            print("  ", d, l["no"], l["token"], l["pt"], "fim", l["fim_x"], "exc", l["excedente_px"], "arte", l["sobreposicao_arte_icone"])


if __name__ == "__main__":
    main()
