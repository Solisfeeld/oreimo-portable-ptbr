#!/usr/bin/env python3
"""Rotas, finais e requisitos — simulador ESTÁTICO do interpretador de cenas (08/12/2026, pedido "rotas, finais e desbloqueáveis").

Só lê os OBJ do JP extraído (build/extraido/discoN_jp). Não altera nada. A estrutura das cenas PT é igual à do JP (E11: 0 erro de
salto/opção nas ISOs EXP), então o resultado vale para as ISOs EXP.

Semântica usada (lida no código do EBOOT do D2 e conferida pelo uso nos scripts; registrada em ROTAS_08DEZ/LEIA-ME.md):
  tipo 0    atribui variável: +6 escopo (0 = da partida, 1 = do sistema), +10 variável, +14 operação (0 = recebe, 1 = soma), +18 valor
  tipo 1    condição: +6 n; n × (escopo, variável, comparador, 2, valor); comparador 0 ==, 1 !=, 2 <=, 3 <, 4 >=, 5 >; todas as
            condições têm de valer (E); se valem, executa o bloco seguinte; se não, pula o bloco seguinte
  702       salto dentro da cena (+6 índice de bloco)       703  salto para outra cena (+6 índice no scriptname.txt)
  705       fim de jogo (volta ao título)                     707  créditos
  1300      Record: +6 modo (0 = obtém; 5 e 2 = outros efeitos, sem mudar a posse), +10 número do O.R.E.
  1301      janela de Record: n opções (Record, destino, nº de falas em que é aceita; 0 = não oferecida); sem usar, segue adiante
  1400      réplica da Conversa a Dois: +14 destino com réplica, +18 destino sem réplica
  1900      consulta de save de jogo anterior (só D2): +6 0 = Portable 2011 (ULJS00358), 1 = D1 (NPJH50568); +10 variável ← 0/1/2
  1800      nó do Fluxograma (+6)                             302  aviso de sistema (desbloqueios)
Os Records obtidos (1300 modo 0) ficam na coleção O.R.E. do sistema e valem nas partidas seguintes (ex.: D2 Record 46,
obtido no _KIFK_0007A, abre o _LTAM no prólogo); o cenário "progresso" acumula Records e variáveis de sistema.
Variáveis do sistema que o script lê mas não atribui (ex.: D2 71 = Bônus de conexão de dados) são tratadas como ambiente.

Uso: python3 rotas_estatico_08dez.py SAIDA_DIR [disco ...] [--intervalo] [--iso=ISO_PT]
(D1 sempre usa intervalos; --intervalo força intervalos também no D2, para validar o método contra a enumeração exata.)
"""
import struct
import sys
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "testes"))
import oreimo_script as osc  # noqa: E402
from fluxo import script_names  # noqa: E402

INICIO = {1: "AKYO_0000A", 2: "_AKYO_0000A"}
# 13/12 (noite): entrada 0xFFFFFFFF da janela 1301 = Fuga de emergência (緊急回避; ícone ORN99 「CUIDADO!」 + os_icon 「ESCOLHA」 na tela,
# capturas s127 cob3_d1_02 AKYO_0039A@25 / AKYO_0139A@25). Não é Record da coleção: sempre disponível quando a janela abre.
# 26 janelas, todas no D1; cada Fuga soma +1 à afeição (part[0..3]) da heroína da cena.
FUGA = 4294967295
CMP = {0: lambda a, b: a == b, 1: lambda a, b: a != b, 2: lambda a, b: a <= b, 3: lambda a, b: a < b,
       4: lambda a, b: a >= b, 5: lambda a, b: a > b}
CMPS = {0: "==", 1: "!=", 2: "<=", 3: "<", 4: ">=", 5: ">"}
U = lambda raw, off, n=1: struct.unpack_from(f"<{n}I", raw, off)  # noqa: E731


