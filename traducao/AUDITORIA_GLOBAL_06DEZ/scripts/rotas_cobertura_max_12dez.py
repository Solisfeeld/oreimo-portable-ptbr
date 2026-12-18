#!/usr/bin/env python3
"""Partidas que cobrem as falas ainda não exibidas em jogo normal — planejamento guloso (12/12/2026). Só leitura.

Entrada: ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/lacunas_D{d}.tsv (rotas_cobertura_blocos_12dez.py). Monta o grafo de estados do simulador
estático (rotas_estatico_08dez.py; D2 exato; D1 por intervalos) com o cartão no estado atual (progresso acumulado: todos os fins e
Records, como o cartão isolado depois dos 64 fins) e escolhe, repetidamente, a partida completa (Novo jogo → qualquer 705) que exibe mais
falas ainda não cobertas; marca-as e repete até o ganho ficar abaixo de --minimo. Cada partida sai como roteiro no formato de
ROTAS_D2_ROTEIROS.tsv (fim, custo, decisões "CENA@bloco:usar Record R | CENA@bloco:réplica (□)", cenas), pronto para
rotas_plano_piloto_08dez.py. O ganho é estimativa do mapa estático; a cobertura real é medida depois, pela repetição das partidas.

Uso: rotas_cobertura_max_12dez.py DISCO SAIDA_DIR [--minimo=N] [--max=N] [--heroinas=saori,manami,...]

13/12 (D1): o grafo por intervalos superestima o que é alcançável — 8 das 11 partidas da s122 caíram em LAKA_0000 no fim do
AKYO_0200A (afeição da heroína abaixo do limiar). No D1 o planejamento passa a ser POR HEROÍNA, como os 34 fins
(rotas_testemunhas_d1_08dez.py): grafo exato com a afeição e a flag de rota da heroína, as das outras quatro descartadas (condição que
dependa delas vale como V ou F); cada partida escolhida é REEXECUTADA de forma exata (todas as variáveis; decisões do roteiro na ordem;
o resto neutro) e só o que a reexecução exibe conta como ganho. Partida cuja reexecução diverge entra com o fim, as decisões usadas e
as cenas da reexecução (é uma partida possível); as falas que o grafo prometia e a reexecução não deu ficam fora do alvo dessa heroína
(continuam pendentes para as outras). Heroínas (padrão: todas, na ordem do maior número de lacunas): kirino, kuroneko, saori, manami,
ayase. O modo por intervalos (anterior) fica com --intervalo. Nos dois modos o D1 começa SEM Records (os da janela são os obtidos na
partida; ver main).
"""
import sys
from collections import defaultdict, deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as E  # noqa: E402
from rotas_cobertura_blocos_12dez import Repeticao, decod_jp  # noqa: E402
import rotas_testemunhas_d1_08dez as T  # noqa: E402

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


def grafo(d, cenas, amb, g, rr, desc=None):
    """-> estados, arestas {st: [(nx, acao)]}, falas {st: set}, fim {st: bool}. D1 com desc (variáveis da partida descartadas):
    grafo exato projetado (SimProj, sem intervalos)."""
    proj = d == 1 and desc is not None
    if proj:
        s = T.SimProj(1, cenas, dict(g), amb, rr, descartar=desc)
    else:
        cls = E.SimIntervalo if d == 1 else E.Simulador
        s = cls(d, cenas, dict(g), amb, rr)
    ar, fal, fim = {}, {}, {}
    inter = {}   # D1: chave sem contadores -> intervalos dos contadores (como SimIntervalo.explorar)

    def chave(st):
        if d != 1 or proj:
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
        if d == 1 and not proj:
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


