#!/usr/bin/env python3
"""CANDIDATA CORRIGIDA (20/11) de image_block/title/bd_thelp01.gim (Block Kuzushi, instruções) — fonte PT-BR = fonte do EN do D2.
Nada é integrado: grava só candidatas/d1/bd_thelp01.gim.png e candidatas/d2/bd_thelp01.gim.png (iguais: a textura JP é a mesma nos
dois discos, md5 4efdea23…) e guarda a PT-BR anterior em candidatas/_HISTORICO_BLOCO/.

Método
  * base = textura JP original (pixels intactos fora das áreas de texto); áreas de texto [12:62,150:480] e [66:262,150:480]
    zeradas para o fundo uniforme do JP (0,0,0,191) — nessas áreas o JP só tem texto (ícones, bola e barra ficam em x < 150);
  * glifos = pixels RGBA EXATOS do EN do D2, cada um tirado de um exemplar escolhido à mão (ATLAS: linha de base e colunas; os
    exemplares que encostam em vizinhos têm os pixels do vizinho excluídos explicitamente); "START" e "○" entram inteiros (palavra
    idêntica ao EN, com o kerning do EN);
  * 10 caracteres ausentes no EN (b f j q x z á ã ç ?) montados SÓ com pixels/tons do EN: b = haste do h + corpo do p; q = corpo do d +
    haste do d descendo; f = gancho (base do t, invertida) + barra e haste do t; j = pingo e haste do i + cauda do g; x = linhas do v
    (cima) + as mesmas invertidas (baixo); z = barras do "e" + diagonal com o par de tons da diagonal do v; ? = arco do 3 + haste e
    ponto do !; á/ã = a do EN + acento/til desenhado acima (linhas −9/−8, uma linha vazia antes do corpo); ç = c do EN + cedilha
    (+1…+3). O corpo da letra base não muda;
  * espaçamento: 1 coluna vazia entre núcleos (tinta > 90) de letras, 6 entre palavras (medianas do EN); onde o antisserrilhado de
    duas letras cai na mesma coluna fica o pixel mais claro (como no EN);
  * posições (medidas no EN do D2): comandos — coluna esquerda x 160, direita x 261, bases 25/41/57; itens — x 161, bases 85 + 24k;
  * paleta ≤ 256 cores (P8 do JP) com os pixels do texto fixos (cores exatas do EN).
  build/venv/bin/python bloco_pt_fonte_en.py
"""
import hashlib, json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import et_bg_camadas as CAM  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; T = OUT / "candidatas/_testes_BLOCO"; HIST = OUT / "candidatas/_HISTORICO_BLOCO"
FUNDO = np.array([0, 0, 0, 191]); CIMA, BAIXO = 10, 3          # recorte: linhas base−10 … base+3
VAO_LETRA, VAO_PALAVRA = 1, 6
LIM = 90                                                        # tinta do "núcleo" (mesmo critério da auditoria)

# char: (linha de base no EN, x0, x1, excluir(x, linha_rel) -> True para pixels do vizinho)
ATLAS = {
    "D": (25, 160, 168, None), "M": (25, 261, 271, None), "B": (41, 178, 185, None), "L": (41, 261, 268, None),
    "S": (157, 207, 214, None), "U": (157, 259, 266, None), "P": (133, 161, 168, None), "G": (57, 293, 301, None),
    "T": (57, 168, 175, lambda x, r: r > -8 and x > 173),           # "START": o pé do A entra em x 174–175
    "A": (57, 174, 183, lambda x, r: r == -8 and x < 176),          # barra do T em x 174–175 na linha −8
    "R": (57, 185, 192, lambda x, r: r == -8 and x == 192),         # ponta da barra do 2º T
    "a": (205, 170, 176, None), "c": (109, 285, 291, None), "d": (25, 314, 320, None), "e": (205, 235, 241, None),
    "g": (253, 222, 227, None), "h": (41, 299, 305, None), "i": (205, 218, 219, None), "l": (41, 328, 329, None),
    "m": (133, 239, 248, None), "n": (253, 214, 220, None), "o": (133, 231, 237, None), "p": (85, 211, 217, None),
    "r": (133, 301, 306, None), "s": (157, 246, 252, None), "t": (85, 178, 183, None), "u": (41, 276, 282, None),
    "v": (25, 280, 286, None), "!": (85, 219, 220, None), "3": (253, 289, 296, None), "○": (41, 161, 171, None),
    "START": (57, 160, 199, None),
}
COMANDOS = [("Direcionais", "Mover a raquete"), ("Botão ○", "Lançar a bola"), ("Botão START", "Pausar o jogo")]
ITENS = ["Ganha uma raquete extra!", "A bola atravessa os blocos!", "A raquete fica mais comprida!", "A raquete fica mais rápida!?",
         "A bola gruda na raquete!", "A bola se divide!", "A bola fica mais rápida!?", "Uma barreira impede a bola de cair 3 vezes!"]
