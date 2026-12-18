#!/usr/bin/env python3
"""CANDIDATA (etapa D, 06/12/2026; complemento do Mike, item 2) — lettering de ESCOLHA / ESCOLHER / USAR? do os_icon com o
tratamento interno das letras do JP. NÃO é recurso vigente; nada é formalizado.

Princípio (medido pixel a pixel no SELECT e no SET? do JP de cada disco, ver LEIA-ME da pasta da candidata):
  * traço de 1 px; letras de 3–4 px de miolo; 1 px de placa entre letras (igual ao v6 aprovado: sem diminuir as letras — a v5
    foi rejeitada por letras menores e mais fracas);
  * as curvas (S, C, O, U, ?, topo do A, bojo do R) e as pontas das barras têm MEIOS-TONS (antisserrilhado) em vez de pixel
    branco cheio — é o que deixa o SELECT/SET? mais leves que o v6; S, C, L e ? são os glifos do próprio JP (valores de
    cobertura copiados do disco), O/H/A/U/R/E são desenhados no mesmo idioma;
  * placa = dilatação 3×3 da tinta (borda de 1 px), opaca, cantos externos recortados como no v6 (sem semitransparência);
    onde a letra se abre para fora a mais de 1 px da tinta (boca do C, lado do L, pescoço do ?) a placa fica vazada e mostra
    a sombra, como no JP; nenhum vazado é forçado dentro de contraformas de 2 px (O, A, H, U, R);
  * sombra = a do JP de cada disco (deslocada 1,1), cores da placa do JP de cada disco (D1 verde/laranja, D2 laranja/verde).
Base = v6 vigente (círculo, USOU!! do Mike e tudo fora das faixas dos rótulos ficam idênticos ao v6).
Verificação embutida: com cobertura binária (glifos do v6) o método reproduz o v6 bit a bit.

Uso: candidata_lettering_os_icon.py DISCO(1|2) VARIANTE(escolha|escolher) SAIDA.png [q=v6]
  q=v6 -> o "?" de USAR? fica o do v6 (desenhado à mão, só a ponta do gancho em meio-tom), em vez dos tons do "?" do JP
  (alternativa porque a v5 foi rejeitada também por um "?" copiado e borrado).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
V6 = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
sys.path.insert(0, str(V6 / "scripts"))
import os_icon_v6 as v6m  # noqa: E402  (só leitura: glifos, cores e desenho do v6)


def g(*linhas):
    """Glifo de cobertura: cada linha é uma lista de % (0–99); devolve (matriz 0..1, col. inicial do miolo, largura do miolo)."""
    return np.array(linhas, float) / 99.0


# Glifos 6 linhas (faixa do SELECT). (matriz, esquerda_AA, direita_AA): colunas de antisserrilhado que podem invadir o vão.
G6 = {
    # E: barras com a ponta direita mais fraca (E do SELECT, x19–22 do JP D2)
    "E": (g([94, 94, 94, 76], [94, 7, 0, 0], [94, 94, 94, 15], [94, 15, 3, 7], [94, 7, 0, 0], [94, 94, 94, 76]), 0, 0),
    # S: o S do SELECT (x6–10 do JP), miolo de 3 px + 1 coluna de AA de cada lado
    "S": (g([0, 22, 94, 94, 0], [0, 99, 0, 0, 0], [0, 56, 99, 11, 0], [0, 0, 0, 94, 15], [24, 40, 0, 61, 26],
            [7, 86, 94, 86, 7]), 1, 1),
    # C: o C do SELECT (x23–28 do JP), miolo de 4 px; haste mais fraca no meio (curva) + AA para fora
    "C": (g([0, 0, 86, 94, 94, 15], [0, 99, 0, 0, 0, 0], [23, 56, 0, 0, 0, 0], [23, 56, 0, 0, 0, 0], [0, 99, 0, 0, 0, 0],
            [0, 0, 86, 94, 94, 0]), 1, 1),
    # O: o C espelhado e fechado
    "O": (g([0, 10, 90, 90, 10, 0], [0, 99, 0, 0, 99, 0], [23, 56, 0, 0, 56, 23], [23, 56, 0, 0, 56, 23],
            [0, 99, 0, 0, 99, 0], [0, 10, 90, 90, 10, 0]), 1, 1),
    # L: o L do SELECT (x16–18)
    "L": (g([99, 0, 0], [99, 0, 0], [99, 0, 0], [99, 0, 0], [99, 0, 0], [99, 94, 76]), 0, 0),
    # H: hastes do E; barra na linha do meio do E com o mesmo resíduo de AA embaixo
    "H": (g([94, 0, 0, 94], [94, 0, 0, 94], [94, 94, 94, 94], [94, 10, 10, 94], [94, 0, 0, 94], [94, 0, 0, 94]), 0, 0),
    # A: topo arredondado como o do O
    "A": (g([10, 90, 90, 10], [94, 0, 0, 94], [94, 0, 0, 94], [94, 94, 94, 94], [94, 0, 0, 94], [94, 0, 0, 94]), 0, 0),
    # R (só ESCOLHER): bojo com ponta fraca, perna diagonal em meio-tom
    "R": (g([94, 94, 90, 10], [94, 0, 10, 94], [94, 94, 94, 20], [94, 0, 80, 10], [94, 0, 30, 80], [94, 0, 0, 94]), 0, 0),
}
# Glifos 7 linhas (faixa do SET?)
G7 = {
    # S: o S do SET? (x10–14 do JP D2), miolo de 4 px + AA à direita
    "S": (g([26, 99, 99, 26, 6], [99, 0, 0, 44, 9], [98, 89, 0, 0, 9], [0, 62, 99, 62, 0], [0, 0, 0, 99, 0],
            [99, 0, 4, 99, 0], [62, 99, 99, 26, 0]), 0, 1),
    # U, A, R: hastes cheias; só os cantos das curvas em meio-tom leve (15 %), para não somar massa ao v6
    "U": (g([99, 0, 0, 99], [99, 0, 0, 99], [99, 0, 0, 99], [99, 0, 0, 99], [99, 0, 0, 99], [99, 0, 0, 99],
            [15, 99, 99, 15]), 0, 0),
    "A": (g([15, 99, 99, 15], [99, 0, 0, 99], [99, 0, 0, 99], [99, 99, 99, 99], [99, 0, 0, 99], [99, 0, 0, 99],
            [99, 0, 0, 99]), 0, 0),
    "R": (g([99, 99, 99, 15], [99, 0, 0, 99], [99, 0, 0, 99], [99, 99, 99, 15], [99, 0, 89, 0], [99, 0, 0, 99],
            [99, 0, 0, 99]), 0, 0),
    # ?: o ? do SET? (x25–29 do JP D2), miolo de 4 px + AA à direita
    "?": (g([89, 99, 99, 26, 0], [99, 0, 13, 99, 0], [0, 0, 44, 79, 0], [18, 7, 98, 0, 18], [0, 79, 65, 0, 0],
            [0, 0, 0, 0, 0], [0, 92, 40, 0, 0]), 0, 1),
}


Q_V6 = (g([99, 99, 99, 26], [99, 0, 0, 99], [0, 0, 0, 99], [0, 0, 99, 0], [0, 99, 0, 0], [0, 0, 0, 0], [0, 99, 0, 0]),
        0, 0)   # "?" do v6 ("###.","#..#","...#","..#.",".#..","....",".#..") com a ponta do gancho em meio-tom


def cobertura(texto, G, binario=None):
    """Monta a palavra: miolos separados por 1 px; colunas de AA sobrepostas aos vãos (máximo). binario = glifos do v6."""
    h = len(next(iter(G.values()))[0])
    partes, x = [], 0
    for k, ch in enumerate(texto):
        if binario is not None:
            m = np.array([[c == "#" for c in row] for row in binario[ch]], float)
            esq = dir_ = 0
        else:
            m, esq, dir_ = G[ch]
        miolo = m.shape[1] - esq - dir_
        partes.append((x - esq, m))
        x += miolo + 1
    larg = x - 1
    off = max(e for e in [0] + [-p for p, _ in partes])
    cov = np.zeros((h, larg + 2 * off + 2))
    for p, m in partes:
        sl = cov[:, p + off:p + off + m.shape[1]]
        np.maximum(sl, m, out=sl)
    return cov, off, larg   # off = colunas de AA à esquerda do 1º miolo


def desenhar(out, t0, cov, off, larg, x0, cor, som, limiar=0.12):
    """Como v6m.desenhar, com cobertura contínua: tinta = cov > limiar; placa/cantos/sombra pela tinta; cor = mistura."""
    H = out.shape[0]
    full = np.zeros((H, 40))
    h, w = cov.shape
    xs0 = x0 - off
    for y in range(h):
        for x in range(w):
            if 0 <= xs0 + x < 40 and cov[y, x] > 0:
                full[t0 + y, xs0 + x] = cov[y, x]
    let = full > limiar
    cont = let.copy()
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            cont |= np.roll(np.roll(let, dy, 0), dx, 1)
    ys, xs = np.where(cont)
    for yy in (ys.min(), ys.max()):
        for xx in (xs.min(), xs.max()):
            if not let[yy, xx]:
                cont[yy, xx] = False
    somb = np.roll(np.roll(cont, 1, 0), 1, 1) & ~cont
    out[t0:t0 + h + 2, :40] = 0
    sub = out[:, :40]
    sub[somb & (np.arange(H)[:, None] >= t0)] = som
    sub[cont] = cor
    c = full[cont][:, None]
    sub[cont] = np.concatenate([(cor[:3] * (1 - c) + 255 * c).round(), np.full_like(c, 255)], 1).astype(np.uint8)
    return let, cont


def gerar(d, variante, binario=False, q_v6=False):
    import glob
    J = np.array(Image.open(glob.glob(str(V6.parent / f"_trabalho/png/d{d}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
    base = np.array(Image.open(V6 / f"recursos/d{d}_os_icon_v6.png").convert("RGBA"))
    out = base.copy()
    sel = "ESCOLHA" if variante == "escolha" else "ESCOLHER"
    zonas = (((31, 37), sel, G6, v6m.G6), ((71, 77), sel, G6, v6m.G6), ((110, 117), "USAR?", G7, v6m.G7),
             ((150, 157), "USAR?", G7, v6m.G7))
    rel = []
    for (t0, t1), texto, G, Gb in zonas:
        if binario and texto not in ("ESCOLHA", "USAR?"):
            continue
        out[t0 - 1:t1 + 3, :40] = J[t0 - 1:t1 + 3, :40]
        mj = v6m.letras_jp(J, t0, t1)
        ys, xs = np.where(mj)
        cx = (xs.min() + xs.max()) / 2
        if q_v6 and G is G7:
            G = dict(G7, **{"?": Q_V6})
        cov, off, larg = cobertura(texto, G, Gb if binario else None)
        x0 = max(1, int(round(cx - (larg - 1) / 2)))
        let, cont = desenhar(out, t0, cov, off, larg, x0, v6m.cor_plaquinha(J, t0, t1), v6m.cor_sombra(J, t0, t1))
        cx_ = np.where(cont)[1]
        rel.append(f"{texto} linhas {t0}–{t0 + cov.shape[0] - 1}: miolo x {x0}–{x0 + larg - 1} ({larg} px); JP x {xs.min()}–"
                   f"{xs.max()}; placa x {cx_.min()}–{cx_.max()}")
    return out, base, rel


def main():
    d, variante, saida = int(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    # verificação do método: cobertura binária com os glifos do v6 tem de reproduzir o v6
    chk, base, _ = gerar(d, "escolha", binario=True)
    iguais = bool((chk == base).all())
    out, base, rel = gerar(d, variante, q_v6="q=v6" in sys.argv[4:])
    for r in rel:
        print("  " + r)
    ncores = len(np.unique(out.reshape(-1, 4), axis=0))
    fora = all((out[a:b] == base[a:b]).all() for a, b in ((0, 29), (40, 69), (80, 108), (121, 148), (160, 240)))
    print(f"D{d} {variante}: método reproduz o v6 com glifos binários: {iguais}; cores {ncores} (<=256 p/ P8); "
          f"fora das faixas dos rótulos = v6: {fora}")
    saida.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    main()
