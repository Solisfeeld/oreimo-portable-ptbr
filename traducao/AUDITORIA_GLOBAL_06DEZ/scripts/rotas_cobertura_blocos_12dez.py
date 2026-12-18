#!/usr/bin/env python3
"""Cobertura por FALA (bloco de texto) das partidas normais registradas (12/12/2026, complemento do pedido de 12/12, item B). Só leitura.

Para cada partida de RT/PARTIDAS_JOGO_NORMAL.tsv (ISOs EXP; a da entrega fica de fora, o AG21 muda a estrutura do BKIR_0107A):
  1. repete a partida sobre os OBJ do JP (estrutura = EXP, E11 0 erro) com as decisões registradas (Records usados nas janelas 1301,
     réplicas 1400 dadas ou não);
  2. condições sobre variáveis do sistema ainda não atribuídas na partida e consultas 1900 = desconhecidas: o script segue os dois
     lados e só aceita os caminhos que reproduzem a SEQUÊNCIA DE CENAS VISTA NO JOGO até o 705 (ou até a última cena registrada);
  3. falas cobertas = blocos 100/104 executados nos caminhos aceitos; ambiguidades (mais de um caminho aceito com falas diferentes)
     são listadas à parte e NÃO contam como cobertas;
  4. validação independente: cada posição (cena, bloco) que o piloto leu na memória do jogo durante a partida (ciclo_parado, parou,
     save_jogo, shot_alvo) é convertida de bloco PT para o trecho JP correspondente (pelas âncoras = blocos de controle, iguais no JP e no PT)
     e tem de cair num trecho coberto.
  5. (13/12) partida com falas incertas por variável do sistema desconhecida (ex. G10 → part[38] no D1, decide o LAKA_0000) ou
     consulta 1900 (D2) que cria bifurcação ambígua: cada valor de cada incógnita é testado com as demais livres e sai se nenhum
     caminho com ele reproduz as cenas, as decisões E põe todas as posições do traço em trecho executado; incógnita com um só valor
     restante fica fixada e a partida é repetida com as fixadas (o restante segue o passo 3).
  5c. (13/12 noite) consultas 1900 sem valor fixado: todas as combinações; certas = falas comuns às combinações aceitas pelo traço.
  5d. (14/12) incógnitas do sistema com vários valores aceitos pelo traço: todas as combinações desses valores; certas = comuns.
  5e. (14/12) partida parcial (registro "parada: [cena, bloco PT]", sem título): a última cena só conta até a parada.
Lacunas = falas do JP (todas as cenas, menos _AASTARTPOINT) fora da união das partidas, com o motivo de entrada (janela, réplica,
condição, salto) do início de cada trecho.

Uso: rotas_cobertura_blocos_12dez.py SAIDA_DIR
"""
import re
import sys
from bisect import bisect_right
from collections import defaultdict, deque
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "testes"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
from fluxo import script_names  # noqa: E402
import rotas_estatico_08dez as E  # noqa: E402

AG = ROOT / "traducao" / "AUDITORIA_GLOBAL_06DEZ"
RT = AG / "ROTAS_08DEZ"
ISOS = {"Oreimo_D1_TESTE_EXP_E5_07dez.iso": (1, ROOT / "build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso"),
        "Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso": (2, ROOT / "build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso")}
NEG = re.compile(r"não usado|NÃO dada|não executada|não apareceu", re.I)


def tsv(p):
    ls = Path(p).read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in ls[1:] if l.strip()]


def decod_jp(d):
    ext = ROOT / "build" / "extraido" / f"disco{d}_jp"
    rd = osc.ResDat.load(ext / "RES.DAT")
    return E.decodificar(rd, script_names((ext / "first.dat").read_bytes())), rd


def decod_pt(iso):
    rd = osc.ResDat(isofs.read_file(str(iso), "/PSP_GAME/INSDIR/RES.DAT"))
    return E.decodificar(rd, script_names(isofs.read_file(str(iso), "/PSP_GAME/USRDIR/first.dat")))