def reexec_cob(cenas, amb, g, rr, cam, neutro_se_impossivel=False):
    """Reexecução exata do D1 (como T.reexecutar) seguindo as decisões de `cam` ("CENA@b:usar Record R" / "CENA@b:réplica (□)")
    na ordem; no resto, neutro. -> (fim ou motivo, decisões usadas, cenas, falas exibidas)."""
    decs = []
    for a in cam:
        cb, acao = a.split(":", 1)
        c, b = cb.split("@"); b = int(b)
        t, arg = cenas[c][b]
        if t == 1301:
            rec = int(acao.split("Record ")[1].split("/")[0])
            decs.append((c, b, next(o[1] for o in arg if o[0] == rec and o[2]), a))
        else:
            decs.append((c, b, arg[0], a))
    s = E.Simulador(1, cenas, dict(g), amb, rr)
    st = (E.INICIO[1], 0, (), frozenset(rr), tuple(sorted(g.items())), "")
    usadas, cen, cob = [], [E.INICIO[1]], set()
    for _ in range(200000):
        s.ultimo = None
        COL.clear()
        fins0 = set(s.fins)
        succ = s.rodar(*st)
        cob |= set(COL)
        cen.extend(x[0] for x in succ if x[1] == 0 and len(succ) == 1)
        novos = set(s.fins) - fins0
        if novos:
            return sorted(novos)[0], usadas, list(dict.fromkeys(cen)), cob
        if not succ:
            return None, usadas, list(dict.fromkeys(cen)), cob
        u = s.ultimo
        if u and u[2] in (1301, 1400) and decs and (decs[0][0], decs[0][1]) == (u[0], u[1]):
            _c, _b, dest, txt = decs.pop(0)
            nx = next((x for x in succ if x[0] == u[0] and x[1] == dest), None)
            if nx is None and not neutro_se_impossivel:
                return f"decisão impossível em {u[0]}@{u[1]}", usadas, list(dict.fromkeys(cen)), cob
            if nx is None:   # como no jogo: o Record usado não serve à janela → segue sem Record (s122, 13/12)
                nx = next(x for x in succ if x[1] == (u[1] + 1 if u[2] == 1301 else cenas[u[0]][u[1]][1][1]))
            else:
                usadas.append(txt)
            st = nx
        elif u and u[2] == 1301:
            st = next(x for x in succ if x[1] == u[1] + 1)
        elif u and u[2] == 1400:
            st = next(x for x in succ if x[1] == cenas[u[0]][u[1]][1][1])
        else:
            if len(succ) != 1:
                return f"ramo inesperado em {u}", usadas, list(dict.fromkeys(cen)), cob
            st = succ[0]
    return None, usadas, list(dict.fromkeys(cen)), cob


def main_d1_heroinas(cenas, amb, g, rr, falta, saida, minimo, maxp):
    hs = next((x.split("=", 1)[1].split(",") for x in sys.argv if x.startswith("--heroinas=")),
              ["kirino", "kuroneko", "saori", "manami", "ayase"])
    linhas = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas\tganho_reexecucao_exata\tpendentes_depois\theroina\t"
              "fim_do_grafo\tganho_estimado_grafo"]
    resto = set(falta)
    n = 0
    for h in hs:
        aff, flag = T.HER[h]
        desc = frozenset({0, 1, 2, 3, 4, 31, 32, 33, 34, 35} - {aff, flag})
        ini, ar, fal, fim = grafo(1, cenas, amb, g, rr, desc)
        alvo = set(resto)
        print(f"D1 {h}: estados {len(ar)}; pendentes {len(resto)}; no grafo {len(resto & set().union(*fal.values()))}", flush=True)
        while n < maxp:
            est, cam, cob_est, cenas_p = melhor(ini, ar, fal, fim, alvo)
            if est < minimo:
                break
            r_fim, usadas, r_cen, r_cob = reexec_cob(cenas, amb, g, rr, cam)
            real = r_cob & resto
            alvo -= cob_est - r_cob          # prometidas pelo grafo e não dadas pela reexecução: fora do alvo desta heroína
            alvo -= r_cob
            ok = isinstance(r_fim, str) and r_fim == cenas_p[-1]
            print(f"  {h}: grafo fim {cenas_p[-1]} est {est}; reexecução {r_fim} real {len(real)}", flush=True)
            if not isinstance(r_fim, str) or r_fim.startswith(("decisão", "ramo")) or len(real) < minimo:
                continue
            resto -= r_cob
            n += 1
            linhas.append(f"{r_fim}\t{len(usadas)}\t{' | '.join(usadas)}\t{' '.join(r_cen)}\t{len(real)}\t{len(resto)}\t{h}\t"
                          f"{cenas_p[-1]}{'' if ok else ' (divergiu)'}\t{est}")
            print(f"  partida {n}: fim {r_fim}, {len(usadas)} ações, ganho {len(real)}, restam {len(resto)}", flush=True)
        del ini, ar, fal, fim
    (saida / "ROTAS_D1_COBERTURA_MAX.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    (saida / "ROTAS_D1_COBERTURA_RESTO.tsv").write_text("cena\tbloco\n" + "".join(f"{a}\t{b}\n" for a, b in sorted(resto)),
                                                       encoding="utf-8")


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
    if d == 1:
        # 13/12: no D1 os Records da janela são só os obtidos na partida (Novo jogo começa sem nenhum; reexecução exata das 11
        # partidas da s122: 11/11 fins iguais ao jogo sem Records herdados, 3/11 com eles). Como em rotas_testemunhas_d1_08dez.py.
        rr = frozenset()
    if d == 1 and "--intervalo" not in sys.argv:
        return main_d1_heroinas(cenas, amb, g, rr, falta, saida, minimo, maxp)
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