X_ESQ, X_DIR, BASES_CMD, X_ITEM, BASE_ITEM, PASSO_ITEM = 160, 261, (25, 41, 57), 161, 85, 24
X_MAX = 479                                                     # x ≥ 480 é transparente na textura


def lum_de(p):
    p = p.astype(float); return p[..., :3].mean(-1) * p[..., 3] / 255


class Glifo:
    """pix: (14, w, 4) RGBA; m: máscara de pixels da letra; linha k do recorte = linha de base + (k − CIMA)"""
    def __init__(self, pix, m, caixa=None):
        self.pix, self.m = pix, m
        nuc = ((lum_de(pix) > LIM) & m).any(0); cols = np.where(nuc)[0]
        self.caixa = caixa or (int(cols[0]), int(cols[-1]))

    @staticmethod
    def vazio(w):
        return Glifo.__new__(Glifo)._init_vazio(w)

    def _init_vazio(self, w):
        self.pix = np.zeros((CIMA + BAIXO + 1, w, 4), int); self.m = np.zeros((CIMA + BAIXO + 1, w), bool); self.caixa = None; return self

    def put(self, r, c, px):
        self.pix[r + CIMA, c] = px; self.m[r + CIMA, c] = True

    def fechar(self, caixa=None):
        nuc = ((lum_de(self.pix) > LIM) & self.m).any(0); cols = np.where(nuc)[0]
        self.caixa = caixa or (int(cols[0]), int(cols[-1])); return self


def extrair(en):
    G = {}
    for c, (base, x0, x1, excl) in ATLAS.items():
        pix = en[base - CIMA:base + BAIXO + 1, x0:x1 + 1].copy(); m = ~(pix == FUNDO).all(-1)
        if excl:
            for k in range(pix.shape[0]):
                for x in range(x0, x1 + 1):
                    if excl(x, k - CIMA):
                        m[k, x - x0] = False
        pix[~m] = 0; G[c] = Glifo(pix, m)
    return G


def tons(en, G):
    """tons disponíveis (pixels de letra do EN), por luminância"""
    todos = np.unique(np.vstack([g.pix[g.m] for g in G.values()]), axis=0)
    L = lum_de(todos)
    def tom(alvo):
        return todos[int(np.argmin(np.abs(L - alvo)))].copy()
    return tom, todos


def linha(g, r):
    return g.pix[r + CIMA], g.m[r + CIMA]


