#!/usr/bin/env python3
"""ÍCONES DO SISTEMA (22/11) — CANDIDATAS (nada aprovado/promovido/integrado). Nomenclatura do Mike: セーブデータ/SAVE DATA = "DADOS DE
SALVAMENTO"; インストールデータ/INSTALL DATA = "DADOS DE INSTALAÇÃO".
Base tipográfica = a legenda APROVADA do D1 ICON0 (candidatas/d1/ICON0.PNG, md5 fe38ab6b…): cobertura c de cada pixel da faixa
y 62–77 = (255 − C)/(255 − cor sólida (4,111,59)), média RGB. Letras = colunas de cada núcleo (≥ 0,5) ± antisserrilhado; união
1 − (1 − a)(1 − b) (a mesma da composição das CG30x).
  * "DADOS DE INSTALAÇÃO" (D2) = a cobertura aprovada INTEIRA, sem mexer em nada, na cor sólida da legenda JP do D2 (150,37,46).
  * "DADOS DE SALVAMENTO" = "DADOS DE " idêntico à aprovada (mesmas letras e vãos) + S A L V A M E N T O: letras aprovadas; vão de núcleo
    1 px dentro da palavra (o da aprovada), L→V 2 px (= L→A da aprovada); V e M MONTADOS com traços aprovados (V = pernas do A invertidas,
    sem a barra; M = hastes do N + metade de cima da diagonal do N espelhada); centro horizontal = o da legenda aprovada.
Cada ícone parte do PRÓPRIO original JP: linhas 63–77 (legenda JP) → branco + texto = branco·(1−c) + cor·c; linha 62 = JP (logotipo), salvo o til do Ã; o resto = JP byte a byte.
Destinos (D1 save/ICON1 = D1 INSDIR/ICON0 JP byte a byte → recebe a aprovada sem mudança; D2 save/ICON1 = D2 INSDIR/ICON0 JP byte a byte
→ recebe a mesma candidata do D2 INSDIR).
  build/venv/bin/python icones_sistema_pt.py
"""
import hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
APROV = OUT / "candidatas/d1/ICON0.PNG"; APROV_MD5 = "fe38ab6b7392c7d448113fd716c679ff"
PX = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png"
JP = {"D1_INSDIR": "5ffe7693d7b4e632af450d8595813320", "D1_save_ICON0": "b8c4e6396f12217237e0f3f902fb1fb8",
      "D2_INSDIR": "4435481647245a4cc554642b91453ee9", "D2_save_ICON0": "6f70cb0b8099f42e86cbacfe03381bae"}
SAI = OUT / "candidatas/_ICONES_SISTEMA"; Y0, Y1 = 62, 78
COR_D1 = np.array([4, 111, 59.]); COR_D2 = np.array([150, 37, 46.])
# letras da legenda aprovada: (letra, núcleo x0, x1) — medidas no arquivo aprovado (núcleo = colunas com c ≥ 0,5 nas linhas 64–73)
NUC = [("D", 11, 16), ("A", 18, 24), ("D", 26, 31), ("O", 33, 39), ("S", 41, 46), ("D", 51, 56), ("E", 59, 63), ("I", 69, 70), ("N", 72, 77),
       ("S", 79, 84), ("T", 86, 90), ("A", 93, 97), ("L", 99, 103), ("A", 106, 111), ("Ç", 113, 118), ("Ã", 120, 126), ("O", 128, 133)]


def cobertura():
    a = np.array(Image.open(APROV).convert("RGB")).astype(float)
    assert hashlib.md5(APROV.read_bytes()).hexdigest() == APROV_MD5
    j = np.array(Image.open(PX / f"{JP['D1_INSDIR']}.png").convert("RGB")).astype(float)
    texto = (a[Y0:Y1] != j[Y0:Y1]).any(-1)                 # só o que a aprovação mudou (exclui o logotipo que encosta na linha 62)
    return np.where(texto, np.clip(((255 - a[Y0:Y1]) / (255 - COR_D1)).mean(-1), 0, 1), 0.0)


