#!/usr/bin/env python3
"""VARIANTE "ÍCONES JP" (20/11) de bd_thelp01 (Block Kuzushi): arte do JP preservada pixel a pixel, letras com a geometria do EN.
Parte da candidata corrigida (candidatas/d1/bd_thelp01.gim.png, que NÃO é alterada):
  * fora das áreas de texto ([12:62,150:480] e [66:262,150:480]) → pixels do JP original, exatos (RGB e alfa);
  * dentro das áreas de texto → os MESMOS pixels de letra da candidata (mesma posição, mesma máscara = mesma geometria), só com o tom
    remapeado para caber na paleta: paleta final = as 252 cores da arte JP (intocadas) + 4 entradas livres (as 4 cores que o JP só usava
    no texto japonês, que saiu). As 4 entradas livres recebem os tons do EN que, somados, mais reduzem o erro (busca exaustiva das
    C(n,4) combinações, peso = nº de pixels); os demais tons vão para a cor mais próxima entre as cores NEUTRAS (cinzas, R≈G≈B) da
    paleta — distância em RGB pré-multiplicado + alfa, que é o que aparece na tela. Conferido que a ordem de claridade da escala do
    antisserrilhado se mantém (o degradê das bordas não inverte).
Saída: candidatas/_variantes_BLOCO/bd_thelp01_icones_JP.png + candidatas/_testes_BLOCO/medidas_variante_icones_jp.json
  build/venv/bin/python bloco_variante_icones_jp.py
"""
import hashlib, itertools, json, sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import bloco_pt_fonte_en as B  # noqa: E402

OUT = B.OUT; T = B.T
CAND = OUT / "candidatas/d1/bd_thelp01.gim.png"; SAIDA = OUT / "candidatas/_variantes_BLOCO/bd_thelp01_icones_JP.png"
NEUTRO = 6                                     # cor "neutra": maior diferença entre canais ≤ 6


def vis(c):
    """vetor do que aparece: RGB pré-multiplicado pelo alfa + alfa"""
    c = np.asarray(c, float); return np.concatenate([c[..., :3] * c[..., 3:4] / 255, c[..., 3:4]], -1)


def regioes(shape):
    m = np.zeros(shape[:2], bool); m[12:62, 150:480] = True; m[66:262, 150:480] = True; return m


def main():
    jp = np.array(Image.open(T / "D1_JP.png").convert("RGBA")).astype(int)
    cand = np.array(Image.open(CAND).convert("RGBA")).astype(int)
    txt = regioes(jp.shape)
    out = jp.copy(); out[txt] = cand[txt]                                   # arte = JP exato; texto = candidata (tons exatos do EN)
    arte = set(map(tuple, jp[~txt]))
    tons = Counter(map(tuple, cand[txt]))
    novos = [k for k in tons if k not in arte]
    livres = 256 - len(arte)
    neutras = [c for c in arte if max(c[:3]) - min(c[:3]) <= NEUTRO]
    def custo(escolhidos):
        alvo = np.array(neutras + list(escolhidos)); va = vis(alvo); tot = 0.0; mapa = {}
        for k in novos:
            if k in escolhidos:
                mapa[k] = k; continue
            d = np.linalg.norm(va - vis(k), axis=1); i = int(d.argmin()); mapa[k] = tuple(alvo[i]); tot += tons[k] * d[i]
        return tot, mapa
    melhor = min((custo(c) + (c,) for c in itertools.combinations(novos, livres)), key=lambda x: x[0])
    total, mapa, escolhidos = melhor
    r = out.copy(); ys, xs = np.where(txt)
    for y, x in zip(ys, xs):
        k = tuple(r[y, x])
        if k in mapa:
            r[y, x] = mapa[k]
    # verificações
    cores = len(np.unique(r.reshape(-1, 4), axis=0)); assert cores <= 256, cores
    fora_dif = int((r[~txt] != jp[~txt]).any(-1).sum())
    letra = txt & ~(cand == B.FUNDO).all(-1)
    geom = bool((letra == (txt & ~(r == B.FUNDO).all(-1))).all())            # mesmos pixels de letra (máscara idêntica)
    # escala do EN (tons com mais de 50 px) e a escala resultante: a ordem de claridade tem de ser a mesma
    escala = sorted([k for k in tons if tons[k] > 50 and k != tuple(B.FUNDO)], key=lambda k: vis(k)[:3].mean())
    lum = lambda c: float(vis(c)[:3].mean())
    ordem_ok = all(lum(mapa.get(a, a)) <= lum(mapa.get(b, b)) for a, b in zip(escala, escala[1:]))
    tab = []
    for k in sorted(tons, key=lambda k: -tons[k]):
        if k == tuple(B.FUNDO):
            continue
        m_ = mapa.get(k, k); dv = vis(m_) - vis(k)
        tab.append(dict(EN=list(map(int, k)), PT=list(map(int, m_)), px=tons[k], origem="exata (já na arte)" if k in arte else
                        ("exata (entrada livre)" if k in escolhidos else "cor neutra existente na paleta"),
                        dif_RGB_max=int(np.abs(np.array(m_[:3]) - np.array(k[:3])).max()), dif_alfa=int(m_[3] - k[3]),
                        dif_visivel=round(float(np.abs(dv[:3]).max()), 1)))
    px_txt = sum(t["px"] for t in tab); px_mud = sum(t["px"] for t in tab if t["dif_visivel"] > 0 or t["dif_alfa"])
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    if SAIDA.exists():
        raise SystemExit(f"{SAIDA} já existe — não sobrescrevo")
    Image.fromarray(r.astype(np.uint8), "RGBA").save(SAIDA)
    info = dict(saida=str(SAIDA.relative_to(OUT)), md5_png=hashlib.md5(SAIDA.read_bytes()).hexdigest(), cores=cores, cores_arte_JP=len(arte),
                entradas_livres=livres, tons_EN_nas_entradas_livres=[list(map(int, c)) for c in escolhidos],
                fora_do_texto_px_diferentes_do_JP=fora_dif, geometria_igual_a_candidata=geom, ordem_da_escala_preservada=ordem_ok,
                px_de_letra=int(letra.sum()), px_de_letra_com_tom_alterado=int(px_mud), px_texto_tons=px_txt,
                dif_visivel_max=max(t["dif_visivel"] for t in tab), dif_visivel_media_ponderada=round(sum(t["dif_visivel"] * t["px"] for t in tab) / px_txt, 2),
                tons=tab)
    json.dump(info, open(T / "medidas_variante_icones_jp.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k != "tons"}, ensure_ascii=False))
    for t in tab:
        print(f"  EN {t['EN']} → PT {t['PT']}  {t['px']:5d} px  {t['origem']:30s} RGB±{t['dif_RGB_max']:2d} alfa{t['dif_alfa']:+3d} visível±{t['dif_visivel']}")


if __name__ == "__main__":
    main()
