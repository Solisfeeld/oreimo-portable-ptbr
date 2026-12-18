#!/usr/bin/env python3
"""D1 (09/12/2026): busca roteiros que cheguem a uma janela de Record COM o Record em mãos (variações do Álbum que faltam).

Mesma busca do rotas_testemunhas_d1_08dez.py (BFS 0-1 com a abstração por heroína), partindo do progresso de sistema ATUAL do cartão
(acumulado das 26 partidas concluídas, ver rotas_d1_cg_faltantes_09dez.py). Alvo = estado logo depois de usar o Record na janela.
O roteiro achado (decisões até a janela + a janela) é reexecutado de forma EXATA (todas as variáveis) até o fim, e as imagens
exibidas são conferidas. Saída: linhas no formato dos ROTAS_D1_ROTEIROS_*.tsv (+ colunas de conferência).
Uso: rotas_d1_cg_busca_09dez.py SAIDA.tsv"""
import struct, sys
from collections import deque
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import rotas_estatico_08dez as R            # noqa: E402
import rotas_resumo_08dez as RS             # noqa: E402
import rotas_testemunhas_d1_08dez as T      # noqa: E402
from rotas_d1_cg_faltantes_09dez import reexec  # noqa: E402

# progresso de sistema do cartão depois das 26 partidas (impresso por rotas_d1_cg_faltantes_09dez.py, 09/12)
G_ATUAL = {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 2, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1, 16: 1, 17: 1,
           20: 1, 21: 1, 22: 1, 23: 1, 24: 1}
ALVOS = [  # (heroína, cena, bloco da janela, Record, extras opcionais a tentar acrescentar depois)
    ("kirino", "BKIR_0107A", 214, 27, [("BKIR_0070A", 38, 1)]),
    ("kirino", "BKIR_0120A", 42, 11, [("BKIR_0070A", 38, 1)]),
    ("kuroneko", "CKUR_0170A", 190, 37, []),
    ("saori", "DSAO_0087A", 105, 44, []),
]


def main():
    saida = Path(sys.argv[1])
    ext = R.ROOT / "build" / "extraido" / "disco1_jp"
    b = (ext / "RES.DAT").read_bytes()
    rd = R.osc.ResDat(b)
    cenas = R.decodificar(rd, R.script_names((ext / "first.dat").read_bytes()))
    img_ent = {i: t for t, ids in RS.album(b) for i in ids}
    img_bloco = {}
    for sc in cenas:
        if "AASTART" in sc:
            continue
        for k, bl in enumerate(R.osc.parse_obj(rd.obj(sc)).blocks):
            if bl.type in (212, 213, 218, 219) and len(bl.raw) >= 10:
                v = struct.unpack_from("<I", bl.raw, 6)[0]
                if v in img_ent:
                    img_bloco[(sc, k)] = v
    out = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas\talvo\timagens_exibidas_do_alvo"]
    G0 = dict(G_ATUAL)
    for her, sc, win, rec, extras in ALVOS:
        d_alvo = next(dd for r_, dd, _n in cenas[sc][win][1] if r_ == rec)
        aff, flag = T.HER[her]
        desc = frozenset({0, 1, 2, 3, 4, 31, 32, 33, 34, 35} - {aff, flag})
        s = T.SimProj(1, cenas, G0, {}, frozenset(), descartar=desc)
        ini = (R.INICIO[1], 0, (), frozenset(), tuple(sorted(G0.items())), "")
        dist, pai = {ini: 0}, {ini: None}
        dq = deque([ini]); achado = None
        while dq and achado is None:
            st = dq.popleft()
            if len(dist) > 3_000_000:
                break
            s.ultimo = None
            succ = s.rodar(*st)
            ult = s.ultimo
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
                    dist[nx] = nd; pai[nx] = (st, dec)
                    (dq.appendleft if custo == 0 else dq.append)(nx)
                if dec == (sc, win, d_alvo):
                    achado = nx; break
        if achado is None:
            print(f"{sc}@{win} Record {rec}: NÃO achado ({len(dist)} estados)"); continue
        decs, _cen = T.caminho(pai, achado)

        def txt(c, bb, d):
            t, a = cenas[c][bb]
            if t == 1301:
                return f"{c}@{bb}:usar Record {next(r_ for r_, dd, _n in a if dd == d)}"
            return f"{c}@{bb}:réplica (□)"
        base = [(c, bb, d, txt(c, bb, d)) for c, bb, d in decs]
        melhor = None
        for tentar in ([extras] if extras else []) + [[]]:
            dd = list(base)
            for c, bb, r_ in tentar:
                d = next(x for rr, x, _n in cenas[c][bb][1] if rr == r_)
                dd.append((c, bb, d, f"{c}@{bb}:usar Record {r_}"))
            dd.sort(key=lambda x: (_cen.index(x[0]) if x[0] in _cen else 10 ** 6, x[1]))
            fim, vistas, ordem, usadas = reexec(cenas, dd, G0, img_bloco)
            alvo_imgs = sorted(v for (c2, k2), v in img_bloco.items() if c2 in (sc,) + tuple(e[0] for e in tentar) and v in vistas)
            ok = isinstance(fim, str) and "impossível" not in fim and "não alcançadas" not in fim and "inesperado" not in fim
            print(f"{sc}@{win} Record {rec} (+{tentar}): fim={fim} decisões={len(usadas)} imagens={alvo_imgs} {'OK' if ok else ''}")
            if ok:
                melhor = (fim, usadas, ordem, alvo_imgs); break
        if melhor:
            fim, usadas, ordem, imgs = melhor
            out.append(f"{fim}\t{len(usadas)}\t{' | '.join(usadas)}\t{' '.join(ordem)}\t{sc}@{win}:Record {rec}\t{' '.join(map(str, imgs))}")
    saida.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