def glifos(cov):
    """cada letra = suas colunas do núcleo ± 1 coluna de antisserrilhado; a coluna compartilhada entre duas letras é dividida: cada
    letra leva só o que está do seu lado (o vizinho é zerado na cópia)"""
    G = {}
    for i, (c, x0, x1) in enumerate(NUC):
        a = max(x0 - 1, NUC[i - 1][2] + 1 if i else 0); b = min(x1 + 1, NUC[i + 1][1] - 1 if i + 1 < len(NUC) else 143)
        g = np.zeros((Y1 - Y0, (x1 + 2) - (x0 - 1))); g[:, a - (x0 - 1):b - (x0 - 1) + 1] = cov[:, a:b + 1]
        G.setdefault(c, (g, x0 - 1))
    return G


def montar_V(A):
    """V = A invertido verticalmente no corpo (linhas 64–74 → 74–64), sem a barra: as linhas que vinham da barra (A 71–72) passam a
    ter só as pernas, interpoladas entre as linhas vizinhas do próprio A (70 e 73) — nada desenhado fora do traço aprovado"""
    g = A.copy(); b0, b1 = 64 - Y0, 74 - Y0
    corpo = g[b0:b1 + 1].copy()
    # tira a barra: nas linhas 71 e 72 do A, o miolo (entre as pernas) vira o miolo das linhas 70/73
    for y_bar, y_ref in ((71, 70), (72, 73)):
        r = y_bar - Y0 - b0; rr = y_ref - Y0 - b0
        perna = corpo[rr] > 0.5; esq = np.where(perna)[0].min(); dir_ = np.where(perna)[0].max()
        meio = slice(esq + 2, dir_ - 1)
        corpo[r, meio] = np.minimum(corpo[r, meio], corpo[rr, meio])
    g[b0:b1 + 1] = corpo[::-1]
    return g


def montar_M(N, V):
    """M = hastes do N (esquerda e a mesma espelhada à direita) + o MEIO em V = metade de baixo do V montado (as pernas do A aprovado
    convergindo), encaixada entre as hastes nas linhas 65–71 → vértice no centro na linha ~70, separado das hastes embaixo. Só traços
    aprovados (haste do N, pernas do A); 1ª versão (meia-diagonal do N espelhada) descartada: formava uma barra e lia como "H"."""
    L = 11; M = np.zeros((N.shape[0], L))
    haste = N[:, :3]; M[:, :3] = haste; M[:, L - 3:] = np.maximum(M[:, L - 3:], haste[:, ::-1])
    meio = V[68 - Y0:75 - Y0]                               # linhas 68–74 do V = linhas 70…64 do A (pernas convergindo + antisserrilhado)
    y0 = 65 - Y0
    for k in range(meio.shape[0]):
        if y0 + k < M.shape[0]:
            M[y0 + k, 1:10] = 1 - (1 - M[y0 + k, 1:10]) * (1 - meio[k])
    return M


