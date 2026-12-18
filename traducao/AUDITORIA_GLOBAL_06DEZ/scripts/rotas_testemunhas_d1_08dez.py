#!/usr/bin/env python3
"""Roteiros de decisões do D1 (08/12/2026), por heroína. Só leitura.

A enumeração exata do D1 é inviável (afeição das 5 heroínas). Para a heroína H, a busca descarta a afeição e a flag de rota das
OUTRAS quatro (variáveis da partida 0–4 e 31–35): uma condição que dependa delas vale como "pode dar V ou F". O resto é exato. Busca
0-1 como no D2 (usar Record ou dar réplica custa 1). Cada roteiro achado é REEXECUTADO de forma exata (todas as variáveis, decisões
do roteiro, o resto neutro); só os que chegam ao mesmo fim na reexecução são gravados como "conferido".
Heroínas: kirino (afeição 0, flag 31), kuroneko (1, 32), saori (2, 33), manami (3, 34), ayase (4, 35); "nenhuma" = sem descarte.
Uso: rotas_testemunhas_d1_08dez.py SAIDA_DIR HEROINA [--sistema=v:x,...] [--recs=a,b]
  --sistema: valores iniciais de variáveis do sistema (progresso de partidas anteriores; ex. 0:1,1:1 para finais verdadeiros)
  --recs: Records já obtidos em partidas anteriores (persistem)
  --passar=CENA1,CENA2: em vez dos fins, um roteiro por cena-alvo: melhor caminho até a cena + caminho mínimo dela até um fim
           (a reexecução exata confere que a cena foi percorrida e o fim)
"""
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as R  # noqa: E402

HER = {"kirino": (0, 31), "kuroneko": (1, 32), "saori": (2, 33), "manami": (3, 34), "ayase": (4, 35), "nenhuma": (None, None)}


class SimProj(R.Simulador):
    def __init__(self, *a, descartar=frozenset(), **k):
        super().__init__(*a, **k)
        self.desc = descartar          # variáveis da partida descartadas

    def rodar(self, sc, i, L, Rr, G, rota):
        L, G = dict(L), dict(G)
        bl = self.c[sc]
        passos = 0
        while True:
            passos += 1
            if passos > 200000 or i >= len(bl):
                return []
            t, a = bl[i]
            if t == 0:
                esc, var, op, v = a
                if esc == 0 and var in self.desc:
                    i += 1
                    continue
                D = L if esc == 0 else G
                D[var] = v if op == 0 else D.get(var, 0) + v
                if (esc, var) not in self.teto and not (esc == 1 and var == 20):
                    D.pop(var, None)
                elif (esc, var) in self.teto and D.get(var, 0) > self.teto[(esc, var)]:
                    D[var] = self.teto[(esc, var)]
                if D.get(var, 0) == 0:
                    D.pop(var, None)
                i += 1
            elif t == 1:
                if any(esc == 0 and var in self.desc for esc, var, *_ in a):
                    resto = [x for x in a if not (x[0] == 0 and x[1] in self.desc)]
                    ok_resto = all(R.CMP[c](self.val(e, v, L, G), k) for e, v, c, _k, k in resto)
                    lt, gt = tuple(sorted(L.items())), tuple(sorted(G.items()))
                    self.ultimo = (sc, i, 1)
                    saidas = [(sc, i + 2, lt, Rr, gt, rota)]          # F sempre possível
                    if ok_resto:
                        saidas.append((sc, i + 1, lt, Rr, gt, rota))  # V possível
                    return saidas
                ok = all(R.CMP[c](self.val(e, v, L, G), k) for e, v, c, _k, k in a)
                i += 1 if ok else 2
            else:
                r = self._um_passo(sc, i, L, Rr, G, rota)
                if r[0] == "seguir":
                    i, Rr = r[1], r[2]
                    continue
                return r[1]