def decodificar(rd, nomes):
    cenas = {}
    for sc in rd.scene_names():
        if "AASTART" in sc:
            continue
        o = osc.parse_obj(rd.obj(sc))
        bl = []
        for b in o.blocks:
            t, r = b.type, b.raw
            if t == 0:
                bl.append((0, U(r, 6, 4)))
            elif t == 1:
                n = U(r, 6)[0]
                bl.append((1, [U(r, 10 + 20 * j, 5) for j in range(n)]))
            elif t == 702:
                bl.append((702, U(r, 6)[0]))
            elif t == 703:
                k = U(r, 6)[0]
                bl.append((703, nomes[k] if k < len(nomes) else f"?{k}"))
            elif t == 1301:
                n = U(r, 6)[0]
                bl.append((1301, [U(r, 10 + 12 * j, 3) for j in range(n)]))
            elif t == 1400:
                bl.append((1400, U(r, 14, 2)))
            elif t == 1300:
                bl.append((1300, U(r, 6, 2)))
            elif t == 1900:
                bl.append((1900, U(r, 6, 2)))
            elif t == 1800:
                bl.append((1800, U(r, 6)[0]))
            elif t in (100, 104):
                bl.append((100, None))
            elif t == 302:
                bl.append((302, b.text))
            elif t in (705, 707):
                bl.append((t, None))
            else:
                bl.append((t, None))
        cenas[sc] = bl
    return cenas


