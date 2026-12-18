#!/usr/bin/env python3
"""Fase 10: compara as trilhas do oráculo de _GSEN_0024A (ISO conjunta, A1/A2) com a JP original (Fase 8), mapeando os
índices JP → RT pelo mapa do construtor experimental (somente leitura)."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verificar_pre_build as PB  # noqa: E402

E8, E10 = ROOT / "testes/inspecao_v4_f8/execucoes", ROOT / "testes/inspecao_v4_f10/execucoes"


def trilha(p):
    return [x["bloco"] if isinstance(x, dict) else x for x in json.loads((p / "relatorio.json").read_text())["trilha"]]


def main():
    rj = PB.OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    ent = PB.tradfile.parse(PB.SANDBOX / "traducao/disco2/cenas/_GSEN_0024A.txt")[1]
    _, mp, n, _ = PB.construir_cena(PB.T9.EX, rj.obj("_GSEN_0024A"), ent, PB.construir.load_names(disco="2"))
    m = lambda j: mp.get(j, j)  # noqa: E731
    res = []
    for jp, f10, f8 in [("jp_G2_record_direita", "_GSEN_0024A_A1_record54_direita", "v4exp_G2_record_direita"),
                        (None, "_GSEN_0024A_A2_record_esquerda", "v4exp_G2_record_esquerda")]:
        t10 = trilha(E10 / f10)
        t8 = trilha(E8 / f8)
        linha = {"execucao": f10, "blocos": len(t10), "igual_fase8_exp": t10 == t8}
        if jp:
            # os dois roteiros param ao chegar ao bloco 300 (--ate-bloco 300): na JP isso é JP 300 = RT 302, além do ponto de
            # parada da RT; compara-se até o RT 300
            tj = [m(b) for b in trilha(E8 / jp) if m(b) <= 300]
            # a RT tem caixas de continuação a mais: a trilha JP mapeada tem de ser subsequência da RT, e o que sobra só continuações
            extra = [b for b in t10 if b not in tj]
            linha.update(jp_mapeada_subsequencia=all(b in t10 for b in tj), so_na_rt=extra,
                         so_na_rt_sao_continuacoes=sorted(set(range(n)) - set(mp.values())) and all(b not in mp.values() for b in extra))
        res.append(linha)
        print(linha)
    (PB.F10 / "evidencias" / "comparacao_trilhas_0024A.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
