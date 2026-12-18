#!/usr/bin/env python3
"""T-8 (17/12/2026) — conferência da v4: CONFERENCIA_14_REFINAMENTOS.md (só os 14 casos refinados: JP, PT v3, PT v4, justificativa,
medidas reais e par ANTES × DEPOIS) e APROVADAS_V3_44.tsv (as 44 alterações da v3 aprovadas pelo Mike em 17/12, inalteradas na v4).
Só leitura das tabelas de T8_REVISAO_LINGUISTICA_17DEZ e T8_REFINAMENTO_V4_17DEZ."""
import csv
import sys
from pathlib import Path
csv.field_size_limit(sys.maxsize)
AG = Path(__file__).resolve().parents[1]
R3, R4 = AG / "T8_REVISAO_LINGUISTICA_17DEZ", AG / "T8_REFINAMENTO_V4_17DEZ"


def unq(s):
    return s[1:-1].replace('""', '"') if len(s) >= 2 and s[0] == s[-1] == '"' else s


def tab(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))


r3, r4 = tab(R3 / "REVISAO_LINGUISTICA_17DEZ.tsv"), tab(R4 / "REFINAMENTO_V4_17DEZ.tsv")
med = {r["token"] + "/" + r["pagina"][1]: r for r in tab(R4 / "MEDIDAS_V4.tsv")}
k4 = {(r["disco"], r["token"]) for r in r4}
apr = [r for r in r3 if (r["disco"], r["token"]) not in k4]
assert len(r4) == 14 and len(apr) == 44 and k4 <= {(r["disco"], r["token"]) for r in r3}
with open(R4 / "APROVADAS_V3_44.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "no", "token", "tipo", "pt_v3_aprovado"])
    for r in apr:
        w.writerow([r["disco"], r["no"], r["token"], r["tipo"], unq(r["pt_v3"])])
o = ["# T-8 — refinamento final: os 14 casos (v3 → v4)", "",
     "Pedido: `AG/PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md`. Gerado por `AG/scripts/t8_relatorio_v4_17dez.py`.",
     "", "* As outras 44 alterações da v3 (aprovadas pelo Mike) estão idênticas na v4 (`APROVADAS_V3_44.tsv`).",
     "* \"/\" = quebra de linha real da página no jogo (no JP, a do original).",
     "* Medidas na captura real em software 1× da ISO v4. Tinta na figura e no rodapé em px; x máximo das linhas ao lado da figura",
     "  (limite 294); última tinta (limite 243).",
     "* Captura ANTES (v3) × DEPOIS (v4): `conferencia/PAR_<página>.png`.",
     "* ISOs de teste v4: `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v4.iso` e `…_D2_…_v4.iso`.", ""]
disco = None
for r in r4:
    if r["disco"] != disco:
        disco = r["disco"]
        o += ["", f"## Disco {disco}", ""]
    m = next(v for k, v in med.items() if k == r["token"] + "/" + r["disco"])
    o += [f"### D{r['disco']} No. {int(r['no']):02d} — {m['pagina'].split('_')[-1]} (token {r['token']})", "",
          f"* **JP:** {r['jp'].replace('_', ' / ')}",
          f"* **PT v3:** {unq(r['pt_v3']).replace('_', ' / ')}",
          f"* **PT v4:** {unq(r['pt_v4']).replace('_', ' / ')}",
          f"* **Justificativa:** {unq(r['justificativa'])}",
          f"* **Medidas (v4, sw 1×):** figura {m['tinta_na_figura_px']} px; rodapé {m['faixas_no_rodape']}; x máx "
          f"{m['x_max_ao_lado_da_figura']}; última tinta y {m['ultima_tinta_y']}; larguras {r['larguras_u']} u ({r['quebra']})",
          f"* **Captura ANTES × DEPOIS:** `conferencia/PAR_{m['pagina']}.png`", ""]
(R4 / "CONFERENCIA_14_REFINAMENTOS.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print("casos", len(r4), "aprovadas", len(apr))
