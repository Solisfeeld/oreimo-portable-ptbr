#!/usr/bin/env python3
"""T-8 (17/12/2026) — prova ESTÁTICA de área sem uso no EBOOT do D1 (EN decifrado, base do eboot_pt.py) para o código do título em 2 linhas.

Método (conservador):
* Tabela de relocação PSP (tipo 0x700000a0): todo endereço de código que o programa pode obter vem de uma relocação — R_MIPS_26 (jal/j),
  HI16/LO16 (endereço montado em registrador: ponteiro de função) ou R_MIPS_32 (vtables, tabelas de ponteiros, exports, switch).
* Nós = todo endereço de .text que é alvo de relocação. A "função" de um nó vai até o próximo nó (se uma função morta não tiver nó
  próprio, o corpo dela fica com a anterior: erro só para o lado seguro).
* Raízes = nós cujo endereço é obtido por HI16/LO16 ou R_MIPS_32 (podem ser chamados indiretamente) + os do segmento de exports.
* Arestas = execução contínua para o nó seguinte quando o corpo não termina em jr/j/b; j/jal dentro do corpo de uma função alcançada. Branches PC-relativos ficam dentro do corpo (o GCC usa `j` em chamadas de cauda),
  e qualquer branch que saia do corpo é tratado como aresta.
* Morta = função não alcançada a partir das raízes. Candidata = faixa contígua de uma função morta, sem nenhuma POSIÇÃO de relocação
  (o carregador não mexe nela) e sem nenhum ALVO de relocação.
Saída: <pasta>/area_eboot_candidatas.json
"""
import json, struct, sys, bisect
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import mipsdis as M

ELF = ROOT / "build/eboot/EBOOT_en_dec.elf"
d = open(ELF, "rb").read()
W = lambda a: struct.unpack_from("<I", d, a + 0xC0)[0]
TEXT_FIM = 0x209fb0
SEG = [0x0, 0x281358]
REL_OFF, REL_SZ = 0x282ab8, 0xd9bd8

pos_rel, alvo26, raiz = set(), set(), set()
hi = None
for i in range(0, REL_SZ, 8):
    o, info = struct.unpack_from("<2I", d, REL_OFF + i)
    t, ob, ab = info & 0xFF, (info >> 8) & 0xFF, (info >> 16) & 0xFF
    a = SEG[ob] + o
    if ob == 0:
        pos_rel.add(a)
    if ab != 0:
        if t == 5: hi = None
        continue
    w = W(a)
    if t == 4:
        alvo26.add((w & 0x3FFFFFF) << 2)
    elif t == 2:
        raiz.add(w)
    elif t == 5:
        hi = w
    elif t == 6 and hi is not None:
        v = ((hi & 0xFFFF) << 16) + struct.unpack("<h", struct.pack("<H", w & 0xFFFF))[0]
        raiz.add(v)
raiz = {x for x in raiz if x < TEXT_FIM}
nos = sorted({x for x in (alvo26 | raiz) if x < TEXT_FIM} | {0})
fim_de = {n: (nos[i + 1] if i + 1 < len(nos) else TEXT_FIM) for i, n in enumerate(nos)}
dono = lambda a: nos[bisect.bisect_right(nos, a) - 1]

def saidas(n):
    out = set()
    for a in range(n, fim_de[n], 4):
        w = W(a); op = w >> 26
        if op in (2, 3):
            out.add(dono((w & 0x3FFFFFF) << 2))
        elif op in (1, 4, 5, 6, 7, 20, 21, 22, 23) or (op == 0x11 and (w >> 21) & 31 == 8):
            alvo = a + 4 + (struct.unpack("<h", struct.pack("<H", w & 0xFFFF))[0] << 2)
            if not (n <= alvo < fim_de[n]) and 0 <= alvo < TEXT_FIM:
                out.add(dono(alvo))
    # execução contínua: se o corpo não termina em salto incondicional (jr, j, b), o nó seguinte também roda
    e = fim_de[n]
    while e - 4 > n and W(e - 4) == 0:          # nops de alinhamento no fim
        e -= 4
    ult = W(e - 8) if e - 8 >= n else 0          # instrução antes do último delay slot
    incond = (ult >> 26 == 0 and ult & 0x3F == 8) or ult >> 26 == 2 or (ult >> 16) == 0x1000
    if not incond and fim_de[n] < TEXT_FIM:
        out.add(fim_de[n])
    return out

E_ENTRY = struct.unpack_from("<I", d, 0x18)[0]
raiz.add(E_ENTRY)
vistos, pilha = set(), [dono(r) for r in raiz]
while pilha:
    n = pilha.pop()
    if n in vistos: continue
    vistos.add(n); pilha.extend(saidas(n) - vistos)
mortas = [n for n in nos if n not in vistos and n != 0]
alvos_tudo = sorted(x for x in (alvo26 | raiz) if x < TEXT_FIM)
cands = []
for n in mortas:
    a = n
    while a < fim_de[n]:  # faixas sem posição de relocação
        if a in pos_rel: a += 4; continue
        b = a
        while b < fim_de[n] and b not in pos_rel: b += 4
        j = bisect.bisect_left(alvos_tudo, a + 1)
        alvo_dentro = j < len(alvos_tudo) and alvos_tudo[j] < b
        if b - a >= 64 and not alvo_dentro:
            cands.append({"funcao": hex(n), "funcao_tam": fim_de[n] - n, "faixa": [hex(a), hex(b)], "bytes": b - a})
        a = b
cands.sort(key=lambda c: -c["bytes"])
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
res = {"nos": len(nos), "raizes": len(raiz), "alcancadas": len(vistos), "mortas": len(mortas),
       "mortas_bytes": sum(fim_de[n] - n for n in mortas), "candidatas": cands[:60]}
(out / "area_eboot_candidatas.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in res.items() if k != "candidatas"}), "| maiores:", [(c["faixa"], c["bytes"]) for c in cands[:8]])
