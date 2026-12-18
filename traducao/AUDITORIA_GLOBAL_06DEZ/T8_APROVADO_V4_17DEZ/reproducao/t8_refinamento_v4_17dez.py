#!/usr/bin/env python3
"""T-8 (17/12/2026) — refinamento final de 14 páginas das Dicas = versão v4
(pedido AG/PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md).

Entrada (só leitura): T8_REVISAO_LINGUISTICA_17DEZ/envpsp_D{1,2}_T8_v3.tsv (v3; 44 alterações aprovadas pelo Mike em 17/12).
Só as 14 strings de V4 mudam; todas as outras linhas do envpsp ficam byte a byte iguais à v3 (conferido).
Quebra no MESMO padrão aprovado (t8_dicas_layout_17dez: título de 1 linha → 4×360 + 3×580 u; 2 linhas → 3×360 + 3×580),
pela DP ou pelas linhas escolhidas à mão em V4[...]["linhas"] (larguras conferidas por cabe()).
Saídas em T8_REFINAMENTO_V4_17DEZ/: envpsp_D{1,2}_T8_v4.tsv e REFINAMENTO_V4_17DEZ.tsv (JP, PT v3, PT v4, larguras, justificativa).
"""
import csv
import io
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import t8_dicas_layout_17dez as L  # noqa: E402

AG = AQUI.parent
T8C = AG / "T8_CORRECAO_COMPLETA_17DEZ"
T8R = AG / "T8_REVISAO_LINGUISTICA_17DEZ"
SAI = AG / "T8_REFINAMENTO_V4_17DEZ"
sys.path.insert(0, str(SAI))
from textos_v4 import V4  # noqa: E402  (textos e justificativas ficam num arquivo separado, de dados)


def main():
    mat = json.load(open(T8R / "MATERIAL_REVISAO.json", encoding="utf-8"))
    info = {}
    for e in mat:
        for p in e["paginas"]:
            info[(e["disco"], str(p["token"]))] = (e, p)
    diag = {(int(r["disco"]), r["token_pagina"]): r for r in csv.DictReader(open(T8C / "DIAGRAMACAO_DICAS_D1_D2.tsv", encoding="utf-8"),
                                                                             delimiter="\t")}
    env = {d: {r["token"]: r["pt"] for r in csv.DictReader(open(T8R / f"envpsp_D{d}_T8_v3.tsv", encoding="utf-8"), delimiter="\t")}
           for d in (1, 2)}
    assert len(V4) == 14, len(V4)
    novos, out, problemas = {1: {}, 2: {}}, [], []
    for (d, tok), v in sorted(V4.items()):
        e, p = info[(d, tok)]
        ant = env[d][tok]
        lims = L.LIM_2L if diag[(d, tok)]["linhas_titulo"] == "2" else L.LIM_1L
        corrido = " ".join(v["texto"].split())
        nova = v.get("linhas") or L.quebrar(corrido, lims) or []
        assert not nova or " ".join(nova).split() == corrido.split(), (d, tok, "linhas manuais ≠ texto")
        estado = "NAO_CABE" if not nova else ("OK" if L.cabe(nova, lims) else "FORA_DO_PERFIL")
        if estado != "OK":
            problemas.append((d, tok, estado))
        assert "_".join(nova) != ant, (d, tok, "igual à v3")
        novos[d][tok] = "_".join(nova)
        out.append([d, e["no"], tok, p["jp"], ant, "_".join(nova), " ".join(str(L.E4.W(x)) for x in nova), len(nova),
                    "manual" if v.get("linhas") else "DP", estado, v["justificativa"]])
    SAI.mkdir(parents=True, exist_ok=True)
    with open(SAI / "REFINAMENTO_V4_17DEZ.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["disco", "no", "token", "jp", "pt_v3", "pt_v4", "larguras_u", "n_linhas", "quebra", "estado", "justificativa"])
        w.writerows(out)
    for d in (1, 2):                               # mesmo método da v2/v3: edição por linha com round-trip conferido
        bruto = (T8R / f"envpsp_D{d}_T8_v3.tsv").read_bytes().decode("utf-8")
        linhas = bruto.split("\n")
        orig = list(linhas)
        ip = linhas[0].split("\t").index("pt")
        n = 0
        for k, ln in enumerate(linhas):
            if not ln or "\t" not in ln:
                continue
            campos = next(csv.reader([ln], delimiter="\t"))
            if campos[0] in novos[d]:
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                assert buf.getvalue() == ln, campos[0]
                campos[ip] = novos[d][campos[0]]
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                linhas[k] = buf.getvalue()
                n += 1
        assert n == len(novos[d]), (d, n, len(novos[d]))
        dif = sum(1 for a, b in zip(orig, linhas) if a != b)
        assert dif == n and len(orig) == len(linhas), (d, dif, n)
        (SAI / f"envpsp_D{d}_T8_v4.tsv").write_bytes("\n".join(linhas).encode("utf-8"))
    print("strings alteradas:", {d: len(v) for d, v in novos.items()}, "| problemas:", problemas or "nenhum")
    for x in out:
        print(f"\nD{x[0]} No{x[1]:02d} {x[2]} [{x[6]}] {x[8]} {x[9]}")
        for ln in x[5].split("_"):
            print("   |", ln)


if __name__ == "__main__":
    main()
