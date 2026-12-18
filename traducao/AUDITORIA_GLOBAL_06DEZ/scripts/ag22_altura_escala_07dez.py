#!/usr/bin/env python3
"""AG22 (07/12/2026): altura das caixas com texto ampliado ｛N：…｝. Só leitura.
Para cada bloco de texto (tipo 100/104) do OBJ final: linhas = texto dividido por ＿; altura da linha = maior escala presente nela
(texto fora de comando = 100); altura da caixa = soma. Calibração: a mesma conta nos OBJ do JP (que não transbordam no jogo).
Uso: SAIDA_TSV ISO_PT disco"""
import re
import sys
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
ESC = re.compile(r"｛(\d+)：([^｝]*)｝")


def alturas(txt):
    corpo = osc.split_speaker(txt)[1] if "「" in txt else txt
    hs = []
    for ln in corpo.split("＿"):
        fora = ESC.sub("", ln).strip("「」 ")
        esc = [int(m.group(1)) for m in ESC.finditer(ln) if m.group(2).strip()]
        hs.append(max(esc + ([100] if fora else [])) if (esc or fora) else 100)
    return hs


def varrer(rd):
    out = []
    for c in rd.scene_names():
        try:
            o = osc.parse_obj(rd.obj(c))
        except Exception:
            continue
        for i, b in enumerate(o.blocks):
            if b.type in (100, 104) and b.text and "｛" in b.text:
                hs = alturas(b.text)
                out.append((c, i, sum(hs), hs, b.text))
    return out


saida, iso, disco = sys.argv[1], sys.argv[2], sys.argv[3]
jp = varrer(osc.ResDat.load(ROOT / "build" / "extraido" / f"disco{disco}_jp" / "RES.DAT"))
pt = varrer(osc.ResDat(isofs.read_file(iso, "/PSP_GAME/INSDIR/RES.DAT")))
mj = max(s for *_x, s, _h, _t in [(a, b, s, h, t) for a, b, s, h, t in jp]) if jp else 0
print("JP: caixas com escala", len(jp), "altura máx", mj, Counter(s for _a, _b, s, _h, _t in jp).most_common(8))
print("PT: caixas com escala", len(pt), "altura máx", max((s for _a, _b, s, _h, _t in pt), default=0),
      Counter(s for _a, _b, s, _h, _t in pt).most_common(8))
acima = sorted([r for r in pt if r[2] > mj], key=lambda r: -r[2])
with open(saida, "w", encoding="utf-8") as f:
    f.write(f"# altura máxima no JP (mesmo disco) = {mj}; listadas as caixas PT acima dela\ncena\tbloco_pt\taltura\tlinhas\ttexto\n")
    for c, i, s, hs, t in acima:
        f.write(f"{c}\t{i}\t{s}\t{'+'.join(map(str, hs))}\t{t}\n")
print("PT acima do máx do JP:", len(acima))
for r in acima[:15]:
    print(r[0], r[1], r[2], r[3], r[4][:110])
