#!/usr/bin/env python3
"""FAIXAS "Changing Perspective" (D2 image_event/CG30xA) — 1ª ETAPA: FUNDO LIMPO, SEM LETRAS (20/11). Por enquanto só CG302A.
Nada é integrado; a candidata anterior (candidatas/d2/CG302A.gim.png = Fase 14) não é alterada e é copiada para o histórico.

Método (sem blur, sem inpaint, sem interpolação, sem média):
  as duas faixas do CG302A são degradês VERTICAIS: em cada linha, todos os pixels da faixa fora das letras têm exatamente o mesmo
  RGBA (verificado coluna a coluna: à esquerda e à direita do texto, nas colunas limpas). Para cada faixa:
    1. "colunas de referência" = colunas limpas dos dois lados do texto (entre a ponta/curva da faixa e a 1ª/última letra);
    2. ASSERT: em cada linha da caixa, todas as colunas de referência têm o mesmo RGBA (senão a linha é marcada como NÃO
       reconstruível exatamente e nada é inventado);
    3. pixels da caixa diferentes desse RGBA = letra/sombra JP → recebem o RGBA da própria linha (cor que já existe nessa linha
       do JP); os demais pixels não mudam.
  Prova adicional (família): no CG307A ("an intermission"), mesma faixa laranja e mesmo início do texto (x 322), as colunas
  x 427–479 — que no CG302A ficam sob "…if route" — estão limpas e são iguais à cor da linha (cada textura tem paleta própria,
  então os valores do CG307A não são copiados, só confirmam a estrutura).
Saídas: candidatas/_fundos_limpos_CG30x/CG302A_fundo_limpo.png; candidatas/_testes_CG30x/medidas_CG302A.json
  build/venv/bin/python cg30x_fundo_limpo.py
"""
import hashlib, json, shutil, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
JP2, EN2 = ROOT / "build/imagens/disco2/jp", ROOT / "build/imagens/disco2/en"
SAI = OUT / "candidatas/_fundos_limpos_CG30x"; TST = OUT / "candidatas/_testes_CG30x"; HIST = OUT / "candidatas/_HISTORICO_CG30x"

# faixa: nome, linhas (y0, y1), caixa de colunas a limpar (x0, x1), colunas de referência (intervalos inclusivos)
FAIXAS = {
    "CG302A": [
        # colunas limpas medidas no JP: superior — texto em x 105–257 (sombra do "e" em x 257, linha 227), linhas 217–230; curva da faixa a partir de x 263 (linhas ≤ 216)
        # e x 265+ (linha 216); inferior — diagonal até x 316, texto em x 321–472, linhas 234–247; x 479 é borda (desvia em 226–229)
        dict(nome="faixa superior — 'Changing Perspective'", y=(216, 231), x=(100, 257), ref=[(0, 99), (258, 262)]),
        dict(nome="faixa inferior — 'Another Story if route'", y=(230, 249), x=(317, 473), ref=[(317, 320), (474, 478)]),
    ],
}


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(int)


def limpar(jp, faixas):
    out = jp.copy(); mud = np.zeros(jp.shape[:2], bool); rel = []
    for f in faixas:
        (y0, y1), (x0, x1) = f["y"], f["x"]
        refs = f["ref"]
        nao = []; cores = {}
        for y in range(y0, y1 + 1):
            amostra = np.vstack([jp[y, a:b + 1] for a, b in refs])
            u = np.unique(amostra, axis=0)
            if len(u) != 1:
                nao.append(dict(y=y, cores_distintas=len(u))); continue
            c = u[0]; cores[y] = c
            seg = out[y, x0:x1 + 1]; dif = (seg != c).any(-1)
            seg[dif] = c; mud[y, x0:x1 + 1] |= dif
        rel.append(dict(nome=f["nome"], linhas=list(f["y"]), caixa_x=list(f["x"]), colunas_ref=[list(map(int, r)) for r in refs],
                        px_refeitos=int(mud[y0:y1 + 1, x0:x1 + 1].sum()), linhas_nao_reconstruiveis=nao,
                        cor_por_linha={int(y): list(map(int, c)) for y, c in cores.items()}))
    return out, mud, rel


def prova_cg307a():
    a = rgba(JP2 / "image_event__CG307A.gim.png"); res = {}
    for y in range(231, 249):
        ref = a[y, 470]; seg = a[y, 427:479]
        res[y] = bool((seg == ref).all())
    return dict(linhas_y231_248_x427_478_uniformes=all(res.values()), detalhe=res)


def main():
    for d in (SAI, TST, HIST):
        d.mkdir(parents=True, exist_ok=True)
    nome = "CG302A"; jp = rgba(JP2 / f"image_event__{nome}.gim.png")
    ant = OUT / f"candidatas/d2/{nome}.gim.png"; h = HIST / f"{nome}_PT_anterior_F14_{hashlib.md5(ant.read_bytes()).hexdigest()[:8]}.png"
    if not h.exists():
        shutil.copy2(ant, h)
    out, mud, rel = limpar(jp, json.loads(json.dumps(FAIXAS[nome])))
    p = SAI / f"{nome}_fundo_limpo.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    # verificações
    caixa = np.zeros(jp.shape[:2], bool)
    for r in rel:
        caixa[r["linhas"][0]:r["linhas"][1] + 1, r["caixa_x"][0]:r["caixa_x"][1] + 1] = True
    fora = int(((out != jp).any(-1) & ~caixa).sum())
    resid = []
    for r in rel:                                        # depois da limpeza: cada linha da caixa inteira = 1 só RGBA (= referência)
        for y in range(r["linhas"][0], r["linhas"][1] + 1):
            seg = out[y, r["caixa_x"][0]:r["caixa_x"][1] + 1]
            if len(np.unique(seg, axis=0)) != 1:
                resid.append(y)
    cores_jp = len(np.unique(jp.reshape(-1, 4), axis=0)); cores = len(np.unique(out.reshape(-1, 4), axis=0))
    novas = len(set(map(tuple, out.reshape(-1, 4))) - set(map(tuple, jp.reshape(-1, 4))))
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{nome}.gim"}).get(f"{nome}.gim")
    gim, aviso = encode_to_gim(p.read_bytes(), fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    info = dict(arquivo=f"image_event/{nome}.gim (Disco 2; não existe no Disco 1)", saida=str(p.relative_to(OUT)), md5_png=hashlib.md5(p.read_bytes()).hexdigest(),
                tamanho=list(out.shape[:2]), faixas=rel, px_alterados=int(mud.sum()), px_alterados_fora_das_caixas=fora,
                linhas_com_residuo_apos_limpeza=resid, cores_JP=cores_jp, cores=cores, cores_novas_fora_da_paleta_JP=novas,
                alfa_igual_JP=bool((out[..., 3] == jp[..., 3]).all()),
                ciclo_gim=dict(formato=fmt, px_diferentes=int((dd != out).any(-1).sum()), aviso=bool(aviso)),
                prova_cg307a=prova_cg307a(), historico=str(h.relative_to(OUT)))
    json.dump(info, open(TST / f"medidas_{nome}.json", "w"), indent=1, ensure_ascii=False)
    np.save(TST / f"{nome}_mapa_alterados.npy", mud)
    print(json.dumps({k: v for k, v in info.items() if k != "faixas"}, ensure_ascii=False, default=str)[:1500])
    for r in rel:
        print(" ", r["nome"], "| linhas", r["linhas"], "| caixa x", r["caixa_x"], "| ref", r["colunas_ref"], "| px", r["px_refeitos"],
              "| não reconstruíveis", r["linhas_nao_reconstruiveis"])


if __name__ == "__main__":
    main()
