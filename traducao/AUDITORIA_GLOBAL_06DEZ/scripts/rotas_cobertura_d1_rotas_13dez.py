#!/usr/bin/env python3
"""Partidas de cobertura do D1 a partir da ENTRADA de cada rota (13/12/2026). Só leitura.

Por que: o grafo exato do D1 inteiro (5,7 milhões de estados) e até o projetado por heroína (> 1,5 milhão) não cabem no planejador
guloso (arestas + falas por estado). As falas que faltam no D1 estão quase todas DENTRO das rotas (BKIR/CKUR/DSAO/EMAN/LAKA/GIFG), e
dentro de uma rota, a partir de um estado concreto, a enumeração exata é pequena.

Método (tudo exato, sem intervalos, D1 sem Records herdados: os da janela são os obtidos na partida — achado de 13/12):
 1. prefixos = decisões de roteiros já existentes (ROTAS_08DEZ/ROTAS_D1_ROTEIROS_*.tsv e COBERTURA_FALAS_12DEZ/roteiros/cob_d1_*.tsv);
    cada um é reexecutado do Novo jogo até a 1ª cena fora do tronco comum (AKYO_*): o estado concreto (cena, variáveis, Records) da
    entrada; decisão que a reexecução não consegue aplicar segue sem Record/réplica, como no jogo;
 2. para cada estado de entrada distinto: enumeração exata (rotas_estatico_08dez.Simulador) daí até os 705;
 3. guloso: a partida (prefixo + caminho na rota) que exibe mais falas pendentes; a partida inteira é REEXECUTADA do Novo jogo e só o
    que a reexecução exibe conta; repete até o ganho ficar abaixo de --minimo.
Saída: ROTAS_D1_COBERTURA_ROTAS.tsv (formato dos roteiros: fim, custo, decisoes_com_acao, cenas_percorridas, ganho...) e o resto.

Uso: rotas_cobertura_d1_rotas_13dez.py SAIDA_DIR [--minimo=N] [--max=N] [--limite_estados=N] [--so_fuga=1]
"""
import glob
import os
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_cobertura_max_12dez as M  # noqa: E402

E = M.E
AG = M.AG


