#!/usr/bin/env python3
"""CG309A — candidata FIEL À VARIANTE V4 (escolhida em 20/11 e DEPOIS PRETERIDA pelo Mike em 21/11 a favor da V3 — NÃO RODAR para a
candidata atual; serve só para reproduzir a V4 do histórico, …_v3_V4_nao_escolhida.png).
  * dentro da zona de "Ayase" (y 228–252, x 380–439): pixels da V4 original (candidatas/_testes_CG30x/ayase_variantes/CG309A_V4.png,
    gerada por cg309a_ayase_variantes.py: A-y −1, y-a 2, a-s 1, s-e 2, mesmos glifos, fundo v2 e sombra 0,497 / 0,498);
  * fora da zona: pixels EXATOS da versão anterior (faixa superior, "Visão da", fundo v2) — nada muda fora de "Ayase";
  * paleta P8: a junção dá 259 cores (> 256). Só cores que existem APENAS dentro da zona podem ser fundidas; são fundidas as 3 de
    menor custo (nº de pixels × distância à cor mais próxima que permanece), cada uma na cor mais próxima. Coordenadas e valores
    alterados ficam registrados no json.
Ordem: cg30x_manual_pt2.py CG309A (composição V4, glifos/medidas) → este script (imagem final fiel à V4).
Saídas: candidatas/_pt_CG30x/CG309A_pt_manual.png e _testes_CG30x/CG309A_pt_manual.json (+ ciclo PNG→GIM→PNG).
  build/venv/bin/python cg309a_v4_candidata.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG309A"
V4 = C.TST / "ayase_variantes/CG309A_V4.png"
ANT = C.OUT / "candidatas/_HISTORICO_CG30x/CG309A_pt_manual_v1_Ay-2_REVOGADA.png"
ZONA = (228, 253, 380, 440)   # y0, y1, x0, x1 (palavra "Ayase" + sombra + margem)


def main():
    L = lambda p: np.array(Image.open(p).convert("RGBA")).astype(int)
    v4, ant, jp = L(V4), L(ANT), C.jp(N).astype(int); bg = L(C.SAI / f"{N}_fundo_limpo_v2.png")
    z = np.zeros(v4.shape[:2], bool); z[ZONA[0]:ZONA[1], ZONA[2]:ZONA[3]] = True
    out = np.where(z[..., None], v4, ant)
    fora = set(map(tuple, out[~z].reshape(-1, 4))); cores, cnt = np.unique(out[z].reshape(-1, 4), axis=0, return_counts=True)
    so_zona = [(tuple(c), int(n)) for c, n in zip(cores, cnt) if tuple(c) not in fora]
    total = len(fora | set(map(tuple, cores))); excesso = max(0, total - 256); fundidas = []
    restantes = fora | set(map(tuple, cores))
    for _ in range(excesso):
        melhor = None
        for c, n in so_zona:
            if c not in restantes:
                continue
            outras = np.array([q for q in restantes if q != c and q[3] == c[3]]); dist = np.abs(outras - np.array(c)).max(1)
            k = int(dist.argmin()); custo = n * int(dist[k])
            if melhor is None or custo < melhor[0]:
                melhor = (custo, c, tuple(int(v) for v in outras[k]), int(dist[k]), n)
        _, c, dest, dist, n = melhor; restantes.discard(c); fundidas.append(dict(cor=[int(v) for v in c], para=list(dest), distancia=dist, px=n))
    alterados = []
    for f in fundidas:
        m = (out == np.array(f["cor"])).all(-1) & z
        for y, x in zip(*np.where(m)):
            alterados.append(dict(x=int(x), y=int(y), V4=[int(v) for v in out[y, x, :3]], candidata=f["para"][:3], delta=f["distancia"]))
        out[m] = f["para"]
    p = C.OUT / f"candidatas/_pt_CG30x/{N}_pt_manual.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{N}.gim"})[f"{N}.gim"]
    gim, aviso = encode_to_gim(p.read_bytes(), fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    rr = np.array(Image.open(p).convert("RGBA")).astype(int)
    info = dict(base="variante V4 (escolha visual do Mike): A-y −1, y-a 2, a-s 1, s-e 2", v4=str(V4.relative_to(C.OUT)), md5_v4=hashlib.md5(V4.read_bytes()).hexdigest(),
                anterior=str(ANT.relative_to(C.OUT)), zona_Ayase=dict(y=[ZONA[0], ZONA[1] - 1], x=[ZONA[2], ZONA[3] - 1]),
                fora_da_zona_igual_a_anterior=bool((rr[~z] == ant[~z]).all()), zona_igual_a_V4_px_diferentes=int((rr != v4).any(-1)[z].sum()),
                cores_antes_da_fusao=total, cores_fundidas=fundidas, px_alterados_pela_paleta=alterados, cores=int(len(np.unique(rr.reshape(-1, 4), axis=0))),
                fora_do_texto_igual_ao_fundo=bool((rr[(v4 == bg).all(-1) & (ant == bg).all(-1)] == bg[(v4 == bg).all(-1) & (ant == bg).all(-1)]).all()),
                ciclo_gim_px=int((dd != rr).any(-1).sum()), aviso_gim=bool(aviso), alfa_igual_JP=bool((rr[..., 3] == jp[..., 3]).all()),
                letras_inferior=[["V", 321], ["i", 331], ["s", 334], ["ã", 342], ["o", 350], ["d", 363], ["a", 372], ["A", 384], ["y", 393], ["a", 402], ["s", 410], ["e", 419]],
                md5_png=hashlib.md5(p.read_bytes()).hexdigest())
    # mantém os campos da composição (posições, vãos, glifos, sombra) gravados por cg30x_manual_pt2.py com o kerning V4 — mesma composição
    base = json.load(open(C.TST / f"{N}_pt_manual.json")); assert base["inferior"]["vaos_por_par"]["Ay"] == -1, "rodar antes: cg30x_manual_pt2.py CG309A (V4)"
    base.update(info); base["quantizacao_texto_max"] = max([a["delta"] for a in alterados] or [0]); info = base
    json.dump(info, open(C.TST / f"{N}_pt_manual.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k != "letras_inferior"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
