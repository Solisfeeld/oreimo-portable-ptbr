import sys
from analise_offset import load, analisar, ISO_JP, ISO_V4
from collections import Counter
rj, rv = load(ISO_JP), load(ISO_V4)
cena, a0, a1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
oj, ov, mapa, extras, prob, saltos = analisar(rj, rv, cena)
print("tipos JP:", Counter(b.type for b in oj.blocks))
inv = {v:k for k,v in mapa.items()}
for j in range(mapa[a0], mapa[min(a1, len(oj.blocks))]):
    bv = ov.blocks[j]; a = inv.get(j)
    jt = oj.blocks[a].text if a is not None else "(continuação inserida)"
    print(f"V4@{j:3d} <- JP@{a if a is not None else '--':>3} tipo {bv.type} id {bv.msg_id}\n    JP: {jt}\n    V4: {bv.text}")
