#!/usr/bin/env python3
"""VARIANTES DE SOMBRA (20/11) — só a opacidade da sombra muda; NÃO substitui nem promove nada.
Auditoria (auditoria_cg30x_sombra.py): sombra original = 0,50 em CG302A–CG306A e 0,34 no CG307A (as duas linhas); as PT usavam 0,465
(ajuste inicial que misturava arquivos). Aqui a MESMA composição aprovada de cada arquivo (mesmos glifos, vãos, posições, fundo) é refeita
com a opacidade do original do próprio arquivo. As saídas vão para candidatas/_variantes_CG30x_sombra/ (os scripts originais escrevem em
caminhos fixos; aqui P.SAI e C.TST são redirecionados para essa pasta — nenhum arquivo aprovado é tocado).
  build/venv/bin/python cg30x_variantes_sombra.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

K_ORIGINAL = {"CG302A": 0.50, "CG303A": 0.50, "CG304A": 0.50, "CG305A": 0.50, "CG306A": 0.50, "CG307A": 0.34}
DEST = C.OUT / "candidatas/_variantes_CG30x_sombra"


def main():
    DEST.mkdir(parents=True, exist_ok=True); tst_orig, sai_orig = C.TST, P.SAI
    import shutil
    for f in ("mascaras.npz", "mascaras.json"):                  # entradas (as máscaras dos glifos) copiadas, sem mudança
        shutil.copy2(tst_orig / f, DEST / f)
    import cg302a_pt as Q, cg303a_pt as R, cg30x_manual_pt as MP
    rel = {}
    try:
        C.TST = DEST; P.SAI = DEST
        for n, k in K_ORIGINAL.items():
            P.K = k
            if n == "CG302A":
                Q.main()
            elif n == "CG303A":
                R.main()
            else:
                MP.main(n)
            src = DEST / f"{n}_pt_manual.png"; dst = DEST / f"{n}_pt_sombra_{str(k).replace('.', '')}.png"; src.replace(dst)
            rel[n] = dict(k=k, arquivo=str(dst.relative_to(C.OUT)))
    finally:
        C.TST, P.SAI = tst_orig, sai_orig; P.K = 0.465
    # conferência: em relação à PT aprovada/atual, só pixels de SOMBRA podem mudar (o branco da letra é o mesmo)
    apr = {"CG307A": "CG307A_pt_manual.png"}
    for n, r in rel.items():
        a = C.rgba(C.OUT / "candidatas/_pt_CG30x" / apr.get(n, f"{n}_pt_APROVADA_20nov.png")); v = C.rgba(C.OUT / r["arquivo"])
        fundo = C.rgba(C.SAI / (f"{n}_fundo_limpo_v2.png" if (C.SAI / f"{n}_fundo_limpo_v2.png").exists() else f"{n}_fundo_limpo.png"))
        dif = (a != v).any(-1); branco = (a[..., :3] >= 250).all(-1)
        r.update(px_diferentes_da_aprovada=int(dif.sum()), px_brancos_diferentes=int((dif & branco).sum()),
                 fora_do_texto_igual_ao_fundo=bool(((v != fundo).any(-1) & ~((a != fundo).any(-1))).sum() == 0))
    json.dump(rel, open(DEST / "variantes.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(rel, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