def compor(seq, G, extra):
    """seq = [(letra, vão de núcleo antes)], posições a partir de x 0; devolve camada (16×W) e posições de núcleo"""
    W = np.zeros((Y1 - Y0, 200)); x = 2; pos = []
    for c, vao in seq:
        g, _ = extra[c] if c in extra else G[c]
        cols = np.where((g[2:12] >= 0.5).any(0))[0]; n0 = int(cols.min())
        x0 = x + vao if pos else x
        sl = W[:, x0 - n0:x0 - n0 + g.shape[1]]; W[:, x0 - n0:x0 - n0 + g.shape[1]] = 1 - (1 - sl) * (1 - g)
        x = x0 + int(cols.max() - cols.min()) + 1; pos.append((c, x0))
    return W, pos


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    cov = cobertura(); G = glifos(cov)
    V = montar_V(G["A"][0]); M = montar_M(G["N"][0], V); extra = {"V": (V, 0), "M": (M, 0)}
    # "DADOS DE " com os vãos da aprovada; depois SALVAMENTO
    vaos_apr = {i: NUC[i][1] - NUC[i - 1][2] - 1 for i in range(1, len(NUC))}
    seq = [(NUC[0][0], 0)] + [(NUC[i][0], vaos_apr[i]) for i in range(1, 7)]
    seq += [("S", vaos_apr[7])] + [("A", 1), ("L", 1), ("V", 2), ("A", 1), ("M", 1), ("E", 1), ("N", 1), ("T", 1), ("O", 1)]
    Ws, pos = compor(seq, G, extra)
    ink = np.where((Ws > 0.08).any(0))[0]; ink_apr = np.where((cov > 0.08).any(0))[0]
    centro_apr = (ink_apr.min() + ink_apr.max()) / 2; centro = (ink.min() + ink.max()) / 2; dx = int(round(centro_apr - centro))
    camada_sal = np.zeros_like(cov); src = Ws[:, ink.min():ink.max() + 1]; camada_sal[:, ink.min() + dx:ink.max() + dx + 1] = src
    R = dict(letras_salvamento=[(c, int(x) + dx) for c, x in pos], tinta_x=[int(ink.min() + dx), int(ink.max() + dx)], tinta_x_aprovada=[int(ink_apr.min()), int(ink_apr.max())],
             centro=float((ink.min() + ink.max()) / 2 + dx), centro_aprovada=float(centro_apr))
    jp = {k: np.array(Image.open(PX / f"{v}.png").convert("RGB")).astype(float) for k, v in JP.items()}
    modo = {k: Image.open(PX / f"{v}.png").mode for k, v in JP.items()}
    saidas = {"D1_save_ICON0_DADOS_DE_SALVAMENTO": ("D1_save_ICON0", camada_sal, COR_D1),
              "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO": ("D2_INSDIR", cov, COR_D2),
              "D2_save_ICON0_DADOS_DE_SALVAMENTO": ("D2_save_ICON0", camada_sal, COR_D2)}
    for nome, (base, c, cor) in saidas.items():
        o = jp[base].copy(); o[Y0 + 1:Y1] = 255                # legenda JP (linhas 63–77) → branco; a linha 62 (logotipo) fica
        tx = c > 0; o[Y0:Y1][tx] = (255 * (1 - c[..., None]) + cor * c[..., None])[tx]
        o = np.clip(np.round(o), 0, 255).astype(np.uint8)
        p = SAI / f"{nome}_candidata_22nov.png"; Image.fromarray(o, "RGB").save(p)
        d = (o.astype(int) != jp[base].astype(int)).any(-1); ys, xs = np.where(d)
        R[nome] = dict(base_jp=JP[base], md5=hashlib.md5(p.read_bytes()).hexdigest(), px_alterados=int(d.sum()),
                       linhas_alteradas=[int(ys.min()), int(ys.max())], fora_da_faixa=int(d[:Y0].sum() + d[Y1:].sum()), tamanho=list(o.shape[1::-1]))
    # D1 save/ICON1 = D1 INSDIR JP byte a byte → recebe a APROVADA sem mudança
    a = np.array(Image.open(APROV).convert("RGB")).astype(int)
    R["D1_save_ICON1"] = dict(jp_igual_D1_INSDIR=JP["D1_INSDIR"] == "5ffe7693d7b4e632af450d8595813320", recebe="candidatas/d1/ICON0.PNG (APROVADA, sem mudança)",
                              aprovada_fora_da_faixa_igual_JP=bool((a[:Y0] == jp["D1_INSDIR"][:Y0]).all() and (a[Y1:] == jp["D1_INSDIR"][Y1:]).all()))
    R["D2_save_ICON1"] = dict(recebe="a mesma candidata do D2 INSDIR/ICON0 (JP idêntico byte a byte)")
    np.save(SAI / "camada_DADOS_DE_SALVAMENTO.npy", camada_sal); np.save(SAI / "glifo_V_montado.npy", V); np.save(SAI / "glifo_M_montado.npy", M)
    json.dump(R, open(SAI / "candidatas.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(R, ensure_ascii=False, indent=1, default=float))
    for n, g in (("V", V), ("M", M), ("A (aprovado)", G["A"][0]), ("N (aprovado)", G["N"][0])):
        print(n)
        for y in range(64 - Y0, 75 - Y0):
            print("  " + " ".join(f"{int(round(v * 9))}" if v > 0.04 else "." for v in g[y]))


if __name__ == "__main__":
    main()
