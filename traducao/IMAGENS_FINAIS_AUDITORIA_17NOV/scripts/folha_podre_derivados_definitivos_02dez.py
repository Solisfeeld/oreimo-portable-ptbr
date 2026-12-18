#!/usr/bin/env python3
"""Folhas (02/12): ORN149 PODRE — derivados DEFINITIVOS (matriz podre_R_retoque_02dez). Só leitura das imagens.
  A  JP × EN × PT definitivo: ícone, pequeno e cut-in em 1×/3×/6×
  B  integração do "Pegou!": cut aprovado (sobre o ícone antigo) × matriz × cut definitivo, detalhes 12×/24×
  C  "Pegou!" isolado (camada recuperada) sobre xadrez, preto e branco: contorno e sombra semitransparentes
  D  derivados anteriores (variante E, histórico) × rascunho da 1ª geração × definitivos, com mapas de diferença
  build/venv/bin/python folha_podre_derivados_definitivos_02dez.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/d2/records"
B = R / "build/imagens/disco2"; O = C / "podre_derivados_definitivos_02dez"; H = C / "_HISTORICO_podre_derivados_variante_E_02dez"
RA = C / "_RASCUNHO_podre_derivados_definitivos_02dez_residuo_fundo_antigo"
LOTE = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
CUT_APROVADO = LOTE / "lote_final_c_30nov/D2/CUT_ORN149.png"; ANTIGO = C / "ORN149_ornament.png"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FUNDO = (70, 70, 70)


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def cel(img, esc, caixa=None, fundo="xadrez", grade=True):
    """img: caminho ou array RGBA; fundo 'xadrez' | (r,g,b) | None (já RGB)."""
    a = rgba(img) if isinstance(img, Path) else img.astype(float)
    if caixa:
        x0, y0, x1, y1 = caixa; a = a[y0:y1, x0:x1]
    a = np.kron(a, np.ones((esc, esc, 1)))
    if a.shape[2] == 4:
        h, w = a.shape[:2]
        if fundo == "xadrez":
            yy, xx = np.mgrid[:h, :w]; q = max(4, min(8, esc * 2))
            bg = np.where(((yy // q) + (xx // q)) % 2, 196, 232)[..., None].repeat(3, -1).astype(float)
        else:
            bg = np.broadcast_to(np.array(fundo, float), (h, w, 3))
        al = a[..., 3:] / 255; a = a[..., :3] * al + bg * (1 - al)
    if grade and esc >= 12:
        a[::esc] *= 0.86; a[:, ::esc] *= 0.86
    return Image.fromarray(np.clip(np.round(a), 0, 255).astype(np.uint8))


def folha(colunas, linhas, titulo, saida, notas=()):
    """colunas = [rótulo]; linhas = [(rótulo, [Image por coluna])]"""
    larg = [max(l[1][j].width for l in linhas) for j in range(len(colunas))]
    alt = [max(c.height for c in l[1]) for l in linhas]
    M = 14; LR = 190; topo = 40 + 22 * len(notas) + 26
    W = LR + sum(larg) + M * (len(colunas) + 1); Ht = topo + sum(alt) + M * (len(linhas) + 1)
    out = Image.new("RGB", (W, Ht), FUNDO); d = ImageDraw.Draw(out); d.text((M, 10), titulo, font=FT, fill=(255, 255, 255))
    for i, n in enumerate(notas):
        d.text((M, 36 + 22 * i), n, font=FS, fill=(200, 200, 200))
    x = LR + M
    for j, rot in enumerate(colunas):
        d.text((x, topo - 24), rot, font=FT, fill=(255, 230, 120)); x += larg[j] + M
    y = topo + M
    for i, (rot, imgs) in enumerate(linhas):
        for k, parte in enumerate(rot.split("\n")):
            d.text((M, y + 4 + 17 * k), parte, font=FS, fill=(220, 220, 220))
        x = LR + M
        for j, im in enumerate(imgs):
            out.paste(im, (x, y)); x += larg[j] + M
        y += alt[i] + M
    if saida.exists():
        saida.chmod(0o644)
    out.save(saida); saida.chmod(0o444); print(saida, out.size)


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def mapa(a, b, ganho=4.0):
    """|a − b| (pré-mult., máx. dos canais) em calor sobre a matriz esmaecida; 0 = cinza escuro."""
    d = np.abs(pm(a) - pm(b)).max(-1); t = np.clip(d * ganho / 255, 0, 1)
    base = pm(rgba(O / "ORN149_ornament.png"))[..., :3] if a.shape[:2] == (128, 128) else np.zeros(a.shape[:2] + (3,))
    base = 30 + 0.18 * base
    cor = np.stack([np.clip(t * 3, 0, 1) * 255, np.clip(t * 3 - 1, 0, 1) * 255, np.clip(t * 3 - 2, 0, 1) * 255], -1)
    out = np.where((d > 0)[..., None], np.maximum(cor, 60 * (d > 0)[..., None] * np.array([1, 0, 0])), base)
    return np.dstack([out, np.full(d.shape, 255.0)])


def main():
    S = IF / "folhas"
    ref = lambda lg: {"o": B / f"{lg}/image_ornament__ORN149.gim.png", "m": B / f"{lg}/image_main__ORN149.gim.png",
                      "c": B / f"{lg}/image_cutin__CUT_ORN149.gim.png"}
    pt = {"o": O / "ORN149_ornament.png", "m": O / "ORN149_main.png", "c": O / "CUT_ORN149.png"}
    cols = [ref("jp"), ref("en"), pt]
    # ---- A
    lin = []
    for nome, k in (("ícone 128×128", "o"), ("pequeno 64×48", "m"), ("cut-in 128×128", "c")):
        for e in (1, 3, 6):
            lin.append((f"{nome}\n{e}×", [cel(c[k], e) for c in cols]))
    folha(["JP", "EN", "PT definitivo"], lin, "ORN149 PODRE — derivados definitivos (matriz podre_R_retoque_02dez) — JP × EN × PT",
          S / "ORN149_PODRE_definitivos_A_JP_EN_PT_02dez.png",
          ["Fundo xadrez = transparência. Ícone PT = cópia byte a byte da matriz. Pequeno = redução da matriz pelo método dos Records (base EN).",
           "Cut-in = 'Pegou!' do cut aprovado (lote_final_c_30nov) recomposto sobre a matriz."])
    # ---- B
    cA, ant, mz, cN = CUT_APROVADO, ANTIGO, O / "ORN149_ornament.png", O / "CUT_ORN149.png"
    det = [("Pegou — P e 12×", (0, 76, 44, 128), 12), ("Pegou — g o 12×", (40, 76, 84, 128), 12), ("Pegou — u ! 12×", (84, 76, 128, 128), 12),
           ("borda sup. P-e-g\n(vórtice) 24×", (36, 78, 60, 96), 24), ("sombra sob o P\n24×", (0, 108, 20, 128), 24),
           ("contraforma do u\ne sombra do ! 24×", (96, 96, 120, 116), 24), ("PODRE no cut-in 12×", (50, 0, 128, 72), 12)]
    lin = [(r, [cel(p, e, cx) for p in (ant, cA, mz, cN)]) for r, cx, e in det]
    folha(["ícone antigo (sob o cut aprovado)", "cut-in aprovado (lote_final_c)", "matriz definitiva", "cut-in definitivo"], lin,
          "ORN149 — integração do 'Pegou!' com a arte definitiva (detalhes 12×/24×)", S / "ORN149_PODRE_definitivos_B_detalhes_02dez.png",
          ["Vermelho nas contraformas do 'Pegou!' e sob a sombra = vórtice/brilho da MATRIZ (aparece porque ali o Pegou é vazado ou translúcido).",
           "Contorno branco (255,254,254) e sombra cinza (129,127,126) do cut aprovado; letras opacas byte a byte do cut aprovado."])
    # ---- C
    pg = O / "pegou_isolado.png"
    lin = [("3× inteiro", [cel(pg, 3, fundo=f) for f in ("xadrez", (0, 0, 0), (255, 255, 255))]),
           ("6× faixa do Pegou", [cel(pg, 6, (0, 72, 128, 128), fundo=f) for f in ("xadrez", (0, 0, 0), (255, 255, 255))]),
           ("12× P e (contorno\ne sombra)", [cel(pg, 12, (0, 76, 44, 128), fundo=f) for f in ("xadrez", (0, 0, 0), (255, 255, 255))]),
           ("24× u ! (sombra)", [cel(pg, 24, (98, 96, 128, 128), fundo=f) for f in ("xadrez", (0, 0, 0), (255, 255, 255))])]
    folha(["sobre xadrez", "sobre preto", "sobre branco"], lin, "ORN149 — 'Pegou!' isolado (camada pré-multiplicada usada no cut-in definitivo)",
          S / "ORN149_PODRE_definitivos_C_pegou_isolado_02dez.png",
          ["Sobre preto aparece o contorno branco; sobre branco aparece a sombra cinza deslocada (2,2). Nenhuma cor do fundo antigo na camada."])
    # ---- D
    ic_h, pq_h, ct_h = rgba(H / "ORN149_ornament.png"), rgba(H / "ORN149_main.png"), rgba(H / "CUT_ORN149.png")
    ic_n, pq_n, ct_n = rgba(pt["o"]), rgba(pt["m"]), rgba(pt["c"]); ct_r = rgba(RA / "CUT_ORN149.png")
    vazio = lambda w, h: np.dstack([np.full((h, w, 3), 70.0), np.full((h, w), 255.0)])
    lin = [("ícone 3×", [cel(ic_h, 3), cel(vazio(128, 128), 3), cel(ic_n, 3), cel(mapa(ic_h, ic_n), 3), cel(vazio(128, 128), 3)]),
           ("pequeno 6×", [cel(pq_h, 6), cel(vazio(64, 48), 6), cel(pq_n, 6), cel(mapa(pq_h, pq_n), 6), cel(vazio(64, 48), 6)]),
           ("cut-in 3×", [cel(ct_h, 3), cel(ct_r, 3), cel(ct_n, 3), cel(mapa(ct_h, ct_n), 3), cel(mapa(ct_r, ct_n), 3)]),
           ("cut-in 12×\nborda sup. do Pegou", [cel(x, 12, (36, 76, 72, 100)) for x in (ct_h, ct_r, ct_n)] +
            [cel(mapa(ct_h, ct_n), 12, (36, 76, 72, 100)), cel(mapa(ct_r, ct_n), 12, (36, 76, 72, 100))])]
    folha(["anterior (variante E, histórico)", "rascunho 1ª geração (só cut)", "DEFINITIVO", "mapa anterior × definitivo", "mapa rascunho × definitivo"],
          lin, "ORN149 — derivados anteriores × definitivos (mapas: |dif| pré-mult., ganho 4; preto→vermelho→amarelo→branco)",
          S / "ORN149_PODRE_definitivos_D_anteriores_02dez.png",
          ["Anterior = derivados da variante E (sem as letras v1, P_haste e R_retoque). Rascunho = 1ª geração de hoje: pontos vermelhos do vórtice antigo",
           "acima do 'Pegou!' (limite do alfa sem tolerância ao ruído). O mapa rascunho × definitivo mostra exatamente esses px."])


if __name__ == "__main__":
    main()
