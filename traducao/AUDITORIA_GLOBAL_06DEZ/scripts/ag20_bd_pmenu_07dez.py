#!/usr/bin/env python3
"""AG20 (07/12/2026, noite) — bd_pmenu, rótulo "Personagens" no estado NORMAL (vazado) cortado ("ersonagen").

Reabertura autorizada pelo Mike (item 2), só deste rótulo. Causa (medida): no estado normal a palavra é vazada na mancha
branca, e as letras só aparecem onde há mancha. A palavra v3 (Anton 16, espaçamento +1,1, negrito 0,40, aprovada em 16/11)
tem 95 px (x 14–108 da célula), e a mancha só tem ~80 px úteis na altura do texto (x 18/22–100/104). A haste do P e o s
ficam fora da mancha. O jogo exibe a célula inteira; não há recorte por coordenada (casamento textura × captura s38).

Candidata: a PALAVRA fica idêntica à v3 (mesma máscara do gerador pmenu_v3.palavra, mesma posição, corpo, espaçamento,
negrito e antisserrilhado). Só a MANCHA BRANCA desse rótulo fica mais comprida: a pincelada é cortada no meio e as duas
pontas (bordas originais do JP, intactas) se afastam L/R px; o vão é preenchido repetindo colunas do miolo da própria
pincelada (bordas de cima e de baixo irregulares, como no original). Os respingos soltos ficam onde estão. Resultado: a
palavra inteira dentro da mancha, com ≥ MARGEM px de folga. As outras 9 células ficam idênticas byte a byte. Os texels
transparentes da célula seguem a regra E5 (RGB branco = cor do JP).

Saídas (AG/AG20_bd_pmenu_07dez/candidata/): d{1,2}_bd_pmenu_AG20_sobre_E5.png (base = versão E5 que está nas ISOs
experimentais) e d{1,2}_bd_pmenu_AG20_sobre_v3.png (base = v3 do manifesto 22NOV_ap), MEDIDAS_AG20.txt.
Rodar com build/venv/bin/python (OpenCV)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(RC / "scripts")); sys.path.insert(0, str(ROOT / "ferramentas"))
import pmenu_v3 as P  # noqa: E402

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
OUT = AG / "AG20_bd_pmenu_07dez/candidata"
BASES = {
    (1, "v3"): RC / "recursos/d1_bd_pmenu_v3.png",
    (2, "v3"): RC / "recursos/d2_bd_pmenu_v3.png",
    (1, "E5"): AG / "CANDIDATAS_D1_07DEZ/candidatas_sobre_manifesto/D1__image_block__game_sharing__bd_pmenu.gim__CANDIDATA_A_sobre_manifesto.png",
    (2, "E5"): AG / "E5_TRANSPARENCIAS_07DEZ/candidatas/D2__image_block__game_sharing__bd_pmenu.gim__CANDIDATA_B.png",
}
LIN, Y0, X0, CW, CH = 1, 56, 0, 128, 56     # célula: linha 1 (Personagens), coluna 0 (estado normal)
MARGEM = 1                                   # folga mínima (px) de mancha opaca em volta de cada letra
CORTE = 61                                   # coluna onde a pincelada é cortada (centro da palavra: 61,5)
log = []


def p(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)


def mascara_palavra():
    corpo, esp, neg = P.PARAM["Personagens"]
    return P.palavra((CW, CH), "anton", corpo, "Personagens", 33 + P.DESCE.get("Personagens", 0), 61.5, esp, neg) / 255.0


def interior(alpha):
    """pixels dentro da silhueta da mancha (furos das letras preenchidos)."""
    fora = (alpha <= 128).astype(np.uint8)
    h, w = fora.shape
    pad = np.pad(fora, 1, constant_values=1)
    mask = np.zeros((h + 4, w + 4), np.uint8)
    cv2.floodFill(pad, mask, (0, 0), 2)
    exterior = pad[1:-1, 1:-1] == 2
    return ~exterior


def mancha_sem_letras(cel, m):
    """alfa da mancha antes do vazado: dentro da silhueta, 255; fora, o alfa da borda."""
    a = cel[..., 3].astype(float)
    dentro = interior(cel[..., 3])
    pl = a.copy()
    pl[dentro & (m > 0)] = 255.0
    return pl, dentro


def componentes(alpha):
    n, lab, st, _ = cv2.connectedComponentsWithStats((alpha > 0).astype(np.uint8), 8)
    princ = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    return lab == princ


def esticar(pl, princ, L, R):
    """corta a pincelada principal na coluna CORTE e afasta as pontas L (esq.) e R (dir.) px; o vão recebe colunas do miolo."""
    h, w = pl.shape
    base = np.where(princ, pl, 0.0)
    novo = np.zeros_like(base)
    esq = base[:, :CORTE + 1]; dirr = base[:, CORTE + 1:]
    novo[:, max(0, -L):CORTE + 1 - L] = esq[:, max(0, L):] if L > 0 else esq     # ponta esquerda deslocada
    novo[:, CORTE + 1 + R:] = dirr[:, :w - (CORTE + 1 + R)]                         # ponta direita deslocada
    gap = L + R
    if gap:
        miolo = base[:, CORTE + 1 - gap:CORTE + 1]           # repete o trecho do miolo imediatamente à esquerda do corte
        novo[:, CORTE + 1 - L:CORTE + 1 + R] = miolo
    respingos = np.where(~princ, pl, 0.0)
    return np.maximum(novo, respingos)


def gerar(disco, base_nome):
    B = np.array(Image.open(BASES[(disco, base_nome)]).convert("RGBA"))
    cel = B[Y0:Y0 + CH, X0:X0 + CW].astype(float)
    m = mascara_palavra()
    pl, dentro = mancha_sem_letras(cel, m)
    # conferência: a mancha sem letras × (1 − m) reproduz a célula atual?
    rep = np.round(pl * (1 - m)).clip(0, 255)
    dif = np.abs(rep - cel[..., 3])
    p(f"D{disco} base {base_nome}: reprodução do vazado atual (alfa = mancha × (1 − letra)): máx {dif.max():.0f}, "
      f"px com |dif| > 8: {int((dif > 8).sum())}")
    princ = componentes(np.where(dentro, 255, cel[..., 3]))
    letra = cv2.dilate((m >= 0.5).astype(np.uint8), np.ones((2 * MARGEM + 1, 2 * MARGEM + 1), np.uint8)) > 0
    p(f"   palavra x {np.nonzero(letra.any(0))[0][[0, -1]]}, px de letra (com folga {MARGEM}) sem mancha opaca hoje: "
      f"{int((letra & (pl < 250)).sum())}")
    melhor = None
    for L in range(0, 16):
        for R in range(0, 16):
            pn = esticar(pl, princ, L, R)
            fal = int((letra & (pn < 250)).sum())
            if fal == 0 and (melhor is None or L + R < melhor[0]):
                melhor = (L + R, L, R)
    assert melhor, "nenhum L/R ≤ 15 cobre a palavra"
    _, L, R = melhor
    pn = esticar(pl, princ, L, R)
    xs = np.nonzero((pn > 128).any(0))[0]
    p(f"   extensão mínima: L={L} px, R={R} px → mancha x {xs[0]}–{xs[-1]} (antes {np.nonzero((pl > 128).any(0))[0][[0, -1]]})")
    a_novo = np.round(pn * (1 - m)).clip(0, 255)
    rgb_mancha = cel[..., :3][cel[..., 3] > 0]
    p(f"   RGB da mancha atual: {np.unique(rgb_mancha.astype(int), axis=0).shape[0]} cores; branco puro em "
      f"{(rgb_mancha.min(1) >= 250).mean():.3f} dos px")
    # cor de cada pixel novo = cor do pixel-fonte deslocado (preserva os tons das bordas)
    src = np.zeros((CH, CW, 3)); src[:] = 255.0
    esq_rgb = cel[..., :3][:, :CORTE + 1]; dir_rgb = cel[..., :3][:, CORTE + 1:]
    src[:, :CORTE + 1 - L] = esq_rgb[:, L:]
    src[:, CORTE + 1 + R:] = dir_rgb[:, :CW - (CORTE + 1 + R)]
    if L + R:
        src[:, CORTE + 1 - L:CORTE + 1 + R] = cel[..., :3][:, CORTE + 1 - (L + R):CORTE + 1]
    # onde a fonte deslocada era furo/transparente mas o pixel novo é mancha: branco (a cor da mancha)
    fonte_a = np.zeros((CH, CW)); fonte_a[:, :CORTE + 1 - L] = cel[..., 3][:, L:CORTE + 1]
    fonte_a[:, CORTE + 1 + R:] = cel[..., 3][:, CORTE + 1:CW - R]
    if L + R:
        fonte_a[:, CORTE + 1 - L:CORTE + 1 + R] = cel[..., 3][:, CORTE + 1 - (L + R):CORTE + 1]
    src[fonte_a < 250] = 255.0
    # pixel mantido = onde a mancha não muda (miolo e respingos): byte a byte o da base (letras e bordas originais)
    manter = np.abs(pn - pl) < 0.5
    pal = np.unique(B.reshape(-1, 4), axis=0).astype(int)
    pal_vis = pal[pal[:, 3] > 0]
    transp = cel[cel[..., 3] == 0].astype(int)
    vals, cont = np.unique(transp, axis=0, return_counts=True)
    cor_transp = vals[cont.argmax()]
    p(f"   cor dos texels transparentes da base nesta célula (a mais comum): {tuple(cor_transp)}")
    out = B.copy()
    C = out[Y0:Y0 + CH, X0:X0 + CW].astype(int)
    erro_max = 0.0
    for y in range(CH):
        for x in range(CW):
            if manter[y, x]:
                continue
            a = int(a_novo[y, x])
            if a == 0:
                C[y, x] = C[y, x] if cel[y, x, 3] == 0 else cor_transp
                continue
            alvo = np.array([*src[y, x], a])
            d = 4 * (pal_vis[:, 3] - a) ** 2 + ((pal_vis[:, :3] - alvo[:3]) ** 2).sum(1)
            k = int(d.argmin()); erro_max = max(erro_max, float(np.sqrt(d[k])))
            C[y, x] = pal_vis[k]
    out[Y0:Y0 + CH, X0:X0 + CW] = C.astype(np.uint8)
    p(f"   pixels mantidos da base: {int(manter.sum())}; recalculados: {int((~manter).sum())}; quantização (paleta da base, "
      f"{len(pal)} cores, só entradas visíveis para px visíveis): erro máx {erro_max:.1f}; cores no resultado "
      f"{len(np.unique(out.reshape(-1, 4), axis=0))}")
    # conferências
    outras = np.ones(B.shape[:2], bool); outras[Y0:Y0 + CH, X0:X0 + CW] = False
    p(f"   fora da célula: {int((out[outras] != B[outras]).any(-1).sum())} px diferentes (tem de ser 0)")
    vis = out[Y0:Y0 + CH, X0:X0 + CW, 3] > 0
    p(f"   px de letra (m ≥ 0,5) agora vazados dentro de mancha opaca: {int(((m >= 0.5) & (pn >= 250)).sum())}/{int((m >= 0.5).sum())}")
    nt = (out[Y0:Y0 + CH, X0:X0 + CW, 3] == 0) & (out[Y0:Y0 + CH, X0:X0 + CW, :3].min(-1) < 255)
    nt0 = (B[Y0:Y0 + CH, X0:X0 + CW, 3] == 0) & (B[Y0:Y0 + CH, X0:X0 + CW, :3].min(-1) < 255)
    p(f"   texels alfa 0 com RGB ≠ branco: {int(nt.sum())} (base: {int(nt0.sum())})")
    mud = (out[Y0:Y0 + CH, X0:X0 + CW] != B[Y0:Y0 + CH, X0:X0 + CW]).any(-1)
    p(f"   px alterados na célula: {int(mud.sum())} (de {CW * CH}); visíveis alterados: {int((mud & vis).sum())}")
    return out, (L, R)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for disco in (1, 2):
        for b in ("v3", "E5"):
            out, lr = gerar(disco, b)
            f = OUT / f"d{disco}_bd_pmenu_AG20_sobre_{b}.png"
            Image.fromarray(out, "RGBA").save(f)
            p(f"   → {f.relative_to(ROOT)}")
    (OUT / "MEDIDAS_AG20.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