class Simulador:
    """Explora todos os estados (cena, bloco, variáveis, Records) a partir do início, ramificando em 1301/1400/1900 e nas
    variáveis de ambiente. Guarda, por estado de decisão, de qual rota (1ª cena depois do prólogo) veio."""

    def __init__(self, disco, cenas, globais_ini, ambiente, recs_ini=frozenset()):
        self.d, self.c = disco, cenas
        self.r0 = frozenset(recs_ini)
        self.g0 = dict(globais_ini)
        self.amb = ambiente  # dict var_sistema -> valor fixo (lida e nunca atribuída pelo script)
        self.visto = set()
        self.cena_rotas = defaultdict(set)
        self.fins = defaultdict(set)            # cena com 705 -> rotas
        self.fim_globais = set()                # estados globais ao chegar a um 705
        self.janelas = {}                       # (cena, bloco) -> opções
        self.janela_usos = defaultdict(set)     # (cena, bloco) -> {(Record ou None, Records possuídos?)}
        self.recs_obtidos = defaultdict(set)    # Record -> cenas onde é obtido (modo 0)
        self.conds = defaultdict(set)           # (cena, bloco) -> resultados observados (True/False)
        self.avisos = defaultdict(set)          # (cena, texto 302) -> rotas
        self.arestas = defaultdict(set)         # cena -> cenas seguintes
        self.fluxo = {}                         # cena -> nó do Fluxograma
        self.passos = 0
        # abstração exata: variável nunca lida é descartada; valor acima da maior constante comparada satura em max+1
        # (as somas são sempre positivas e as comparações são só contra constantes, então o resultado das condições não muda)
        self.teto = {}
        for bl in cenas.values():
            for t, a in bl:
                if t == 1:
                    for e, v, _c, _k, val in a:
                        self.teto[(e, v)] = max(self.teto.get((e, v), 0), val + 1)

    def val(self, esc, var, L, G):
        if esc == 0:
            return L.get(var, 0)
        if var in self.amb:
            return self.amb[var]
        return G.get(var, 0)

    def explorar(self):
        ini = (INICIO[self.d], 0, (), self.r0, tuple(sorted(self.g0.items())), "")
        fila = deque([ini])
        while fila:
            st = fila.popleft()
            if st in self.visto:
                continue
            self.visto.add(st)
            for nxt in self.rodar(*st):
                if nxt not in self.visto:
                    fila.append(nxt)
            if len(self.visto) > 2_000_000:
                raise SystemExit("estados demais")

    def rodar(self, sc, i, L, R, G, rota):
        L, G = dict(L), dict(G)
        bl = self.c[sc]
        passos = 0
        if i == 0:
            self.cena_rotas[sc].add(rota)
        while True:
            passos += 1
            if passos > 200000 or i >= len(bl):
                return []
            t, a = bl[i]
            self.passos += 1
            if t == 0:
                esc, var, op, v = a
                D = L if esc == 0 else G
                if op == 0:
                    D[var] = v
                elif op == 1:
                    D[var] = D.get(var, 0) + v
                else:
                    raise ValueError(f"op {op} em {sc}@{i}")
                if (esc, var) not in self.teto and not (esc == 1 and var == 20):
                    D.pop(var, None)
                elif (esc, var) in self.teto and D.get(var, 0) > self.teto[(esc, var)]:
                    D[var] = self.teto[(esc, var)]
                if D.get(var, 0) == 0:
                    D.pop(var, None)
                i += 1
            elif t == 1:
                ok = all(CMP[cmp](self.val(esc, var, L, G), v) for esc, var, cmp, _k, v in a)
                self.conds[(sc, i)].add(ok)
                i += 1 if ok else 2
            else:
                r = self._um_passo(sc, i, L, R, G, rota)
                if r[0] == "seguir":
                    i, R = r[1], r[2]
                    continue
                return r[1]

    def _um_passo(self, sc, i, L, R, G, rota):
        """Blocos que não mexem em variável: ("seguir", novo_i, R) ou ("fim", [estados seguintes])."""
        t, a = self.c[sc][i]
        lt, gt = tuple(sorted(L.items())), tuple(sorted(G.items()))
        self.ultimo = (sc, i, t)
        if t == 702:
            return ("seguir", a, R)
        if t == 703:
            rota_n = a if (sc == INICIO[self.d] and not rota) else rota
            self.arestas[sc].add(a)
            return ("fim", [(a, 0, lt, R, gt, rota_n)])
        if t == 705:
            self.fins[sc].add(rota)
            self.fim_globais.add(gt)
            return ("fim", [])
        if t == 1300:
            modo, rec = a
            if modo == 0:
                R = R | {rec}
                self.recs_obtidos[rec].add(sc)
            return ("seguir", i + 1, R)
        if t == 1301:
            self.janelas[(sc, i)] = a
            saidas = []
            for rec, dest, cnt in a:
                if cnt and (rec in R or rec == FUGA):   # 13/12: a Fuga de emergência não é Record obtido; está sempre na janela
                    self.janela_usos[(sc, i)].add(rec)
                    saidas.append((sc, dest, lt, R, gt, rota))
            self.janela_usos[(sc, i)].add(None)
            saidas.append((sc, i + 1, lt, R, gt, rota))
            return ("fim", saidas)
        if t == 1400:
            return ("fim", [(sc, a[0], lt, R, gt, rota), (sc, a[1], lt, R, gt, rota)])
        if t == 1900:
            param, var = a
            res = []
            for v in self.amb.get(("prev", param), (0,)):
                L2 = dict(L)
                if v:
                    L2[var] = v
                else:
                    L2.pop(var, None)
                res.append((sc, i + 1, tuple(sorted(L2.items())), R, gt, rota))
            return ("fim", res)
        if t == 1800:
            self.fluxo.setdefault(sc, a)
        elif t == 302:
            self.avisos[(sc, a)].add(rota)
        return ("seguir", i + 1, R)