def acoes(txt, seq=None):
    """-> {(cena, bloco_jp): ('rec', R) | ('rep', None)} só das ações FEITAS. Com seq (dict), guarda também a ordem de TODAS as
    decisões de cada janela (13/12: a mesma janela pode ser usada mais de uma vez num laço, ex. D2 _AKYO_0000A@166 na s124)."""
    res, cena = {}, None
    for parte in txt.split(";"):
        parte = parte.strip()
        m = re.match(r"(réplica\s+)?(\S*?)@(\d+)", parte)
        if not m:
            continue
        if m.group(2):
            cena = m.group(2)
        if cena is None or NEG.search(parte) or "←" in parte:
            continue
        b = int(m.group(3))
        if not m.group(1) and "passagem sem escolha" in parte:
            # 14/12: passagem pela janela sem escolher (piloto "passagem_sem_escolha", pular_passagens): só entra na ordem das passagens
            if seq is not None:
                seq.setdefault((cena, b), []).append(("nada", None))
            continue
        if m.group(1):
            res[(cena, b)] = ("rep", None)
        else:
            r = re.search(r"Record (\d+)", parte)
            if r:
                res[(cena, b)] = ("rec", int(r.group(1)))
            else:
                continue
        if seq is not None:
            seq.setdefault((cena, b), []).append(res[(cena, b)])
    return res


