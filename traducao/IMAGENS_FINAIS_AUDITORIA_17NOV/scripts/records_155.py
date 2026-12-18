#!/usr/bin/env python3
"""D2 Record 155 「ひっさつわざ」 (3ª janela do menu de RPG, irmã de たたかう/ぼうぎょ = LUTAR/DEFENDER, ORN153/154) →
"GOLPE ESPECIAL" (nome do Record no texto: envpsp 2771; GLOSSARIO §2: menu de RPG em maiúsculas).

Mesmo método e mesma fonte de pixel do LUTAR/DEFENDER APROVADO em 14 px (PROPAGACAO_PEGOU_V12_17NOV/scripts/emblema_14px.py
→ RETOMADA…/scripts/emblema_d2.py, usados sem alteração: módulo de 2 px, letras 4×7, mesma sombra, moldura e transparência
do JP). Glifos que faltavam (G, O, P, S, I) desenhados no mesmo padrão 4×7 (I com 3 colunas, como o T tem 5).
Composição: "GOLPE ESPECIAL" em uma linha teria 138 px (a janela tem 88 por dentro) → 2 linhas, como o EN ("Special" /
"Move"), cada uma com a altura do kana JP (14 px, a mesma do LUTAR/DEFENDER), entrelinha de 4 px, o bloco centrado no centro
do kana (y 63,5): "GOLPE" y 48–61, "ESPECIAL" y 66–79 (o EN usa y 46–82).
  build/venv/bin/python records_155.py
"""
import contextlib, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(RC / "scripts")); sys.path.insert(0, str(ROOT / "ferramentas"))
import emblema_d2 as e  # noqa: E402

NOVOS = {"G": [".###", "#...", "#...", "#.##", "#..#", "#..#", ".###"],
         "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
         "P": ["###.", "#..#", "#..#", "###.", "#...", "#...", "#..."],
         "S": [".###", "#...", "#...", ".##.", "...#", "...#", "###."],
         "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"]}
LINHAS_TXT = ("GOLPE", "ESPECIAL")
ENTRE = 4


def emblema_2linhas(jp):
    a = np.array(jp)
    ms = [e.mascara(t) for t in LINHAS_TXT]
    h = ms[0].shape[0]; assert h == 14
    total = 2 * h + ENTRE
    y0 = int(round(63.5 - (total - 1) / 2))                       # 48
    # o kana JP do 155 vai de borda a borda: a sombra dele invade a sombra interna da moldura (x 12–19 e 108–115, y 52–77).
    # Essas colunas são verticalmente uniformes na moldura → cada uma volta à mediana das linhas limpas (y 44–50 e 78–84).
    limpas = np.r_[44:51, 78:85]
    for x in list(range(10, 20)) + list(range(108, 118)):
        ref = np.median(a[limpas, x].astype(float), 0)
        a[52:78, x] = np.round(ref).astype(np.uint8)
    a[46:84, 20:108] = (255, 255, 255, 0)                         # interior da janela (o JP é transparente aqui fora o kana)
    let = np.zeros(a.shape[:2], bool); caixas = []
    for i, m in enumerate(ms):
        w = m.shape[1]; x0 = int(round(63.5 - (w - 1) / 2)); yy = y0 + i * (h + ENTRE)
        assert x0 >= 22 and x0 + w <= 106, (LINHAS_TXT[i], x0, w)
        let[yy:yy + h, x0:x0 + w] = m; caixas.append((x0, yy, x0 + w - 1, yy + h - 1))
    # sombra = emblema_d2 (dilata 1, desce 1, σ 2,5, ×1,14), confinada ao interior
    s = cv2.dilate(let.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    s = np.clip(1.14 * cv2.GaussianBlur(np.roll(s, 1, 0), (0, 0), 2.5), 0, 1)
    s[:44] = 0; s[86:] = 0; s[:, :16] = 0; s[:, 112:] = 0
    al = a[..., 3].astype(np.float32) / 255
    preto = a[..., :3].max(-1) < 40
    novo = 1 - (1 - np.where(preto | (a[..., 3] == 0), al, 0)) * (1 - s)
    upd = (s > 0.002) & (preto | (a[..., 3] == 0))
    a[upd, :3] = 0
    a[upd, 3] = np.round(novo[upd] * 255).astype(np.uint8)
    a[a[..., 3] == 0] = (255, 255, 255, 0)
    a[let] = (255, 255, 255, 255)
    return Image.fromarray(a, "RGBA"), caixas


def main():
    e.LINHAS = 7
    e.G.update(NOVOS)
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401  (ornamentos lê o JP do Disco 2)
        import ornamentos as o
    from textura_jp import textura
    jp = textura(2, "image_ornament/ORN155.gim")
    g, caixas = emblema_2linhas(jp)
    g = e.na_paleta(g, jp)
    sai = OUT / "candidatas/d2/records"; sai.mkdir(parents=True, exist_ok=True)
    g.save(sai / "ORN155_ornament.png")
    with contextlib.redirect_stdout(io.StringIO()):
        p = o.pequeno(155, g, base=155)
    p = e.na_paleta(p, textura(2, "image_main/ORN155.gim"))
    p.save(sai / "ORN155_main.png")
    a = np.array(g).astype(int); j = np.array(jp).astype(int)
    dif = np.abs(a - j).max(-1) > 0; yy, xx = np.where(dif)
    info = dict(texto=list(LINHAS_TXT), caixas_linhas=[list(map(int, c)) for c in caixas], altura_letra_px=14, entrelinha_px=ENTRE,
                glifos_novos=NOVOS, px_diferentes_do_JP=int(dif.sum()), faixa_alterada=[int(xx.min()), int(yy.min()), int(xx.max()), int(yy.max())],
                cores=len(np.unique(a.reshape(-1, 4), axis=0)), cores_pequeno=len(np.unique(np.array(p).reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_155.json", "w"), indent=1, ensure_ascii=False)
    print({k: v for k, v in info.items() if k != "glifos_novos"})


if __name__ == "__main__":
    main()