class SimIntervalo(Simulador):
    """Variante para contadores (variáveis que recebem soma, op 1): cada contador vira um intervalo [mín, máx] e os estados que só
    diferem nos contadores são juntados (interpretação abstrata). Superestima o alcance (pode dar como alcançável uma combinação
    que não ocorre junta), nunca subestima. Usada no D1, onde a afeição (variáveis 0–4) torna a enumeração exata inviável;
    validada no D2 contra a enumeração exata (mesmas cenas e fins)."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.cont = set()
        for bl in self.c.values():
            for t, x in bl:
                if t == 0 and x[2] == 1:
                    self.cont.add((x[0], x[1]))
        self.inter = {}

    def _sep(self, D, esc):
        disc, itv = {}, {}
        for k, v in D.items():
            (itv if (esc, k) in self.cont else disc)[k] = v
        return disc, itv

    def explorar(self):
        fila = deque()

        def por(sc, i, L, R, G, rota):
            Ld, Li = self._sep(dict(L), 0)
            Gd, Gi = self._sep(dict(G), 1)
            chave = (sc, i, tuple(sorted(Ld.items())), R, tuple(sorted(Gd.items())), rota)
            iv = (tuple(sorted(Li.items())), tuple(sorted(Gi.items())))
            velho = self.inter.get(chave)
            if velho is not None:
                j = (self._junta(velho[0], iv[0]), self._junta(velho[1], iv[1]))
                if j == velho:
                    return
                iv = j
            self.inter[chave] = iv
            fila.append(chave)

        por(INICIO[self.d], 0, (), self.r0, tuple(sorted(self.g0.items())), "")
        while fila:
            chave = fila.popleft()
            sc, i, Ld, R, Gd, rota = chave
            Li, Gi = self.inter[chave]
            self.visto.add(chave)
            for nxt in self.rodar(sc, i, tuple(sorted({**dict(Ld), **dict(Li)}.items())), R,
                                  tuple(sorted({**dict(Gd), **dict(Gi)}.items())), rota):
                por(*nxt)
            if len(self.inter) > 3_000_000:
                raise SystemExit("estados demais")

    @staticmethod
    def _junta(a, b):
        A, B = dict(a), dict(b)
        out = {}
        for k in set(A) | set(B):
            x, y = A.get(k, (0, 0)), B.get(k, (0, 0))
            x = x if isinstance(x, tuple) else (x, x)
            y = y if isinstance(y, tuple) else (y, y)
            out[k] = (min(x[0], y[0]), max(x[1], y[1]))
        return tuple(sorted(out.items()))

    def rodar(self, sc, i, L, R, G, rota):
        L, G = dict(L), dict(G)
        bl = self.c[sc]
        if i == 0:
            self.cena_rotas[sc].add(rota)
        passos = 0

        def iv(esc, var, D):
            if esc == 1 and var in self.amb:
                v = self.amb[var]
                return (v, v)
            v = D.get(var, 0)
            return v if isinstance(v, tuple) else (v, v)

        def pode(esc, var, cmp, val, D):
            lo, hi = iv(esc, var, D)
            vals = range(lo, hi + 1)
            r = {CMP[cmp](x, val) for x in vals}
            return r

        while True:
            passos += 1
            if passos > 200000 or i >= len(bl):
                return []
            t, a = bl[i]
            if t == 0:
                esc, var, op, v = a
                D = L if esc == 0 else G
                if op == 0:
                    D[var] = (v, v) if (esc, var) in self.cont else v
                else:
                    lo, hi = iv(esc, var, D)
                    D[var] = (lo + v, hi + v)
                tt = self.teto.get((esc, var))
                if tt is None and not (esc == 1 and var == 20):
                    D.pop(var, None)
                elif tt is not None and isinstance(D.get(var), tuple):
                    lo, hi = D[var]
                    D[var] = (min(lo, tt), min(hi, tt))
                elif tt is not None and isinstance(D.get(var), int) and D[var] > tt:
                    D[var] = tt
                if D.get(var, 0) in (0, (0, 0)):
                    D.pop(var, None)
                i += 1
            elif t == 1:
                poss = [pode(e, var, cmp, val, L if e == 0 else G) for e, var, cmp, _k, val in a]
                if any(p == {False} for p in poss):
                    res = {False}
                elif all(p == {True} for p in poss):
                    res = {True}
                else:
                    res = {True, False}
                self.conds[(sc, i)] |= res
                if len(res) == 1:
                    i += 1 if True in res else 2
                    continue
                saidas = []
                for ok in (True, False):
                    L2, G2 = dict(L), dict(G)
                    if len(a) == 1:  # estreita o intervalo no ramo
                        e, var, cmp, _k, val = a[0]
                        D = L2 if e == 0 else G2
                        if isinstance(D.get(var, 0), tuple) or (e, var) in self.cont:
                            lo, hi = iv(e, var, D)
                            vs = [x for x in range(lo, hi + 1) if CMP[cmp](x, val) == ok]
                            if not vs:
                                continue
                            D[var] = (min(vs), max(vs))
                            if D[var] == (0, 0):
                                D.pop(var)
                    saidas.append((sc, i + (1 if ok else 2), tuple(sorted(L2.items())), R, tuple(sorted(G2.items())), rota))
                return saidas
            else:
                # demais tipos: mesma semântica do Simulador (reaproveita um passo dele)
                r = Simulador._um_passo(self, sc, i, L, R, G, rota)
                if r[0] == "seguir":
                    i, R = r[1], r[2]
                    continue
                return r[1]


def lidas_sem_atribuir(cenas):
    lidas, atrib = set(), set()
    for bl in cenas.values():
        for t, a in bl:
            if t == 1:
                lidas |= {(e, v) for e, v, *_ in a}
            elif t == 0:
                atrib.add((a[0], a[1]))
    return sorted(x for x in lidas - atrib)


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    intervalo_forcado = "--intervalo" in sys.argv
    discos = [int(x) for x in sys.argv[2:] if x.isdigit()] or [1, 2]
    for d in discos:
        ext = ROOT / "build" / "extraido" / f"disco{d}_jp"
        iso = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--iso=")), None)
        if iso:   # estrutura de uma ISO PT (ex.: entrega do D1) em vez do JP extraído
            import isofs
            rd = osc.ResDat(isofs.read_file(iso, "/PSP_GAME/INSDIR/RES.DAT"))
            nomes = script_names(isofs.read_file(iso, "/PSP_GAME/USRDIR/first.dat"))
        else:
            rd = osc.ResDat.load(ext / "RES.DAT")
            nomes = script_names((ext / "first.dat").read_bytes())
        cenas = decodificar(rd, nomes)
        amb_vars = lidas_sem_atribuir(cenas)
        sis_amb = [v for e, v in amb_vars if e == 1]
        rel = [f"# Disco {d} — simulação estática (JP; estrutura = ISO EXP)", "",
               f"Variáveis lidas e nunca atribuídas por script (ambiente): {amb_vars}"]
        # cenários: (1) sistema novo, sem saves anteriores; (2) com tudo do ambiente = 1/2 (save completo do anterior, Bônus)
        cenarios = {"novo": {("prev", 0): (0,), ("prev", 1): (0,)}}
        amb_cheio = {v: 1 for v in sis_amb}
        amb_cheio.update({("prev", 0): (0, 1, 2), ("prev", 1): (0, 1, 2)})
        cenarios["ambiente_completo"] = amb_cheio
        resultados = {}
        for nome_c, amb in cenarios.items():
            # variáveis do sistema: (a) sistema novo; (b) progresso acumulado = máximo de cada variável de sistema em todos os fins
            # alcançáveis, repetido até estabilizar (as variáveis de sistema só sobem nos scripts, fora a 20 = último fim visto).
            # Enumerar cada combinação de fins explode (2^n); a união monotônica basta para achar o que depende de progresso.
            g, rr, sims = (), frozenset(), []
            for _ in range(10):
                cls = SimIntervalo if (d == 1 or intervalo_forcado) else Simulador
                s = cls(d, cenas, dict(g), amb, rr)
                s.explorar()
                sims.append((g, s))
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
            resultados[nome_c] = sims
        # consolidar
        todas = sorted(cenas)
        alc = defaultdict(set)      # cena -> cenários em que é alcançada
        rotas_por_cena = defaultdict(set)
        fins = defaultdict(set)
        cond_res = defaultdict(set)
        jan_usos = defaultdict(set)
        jan = {}
        recs = defaultdict(set)
        avisos = defaultdict(set)
        fluxo = {}
        primeira_vez = set()
        for nome_c, sims in resultados.items():
            for g, s in sims:
                for sc, rs in s.cena_rotas.items():
                    alc[sc].add(nome_c if (g == () and not s.r0) else nome_c + "+progresso")
                    rotas_por_cena[sc] |= rs
                    if g == () and not s.r0 and nome_c == "novo":
                        primeira_vez.add(sc)
                for sc, rs in s.fins.items():
                    fins[sc] |= rs
                for k, v in s.conds.items():
                    cond_res[k] |= v
                for k, v in s.janela_usos.items():
                    jan_usos[k] |= v
                jan.update(s.janelas)
                for k, v in s.recs_obtidos.items():
                    recs[k] |= v
                for k, v in s.avisos.items():
                    avisos[k] |= v
                fluxo.update(s.fluxo)
        nao_alc = [c for c in todas if c not in alc]
        linhas = ["cena\trotas\talcancada_em\tprimeira_partida_sistema_novo\tfinal_705\tfluxograma\trecords_obtidos"]
        for c in todas:
            rs = sorted(x or "(prólogo)" for x in rotas_por_cena.get(c, ()))
            ro = sorted(r for r, scs in recs.items() if c in scs)
            linhas.append(f"{c}\t{' '.join(rs)}\t{' '.join(sorted(alc.get(c, ())))}\t{'sim' if c in primeira_vez else 'nao'}\t"
                          f"{'sim' if c in fins else ''}\t{fluxo.get(c, '')}\t{' '.join(map(str, ro))}")
        (saida / f"ROTAS_D{d}_CENAS.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        # janelas
        jl = ["cena\tbloco\topcoes(Record>destino/falas)\tusos_possiveis(None=sem usar)"]
        for (c, i), ops in sorted(jan.items()):
            u = sorted(jan_usos[(c, i)], key=lambda x: -1 if x is None else x)
            jl.append(f"{c}\t{i}\t{' '.join(f'{r}>{dd}/{n}' for r, dd, n in ops)}\t{' '.join('—' if x is None else str(x) for x in u)}")
        (saida / f"ROTAS_D{d}_JANELAS.tsv").write_text("\n".join(jl) + "\n", encoding="utf-8")
        # condições que só têm um resultado possível (útil para achar requisitos)
        cl = ["cena\tbloco\tcondicao\tresultados_alcancaveis"]
        for (c, i), v in sorted(cond_res.items()):
            t, a = cenas[c][i]
            txt = " E ".join(f"{'sis' if e else 'part'}[{var}] {CMPS[cmp]} {val}" for e, var, cmp, _k, val in a)
            cl.append(f"{c}\t{i}\t{txt}\t{'/'.join(sorted('V' if x else 'F' for x in v))}")
        (saida / f"ROTAS_D{d}_CONDICOES.tsv").write_text("\n".join(cl) + "\n", encoding="utf-8")
        rel += ["", f"Cenas: {len(todas)}; alcançadas em algum cenário: {len(alc)}; não alcançadas: {len(nao_alc)} {nao_alc}",
                f"Alcançadas já na 1ª partida de um sistema novo (sem save anterior nem progresso): {len(primeira_vez)}",
                f"Cenas com 705 (fim de jogo) alcançadas: {len(fins)}",
                "", "Fins por rota:"]
        por_rota = defaultdict(list)
        for f, rs in fins.items():
            for r in rs:
                por_rota[r or "(prólogo)"].append(f)
        for r in sorted(por_rota):
            rel.append(f"  {r}: {sorted(por_rota[r])}")
        rel += ["", "Avisos de sistema (302) alcançáveis:"]
        for (c, txt), rs in sorted(avisos.items()):
            rel.append(f"  {c}: {txt}")
        rel += ["", "Records: obtidos em", *[f"  {r}: {sorted(v)}" for r, v in sorted(recs.items())]]
        (saida / f"ROTAS_D{d}_RESUMO.txt").write_text("\n".join(rel) + "\n", encoding="utf-8")
        print("\n".join(rel[:12]))
        print(f"D{d} ({'intervalos' if (d == 1 or intervalo_forcado) else 'enumeração exata'}): estados explorados:", sum(len(s.visto) for sims in resultados.values() for _g, s in sims),
              "simulações:", sum(len(v) for v in resultados.values()), flush=True)


if __name__ == "__main__":
    main()