class Repeticao:
    def __init__(self, cenas, obs, decis, L_conhecido=True, records_da_partida=False, seq=None, G0=None, f1900=None):
        self.c, self.obs, self.dec = cenas, obs, decis
        self.G0 = tuple(sorted((G0 or {}).items()))   # 13/12: hipótese de valores das variáveis do sistema no início
        self.f1900 = f1900 or {}                       # 13/12: hipótese de resultado das consultas 1900 {(cena, bloco): valor}
        self.desc = set()                              # incógnitas encontradas: ("G", var) | ("Q", cena, bloco)
        # 13/12: janela usada mais de uma vez (seq[j] com 2+ decisões): a n-ésima passagem usa a n-ésima decisão; o contador fica no
        # estado, dentro de R, como ("uso", j, n). Janela com 1 decisão: igual a antes (a mesma decisão em toda passagem).
        self.seq = {j: v for j, v in (seq or {}).items() if len(v) > 1}
        self.Lk = L_conhecido
        # 13/12: no D1 os Records da janela são os obtidos NA PARTIDA (1300 modo 0); um Record registrado que a partida não tem não
        # serve à janela e o jogo segue sem Record (s122: AKYO_0145A@198/401 e AKYO_0183A@47). Sem isso a repetição dava o salto e
        # contava falas que o jogo não exibiu.
        self.Rp = records_da_partida
        self.usadas = set()

    def decisao(self, j, R):
        """-> (decisão desta passagem ou None, R com o contador avançado)."""
        if j is None:
            return None, R
        if j not in self.seq:
            return self.dec[j], R
        n = next((m[2] for m in R if isinstance(m, tuple) and m[1] == j), 0)
        R2 = frozenset(m for m in R if not (isinstance(m, tuple) and m[1] == j)) | {("uso", j, n + 1)}
        return (self.seq[j][n] if n < len(self.seq[j]) else None), R2

    def janela(self, sc, i):
        for k in (i, i - 1, i - 2, i + 1):   # a ação registrada é o bloco da janela (tolerância de 2)
            if (sc, k) in self.dec:
                return (sc, k)
        return None

    CONTROLE = {0, 1, 702, 703, 705, 1300, 1301, 1400, 1900}

    def fala_aberta(self, sc, bl, i):
        """Blocos exibidos com a janela/balão aberto: de i+1 até a 1ª fala, parando num bloco de controle."""
        r = []
        for k in range(i + 1, min(len(bl), i + 12)):
            t = bl[k][0]
            if t in self.CONTROLE:
                return []
            r.append((sc, k))
            if t == 100:
                return r
        return []

    def segmento(self, st):
        """Executa até uma bifurcação desconhecida. -> (blocos visitados, [estados seguintes], aceito?)"""
        sc, i, L, G, k, R = st
        L, G = dict(L), dict(G)
        bl = self.c[sc]
        vis = []
        for _ in range(300000):
            if i >= len(bl):
                return vis, [], False
            t, a = bl[i]
            vis.append((sc, i))
            if t == 0:
                esc, var, op, v = a
                D = L if esc == 0 else G
                D[var] = v if op == 0 else D.get(var, 0) + v
                i += 1
            elif t == 1:
                desc_t = [(e == 1 and v not in G) or (e == 0 and not self.Lk and v not in L) for e, v, *_ in a]
                # 13/12 (noite): a condição é um E (all). Termo CONHECIDO falso = condição falsa, qualquer que seja a incógnita
                # (ex. _BKIR_0018A@55 sis[76]==1 E part[20]==0 com part[20]=1). Só ramifica se todos os termos conhecidos forem verdadeiros.
                falso_conhecido = any(not d_ and not E.CMP[cmp]((L if e == 0 else G).get(v, 0), val)
                                      for d_, (e, v, cmp, _k, val) in zip(desc_t, a))
                desconhecida = any(desc_t) and not falso_conhecido
                if desconhecida:
                    self.desc.update(("G", v) for e, v, *_ in a if e == 1 and v not in G)
                    lt, gt = tuple(sorted(L.items())), tuple(sorted(G.items()))
                    return vis, [(sc, i + 1, lt, gt, k, R), (sc, i + 2, lt, gt, k, R)], False
                ok = all(E.CMP[cmp]((L if e == 0 else G).get(v, 0), val) for e, v, cmp, _k, val in a)
                i += 1 if ok else 2
            elif t == 702:
                i = a
            elif t == 703:
                if k + 1 < len(self.obs) and a == self.obs[k + 1]:
                    return vis, [(a, 0, tuple(sorted(L.items())), tuple(sorted(G.items())), k + 1, R)], False
                return vis, [], False
            elif t == 705:
                return vis, [], k == len(self.obs) - 1
            elif t == 1300:
                if a[0] == 0:
                    R = R | {a[1]}
                i += 1
            elif t == 1301:
                j = self.janela(sc, i)
                dj, R = self.decisao(j, R)
                if dj is None:
                    j = None
                if j and dj[0] == "rec" and self.Rp and dj[1] not in R and dj[1] != E.FUGA:   # Fuga: sempre disponível
                    j = None   # Record que a partida não tem: a janela segue sem Record
                if j and dj[0] == "rec":
                    vis.extend(self.fala_aberta(sc, bl, i))   # a janela fica aberta durante a fala seguinte (o Record é usado nela)
                if j and dj[0] == "rec":
                    self.usadas.add(j)
                    dest = [d for r, d, n in a if r == dj[1] and n]
                    i = dest[0] if dest else i + 1
                else:
                    i += 1
            elif t == 1400:
                vis.extend(self.fala_aberta(sc, bl, i))   # o balão fica aberto durante a fala seguinte; o salto vem depois dela
                j = self.janela(sc, i)
                dj, R = self.decisao(j, R)
                if j and dj and dj[0] == "rep":
                    self.usadas.add(j)
                    i = a[0]
                else:
                    i = a[1]
            elif t == 1900 and (sc, i) in self.f1900:
                L[a[1]] = self.f1900[(sc, i)]
                i += 1
            elif t == 1900:
                self.desc.add(("Q", sc, i))
                lt, gt = tuple(sorted(L.items())), tuple(sorted(G.items()))
                saidas = []
                for v in (0, 1, 2):
                    L2 = dict(L)
                    L2[a[1]] = v
                    saidas.append((sc, i + 1, tuple(sorted(L2.items())), gt, k, R))
                return vis, saidas, False
            else:
                i += 1
        return vis, [], False

    def rodar(self, ultimo_sem_705=False):
        ini = (self.obs[0], 0, (), self.G0, 0, frozenset())
        arestas, aceitos, vis_de = defaultdict(list), set(), {}
        fila, visto = deque([ini]), {ini}
        while fila:
            st = fila.popleft()
            vis, nxt, ok = self.segmento(st)
            vis_de[st] = vis
            if ok or (ultimo_sem_705 and st[4] == len(self.obs) - 1 and not nxt):
                aceitos.add(st)
            for n in nxt:
                arestas[st].append(n)
                if n not in visto:
                    visto.add(n)
                    fila.append(n)
            if len(visto) > 200000:
                break
        # estados vivos = alcançam um aceito
        rev = defaultdict(list)
        for a, ns in arestas.items():
            for n in ns:
                rev[n].append(a)
        vivo, q = set(aceitos), deque(aceitos)
        while q:
            s = q.popleft()
            for p in rev[s]:
                if p not in vivo:
                    vivo.add(p)
                    q.append(p)
        if ini not in vivo:
            return None, [], len(visto)
        # blocos certos = visitados em todos os caminhos vivos (aproximação: em estados vivos sem irmão vivo alternativo)
        amb = []
        incerto = set()
        for s in vivo:
            vs = [n for n in arestas[s] if n in vivo]
            if len(vs) > 1:
                amb.append((s, vs))
        cobertos = set()
        for s in vivo:
            cobertos.update(vis_de[s])
        if amb:
            # blocos que só aparecem em parte dos ramos de uma bifurcação ambígua = incertos
            for s, vs in amb:
                conj = []
                for n in vs:
                    sub, q2, seen = set(), deque([n]), {n}
                    while q2:
                        x = q2.popleft()
                        sub.update(vis_de.get(x, []))
                        for y in arestas[x]:
                            if y in vivo and y not in seen:
                                seen.add(y)
                                q2.append(y)
                    conj.append(sub)
                comum = set.intersection(*conj)
                for c in conj:
                    incerto |= (c - comum)
        return cobertos - incerto, amb, len(visto), incerto