def novos(G, tom):
    N = {}
    col_haste = lambda g, r: int(np.where((lum_de(g.pix[r + CIMA]) > LIM) & g.m[r + CIMA])[0][0])
    # b = corpo do p (−6…0) + ascendente do h (−8, −7) alinhada pela haste esquerda
    p, h = G["p"], G["h"]; b = Glifo.vazio(p.pix.shape[1]); dx = col_haste(p, -3) - col_haste(h, -3)
    for r in range(-6, 1):
        for c in range(p.pix.shape[1]):
            if p.m[r + CIMA, c]:
                b.put(r, c, p.pix[r + CIMA, c])
    for r in (-8, -7):
        for c in range(h.pix.shape[1]):
            if h.m[r + CIMA, c] and 0 <= c + dx < b.pix.shape[1]:
                b.put(r, c + dx, h.pix[r + CIMA, c])
    N["b"] = b.fechar()
    # q = corpo do d (−6…0) + haste do d (pixels da linha −7) em +1…+3
    d = G["d"]; q = Glifo.vazio(d.pix.shape[1])
    for r in range(-6, 1):
        for c in range(d.pix.shape[1]):
            if d.m[r + CIMA, c]:
                q.put(r, c, d.pix[r + CIMA, c])
    for r in (1, 2, 3):
        for c in range(d.pix.shape[1]):
            if d.m[-7 + CIMA, c]:
                q.put(r, c, d.pix[-7 + CIMA, c])
    N["q"] = q.fechar()
    # f = gancho (linha 0 do t) em −8, haste do t em −7, barra do t em −6, haste do t em −5…0
    t = G["t"]; f = Glifo.vazio(t.pix.shape[1]); ht = col_haste(t, -4)
    haste = {c: t.pix[-4 + CIMA, c] for c in range(t.pix.shape[1]) if t.m[-4 + CIMA, c]}
    for c in range(t.pix.shape[1]):
        if t.m[0 + CIMA, c]:
            f.put(-8, c, t.pix[0 + CIMA, c])
        if t.m[-6 + CIMA, c]:
            f.put(-6, c, t.pix[-6 + CIMA, c])
    for r in (-7, -5, -4, -3, -2, -1, 0):
        for c, px in haste.items():
            f.put(r, c, px)
    N["f"] = f.fechar()
    # j = pingo (−9) e haste (−6…+2) do i, deslocados para a coluna da haste direita do g; cauda do g em +2, +3
    i, g = G["i"], G["g"]; j = Glifo.vazio(g.pix.shape[1]); hi = col_haste(i, -3); hg = col_haste(g, 2) if False else None
    cols_g_dir = [c for c in range(g.pix.shape[1]) if g.m[1 + CIMA, c]]           # a linha +1 do g só tem a haste direita
    dx = cols_g_dir[-1] - 1 - hi if len(cols_g_dir) >= 2 else cols_g_dir[0] - hi
    for r in [-9] + list(range(-6, 3)):
        rr = r if r <= 0 else -3
        for c in range(i.pix.shape[1]):
            if i.m[rr + CIMA, c]:
                j.put(r, c + dx, i.pix[rr + CIMA, c])
    for r in (2, 3):
        for c in range(g.pix.shape[1]):
            if g.m[r + CIMA, c] and not j.m[r + CIMA, c]:
                j.put(r, c, g.pix[r + CIMA, c])
    nuc_cima = ((lum_de(j.pix[:CIMA + 1]) > LIM) & j.m[:CIMA + 1]).any(0); cc = np.where(nuc_cima)[0]
    N["j"] = j.fechar(caixa=(int(cc[0]), int(cc[-1])))     # avanço pela haste; a cauda entra no espaço anterior (como o g/y do EN)
    # x = linhas −6, −4, −2 do v em −6, −5, −4; centro = linha 0 do v em −3; espelho vertical em −2, −1, 0
    v = G["v"]; x = Glifo.vazio(v.pix.shape[1])
    for rd, ro in ((-6, -6), (-5, -4), (-4, -2), (-3, 0), (-2, -2), (-1, -4), (0, -6)):
        for c in range(v.pix.shape[1]):
            if v.m[ro + CIMA, c]:
                x.put(rd, c, v.pix[ro + CIMA, c])
    N["x"] = x.fechar()
    # z = barra do e (linha −3, colunas do núcleo) em −6 e 0; diagonal de cima/direita para baixo/esquerda com o par de tons do v
    e = G["e"]; z = Glifo.vazio(e.pix.shape[1]); barra = [(c, e.pix[-3 + CIMA, c]) for c in range(e.pix.shape[1])
                                                          if e.m[-3 + CIMA, c] and lum_de(e.pix[-3 + CIMA, c][None])[0] > LIM]
    for r in (-6, 0):
        for c, px in barra:
            z.put(r, c, px)
    c0, c1 = barra[0][0], barra[-1][0]                                    # colunas extremas da barra
    forte, fraco = tom(229), tom(85)
    for k, r in enumerate(range(-5, 0)):                                  # 5 linhas, 2 px por linha, descendo 1 coluna por linha
        cc_ = c1 - 1 - k
        z.put(r, cc_, forte); z.put(r, cc_ + 1, forte if k == 0 else fraco)
        if cc_ - 1 >= c0 and k > 0:
            pass
    N["z"] = z.fechar()
    # ? = linhas −8…−5 do 3 + linha −4 do 3 (barra que volta ao centro) + haste do ! (−3, −2) + ponto do ! (0)
    tres, ex = G["3"], G["!"]; qq = Glifo.vazio(tres.pix.shape[1])
    for r in (-8, -7, -6, -5, -4):
        for c in range(tres.pix.shape[1]):
            if tres.m[r + CIMA, c]:
                qq.put(r, c, tres.pix[r + CIMA, c])
    c_meio = col_haste(tres, -4)                                          # 1ª coluna forte da barra do meio do 3 (ponta esquerda)
    he = col_haste(ex, -5)
    for r, ro in ((-3, -5), (-2, -5), (0, 0)):
        for c in range(ex.pix.shape[1]):
            if ex.m[ro + CIMA, c]:
                qq.put(r, c - he + c_meio, ex.pix[ro + CIMA, c])
    # tira o pé esquerdo do 3 na linha −6 ("#+"): no "?" o arco só desce pela direita
    for c in range(tres.pix.shape[1] // 2):
        qq.m[-6 + CIMA, c] = False; qq.pix[-6 + CIMA, c] = 0
    N["?"] = qq.fechar()
    # á, ã, ç sobre o a / c do EN
    def com_sinal(base_g, pts):
        s = Glifo(base_g.pix.copy(), base_g.m.copy(), base_g.caixa)
        for r, c, alvo in pts:
            s.put(r, c, tom(alvo))
        return s
    a_ = G["a"]; ca = a_.caixa                                            # núcleo do a: colunas ca[0]…ca[1]
    N["á"] = com_sinal(a_, [(-9, ca[0] + 4, 229), (-9, ca[0] + 3, 110), (-8, ca[0] + 3, 229), (-8, ca[0] + 2, 110)])
    N["ã"] = com_sinal(a_, [(-9, ca[0] + 1, 110), (-9, ca[0] + 2, 229), (-9, ca[0] + 3, 140), (-9, ca[0] + 5, 229),
                            (-8, ca[0] + 0, 229), (-8, ca[0] + 2, 140), (-8, ca[0] + 3, 229), (-8, ca[0] + 4, 110)])
    c_ = G["c"]; cc2 = c_.caixa; meio = (cc2[0] + cc2[1]) // 2
    N["ç"] = com_sinal(c_, [(1, meio, 229), (2, meio + 1, 229), (2, meio, 85), (3, meio, 229), (3, meio - 1, 229)])
    # I (só na variante "Interromper o jogo"; não existe nesta fonte em nenhuma textura do EN) = haste da maiúscula L (−8…−1),
    # repetida na linha 0 (a linha 0 do L é a barra)
    Lg = G["L"]; I = Glifo.vazio(Lg.pix.shape[1]); hl = col_haste(Lg, -4)
    for r in range(-8, 1):
        ro = r if r < 0 else -1
        for c in range(Lg.pix.shape[1]):
            if Lg.m[ro + CIMA, c] and c <= hl + 1:
                I.put(r, c, Lg.pix[ro + CIMA, c])
    N["I"] = I.fechar()
    return N


def variante_start(texto, saida):
    """VARIANTE EXPERIMENTAL: parte da candidata atual (candidatas/d1/bd_thelp01.gim.png) e refaz SÓ a coluna direita da 3ª linha de
    comandos (y 47–60, x 261–479) com `texto`; todo o resto fica byte a byte igual. Exige que todas as cores já existam na paleta da
    candidata (sem nova redução de paleta, portanto a arte não muda em relação à candidata)."""
    en = np.array(Image.open(T / "D2_EN.png").convert("RGBA")).astype(int)
    G = extrair(en); tom, _ = tons(en, G); G.update(novos(G, tom))
    cand = np.array(Image.open(OUT / "candidatas/d1/bd_thelp01.gim.png").convert("RGBA")).astype(int)
    out = cand.copy(); b = BASES_CMD[2]; out[b - CIMA:b + BAIXO + 1, X_DIR:480] = FUNDO
    pos = compor(out, texto, X_DIR, b, G)
    assert pos[-1][2] <= X_MAX
    pal = set(map(tuple, cand.reshape(-1, 4))); novas = set(map(tuple, out.reshape(-1, 4))) - pal
    assert not novas, novas
    mud = (out != cand).any(-1); ys, xs = np.where(mud)
    saida.parent.mkdir(parents=True, exist_ok=True); Image.fromarray(out.astype(np.uint8), "RGBA").save(saida)
    info = dict(texto=texto, saida=str(saida.relative_to(OUT)), md5_png=hashlib.md5(saida.read_bytes()).hexdigest(), x=[pos[0][1], pos[-1][2]],
                largura=pos[-1][2] - pos[0][1] + 1, sobra_ate_479=X_MAX - pos[-1][2], px_diferentes_da_candidata=int(mud.sum()),
                caixa_das_diferencas=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], cores=len(set(map(tuple, out.reshape(-1, 4)))),
                posicoes=pos)
    json.dump(info, open(T / "medidas_variante_start.json", "w"), indent=1, ensure_ascii=False, default=int)
    print(json.dumps({k: v for k, v in info.items() if k != "posicoes"}, ensure_ascii=False))
    return G


