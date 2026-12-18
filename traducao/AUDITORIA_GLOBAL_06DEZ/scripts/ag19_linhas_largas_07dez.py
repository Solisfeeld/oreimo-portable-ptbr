#!/usr/bin/env python3
"""AG19 (07/12/2026): todas as unidades (D1 e D2, arquivos de cena oficiais) cuja caixa montada pelo layout do construir.py tem linha
acima de 480 unidades da fonte (1 u ≈ 0,75 px; texto começa em x≈64; a caixa comporta ~512 u até x≈448; 555 u chegam a x≈480, a borda
da tela). Só leitura. Uso: ag19_linhas_largas_07dez.py SAIDA.tsv"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir as C  # noqa
import tradfile  # noqa
lin = ["disco\tcena\tidx\ttipo\tlocutor\tlargura_u\tx_fim_px_aprox\tlinha\tpalavra_mais_longa"]
for d in ("1", "2"):
    for f in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt")):
        for e in tradfile.parse(f)[1]:
            if not e.pt or e.type not in (100, 104):
                continue
            body = e.pt.replace("¶", "¶")
            sp = bool(e.speaker_jp)
            try:
                caixas = C.layout(body, sp)
            except Exception as ex:  # noqa
                continue
            for cx in caixas:
                for ln in cx:
                    w = C.width(ln, sp)
                    if w > C.MAX_WIDTH:
                        tok = max(ln.replace("＿", " ").split(" "), key=lambda t: C.width(t, False))
                        lin.append(f"{d}\t{f.stem}\t{e.idx}\t{e.type}\t{e.speaker_jp or ''}\t{w}\t{round(64 + w * 0.75)}\t{ln[:90]}\t{tok[:60]}")
Path(sys.argv[1]).write_text("\n".join(lin) + "\n")
print(len(lin) - 1, "linhas acima de", C.MAX_WIDTH)
print("\n".join(lin[1:40]))
