#!/usr/bin/env python3
"""SELO "Disc 1/2" → "Disco 1/2" a partir da textura INGLESA original (pedido do Mike, 22/11) — V3, candidata (nada aprovado).
Textura: image_title/image_title/sg_title_disc.gim.gz (EN = JP byte a byte nos 2 discos; 64×48 RGBA, fundo LISO, 17 cores opacas).
Método: D, i, s, c e o número são os PIXELS ORIGINAIS copiados (sem re-rasterizar, sem reescalar), só transladados.
O "o": nenhum "o" da mesma fonte/corpo existe nas texturas do jogo (busca por correlação em 3.708 texturas EN/JP, ver JSON);
construído só com pixels do "c" do mesmo disco: metade esquerda do bojo (colunas 36–39) + o espelho dela → mesmas espessuras,
curvas, antisserrilhado e cores da paleta (nenhuma cor nova). Encosta no "c" como o "c" encosta no "s" (sem coluna vazia).
Geometria (medida): "Disco" no corpo original ocupa 37 colunas; o círculo, nas linhas do texto (7–16), deixa 29–35 → só com
translação horizontal NÃO cabe (falta 5 px). Única solução sem redimensionar e sem mexer nos espaçamentos originais, comum aos
2 discos (busca exaustiva): palavra 3 linhas abaixo e 4 px à esquerda (centralizada no círculo), número 2 linhas abaixo.
  build/venv/bin/python disco_en_o.py
"""
import csv, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
A = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"; SAI = OUT / "candidatas/_DISCO"
COR = {"1": np.array([142, 197, 85]), "2": np.array([228, 132, 37])}
DX, DYW, DYN = -4, 3, 2                       # palavra: 4 px à esquerda e 3 linhas abaixo; número: 2 linhas abaixo
PALAVRA = (6, 17, 15, 45)                    # linhas 6–16, colunas 15–44 ("Disc" inteiro, com o antisserrilhado)
NUMERO = (17, 40, 0, 64)                     # linhas 17–39 (o número)
GLIFOS = {"D": (15, 25), "i": (26, 29), "s": (29, 36), "c": (36, 44)}
O_ESQ = (36, 40)                             # metade esquerda do bojo do "c" → o "o" = esq + espelho(esq), 8 colunas
X_O = 44                                     # coluna do "o" antes da translação (logo depois do "c", como c depois de s)