def compor(canvas, texto, x_ini, base, G):
    """posiciona o texto: 1ª coluna de núcleo em x_ini; devolve [(token, x0_núcleo, x1_núcleo)]"""
    toks = []; i = 0
    while i < len(texto):
        if texto.startswith("START", i):
            toks.append("START"); i += 5
        else:
            toks.append(texto[i]); i += 1
    pos = []; fim = None; espaco = False
    for tk in toks:
        if tk == " ":
            espaco = True; continue
        g = G[tk]
        x = x_ini if fim is None else fim + 1 + (VAO_PALAVRA if espaco else VAO_LETRA)
        ox = x - g.caixa[0]; espaco = False
        for k in range(g.pix.shape[0]):
            y = base + k - CIMA
            for c in range(g.pix.shape[1]):
                if g.m[k, c]:
                    xx = ox + c; novo = g.pix[k, c]; atual = canvas[y, xx]
                    if (atual == FUNDO).all() or lum_de(novo[None])[0] > lum_de(atual[None])[0]:
                        canvas[y, xx] = novo
        fim = ox + g.caixa[1]; pos.append((tk, x, fim))
    return pos


def main():
    jp = np.array(Image.open(T / "D1_JP.png").convert("RGBA")).astype(int)
    en = np.array(Image.open(T / "D2_EN.png").convert("RGBA")).astype(int)
    G = extrair(en); tom, paleta_en = tons(en, G); G.update(novos(G, tom))
    out = jp.copy(); out[12:62, 150:480] = FUNDO; out[66:262, 150:480] = FUNDO
    pos = {}
    for (e_, d_), b in zip(COMANDOS, BASES_CMD):
        pos[e_] = compor(out, e_, X_ESQ, b, G); pos[d_] = compor(out, d_, X_DIR, b, G)
        assert pos[e_][-1][2] < X_DIR - VAO_PALAVRA, (e_, pos[e_][-1])
    for k, t in enumerate(ITENS):
        pos[t] = compor(out, t, X_ITEM, BASE_ITEM + PASSO_ITEM * k, G)
    larg = {t: (p[0][1], p[-1][2], p[-1][2] - p[0][1] + 1) for t, p in pos.items()}
    for t, (a, b, w) in larg.items():
        assert b <= X_MAX, (t, b)
    fixos = np.zeros(out.shape[:2], bool); fixos[12:62, 150:480] = True; fixos[66:262, 150:480] = True   # áreas de texto: cores exatas
    r, ncores = CAM.paleta_final(out, jp, fixos)
    rr = r.astype(int)
    fora = ~fixos; dif = np.abs(rr - jp).max(-1); dif[~fora] = 0
    HIST.mkdir(parents=True, exist_ok=True)
    for nome, src in (("bd_thelp01_PT_ANTERIOR_noto_D1_ISO_entregue.png", T / "D1_PT.png"),
                      ("bd_thelp01_PT_ANTERIOR_noto_D2_ISO_V4_INTEG.png", T / "D2_PT.png"),
                      ("bd_thelp01_PT_ANTERIOR_noto_fonte_build_pt_ui.png", OUT.parent.parent / "build/imagens/pt_ui/bd_thelp01.gim.png")):
        if src.exists() and not (HIST / nome).exists():
            shutil.copy2(src, HIST / nome)
    md5 = {}
    for d in ("d1", "d2"):
        p = OUT / f"candidatas/{d}/bd_thelp01.gim.png"
        if p.exists():
            h = HIST / f"{d}_bd_thelp01_candidata_anterior_{hashlib.md5(p.read_bytes()).hexdigest()[:8]}.png"
            if not h.exists():
                shutil.copy2(p, h)
        Image.fromarray(r, "RGBA").save(p); md5[d] = hashlib.md5(p.read_bytes()).hexdigest()
    texto_exato = bool((rr[fixos] == out[fixos]).all())
    info = dict(md5_png=md5, cores=ncores, texto_cores_exatas=texto_exato, fora_texto_px_alterados_pela_paleta=int((dif > 0).sum()),
                fora_texto_dif_max=int(dif.max()), larguras={t: dict(x0=a, x1=b, largura=w, sobra_ate_479=X_MAX - b) for t, (a, b, w) in larg.items()},
                posicoes={t: p for t, p in pos.items()})
    json.dump(info, open(T / "medidas_bloco_pt_fonte_en.json", "w"), indent=1, ensure_ascii=False, default=int)
    np.savez(T / "glifos_pt_fonte_en.npz", **{f"c{'_'.join(str(ord(ch)) for ch in c)}": np.dstack([g.pix, g.m[..., None] * 255]) for c, g in G.items()})
    print(json.dumps({k: v for k, v in info.items() if k not in ("posicoes", "larguras")}, ensure_ascii=False))
    for t, (a, b, w) in larg.items():
        print(f"  {t:46s} x {a}–{b}  largura {w:3d}  sobra {X_MAX - b}")
    return G


def ascii(g):
    L = lum_de(g.pix) * g.m
    return ["".join(" .:-=+*#%@"[min(9, int(v / 25.6))] for v in row) for row in L]


if __name__ == "__main__":
    if sys.argv[1:2] == ["--variante-start"]:          # bloco_pt_fonte_en.py --variante-start "Interromper o jogo" [glifos…]
        G = variante_start(sys.argv[2], OUT / "candidatas/_variantes_BLOCO/bd_thelp01_START_Interromper_o_jogo.png"); args = sys.argv[3:]
    else:
        G = main(); args = sys.argv[1:]
    for c in args:
        print(f"'{c}' caixa {G[c].caixa}")
        for k, l in enumerate(ascii(G[c])):
            print(f"  {k - CIMA:+3d} |{l}|")
