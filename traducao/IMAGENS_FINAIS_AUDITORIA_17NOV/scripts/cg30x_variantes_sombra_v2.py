#!/usr/bin/env python3
"""VARIANTES DE SOMBRA v2 (20/11) — SÓ a intensidade da sombra muda; nada é substituído nem promovido.
Sombra de referência POR FAIXA (candidatas/_testes_CG30x/sombra_por_faixa.json): mediana da opacidade medida no texto latino
renderizado pelo próprio JP de cada arquivo (faixa superior: "Changing Perspective"; inferior: o texto todo no CG302A/CG307A e só o
"View" nos CG303A–CG306A, que têm kanji antes). O EN desses nomes foi re-renderizado com outra sombra e não serve de referência de sombra.
Garantia de que só a sombra muda:
  1. a composição aprovada de cada arquivo é refeita duas vezes, sem quantizar: com a sombra antiga (0,465) e com a nova (por faixa);
  2. pixels "de sombra" = os que mudam entre as duas (onde s = K·w(x−1,y−1) > 0);
  3. imagem = PT APROVADA com SÓ esses pixels trocados pelo valor novo; os demais ficam FIXOS (valores aprovados, exatos);
  4. a paleta (≤ 256) só escolhe cores para os pixels de sombra.
Saídas: candidatas/_variantes_CG30x_sombra/v2_por_faixa/<CG>_pt_sombra_v2.png + variantes_v2.json (hashes, erros)
  build/venv/bin/python cg30x_variantes_sombra_v2.py
"""
import hashlib, json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

ARQS = ["CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A"]
APROV = {n: f"{n}_pt_APROVADA_20nov.png" for n in ARQS[:5]}; APROV["CG307A"] = "CG307A_pt_manual.png"
DEST = C.OUT / "candidatas/_variantes_CG30x_sombra/v2_por_faixa"; TMP = DEST / "_tmp"


def compor(n, k_sup, k_inf):
    """refaz a composição aprovada com sombras dadas; devolve a imagem NÃO quantizada e a máscara do texto"""
    import cg302a_pt as Q, cg303a_pt as R, cg30x_manual_pt as MP
    captura = {}; pal_orig = CAM.paleta_final; apl_orig = P.aplicar
    def pal(out, jp, fixos):
        captura["out"] = out.copy(); captura["texto"] = ~fixos; return pal_orig(out, jp, fixos)
    def apl(bg, W, y_base, **kw):
        P.K = k_sup if y_base == 227 else k_inf; return apl_orig(bg, W, y_base, **kw)
    tst, sai = C.TST, P.SAI
    try:
        CAM.paleta_final = pal; P.aplicar = apl; C.TST = TMP; P.SAI = TMP
        (Q.main if n == "CG302A" else R.main if n == "CG303A" else (lambda: MP.main(n)))()
    finally:
        CAM.paleta_final = pal_orig; P.aplicar = apl_orig; C.TST = tst; P.SAI = sai; P.K = 0.465
    return captura["out"].astype(int), captura["texto"]


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    for f in ("mascaras.npz", "mascaras.json"):
        shutil.copy2(C.TST / f, TMP / f)
    ref = json.load(open(C.TST / "sombra_por_faixa.json")); rel = {}
    for n in ARQS:
        ks, ki = ref[n]["superior_JP"]["mediana"], ref[n]["inferior_JP"]["mediana"]
        velho, txt = compor(n, 0.465, 0.465); novo, _ = compor(n, ks, ki)
        apr = C.rgba(C.OUT / "candidatas/_pt_CG30x" / APROV[n]); jp = C.jp(n)
        sombra = (velho != novo).any(-1)                                    # só onde a sombra muda o valor
        alvo = apr.copy(); alvo[sombra] = novo[sombra]
        r, ncores = CAM.paleta_final(alvo, jp, ~sombra); rr = r.astype(int)
        # empate: se o valor APROVADO do pixel de sombra já está tão perto do valor novo quanto a cor escolhida (e é uma cor da
        # paleta final), fica o valor aprovado — nada muda sem necessidade
        pal = set(map(tuple, rr.reshape(-1, 4)))
        for y, x in zip(*np.where(sombra)):
            ea = np.abs(apr[y, x] - novo[y, x]).max(); ec = np.abs(rr[y, x] - novo[y, x]).max()
            if ea <= ec and tuple(apr[y, x]) in pal:
                rr[y, x] = apr[y, x]
        r = rr.astype(np.uint8)
        p = DEST / f"{n}_pt_sombra_v2.png"; Image.fromarray(r, "RGBA").save(p)
        mud = (rr != apr).any(-1); branco = (apr[..., :3] >= 250).all(-1)
        erro = np.abs(rr - novo).max(-1)[sombra]
        rel[n] = dict(sombra_superior=ks, sombra_inferior=ki, arquivo=str(p.relative_to(C.OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(),
                      sha256=hashlib.sha256(p.read_bytes()).hexdigest(), px_de_sombra=int(sombra.sum()), px_alterados=int(mud.sum()),
                      px_alterados_fora_da_sombra=int((mud & ~sombra).sum()), px_brancos_alterados=int((mud & branco).sum()),
                      quantizacao_sombra_max=int(erro.max()), quantizacao_sombra_media=round(float(erro.mean()), 2), cores=int(ncores),
                      alfa_igual_aprovada=bool((rr[..., 3] == apr[..., 3]).all()))
        print(n, json.dumps({k: v for k, v in rel[n].items() if k not in ("sha256",)}, ensure_ascii=False))
    shutil.rmtree(TMP)
    json.dump(rel, open(DEST / "variantes_v2.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