def textura(d):
    r = next(x for x in csv.DictReader(open(A / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t") if x["chave"] == "image_title/image_title/sg_title_disc.gim.gz")
    assert r["px_en"] == r["px_jp"]
    return np.array(Image.open(A / "png" / f"{r['px_en']}.png").convert("RGBA")).astype(int), r["px_en"]


def cobertura(px, cor):
    c = np.asarray(cor, float); return np.clip(((px[..., :3] - c) * (255 - c)).sum(-1) / ((255 - c) ** 2).sum(), 0, 1)


def construir(d):
    a, h = textura(d); cor = COR[d]; op = a[..., 3] == 255
    tinta = op & (a[..., :3] != cor).any(-1)                     # pixel de texto (qualquer cor ≠ fundo liso)
    o = a.copy()
    y0, y1, _, _ = PALAVRA
    limpar = tinta.copy(); limpar[:y0] = False; limpar[NUMERO[1]:] = False
    o[limpar, :3] = cor                                          # fundo liso exato onde havia texto
    novo = np.zeros(a.shape[:2], bool); origem = {}

    def colar(ys, xs, dy, dx, nome):
        for y in range(*ys):
            for x in range(*xs):
                if tinta[y, x]:
                    Y, X = y + dy, x + dx; assert op[Y, X], (nome, Y, X)
                    o[Y, X] = a[y, x]; novo[Y, X] = True; origem[(Y, X)] = nome
    colar((y0, y1), (PALAVRA[2], PALAVRA[3]), DYW, DX, "Disc")
    colar((NUMERO[0], NUMERO[1]), (NUMERO[2], NUMERO[3]), DYN, 0, "numero")
    # "o": pixels do "c" (metade esquerda + espelho)
    cols = list(range(*O_ESQ)); cols = cols + cols[::-1]
    px_o = []
    for k, xs in enumerate(cols):
        for y in range(y0, y1):
            if not tinta[y, xs]:
                continue
            Y, X = y + DYW, X_O + k + DX; assert op[Y, X]
            if novo[Y, X] and cobertura(o[Y, X], cor) >= cobertura(a[y, xs], cor):
                continue                                         # já há tinta mais forte do "Disc" ali (antisserrilhado do c)
            o[Y, X] = a[y, xs]; novo[Y, X] = True; origem[(Y, X)] = "o"; px_o.append((Y, X))
    return a, h, o, origem, limpar


def main():
    R = {}
    for d in "12":
        a, h, o, origem, limpar = construir(d); cor = COR[d]
        # PROVA: cada glifo original, transladado de volta, é idêntico pixel a pixel (RGBA)
        prova = {}
        for g, (x0, x1) in GLIFOS.items():
            src = a[PALAVRA[0]:PALAVRA[1], x0:x1]; dst = o[PALAVRA[0] + DYW:PALAVRA[1] + DYW, x0 + DX:x1 + DX]
            m = (src[..., :3] != cor).any(-1)                      # só os pixels de tinta do glifo
            prova[g] = int((src[m] != dst[m]).any(-1).sum())
        src = a[NUMERO[0]:37]; dst = o[NUMERO[0] + DYN:37 + DYN]; m = (src[..., :3] != cor).any(-1) & (src[..., 3] == 255)
        prova["numero"] = int((src[m] != dst[m]).any(-1).sum())
        dif = (o != a).any(-1)
        classe = {"o_novo": 0, "glifo_transladado": 0, "fundo_restaurado": 0, "outros": 0}
        for y, x in zip(*np.where(dif)):
            k = origem.get((y, x))
            classe["o_novo" if k == "o" else ("glifo_transladado" if k else ("fundo_restaurado" if limpar[y, x] else "outros"))] += 1
        cores_novas = len({tuple(p) for p in o[o[..., 3] == 255][:, :3]} - {tuple(p) for p in a[a[..., 3] == 255][:, :3]})
        p = SAI / f"D{d}_sg_title_disc_V3_Disc_original_mais_o_22nov.png"; Image.fromarray(o.astype(np.uint8), "RGBA").save(p)
        np.save(SAI / f"D{d}_V3_origem_pixels.npy", np.array([[y, x, ["o", "Disc", "numero"].index(k)] for (y, x), k in origem.items()]))
        R[f"D{d}"] = dict(textura_en=h, arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), translacao=dict(palavra_dx=DX, palavra_dy=DYW, numero_dy=DYN),
                          prova_glifos_identicos_px_diferentes=prova, alfa_identico=bool((o[..., 3] == a[..., 3]).all()), cores_novas=cores_novas,
                          pixels_alterados=int(dif.sum()), por_classe=classe)
    R["busca_o"] = ("nenhum 'o' da mesma fonte/corpo nas 3.708 texturas EN/JP dos 2 discos (correlação ≥ 0,85 só achou o s e o c do próprio selo; "
                    "os melhores 'o' (0,78–0,82, os02–os07 do D2) são outra família, estreita e de traço uniforme, em texto vertical)")
    R["geometria"] = ("Disco = 37 colunas no corpo original; círculo útil nas linhas 7–16 = 29–35 colunas → só translação horizontal não cabe (falta 5 px). "
                      "Busca exaustiva (o 8/9 colunas, vão D–i, vão c–o, descida palavra 0–4, número 0–2, dx): nenhuma solução sem descer a palavra; "
                      "a única comum aos 2 discos sem mexer em espaçamentos é palavra ↓3 · ←4, número ↓2; margem até o último pixel opaco = 0; vão palavra–número 1 linha (original 2)")
    json.dump(R, open(SAI / "V3_Disc_original_mais_o.json", "w"), ensure_ascii=False, indent=1, default=int)
    print(json.dumps(R, ensure_ascii=False, indent=1, default=int))


if __name__ == "__main__":
    main()