def ler_prefixos():
    fontes = sorted(glob.glob(str(AG / "ROTAS_08DEZ" / "ROTAS_D1_ROTEIROS_*.tsv")))
    fontes += sorted(glob.glob(str(AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ" / "roteiros" / "cob_d1_*.tsv")))
    fontes += sorted(glob.glob(str(AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ" / "roteiros" / "cob2_d1_*.tsv")))   # 13/12, tarde
    fontes += sorted(glob.glob(str(AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ" / "roteiros" / "cob3_d1_*.tsv")))   # 13/12, noite
    vistos, res = set(), []
    for f in fontes:
        ls = Path(f).read_text(encoding="utf-8").splitlines()
        if not ls:
            continue
        cab = ls[0].split("\t")
        if not any(h.startswith("decisoes") for h in cab):
            continue
        cd = next(i for i, h in enumerate(cab) if h.startswith("decisoes"))
        for l in ls[1:]:
            c = l.split("\t")
            if len(c) <= cd:
                continue
            cam = tuple(x.strip() for x in c[cd].split(" | ") if "@" in x)
            # só decisões no formato do planejador (Record / réplica)
            cam = tuple(x for x in cam if ":usar Record " in x or ":réplica" in x)
            if cam not in vistos:
                vistos.add(cam)
                res.append((Path(f).name, cam))
    return res


def decs_de(cenas, cam):
    out = []
    for a in cam:
        cb, acao = a.split(":", 1)
        c, b = cb.split("@")
        b = int(b.split()[0])
        if c not in cenas or b >= len(cenas[c]):
            continue
        t, arg = cenas[c][b]
        if t == 1301 and "Record " in acao:
            rec = int(acao.split("Record ")[1].split("/")[0].split()[0])
            d = [o[1] for o in arg if o[0] == rec and o[2]]
            if d:
                out.append((c, b, d[0], a))
        elif t == 1400:
            out.append((c, b, arg[0], a))
    return out


def ate_entrada(cenas, amb, g, cam):
    """Reexecução exata do Novo jogo até a 1ª cena fora de AKYO_*. -> (estado, decisões usadas, cenas, falas) ou None."""
    decs = decs_de(cenas, cam)
    s = E.Simulador(1, cenas, dict(g), amb, frozenset())
    st = (E.INICIO[1], 0, (), frozenset(), tuple(sorted(g.items())), "")
    usadas, cen, cob = [], [E.INICIO[1]], set()
    for _ in range(200000):
        s.ultimo = None
        M.COL.clear()
        succ = s.rodar(*st)
        cob |= set(M.COL)
        if not succ:
            return None
        u = s.ultimo
        if u and u[2] in (1301, 1400) and decs and (decs[0][0], decs[0][1]) == (u[0], u[1]):
            _c, _b, dest, txt = decs.pop(0)
            nx = next((x for x in succ if x[0] == u[0] and x[1] == dest), None)
            if nx is None:
                nx = next(x for x in succ if x[1] == (u[1] + 1 if u[2] == 1301 else cenas[u[0]][u[1]][1][1]))
            else:
                usadas.append(txt)
        elif u and u[2] == 1301:
            nx = next(x for x in succ if x[1] == u[1] + 1)
        elif u and u[2] == 1400:
            nx = next(x for x in succ if x[1] == cenas[u[0]][u[1]][1][1])
        else:
            if len(succ) != 1:
                return None
            nx = succ[0]
        # descarta decisões de cenas já passadas (a reexecução segue a ordem)
        while decs and decs[0][0] in cen[:-1] and decs[0][0] != nx[0]:
            decs.pop(0)
        if nx[1] == 0:
            cen.append(nx[0])
            if not nx[0].startswith("AKYO"):
                return nx, usadas, cen, cob
        st = nx
    return None


def grafo_de(cenas, amb, g, ini, limite):
    s = E.Simulador(1, cenas, dict(g), amb, frozenset())
    ar, fal, fim = {}, {}, {}
    fila, visto = deque([ini]), {ini}
    while fila:
        st = fila.popleft()
        M.COL.clear()
        s.ultimo = None
        succ = s.rodar(*st)
        ult = s.ultimo
        fal[st] = set(M.COL)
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
            lst.append((nx, acao))
            if nx not in visto:
                visto.add(nx)
                fila.append(nx)
        ar[st] = lst
        if len(visto) > limite:
            return None
    return ar, fal, fim


def main():
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    opt = {x.split("=")[0][2:]: int(x.split("=")[1]) for x in sys.argv[2:] if x.startswith("--") and "=" in x}
    minimo, maxp, limite = opt.get("minimo", 20), opt.get("max", 30), opt.get("limite_estados", 400000)
    cenas, _rd = M.decod_jp(1)
    falta = set()
    lac = AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ" / "lacunas_D1.tsv"
    if os.environ.get("OREIMO_LACUNAS_D1"):   # 14/12: lacunas PREVISTAS (ex.: depois de um lote em curso), no mesmo formato
        lac = Path(os.environ["OREIMO_LACUNAS_D1"])
    for l in lac.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        for i in range(int(c[2]), int(c[3]) + 1):
            if cenas[c[1]][i][0] == 100:
                falta.add((c[1], i))
    if opt.get("so_fuga"):   # 13/12 (noite): só as falas dos ramos de Fuga de emergência (janelas 0xFFFFFFFF)
        fuga = set()
        for c_, bl_ in cenas.items():
            for i_, (t_, a_) in enumerate(bl_):
                if t_ == 1301 and any(r == E.FUGA for r, _d, _n in a_):
                    d_ = next(dd for r, dd, _n in a_ if r == E.FUGA)
                    j_ = d_
                    while j_ < len(bl_) and bl_[j_][0] not in (702, 703, 705, 1301, 1):
                        if bl_[j_][0] == 100:
                            fuga.add((c_, j_))
                        j_ += 1
        falta &= fuga
    amb_vars = E.lidas_sem_atribuir(cenas)
    amb = {v: 1 for e, v in amb_vars if e == 1}
    amb.update({("prev", 0): (0,), ("prev", 1): (0,)})
    g, _rr = M.progresso(1, cenas, amb)
    pref = ler_prefixos()
    entradas = {}   # estado de entrada -> (decisões usadas, cenas, falas do prefixo)
    for _f, cam in pref:
        r = ate_entrada(cenas, amb, g, cam)
        if r and r[0] not in entradas:
            entradas[r[0]] = r[1:]
    por_cena = {}
    for st in entradas:
        por_cena[st[0]] = por_cena.get(st[0], 0) + 1
    print(f"D1: pendentes {len(falta)}; prefixos {len(pref)}; estados de entrada distintos {len(entradas)} {por_cena}", flush=True)
    grafos = {}
    for st in entradas:
        gr = grafo_de(cenas, amb, g, st, limite)
        print(f"  entrada {st[0]} ({len(entradas[st][0])} decisões no prefixo): "
              f"{'estados demais' if gr is None else str(len(gr[0])) + ' estados'}", flush=True)
        if gr:
            grafos[st] = gr
    linhas = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas\tganho_reexecucao_exata\tpendentes_depois\tentrada\t"
              "ganho_estimado"]
    resto = set(falta)
    proibidas = set()   # (entrada, falas) prometidas e não dadas pela reexecução
    for n in range(maxp):
        melhor_c = None
        for st, (ar, fal, fim) in grafos.items():
            usadas_p, cen_p, cob_p = entradas[st]
            alvo = resto - proibidas
            est, cam, cob, cen_r = M.melhor(st, ar, fal, fim, alvo - cob_p)
            tot = est + len(cob_p & alvo)
            if melhor_c is None or tot > melhor_c[0]:
                melhor_c = (tot, st, usadas_p + cam, cob | cob_p, cen_p[:-1] + cen_r)
        if melhor_c is None or melhor_c[0] < minimo:
            break
        tot, st, cam, cob_est, cen_est = melhor_c
        r_fim, usadas, r_cen, r_cob = M.reexec_cob(cenas, amb, g, frozenset(), cam)
        real = r_cob & resto
        if not isinstance(r_fim, str) or r_fim.startswith(("decisão", "ramo")) or r_fim != cen_est[-1] or len(real) < minimo:
            proibidas |= (cob_est - r_cob) or (cob_est & resto)
            print(f"  descartada: entrada {st[0]}, fim previsto {cen_est[-1]}, reexecução {r_fim}, real {len(real)}", flush=True)
            continue
        resto -= r_cob
        linhas.append(f"{r_fim}\t{len(usadas)}\t{' | '.join(usadas)}\t{' '.join(r_cen)}\t{len(real)}\t{len(resto)}\t{st[0]}\t{tot}")
        print(f"  partida {len(linhas) - 1}: entrada {st[0]}, fim {r_fim}, {len(usadas)} ações, ganho {len(real)} "
              f"(estimado {tot}), restam {len(resto)}", flush=True)
    (saida / "ROTAS_D1_COBERTURA_ROTAS.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    (saida / "ROTAS_D1_COBERTURA_ROTAS_RESTO.tsv").write_text(
        "cena\tbloco\n" + "".join(f"{a}\t{b}\n" for a, b in sorted(resto)), encoding="utf-8")


if __name__ == "__main__":
    main()
