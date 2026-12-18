#!/usr/bin/env python3
"""Fase 13: TESTES_PPSSPP_F13.tsv — resultado no jogo de cada fala alterada na candidata (evidencias/execucoes/f13__*.json).
Conferência métrica (medidor da Fase 12) + conferência visual registrada abaixo para falas fora do conteúdo reservado."""
import csv
import json
from pathlib import Path

F13 = Path(__file__).resolve().parents[1]
EXE = Path("/home/mike/Documentos/Oreimo/testes/inspecao_f13/execucoes")
# conferências visuais feitas pelo Claude nas capturas (só falas FORA do conteúdo reservado)
VISUAL = {
    ("_CKUR_0000A", 331): "captura estável pegou o quadro no meio do desenho ('...usando rou', alternando com o texto completo "
                          "sem botão); o quadro p/ mostra as 3 linhas completas",
    ("_DSAO_0030A", 153): "visto: 'Tem péssima fama na escola, os kouhais te chamam / de \"Veterano do Assédio\",' — completo; "
                          "desvio −3,1 px vem do glifo final ('chamam')",
    ("_GSEN_0029E", 38): "visto: 'Que horror! Mesmo depois de adulto, continua / o Veterano do Assédio? Kyaaa!' — completo e "
                         "dentro da caixa; o x = 441 medido vem do cenário atrás da caixa semitransparente (rosto/óculos de um "
                         "personagem), o texto termina em x ≈ 383",
    ("_FAYA_0028A", 55): "visto: 'Enquanto olhávamos os doces na frente da loja, / a vendedora falou lá de dentro.' — completo; "
                         "desvio −4,1 px vem do glifo final (',')",
}


def main():
    alvos = json.loads((F13 / "evidencias/alvos_f13.json").read_text(encoding="utf-8"))
    res = {}
    for p in sorted((F13 / "evidencias/execucoes").glob("f13__*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for a in d["alvos"]:
            for e in a["caixas"]:
                k = (a["cena"], e["bloco"])
                if e.get("capturada") and (k not in res or (not res[k][2].get("ok") and e["medida"]["ok"])):
                    res[k] = (d["execucao"], e, e["medida"], d)
    out = []
    for a in alvos:
        b = a["blocos_emitidos"][0]
        k = (a["cena"], b)
        if k not in res:
            out.append([a["cena"], a["idx_jp"], b, a["escopo"], "—", "—", "—", "—", "—", "NÃO ALCANÇADA",
                        "ramo do Record 45 (obtido só em _KIFK_0007A@81, outro ramo condicional; cadeia de ~15 cenas)"
                        if a["cena"] == "_KIFK_0022A" else "não alcançada nesta rodada"])
            continue
        ex, e, m, d = res[k]
        linhas = [l for l in m["linhas"] if "x_fim" in l]
        vis = VISUAL.get(k, "")
        st = ("CONFERIDA (métrica)" if m["ok"] else ("CONFERIDA (visual)" if vis else "FALHA"))
        out.append([a["cena"], a["idx_jp"], b, a["escopo"], ex, e["captura"], len(linhas),
                    max((abs(l.get("desvio_px", 0)) for l in linhas if not l.get("escala")), default="—"),
                    max((l["x_fim"] for l in linhas), default="—"), st,
                    vis or ("conteúdo reservado: só métrica" if a["escopo"] == "OBJETIVA" else "")])
    cab = ["cena", "idx_jp", "bloco_emitido", "escopo", "execucao", "quadro", "linhas_com_tinta", "maior_desvio_px",
           "maior_x_da_tinta", "resultado", "observacao"]
    with open(F13 / "TESTES_PPSSPP_F13.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(out)
    import collections
    print(collections.Counter(r[9] for r in out))
    for r in out:
        if not r[9].startswith("CONFERIDA (m"):
            print(r[0], r[1], r[9], r[10][:80])


if __name__ == "__main__":
    main()