def ancoras(bl):
    return [i for i, (t, _a) in enumerate(bl) if t != 100]


def main():
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    jp = {d: decod_jp(d)[0] for d in (1, 2)}
    pt = {nome: decod_pt(p) for nome, (d, p) in ISOS.items()}
    texto = {d: {sc: [i for i, (t, _a) in enumerate(bl) if t == 100] for sc, bl in jp[d].items()} for d in (1, 2)}
    cob = {1: set(), 2: set()}
    # 13/12: valores comparados de cada variável do sistema e as "sementes" (condição do sistema seguida de atribuição local)
    valores = {d: defaultdict(set) for d in (1, 2)}
    semente = {d: set() for d in (1, 2)}
    for d in (1, 2):
        for bl in jp[d].values():
            for i, (t, a) in enumerate(bl):
                if t == 1:
                    for e, v, _cm, _k, val in a:
                        if e == 1:
                            valores[d][v].add(val)
                            if i + 1 < len(bl) and bl[i + 1][0] == 0 and bl[i + 1][1][0] == 0:
                                semente[d].add(v)
    lin_p = ["sessao\tdisco\tfim\tcenas\testados\tresultado\tfalas_cobertas\tambiguidades\tfalas_incertas\tdecisoes_registradas\t"
             "decisoes_aplicadas\ttraco_posicoes\ttraco_fora\ttraco_falas_de_janela_usada\ttraco_exemplos_fora\thipoteses_do_traco"]
    for r in tsv(RT / "PARTIDAS_JOGO_NORMAL.tsv"):
        if "INTERROMPIDA" in r["fim"].upper() or r["iso"] not in ISOS:
            continue
        d = ISOS[r["iso"]][0]
        obs = r["cenas_percorridas"].split()
        if not obs or any(x not in jp[d] for x in obs):
            lin_p.append(f"{r['sessao']}\t{d}\t{r['fim']}\t{len(obs)}\t0\tSEM LISTA DE CENAS DO MAPA ({r['cenas_percorridas'][:40]})"
                         f"\t0\t\t\t\t\t\t\t\t")
            continue
        seq = {}
        dec = acoes(r["acoes_feitas"], seq)
        Lk = obs[0] == E.INICIO[d]
        def repetir(G0=None, f1900=None):
            for u in (False, True):
                rp = Repeticao(jp[d], obs, dec, L_conhecido=Lk, records_da_partida=(d == 1 and Lk), seq=seq, G0=G0, f1900=f1900)
                res = rp.rodar(ultimo_sem_705=u)
                if res[0] is not None:
                    return rp, res
            return rp, res

        rp, res = repetir()
        if res[0] is None:
            lin_p.append(f"{r['sessao']}\t{d}\t{r['fim']}\t{len(obs)}\t{res[2]}\tINCONSISTENTE\t0\t\t\t{len(dec)}\t\t\t\t\t")
            continue
        cobertos, amb, nest, incerto = res
        # validação pelo traço do piloto
        sess, _, resto = r["sessao"].partition("/")
        for base in ("etapaE_08dez", "etapaE_09dez"):
            f = ROOT / "testes" / "visuais" / base / f"{sess}_{resto}" / "piloto_log.tsv"
            if f.exists():
                break
        else:
            f = None
        traco_pos = []
        if f:
            ptd = pt[r["iso"]]
            for l in f.read_text(encoding="utf-8", errors="replace").splitlines():
                c = l.split("\t")
                if len(c) < 4 or c[1].strip() not in ("ciclo_parado", "parou", "save_jogo", "shot_alvo"):
                    continue
                sc = c[2].strip()
                if sc not in jp[d] or sc not in ptd or not c[3].strip().isdigit():
                    continue
                b = int(c[3])
                aj, ap = ancoras(jp[d][sc]), ancoras(ptd[sc])
                if len(aj) != len(ap):
                    continue
                p = bisect_right(ap, b) - 1
                if p >= 0 and ap[p] == b:
                    alvo = {aj[p]}
                else:
                    lo = aj[p] if p >= 0 else -1
                    hi = aj[p + 1] if p + 1 < len(aj) else len(jp[d][sc])
                    alvo = set(range(lo + 1, hi))
                traco_pos.append((sc, b, alvo))

        def conferir(cobertos, incerto, rp):
            cobertos = set(cobertos)
            tr_fora, tr_expl, ex = 0, 0, []
            for sc, b, alvo in traco_pos:
                if not any((sc, x) in cobertos or (sc, x) in incerto for x in alvo | {max(alvo) + 1 if alvo else 0}):
                    # janela de Record usada algumas falas depois da abertura (aceita por n falas; modo pular): as falas entre a
                    # janela e a posição lida no jogo foram exibidas -> cobertas pelo traço
                    m = max(alvo) if alvo else -1
                    jan = [j for (s2, j) in rp.usadas if s2 == sc and 0 < m - j <= 15
                           and jp[d][sc][j][0] == 1301]
                    if jan:
                        cobertos |= {(sc, x) for x in range(max(jan) + 1, m + 1)}
                        tr_expl += 1
                        continue
                    tr_fora += 1
                    if len(ex) < 3:
                        ex.append(f"{sc}@{b}")
            return cobertos, tr_fora, tr_expl, ex

        cobertos, tr_fora, tr_expl, ex = conferir(cobertos, incerto, rp)
        hip_txt = ""
        relev = set()
        for s_amb, _vs in amb:   # incógnitas que criam as bifurcações ambíguas (bloco final do segmento do estado)
            v_amb = rp.segmento(s_amb)[0]
            if v_amb:
                sc_a, i_a = v_amb[-1]
                t_a, a_a = jp[d][sc_a][i_a]
                if t_a == 1:
                    relev |= {("G", v) for e, v, *_ in a_a if e == 1}
                elif t_a == 1900:
                    relev.add(("Q", sc_a, i_a))
        relev &= rp.desc
        if f and any(jp[d][x[0]][x[1]][0] == 100 for x in incerto) and relev:
            # passo 5: eliminação por valor. Cada valor de cada incógnita é testado com as demais livres; o valor sai se NENHUM
            # caminho com ele reproduz cenas + decisões + traço (teste sólido). Incógnita com um só valor restante = fixada; a
            # partida é repetida com as fixadas e as demais livres (ambiguidade restante continua fora da contagem).
            incs = sorted(relev, key=str)
            fix_G, fix_Q, txt = {}, {}, []
            restam = {}   # 14/12 (5d): incógnita do sistema -> valores que o traço aceita
            for u in incs:
                if u[0] == "G":
                    vals = {0} | {val for bl in jp[d].values() for t, a in bl if t == 1
                                  for e, v, _cm, _k, val in a if e == 1 and v == u[1]}
                    vals = sorted(vals | {max(vals) + 1})
                else:
                    vals = [0, 1, 2]
                ficam = []
                for v in vals:
                    rp2, res2 = repetir({u[1]: v} if u[0] == "G" else None, {(u[1], u[2]): v} if u[0] == "Q" else None)
                    if res2[0] is not None and conferir(res2[0], res2[3], rp2)[1] == 0:
                        ficam.append(v)
                if u[0] == "G" and 1 <= len(ficam) < len(vals):   # só as estreitadas pelo traço; as demais seguem livres
                    restam[u[1]] = ficam
                nome = f"sis[{u[1]}]" if u[0] == "G" else f"1900@{u[1]}:{u[2]}"
                if len(ficam) == 1:
                    (fix_G if u[0] == "G" else fix_Q)[u[1] if u[0] == "G" else (u[1], u[2])] = ficam[0]
                    txt.append(f"{nome}={ficam[0]}")
                elif len(ficam) < len(vals):
                    txt.append(f"{nome}∈{{{','.join(map(str, ficam))}}}")
            if fix_G or fix_Q:
                rp2, res2 = repetir(fix_G, fix_Q)
                if res2[0] is not None:
                    c2, fo2, _e2, _x2 = conferir(res2[0], res2[3], rp2)
                    if fo2 == 0:
                        cobertos = c2 | cobertos
                        incerto = res2[3] - cobertos
                        hip_txt = "fixadas pelo traço: " + " ".join(txt)
                    else:
                        hip_txt = "fixação rejeitada pelo traço (vale o passo 3): " + " ".join(txt)
                else:
                    hip_txt = "fixação inconsistente (vale o passo 3): " + " ".join(txt)
            else:
                hip_txt = "nenhuma incógnita fixada pelo traço" + (": " + " ".join(txt) if txt else "")
            # 5b: pares de incógnitas "semente" (condição do sistema seguida de atribuição a variável da partida, ex. sis[10] → part[38]
            # no início e sis[79] → part[38] no LAKA_0000): duas sementes podem dar o mesmo valor à variável da partida, e nenhuma fica
            # fixada sozinha. Para cada par, as falas executadas em TODAS as combinações que reproduzem cenas + decisões + traço (as
            # demais incógnitas livres) são certas; a união dessas falas certas entre os pares é certa.
            if any(jp[d][x[0]][x[1]][0] == 100 for x in incerto):
                sem = [u for u in incs if u[0] == "G" and u[1] in semente[d] and u[1] not in fix_G]
                novos = set()
                for ia in range(len(sem)):
                    for ib in range(ia + 1, len(sem)):
                        par = (sem[ia], sem[ib])
                        cands = [sorted({0} | valores[d][u[1]] | {max({0} | valores[d][u[1]]) + 1}) for u in par]
                        certos, ok_par = None, 0
                        for va in cands[0]:
                            for vb in cands[1]:
                                G0 = dict(fix_G)
                                G0.update({par[0][1]: va, par[1][1]: vb})
                                rp2, res2 = repetir(G0, fix_Q)
                                if res2[0] is None:
                                    continue
                                c2, fo2, _e2, _x2 = conferir(res2[0], res2[3], rp2)
                                if fo2 == 0:
                                    ok_par += 1
                                    certos = c2 if certos is None else certos & c2
                        if certos:
                            novos |= certos - cobertos
                if novos:
                    cobertos |= novos
                    incerto -= novos
                    hip_txt += f"; pares de sementes: +{sum(1 for x in novos if jp[d][x[0]][x[1]][0] == 100)} falas certas"
            # 5c (13/12 noite): consultas 1900 não fixadas (ex. prólogo do D2 @224/225: o ramo 268 exige QUALQUER uma = 2, e nenhuma
            # fica fixada sozinha). Todas as combinações de valores (0/1/2, até 3 consultas) são repetidas; as falas executadas em
            # TODAS as combinações que reproduzem cenas + decisões + traço são certas (mesmo critério do 5b).
            if any(jp[d][x[0]][x[1]][0] == 100 for x in incerto):
                qs = [u for u in incs if u[0] == "Q" and (u[1], u[2]) not in fix_Q]
                if 2 <= len(qs) <= 3:
                    certos, ok_c = None, 0
                    for comb in product((0, 1, 2), repeat=len(qs)):
                        FQ = dict(fix_Q)
                        FQ.update({(u[1], u[2]): v for u, v in zip(qs, comb)})
                        rp2, res2 = repetir(dict(fix_G), FQ)
                        if res2[0] is None:
                            continue
                        c2, fo2, _e2, _x2 = conferir(res2[0], res2[3], rp2)
                        if fo2 == 0:
                            ok_c += 1
                            certos = c2 if certos is None else certos & c2
                    if certos:
                        novos = certos - cobertos
                        if novos:
                            cobertos |= novos
                            incerto -= novos
                            hip_txt += (f"; consultas 1900 combinadas ({ok_c} combinações aceitas): "
                                        f"+{sum(1 for x in novos if jp[d][x[0]][x[1]][0] == 100)} falas certas")
            # 5d (14/12): incógnitas do sistema com mais de um valor aceito pelo traço (ex. s91r3 d1_20b: sis[10]=1 fixada e
            # sis[79]∈{0,2}; os dois valores dão o mesmo ramo no LAKA_0000@4, mas a repetição com sis[79] livre reabria o ramo
            # sis[79]=1, já eliminado). Todas as combinações dos valores ACEITOS (até 27) são repetidas com as fixadas; as falas
            # executadas em TODAS as combinações que reproduzem cenas + decisões + traço são certas (mesmo critério do 5b/5c).
            if any(jp[d][x[0]][x[1]][0] == 100 for x in incerto):
                gs = [v for v, fv in sorted(restam.items()) if v not in fix_G and 1 <= len(fv)]
                combos = list(product(*[restam[v] for v in gs])) if gs else []
                if combos and len(combos) <= 27:
                    certos, ok_d = None, 0
                    for comb in combos:
                        G0 = dict(fix_G)
                        G0.update(dict(zip(gs, comb)))
                        rp2, res2 = repetir(G0, dict(fix_Q))
                        if res2[0] is None:
                            continue
                        c2, fo2, _e2, _x2 = conferir(res2[0], res2[3], rp2)
                        if fo2 == 0:
                            ok_d += 1
                            certos = c2 if certos is None else certos & c2
                    if certos:
                        novos = certos - cobertos
                        if novos:
                            cobertos |= novos
                            incerto -= novos
                            hip_txt += (f"; valores aceitos combinados ({ok_d} combinações): "
                                        f"+{sum(1 for x in novos if jp[d][x[0]][x[1]][0] == 100)} falas certas")
        # 14/12: partida PARCIAL (o piloto parou de propósito num alvo, sem chegar ao título; registro "parada: ['cena', 'bloco PT']"):
        # a repetição até a última cena segue a cena até o fim, mas só conta o que vem até a parada. Bloco PT -> JP pelas âncoras; parada
        # entre âncoras com mais de um bloco possível = corte conservador na âncora anterior. Blocos da última cena depois do corte saem.
        mp = re.search(r"parada: \['([^']+)', '(\d+)'\]", r["observacao"])
        if mp and "parou no título" not in r["observacao"] and mp.group(1) in jp[d] and mp.group(1) in pt[r["iso"]]:
            sc_p, b_p = mp.group(1), int(mp.group(2))
            aj, ap = ancoras(jp[d][sc_p]), ancoras(pt[r["iso"]][sc_p])
            if len(aj) == len(ap):
                p = bisect_right(ap, b_p) - 1
                if p >= 0 and ap[p] == b_p:
                    corte = aj[p]
                else:
                    lo = aj[p] if p >= 0 else -1
                    hi = aj[p + 1] if p + 1 < len(aj) else len(jp[d][sc_p])
                    corte = lo + 1 if hi - lo == 2 else lo
            else:
                corte = -1
            fora_p = {x for x in cobertos | incerto if x[0] == sc_p and x[1] > corte}
            n_fora = sum(1 for x in fora_p & cobertos if jp[d][x[0]][x[1]][0] == 100)
            cobertos -= fora_p
            incerto -= fora_p
            hip_txt += f"; partida parcial: {sc_p} só até JP@{corte} (PT@{b_p}); {n_fora} falas depois da parada não contadas"
        falas = {x for x in cobertos if jp[d][x[0]][x[1]][0] == 100}
        cob[d] |= cobertos
        lin_p.append(f"{r['sessao']}\t{d}\t{r['fim']}\t{len(obs)}\t{nest}\tOK\t{len(falas)}\t{len(amb)}\t"
                     f"{sum(1 for x in incerto if jp[d][x[0]][x[1]][0] == 100)}\t{len(dec)}\t{len(rp.usadas)}\t"
                     f"{len(traco_pos) if f else 'sem traço'}\t{tr_fora if f else ''}\t{tr_expl}\t{' '.join(ex)}\t{hip_txt}")
    (saida / "por_partida.tsv").write_text("\n".join(lin_p) + "\n", encoding="utf-8")

    resumo = []
    fa = saida / "falas_alcancaveis.tsv"   # gerado por rotas_alcance_falas_12dez.py (mapa estático)
    alc = set()
    if fa.exists():
        for l in fa.read_text(encoding="utf-8").splitlines():
            dd, sc, i = l.split("\t")
            alc.add((int(dd), sc, int(i)))
    for d in (1, 2):
        c = jp[d]
        # entradas de cada bloco (motivo)
        entra = defaultdict(list)
        for sc, bl in c.items():
            for i, (t, a) in enumerate(bl):
                if t == 702:
                    entra[(sc, a)].append(f"salto de @{i}")
                elif t == 1301:
                    for rec, dest, n in a:
                        if n:
                            entra[(sc, dest)].append(f"janela @{i} Record {rec}")
                elif t == 1400:
                    entra[(sc, a[0])].append(f"réplica @{i} dada")
                    entra[(sc, a[1])].append(f"réplica @{i} não dada")
                elif t == 1:
                    cond = " E ".join(f"{'part' if e == 0 else 'sis'}[{v}] {E.CMPS[cm]} {val}" for e, v, cm, _k, val in a)
                    entra[(sc, i + 1)].append(f"condição @{i} {cond} verdadeira")
                    entra[(sc, i + 2)].append(f"condição @{i} {cond} falsa")
        tot, falt = 0, []
        lin = ["disco\tcena\tde\tate\tfalas\talcancaveis_no_mapa\tentrada_do_trecho\tprimeira_fala_jp"]
        por_cena = defaultdict(lambda: [0, 0])
        for sc, idx in sorted(texto[d].items()):
            if "AASTART" in sc:
                continue
            tot += len(idx)
            por_cena[sc][0] = len(idx)
            run = []
            for i in idx:
                if (sc, i) not in cob[d]:
                    por_cena[sc][1] += 1
                    if run and i != run[-1] + 1 and any(c[sc][k][0] != 100 and (sc, k) in cob[d] for k in range(run[-1] + 1, i)):
                        falt.append((sc, run))
                        run = []
                    run.append(i)
            if run:
                falt.append((sc, run))
        rd = decod_jp(d)[1]
        for sc, run in falt:
            o = osc.parse_obj(rd.obj(sc))
            # motivo: a entrada mais próxima antes ou no início do trecho
            mot = ""
            for k in range(run[0], max(-1, run[0] - 40), -1):
                if entra.get((sc, k)):
                    mot = f"@{k}: " + "; ".join(entra[(sc, k)][:3])
                    break
            txt = (o.blocks[run[0]].text or "").replace("\t", " ")[:60]
            na = sum(1 for x in run if (d, sc, x) in alc)
            lin.append(f"{d}\t{sc}\t{run[0]}\t{run[-1]}\t{len(run)}\t{na if alc else '?'}\t{mot}\t{txt}")
        (saida / f"lacunas_D{d}.tsv").write_text("\n".join(lin) + "\n", encoding="utf-8")
        n_falt = sum(len(r) for _s, r in falt)
        if alc:
            alc_d = {(sc, i) for dd, sc, i in alc if dd == d and "AASTART" not in sc}
            cob_f = {x for x in cob[d] if c[x[0]][x[1]][0] == 100 and "AASTART" not in x[0]}
            falt_alc = sum(1 for sc, r in falt for x in r if (d, sc, x) in alc)
            resumo.append(f"D{d}: mapa estático — falas alcançáveis {len(alc_d)}; não alcançáveis {tot - len(alc_d)}; "
                          f"lacunas alcançáveis {falt_alc}; lacunas não alcançáveis {n_falt - falt_alc}; "
                          f"cobertas no jogo mas fora do mapa (devia ser 0) {len(cob_f - alc_d)}")
        cenas_falt = sorted({s for s, _r in falt})
        resumo.append(f"D{d}: falas do JP (sem _AASTARTPOINT) {tot}; cobertas pelas partidas normais {tot - n_falt}; fora {n_falt} "
                      f"em {len(falt)} trechos de {len(cenas_falt)} cenas")
        lc = ["cena\tfalas\tfora"] + [f"{s}\t{a}\t{b}" for s, (a, b) in sorted(por_cena.items())]
        (saida / f"por_cena_D{d}.tsv").write_text("\n".join(lc) + "\n", encoding="utf-8")
    pp = tsv(saida / "por_partida.tsv")
    resumo.append(f"partidas repetidas {len(pp)}; OK {sum(1 for x in pp if x['resultado'] == 'OK')}; inconsistentes "
                  f"{sum(1 for x in pp if x['resultado'] != 'OK')}; com ambiguidade {sum(1 for x in pp if x['ambiguidades'] not in ('', '0'))}; "
                  f"posições do traço conferidas {sum(int(x['traco_posicoes']) for x in pp if x['traco_posicoes'].isdigit())}, fora "
                  f"{sum(int(x['traco_fora']) for x in pp if x['traco_fora'].isdigit())}")
    (saida / "RESUMO.txt").write_text("\n".join(resumo) + "\n", encoding="utf-8")
    print("\n".join(resumo))


if __name__ == "__main__":
    main()
