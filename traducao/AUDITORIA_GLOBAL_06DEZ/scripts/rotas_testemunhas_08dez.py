#!/usr/bin/env python3
"""Roteiro de decisões para chegar a cada fim (e a cada cena) — D2, enumeração exata (08/12/2026).

Usa o Simulador de rotas_estatico_08dez.py. Busca 0-1: decisões "neutras" (não usar Record, não dar réplica, ambiente sem save
anterior) custam 0; usar um Record ou dar uma réplica custa 1. Assim cada roteiro pede o mínimo de ações do jogador.
Saída: ROTAS_D2_ROTEIROS.tsv (alvo, custo, sequência de decisões "CENA@bloco:ação") e, por fim, a lista de cenas que cada roteiro
percorre. Só leitura.
Uso: python3 rotas_testemunhas_08dez.py SAIDA_DIR [--progresso] [--inicio=CENA@BLOCO --recs=0,1]   (--progresso: Records de partidas anteriores disponíveis)
       [--exige=CENA:VAR=VALOR]  (12/12: só o roteiro mínimo que entra em CENA com a variável da partida VAR = VALOR;
                                  ex. _EMAN_0029E:85=1 = GOOD END da Manami na variante "sem óculos")
"""
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as R  # noqa: E402


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    prog = "--progresso" in sys.argv
    d = 2
    ext = R.ROOT / "build" / "extraido" / f"disco{d}_jp"
    rd = R.osc.ResDat.load(ext / "RES.DAT")
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas = R.decodificar(rd, nomes)
    amb = {("prev", 0): (0,), ("prev", 1): (0,)}
    recs = frozenset()
    if prog:
        s0 = R.Simulador(d, cenas, {}, amb)
        s0.explorar()
        recs = frozenset(s0.recs_obtidos)
    inicio_c, inicio_b = R.INICIO[d], 0
    exige = None
    for x in sys.argv:
        if x.startswith("--exige="):
            c_, vv = x.split("=", 1)[1].split(":")
            v_, val_ = vv.split("=")
            exige = (c_, int(v_), int(val_))
        if x.startswith("--inicio="):          # --inicio=CENA@BLOCO (ex.: save No. 05 = _AKYO_0000A@175)
            inicio_c, inicio_b = x.split("=", 1)[1].split("@")
            inicio_b = int(inicio_b)
        if x.startswith("--recs="):            # --recs=0,1 Records já obtidos no ponto de início
            recs = recs | frozenset(int(v) for v in x.split("=", 1)[1].split(","))
    s = R.Simulador(d, cenas, {}, amb, recs)
    ini = (inicio_c, inicio_b, (), recs, (), "")
    dist, pai = {ini: 0}, {ini: None}
    dq = deque([ini])
    fim_de = {}
    while dq:
        st = dq.popleft()
        if exige and st[0] == exige[0] and dict(st[2]).get(exige[1], 0) == exige[2] and exige[0] not in fim_de:
            fim_de[exige[0]] = st
        s.ultimo = None
        n0 = len(s.fins)
        fins_antes = {k: set(v) for k, v in s.fins.items()}
        succ = s.rodar(*st)
        ult = s.ultimo
        # fim alcançado neste trecho?
        for k, v in s.fins.items():
            if not exige and k not in fim_de and (k not in fins_antes):
                fim_de[k] = st
        for nx in succ:
            custo, acao = 0, "→"
            if ult and ult[2] == 1301 and nx[0] == ult[0]:
                if nx[1] == ult[1] + 1:
                    acao = "sem usar"
                else:
                    recs_ok = [r for r, dd, c in cenas[ult[0]][ult[1]][1] if dd == nx[1] and c]
                    acao, custo = f"usar Record {'/'.join(map(str, recs_ok))}", 1
            elif ult and ult[2] == 1400 and nx[0] == ult[0]:
                com, sem = cenas[ult[0]][ult[1]][1]
                acao, custo = ("réplica (□)", 1) if nx[1] == com and com != sem else ("sem réplica", 0)
            elif ult and ult[2] == 703:
                acao = "cena seguinte"
            nd = dist[st] + custo
            if nx not in dist or nd < dist[nx]:
                dist[nx] = nd
                pai[nx] = (st, f"{ult[0]}@{ult[1]}:{acao}" if ult else acao)
                (dq.appendleft if custo == 0 else dq.append)(nx)
    linhas = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas"]
    for f, st in sorted(fim_de.items()):
        cam, x = [], st
        while pai[x] is not None:
            x, a = pai[x]
            cam.append(a)
        cam.reverse()
        cenas_p, x = [], st
        while x is not None:
            if x[1] == 0:
                cenas_p.append(x[0])
            x = pai[x][0] if pai[x] else None
        cenas_p.reverse()
        acoes = [a for a in cam if ":usar" in a or ":réplica" in a]
        linhas.append(f"{f}\t{dist[st]}\t{' | '.join(acoes)}\t{' '.join(dict.fromkeys(cenas_p + [f]))}")
    suf = next((x.split("=", 1)[1].replace("@", "_") for x in sys.argv if x.startswith("--inicio=")), "")
    if exige:
        suf += f"_EXIGE_{exige[0]}_part{exige[1]}_{exige[2]}"
    nome = "ROTAS_D2_ROTEIROS" + ("_PROGRESSO" if prog else "") + (f"_DE_{suf}" if suf else "") + ".tsv"
    (saida / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(nome, len(linhas) - 1, "fins")


if __name__ == "__main__":
    main()
