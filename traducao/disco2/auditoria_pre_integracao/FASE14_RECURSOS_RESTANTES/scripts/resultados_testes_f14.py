#!/usr/bin/env python3
"""Fase 14: TESTES_PPSSPP_F14.tsv — resultado no jogo de cada recurso testado (evidencias/resultados_testes_f14.json,
gerado por analisar_testes_f14.py) + a conferência visual feita pelo Claude nas capturas (VISUAL abaixo).
Separação exigida: validação técnica (ISO) ≠ visual automatizada (PPSSPP + correlação) ≠ revisão linguística ≠ humana."""
import csv
import json
from pathlib import Path

F14 = Path(__file__).resolve().parents[1]
# conferências visuais feitas pelo Claude nas capturas (capturas/testes/)
VISUAL = {
    "BKIR_0004TB": "visto: balão de espinhos 'Tá errado!' inteiro sobre a Kanako; a correlação ficou baixa pelo cenário colorido atrás",
    "CKUR_0005TB": "visto: 'Vamos numa loja de eletrônicos?' passa da borda do balão com o anel verde (estilo aprovado no Disco 1), "
                   "inteiro na tela",
    "CG303A": "visto: 'Mudança de perspectiva' / 'Visão do Kyousuke' nítidos, sem resto do texto JP",
    "CG307A": "visto: 'Mudança de perspectiva' / 'um interlúdio'",
    "CG310A": "visto: 'Mudança de perspectiva' / 'Visão da Kanako'",
    "CG201C": "visto: 'AAAI~' sobre o balão de pensamento, legível sob a caixa de texto",
}
EXTRAS = [
    ["extras: cabeçalho et_bg2 '_Extras'", "f14_extras_album", "sel_0–4", "—", "—", "—",
     "visto: '…_Extras' na arte da Bajeena (et_bg2); rótulos dos ícones em JP (et_icon: pendente, esperado)", "não"],
    ["minijogo: bd_tbg/bd_tmenu (já PT antes)", "f14_extras_album", "album_0–3 (o roteiro antigo entrou no quebra-blocos)", "—", "—", "—",
     "visto: '■quebra-blocos troca-roupa' e 'Iniciar / Ajuda / Sair' (imagens já existentes; não são da F14)", "não"],
    ["álbum", "f14_album", "album_0, album_d*, album_r*", "—", "—",
     "INCONCLUSIVO: o save descartável não tem CG liberada; cada entrada mostra '-----' no lugar do título",
     "títulos não exibidos sem CG liberada; o AlbumList.txt foi conferido na ISO (verificacao_iso_f14). Observação à parte: o "
     "cabeçalho 'Álbum' (envpsp 3262, já PT antes da F14) aparece com o acento inclinado como 'À' — glifo da fonte, a investigar", "não"],
]


def main():
    r = json.loads((F14 / "evidencias/resultados_testes_f14.json").read_text(encoding="utf-8"))
    out = []
    for x in r["replicas"]:
        vis = VISUAL.get(x["imagem"], "")
        out.append([f"balão {x['imagem']}", x["execucao"], x.get("quadro", "—"), f"{x.get('corr_pt', '—')} × JP {x.get('corr_jp', '—')}",
                    "sim" if x.get("ramo_com_replica") else "não", x["resultado"], vis or "—", "não"])
    for x in r["cartoes"]:
        vis = VISUAL.get(x["cg"], "")
        out.append([f"imagem {x['cg']}", x["execucao"], x.get("quadro", "—"), f"{x.get('corr_pt', '—')} × JP {x.get('corr_jp', '—')}",
                    "—", x["resultado"], vis or "—", "não"])
    out += EXTRAS
    cab = ["recurso", "execucao", "quadro", "correlacao_pt_x_jp", "ramo_com_replica_na_trilha", "resultado_automatico",
           "conferencia_visual_claude", "revisao_humana"]
    with open(F14 / "TESTES_PPSSPP_F14.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(out)
    import collections
    print(collections.Counter(o[5] for o in out))


if __name__ == "__main__":
    main()
