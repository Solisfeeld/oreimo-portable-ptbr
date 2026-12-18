#!/usr/bin/env python3
"""T-8 (17/12/2026) — documento de conferência da revisão linguística (v3), gerado da tabela (nada transcrito à mão).
Entrada: T8_REVISAO_LINGUISTICA_17DEZ/REVISAO_LINGUISTICA_17DEZ.tsv + MEDIDAS_V3.tsv. Saída: CONFERENCIA_CASOS_REVISADOS.md (só os casos
alterados: JP, EN, PT vigente v2, PT revisado v3, justificativa, medidas e a folha ANTES × DEPOIS de captura real).
"""
import csv
from pathlib import Path

SAI = Path(__file__).resolve().parents[1] / "T8_REVISAO_LINGUISTICA_17DEZ"


def linhas(t):
    return " / ".join(t.split("_"))


def main():
    rev = list(csv.DictReader(open(SAI / "REVISAO_LINGUISTICA_17DEZ.tsv", encoding="utf-8"), delimiter="\t"))
    med = {r["token"]: r for r in csv.DictReader(open(SAI / "MEDIDAS_V3.tsv", encoding="utf-8"), delimiter="\t")}
    pag = {r["token"]: r["pagina"] for r in med.values()}
    out = ["# T-8 — revisão linguística das Dicas: casos alterados (v3)\n",
           "Gerado por `AG/scripts/t8_relatorio_v3_17dez.py` a partir de `REVISAO_LINGUISTICA_17DEZ.tsv` e `MEDIDAS_V3.tsv`.",
           "\"/\" = quebra de linha real da página. EN = texto da entrada inteira no EN (as páginas do EN não coincidem com as do JP).",
           "Medidas: captura real software 1× da ISO v3; tinta na figura e no rodapé em px; x máximo das linhas ao lado da figura "
           "(limite 294); última tinta (limite 243).\n"]
    for d in ("1", "2"):
        out.append(f"\n## Disco {d}\n")
        for r in (x for x in rev if x["disco"] == d):
            no = int(r["no"])
            if r["tipo"] == "titulo":
                m = next((v for v in med.values() if v["pagina"].startswith(f"D{d}_No{no:02d}_p1")), None)
                img = f"conferencia/PAR_D{d}_No{no:02d}_p1.png"
                out += [f"### D{d} No. {no:02d} — TÍTULO (token {r['token']})\n", f"* **JP:** {r['jp']}", f"* **EN:** {r['en_entrada']}",
                        f"* **PT vigente (v2):** {r['pt_v2']}", f"* **PT revisado (v3):** {r['pt_v3']}",
                        f"* **Justificativa:** {r['justificativa']}",
                        f"* **Medida:** título até x {m['x_max_titulo'] if m else 'n/d'} (limite 292); ver também a página 1 abaixo.",
                        f"* **Captura ANTES × DEPOIS:** `{img}`\n"]
                continue
            m = med[r["token"]]
            out += [f"### D{d} No. {no:02d} — {m['pagina'].split('_')[2]} (token {r['token']})\n", f"* **JP:** {r['jp']}",
                    f"* **EN (entrada):** {r['en_entrada']}", f"* **PT vigente (v2):** {linhas(r['pt_v2'])}",
                    f"* **PT revisado (v3):** {linhas(r['pt_v3'])}", f"* **Justificativa:** {r['justificativa']}",
                    f"* **Medidas (v3, sw 1×):** figura {m['tinta_na_figura_px']} px; rodapé {m['faixas_no_rodape']}; "
                    f"x máx {m['x_max_ao_lado_da_figura']}; última tinta y {m['ultima_tinta_y']}; larguras {r['larguras_u']} u",
                    f"* **Captura ANTES × DEPOIS:** `conferencia/PAR_{pag[r['token']]}.png`\n"]
    (SAI / "CONFERENCIA_CASOS_REVISADOS.md").write_text("\n".join(out), encoding="utf-8")
    print(len(rev), "casos")


if __name__ == "__main__":
    main()
