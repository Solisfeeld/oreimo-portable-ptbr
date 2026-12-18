#!/usr/bin/env python3
"""Fugas de emergência do TRONCO do D1 (cenas AKYO_*) acrescentadas às partidas planejadas (13/12/2026, noite). Só leitura.

As janelas 0xFFFFFFFF (Fuga de emergência, ver rotas_estatico_08dez.FUGA) do tronco comum ficam antes da entrada das rotas, onde o
planejador por rota (rotas_cobertura_d1_rotas_13dez.py) não varia decisões. Aqui, para cada partida de ROTEIROS.tsv, cada Fuga do
tronco que a partida atravessa é acrescentada (uma por vez, gulosamente, na ordem do percurso) e a partida inteira é REEXECUTADA do
Novo jogo (rotas_cobertura_max_12dez.reexec_cob, exata). A Fuga fica só se a reexecução termina num final (705) e o total de falas
pendentes (as 117 dos ramos de Fuga) exibidas aumenta sem perder nenhuma das já exibidas. A Fuga soma afeição: o final pode mudar;
o final da reexecução é o que vale.

Uso: rotas_fuga_tronco_13dez.py ROTEIROS.tsv SAIDA.tsv
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_cobertura_max_12dez as M  # noqa: E402

E = M.E


def falas_fuga(cenas):
    fuga, janelas = set(), []
    for c, bl in cenas.items():
        for i, (t, a) in enumerate(bl):
            if t == 1301 and any(r == E.FUGA for r, _d, _n in a):
                janelas.append((c, i))
                j = next(dd for r, dd, _n in a if r == E.FUGA)
                while j < len(bl) and bl[j][0] not in (702, 703, 705, 1301, 1):
                    if bl[j][0] == 100:
                        fuga.add((c, j))
                    j += 1
    return fuga, janelas


def main():
    rot, saida = Path(sys.argv[1]), Path(sys.argv[2])
    cenas, _rd = M.decod_jp(1)
    amb_vars = E.lidas_sem_atribuir(cenas)
    amb = {v: 1 for e, v in amb_vars if e == 1}
    amb.update({("prev", 0): (0,), ("prev", 1): (0,)})
    g, _rr = M.progresso(1, cenas, amb)
    fuga, janelas = falas_fuga(cenas)
    tronco = [(c, b) for c, b in janelas if c.startswith("AKYO_")]
    ls = rot.read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    out = [ls[0] + "\tfugas_do_tronco_acrescentadas\tganho_fuga_total"]
    ja = set()
    for l in ls[1:]:
        r = dict(zip(cab, l.split("\t")))
        cam = [x.strip() for x in r["decisoes_com_acao"].split("|") if x.strip()]
        f0, us0, cen0, cob0 = M.reexec_cob(cenas, amb, g, frozenset(), cam)
        base = (cob0 & fuga) - ja
        acres = []
        for c, b in tronco:
            if c not in cen0:
                continue
            pos = cen0.index(c)
            # posição: antes da 1ª decisão de cena posterior (ou do mesmo bloco/maior na mesma cena)
            k = 0
            while k < len(cam):
                cc, bb = cam[k].split(":", 1)[0].split("@")
                if (cc in cen0 and cen0.index(cc) > pos) or (cc == c and int(bb) > b):
                    break
                k += 1
            cand = cam[:k] + [f"{c}@{b}:usar Record {E.FUGA}"] + cam[k:]
            f1, us1, cen1, cob1 = M.reexec_cob(cenas, amb, g, frozenset(), cand)
            ok_fim = isinstance(f1, str) and not f1.startswith(("decisão", "ramo"))
            novo = (cob1 & fuga) - ja
            if ok_fim and len(novo) > len(base) and base <= novo and len(us1) == len(cand):
                cam, f0, cen0, cob0, base = cand, f1, cen1, cob1, novo
                acres.append(f"{c}@{b}")
        ja |= base
        r["decisoes_com_acao"] = " | ".join(cam)
        r["fim"] = f0
        r["cenas_percorridas"] = " ".join(cen0)
        out.append("\t".join(r.get(h, "") for h in cab) + f"\t{' '.join(acres) or '—'}\t{len(base)}")
        print(f"{f0}: +{len(acres)} Fugas do tronco ({' '.join(acres) or '—'}); falas de Fuga novas na partida {len(base)}; "
              f"acumulado {len(ja)}/{len(fuga)}", flush=True)
    saida.write_text("\n".join(out) + "\n", encoding="utf-8")
    resto = sorted(fuga - ja)
    print(f"cobertas {len(ja)}/{len(fuga)}; restam {len(resto)}: {sorted({c for c, _b in resto})}")


if __name__ == "__main__":
    main()
