#!/usr/bin/env python3
"""Fase 11: o que aconteceria se as 2.567 fossem importadas com o construtor OFICIAL atual (sem o patch dos Records)?
Constrói em memória as cenas do ensaio com o módulo oficial e com o experimental e passa o oráculo (somente leitura)."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F11 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AP / "FASE10_TESTE_CONJUNTO/scripts"))
import verificar_pre_build as PB  # noqa: E402

ENS = ROOT / "build/fase11/raiz/traducao/disco2/cenas"


def main():
    rj = PB.OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    nomes = PB.construir.load_names(disco="2")
    res = {"oficial": [], "experimental": []}
    for sc in rj.scene_names():
        p = ENS / f"{sc}.txt"
        if not p.exists():
            continue
        ent = PB.tradfile.parse(p)[1]
        jp = rj.obj(sc)
        for nome, M in (("oficial", PB.OF), ("experimental", PB.T9.EX)):
            ob, mp, n, _ = PB.construir_cena(M, jp, ent, nomes)
            e, _ = PB.T9.conferir_emitido(jp, ob, mp, n)
            res[nome] += [[sc] + list(map(str, x)) for x in e]
    (F11 / "evidencias/construtor_oficial_x_experimental.json").write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                                                            encoding="utf-8")
    for k, v in res.items():
        print(k, len(v), v)


if __name__ == "__main__":
    main()
