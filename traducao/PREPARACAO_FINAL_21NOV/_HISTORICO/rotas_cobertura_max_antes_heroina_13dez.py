#!/usr/bin/env python3
"""Partidas que cobrem as falas ainda não exibidas em jogo normal — planejamento guloso (12/12/2026). Só leitura.

Entrada: ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/lacunas_D{d}.tsv (rotas_cobertura_blocos_12dez.py). Monta o grafo de estados do simulador
estático (rotas_estatico_08dez.py; D2 exato; D1 por intervalos) com o cartão no estado atual (progresso acumulado: todos os fins e
Records, como o cartão isolado depois dos 64 fins) e escolhe, repetidamente, a partida completa (Novo jogo → qualquer 705) que exibe mais
falas ainda não cobertas; marca-as e repete até o ganho ficar abaixo de --minimo. Cada partida sai como roteiro no formato de
ROTAS_D2_ROTEIROS.tsv (fim, custo, decisões "CENA@bloco:usar Record R | CENA@bloco:réplica (□)", cenas), pronto para
rotas_plano_piloto_08dez.py. O ganho é estimativa do mapa estático; a cobertura real é medida depois, pela repetição das partidas.

Uso: rotas_cobertura_max_12dez.py DISCO SAIDA_DIR [--minimo=N] [--max=N]
"""
import sys
from collections import defaultdict, deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as E  # noqa: E402
from rotas_cobertura_blocos_12dez import Repeticao, decod_jp  # noqa: E402

AG = Path(__file__).resolve().parents[1]
COL = []
_orig = E.Simulador._um_passo


def _um_passo(self, sc, i, L, R, G, rota):
    bl = self.c[sc]
    t = bl[i][0]
    if t == 100:
        COL.append((sc, i))
    elif t in (1301, 1400):
        COL.extend(x for x in Repeticao.fala_aberta(Repeticao, sc, bl, i) if bl[x[1]][0] == 100)
    return _orig(self, sc, i, L, R, G, rota)


E.Simulador._um_passo = _um_passo


def progresso(d, cenas, amb):
    g, rr = (), frozenset()
    for _ in range(10):
        cls = E.SimIntervalo if d == 1 else E.Simulador
        s = cls(d, cenas, dict(g), amb, rr)
        s.explorar()
        m = dict(g)
        for fg in s.fim_globais:
            for k, v in fg:
                if k != 20:
                    m[k] = max(m.get(k, 0), v)
        t = tuple(sorted(m.items()))
        r2 = rr | frozenset(s.recs_obtidos)
        if t == g and r2 == rr:
            break
        g, rr = t, r2
    return dict(g), rr


def grafo(d, cenas, amb, g, rr):
    """-> estados, arestas {st: [(nx, acao)]}, falas {st: set}, fim {st: bool}"""
    cls = E.SimIntervalo if d == 1 else E.Simulador
    s = cls(d, cenas, dict(g), amb, rr)
    ar, fal, fim = {}, {}, {}
    inter = {}   # D1: chave sem contadores -> intervalos dos contadores (como SimIntervalo.explorar)

    def chave(st):
        if d != 1:
            return st, False
        sc, i, L, R, G, rota = st
        Ld, Li = s._sep(dict(L), 0)
        Gd, Gi = s._sep(dict(G), 1)
        k = (sc, i, tuple(sorted(Ld.items())), R, tuple(sorted(Gd.items())), rota)
        iv = (tuple(sorted(Li.items())), tuple(sorted(Gi.items())))
        velho = inter.get(k)
        if velho is not None:
            j = (s._junta(velho[0], iv[0]), s._junta(velho[1], iv[1]))
            if j == velho:
                return k, False
            iv = j
        inter[k] = iv
        return k, True

    ini, _ = chave((E.INICIO[d], 0, (), frozenset(rr), tuple(sorted(g.items())), ""))
    fila, visto = deque([ini]), {ini}
    while fila:
        st = fila.popleft()
        COL.clear()
        s.ultimo = None
        if d == 1:
            sc, i, Ld, R, Gd, rota = st
            Li, Gi = inter[st]
            succ = s.rodar(sc, i, tuple(sorted({**dict(Ld), **dict(Li)}.items())), R,
                           tuple(sorted({**dict(Gd), **dict(Gi)}.items())), rota)
        else:
            succ = s.rodar(*st)
        ult = s.ultimo
        fal[st] = set(COL)
        fim[st] = bool(ult and ult[2] == 705)
        lst = []
        for nx in succ:
            acao = ""
            if ult and ult[2] == 1301 and nx[0] == ult[0] and nx[1] != ult[1] + 1:
                recs = [r for r, dd, c in cenas[ult[0]][ult[1]][1] if dd == nx[1] and c]
                acao = f"{ult[0]}@{ult[1]}:usar Record {'/'.join(map(str, recs))}"
            elif ult and ult[2] == 1400 and nx[0] == ult[0]:
                com, sem = cenas[ult[0]][ult[1]][1]
                if nx[1] == com and com != sem:
                    acao = f"{ult[0]}@{ult[1]}:réplica (□)"
            elif ult and ult[2] == 1900:
                acao = ""   # consulta de save anterior: resolvida pelo cartão, não é decisão do jogador
            k, mudou = chave(nx)
            lst.append((k, acao))
            if k not in visto or mudou:
                visto.add(k)
                fila.append(k)
        ar[st] = lst
        if len(visto) > 1_500_000:
            raise SystemExit("estados demais")
    return ini, ar, fal, fim