def reexecutar(cenas, amb, G0, recs0, decisoes, alvo, visitadas=None):
    """Reexecução exata: segue as decisões (lista de (cena, bloco, ação)) na ordem; no resto, neutro. Devolve o fim alcançado."""
    s = R.Simulador(1, cenas, G0, amb, recs0)
    if visitadas is not None:
        visitadas.add(R.INICIO[1])
    st = (R.INICIO[1], 0, (), frozenset(recs0), tuple(sorted(G0.items())), "")
    fila = list(decisoes)
    for _ in range(100000):
        s.ultimo = None
        fins0 = set(s.fins)
        succ = s.rodar(*st)
        if visitadas is not None:
            visitadas.update(x[0] for x in succ if x[1] == 0)
        novos = set(s.fins) - fins0
        if novos:
            return sorted(novos)[0]
        if not succ:
            return None
        u = s.ultimo
        if u and u[2] in (1301, 1400) and fila and (fila[0][0], fila[0][1]) == (u[0], u[1]):
            _c, _b, dest = fila.pop(0)
            nx = next((x for x in succ if x[0] == u[0] and x[1] == dest), None)
            if nx is None:
                return f"decisão impossível em {u[0]}@{u[1]}"
            st = nx
        elif u and u[2] == 1301:
            st = next(x for x in succ if x[1] == u[1] + 1)        # sem usar Record
        elif u and u[2] == 1400:
            st = next(x for x in succ if x[1] == cenas[u[0]][u[1]][1][1])   # sem réplica
        else:
            if len(succ) != 1:
                return f"ramo inesperado em {u}"
            st = succ[0]
    return None


def caminho(pai, st):
    decs, cen, x = [], [], st
    while x is not None:
        if x[1] == 0:
            cen.append(x[0])
        p = pai[x]
        if p and p[1]:
            decs.append(p[1])
        x = p[0] if p else None
    decs.reverse(); cen.reverse()
    return decs, cen


def busca(s, cenas, ini, ate_fim=True):
    """0-1 BFS a partir de ini até o 1º fim (705). Devolve (fim, estado, dist, pai)."""
    dist, pai = {ini: 0}, {ini: None}
    dq = deque([ini])
    melhor = None
    while dq:
        st = dq.popleft()
        if melhor and dist[st] > melhor[2]:
            break
        s.ultimo = None
        fins0 = set(s.fins)
        succ = s.rodar(*st)
        ult = s.ultimo
        novos = set(s.fins) - fins0
        if not succ and ult and ult[2] == 705 and (melhor is None or dist[st] < melhor[2]):
            melhor = (ult[0], st, dist[st])
        for nx in succ:
            custo, dec = 0, None
            if ult and ult[2] == 1301 and nx[0] == ult[0] and nx[1] != ult[1] + 1:
                custo, dec = 1, (ult[0], ult[1], nx[1])
            elif ult and ult[2] == 1400 and nx[0] == ult[0]:
                com, sem = cenas[ult[0]][ult[1]][1]
                if nx[1] == com and com != sem:
                    custo, dec = 1, (ult[0], ult[1], nx[1])
            nd = dist[st] + custo
            if nx not in dist or nd < dist[nx]:
                dist[nx] = nd
                pai[nx] = (st, dec)
                (dq.appendleft if custo == 0 else dq.append)(nx)
    return melhor, dist, pai