def melhor(ini, ar, fal, fim, falta):
    """Caminho até um 705 com o maior nº de falas de `falta` (soma por trecho; DAG; ciclos cortados)."""
    sys.setrecursionlimit(1_000_000)
    memo, ativo = {}, set()
    pilha = [(ini, 0)]
    # DP iterativa em pós-ordem
    ordem = []
    seen = set()
    while pilha:
        st, k = pilha.pop()
        if k == 0:
            if st in seen:
                continue
            seen.add(st)
            pilha.append((st, 1))
            for nx, _a in ar.get(st, []):
                if nx not in seen:
                    pilha.append((nx, 0))
        else:
            ordem.append(st)
    for st in ordem:
        ganho = len(fal[st] & falta)
        best, esc = (None, None), None
        if fim[st]:
            best = (ganho, None)
        for nx, a in ar.get(st, []):
            v = memo.get(nx)
            if v is None or v[0] is None:
                continue
            if best[0] is None or ganho + v[0] > best[0]:
                best = (ganho + v[0], (nx, a))
        memo[st] = best
    if memo.get(ini, (None,))[0] is None:
        return 0, [], set(), []
    cam, st, cob, cenas_p = [], ini, set(), []
    while st is not None:
        cob |= fal[st]
        if st[1] == 0:
            cenas_p.append(st[0])
        v = memo[st]
        if v[1] is None:
            fim_c = st[0]
            break
        nx, a = v[1]
        if a:
            cam.append(a)
        st = nx
    return memo[ini][0], cam, cob, list(dict.fromkeys(cenas_p + [fim_c]))


def main():
    d = int(sys.argv[1])
    saida = Path(sys.argv[2])
    saida.mkdir(parents=True, exist_ok=True)
    minimo = next((int(x.split("=")[1]) for x in sys.argv if x.startswith("--minimo=")), 20)
    maxp = next((int(x.split("=")[1]) for x in sys.argv if x.startswith("--max=")), 40)
    cenas, _rd = decod_jp(d)
    falta = set()
    lac = AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ" / f"lacunas_D{d}.tsv"
    for l in lac.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[1].startswith("_JDAI"):
            continue
        for i in range(int(c[2]), int(c[3]) + 1):
            if cenas[c[1]][i][0] == 100:
                falta.add((c[1], i))
    amb_vars = E.lidas_sem_atribuir(cenas)
    sis_amb = [v for e, v in amb_vars if e == 1]
    amb = {v: 1 for v in sis_amb}
    amb.update({("prev", 0): (0, 1, 2), ("prev", 1): (0, 1, 2)} if d == 2 else {("prev", 0): (0,), ("prev", 1): (0,)})
    g, rr = progresso(d, cenas, amb)
    ini, ar, fal, fim = grafo(d, cenas, amb, g, rr)
    alc = set().union(*fal.values())
    print(f"D{d}: estados {len(ar)}; falas pendentes {len(falta)}; alcançáveis neste estado do cartão {len(falta & alc)}", flush=True)
    linhas = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas\tganho_estimado\tpendentes_depois"]
    resto = set(falta)
    for n in range(maxp):
        ganho, cam, cob, cenas_p = melhor(ini, ar, fal, fim, resto)
        if ganho < minimo:
            break
        resto -= cob
        linhas.append(f"{cenas_p[-1]}\t{len(cam)}\t{' | '.join(cam)}\t{' '.join(cenas_p)}\t{ganho}\t{len(resto)}")
        print(f"  partida {n + 1}: fim {cenas_p[-1]}, {len(cam)} ações, ganho {ganho}, restam {len(resto)}", flush=True)
    (saida / f"ROTAS_D{d}_COBERTURA_MAX.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    nao = sorted(resto)
    (saida / f"ROTAS_D{d}_COBERTURA_RESTO.tsv").write_text("cena\tbloco\n" + "".join(f"{a}\t{b}\n" for a, b in nao), encoding="utf-8")


if __name__ == "__main__":
    main()