def modo_passar(alvos, s, cenas, amb, G0, recs0, dist, pai, saida, her):
    linhas = ["alvo\tfim\tcusto(acoes)\treexecucao_exata\tdecisoes_com_acao\tcenas_percorridas"]
    for alvo in alvos:
        cand = [st for st in dist if st[0] == alvo and st[1] == 0]
        if not cand:
            linhas.append(f"{alvo}\t—\t—\tinalcançável nesta busca\t\t")
            continue
        st = min(cand, key=lambda x: dist[x])
        d1, c1 = caminho(pai, st)
        melhor, dist2, pai2 = busca(s, cenas, st)
        if not melhor:
            linhas.append(f"{alvo}\t—\t{dist[st]}\tsem fim a partir da cena\t\t")
            continue
        fim, st2, custo2 = melhor
        d2, c2 = caminho(pai2, st2)
        decs = d1 + d2
        vis = set()
        r = reexecutar(cenas, amb, G0, recs0, decs, fim, vis)
        conf = "conferido" if (r == fim and alvo in vis) else f"NÃO (chega a {r}; passou: {alvo in vis})"
        txt = []
        for c, b, dest in decs:
            t, a = cenas[c][b]
            if t == 1301:
                txt.append(f"{c}@{b}:usar Record {'/'.join(str(o[0]) for o in a if o[1] == dest and o[2])}")
            else:
                txt.append(f"{c}@{b}:réplica (□)")
        linhas.append(f"{alvo}\t{fim}\t{dist[st] + custo2}\t{conf}\t{' | '.join(txt)}\t{' '.join(dict.fromkeys(c1 + c2 + [fim]))}")
    suf = "" if not G0 else "_SIS_" + "_".join(f"{k}-{v}" for k, v in sorted(G0.items()))
    nome = f"ROTAS_D1_ROTEIROS_PASSAR_{her}{suf}.tsv"
    (saida / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(nome, len(linhas) - 1, "alvos")


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    her = sys.argv[2]
    G0, recs0 = {}, frozenset()
    for x in sys.argv[3:]:
        if x.startswith("--sistema="):
            for p in x.split("=", 1)[1].split(","):
                k, v = p.split(":")
                G0[int(k)] = int(v)
        if x.startswith("--recs="):
            recs0 = frozenset(int(v) for v in x.split("=", 1)[1].split(","))
    ext = R.ROOT / "build" / "extraido" / "disco1_jp"
    rd = R.osc.ResDat.load(ext / "RES.DAT")
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas = R.decodificar(rd, nomes)
    amb = {}
    aff, flag = HER[her]
    desc = frozenset() if aff is None else frozenset({0, 1, 2, 3, 4, 31, 32, 33, 34, 35} - {aff, flag})
    s = SimProj(1, cenas, G0, amb, recs0, descartar=desc)
    ini = (R.INICIO[1], 0, (), recs0, tuple(sorted(G0.items())), "")
    dist, pai = {ini: 0}, {ini: None}
    dq = deque([ini])
    fim_de = {}
    while dq:
        st = dq.popleft()
        if len(dist) > 3_000_000:
            print("estados demais; parcial")
            break
        s.ultimo = None
        fins_antes = set(s.fins)
        succ = s.rodar(*st)
        ult = s.ultimo
        for k in set(s.fins) - fins_antes:
            fim_de.setdefault(k, st)
        for nx in succ:
            custo, dec = 0, None
            if ult and ult[2] == 1301 and nx[0] == ult[0] and nx[1] != ult[1] + 1:
                custo, dec = 1, (ult[0], ult[1], nx[1])
            elif ult and ult[2] == 1400 and nx[0] == ult[0]:
                com, sem = cenas[ult[0]][ult[1]][1]
                if nx[1] == com and com != sem:
                    custo, dec = 1, (ult[0], ult[1], nx[1])
            nd = dist[st] + custo
            if nx not in dist or nd < dist[nx]:
                dist[nx] = nd
                pai[nx] = (st, dec)
                (dq.appendleft if custo == 0 else dq.append)(nx)
    passar = next((x.split("=", 1)[1].split(",") for x in sys.argv if x.startswith("--passar=")), None)
    if passar:
        return modo_passar(passar, s, cenas, amb, G0, recs0, dist, pai, saida, her)
    linhas = ["fim\tcusto(acoes)\treexecucao_exata\tdecisoes_com_acao\tcenas_percorridas"]
    for f, st in sorted(fim_de.items()):
        decs, cen, x = [], [], st
        while x is not None:
            if x[1] == 0:
                cen.append(x[0])
            p = pai[x]
            if p and p[1]:
                decs.append(p[1])
            x = p[0] if p else None
        decs.reverse(); cen.reverse()
        r = reexecutar(cenas, amb, G0, recs0, decs, f)
        conf = "conferido" if r == f else f"NÃO (chega a {r})"
        txt = []
        for c, b, dest in decs:
            t, a = cenas[c][b]
            if t == 1301:
                recs = [o[0] for o in a if o[1] == dest and o[2]]
                txt.append(f"{c}@{b}:usar Record {'/'.join(map(str, recs))}")
            else:
                txt.append(f"{c}@{b}:réplica (□)")
        linhas.append(f"{f}\t{dist[st]}\t{conf}\t{' | '.join(txt)}\t{' '.join(dict.fromkeys(cen + [f]))}")
    suf = "" if not G0 else "_SIS_" + "_".join(f"{k}-{v}" for k, v in sorted(G0.items()))
    nome = f"ROTAS_D1_ROTEIROS_{her}{suf}.tsv"
    (saida / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(nome, len(linhas) - 1, "fins;", len(dist), "estados")


if __name__ == "__main__":
    main()
