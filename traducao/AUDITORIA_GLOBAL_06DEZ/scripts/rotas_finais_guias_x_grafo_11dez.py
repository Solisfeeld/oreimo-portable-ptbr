#!/usr/bin/env python3
"""Conciliação dos finais: blocos 705 do grafo (D1 e D2, JP) × guia game-kouryaku (lista de cenas + menções de final nas páginas
de rota) × partidas normais já feitas (RT/PARTIDAS_JOGO_NORMAL.tsv).  (11/12/2026)

Uso: rotas_finais_guias_x_grafo_11dez.py [SAIDA.tsv]   (padrão: ROTAS_08DEZ/FINAIS_GUIAS_x_GRAFO.tsv)
Só leitura dos dados; grava a tabela completa e imprime o resumo. Casamento por título JP da cena (`@1 titulo` do arquivo de cena):
exato com a lista de cenas do guia; nas páginas de rota, pela parte do título depois de "・" e pelo nome do final citado em 「」.
"""
import re
import sys
from pathlib import Path

import rotas_estatico_08dez as R

AG = Path(__file__).resolve().parent.parent
GUIA = AG / "GUIAS_09DEZ" / "game-kouryaku"
SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else AG / "ROTAS_08DEZ" / "FINAIS_GUIAS_x_GRAFO.tsv"


def titulo(d, cena):
    f = R.ROOT / "traducao" / f"disco{d}" / "cenas" / f"{cena}.txt"
    if not f.exists():
        return ""
    ls = f.read_text(encoding="utf-8").splitlines()
    for i, l in enumerate(ls):
        if l.startswith("@") and " titulo" in l:
            return next((x[4:] for x in ls[i + 1:i + 6] if x.startswith("JP: ")), "")
    return ""


def lista_cenas(d):
    res = {}
    for l in (GUIA / f"disc{d}_scene.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d{2,3})\s+(\S.*?)(\s+〃)?\s*$", l)
        if m:
            res[m.group(2).strip()] = int(m.group(1))
    return res


def mencoes(d):
    """Linhas das páginas de rota que citam final (エンド/END/結末), com arquivo:linha."""
    res = []
    for f in sorted(GUIA.glob(f"disc{d}_*.txt")):
        if f.stem.endswith(("scene", "album", "ore")) or f.stem == "index":
            continue
        for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if "⇒" in l and re.search(r"エンド|END", l):
                res.append((f"{f.name}:{n}", l.strip()))
    return res


def partidas():
    vistos = {}
    f = AG / "ROTAS_08DEZ" / "PARTIDAS_JOGO_NORMAL.tsv"
    ls = f.read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    i_fim = cab.index("fim") if "fim" in cab else 4
    for l in ls[1:]:
        c = l.split("\t")
        # 12/12: só a coluna fim decide (a linha do s106 cita "4 tentativas interrompidas" no início e era descartada por engano)
        if len(c) <= i_fim or "INTERROMPIDA" in c[i_fim].upper():
            continue
        d = c[1]
        vistos.setdefault((d, c[i_fim].strip()), []).append(c[0])
    return vistos


def main():
    vistos = partidas()
    linhas = []
    for d in (1, 2):
        ext = R.ROOT / "build" / "extraido" / f"disco{d}_jp"
        rd = R.osc.ResDat.load(ext / "RES.DAT")
        cen = R.decodificar(rd, R.script_names((ext / "first.dat").read_bytes()))
        lc = lista_cenas(d)
        mc = mencoes(d)
        # contagem "47" do E11 (07/12) = cenas com sufixo E (D1 30, D2 17); no D2 um E pode levar por 703 à cena B que tem o 705
        cenas_e = [c for c in cen if c.endswith("E") and not c.startswith("_JDAI") and c != "AASTARTPOINT"]

        def segue(c, vis):
            vis.add(c)
            r = {c} if any(t == 705 for t, _a in cen[c]) else set()
            for t, a in cen[c]:
                if t == 703 and a in cen and a not in vis:
                    r |= segue(a, vis)
            return r
        conta47 = set().union(*(segue(e, set()) for e in cenas_e)) if d == 2 else set(cenas_e)
        for c in sorted(cen):
            fins = [i for i, (t, _a) in enumerate(cen[c]) if t == 705]
            if not fins:
                continue
            tit = titulo(d, c)
            parte = tit.split("・", 1)[-1] if tit else ""
            n_lista = lc.get(tit, lc.get(parte, ""))
            cit = [f"{k} {v[:70]}" for k, v in mc if parte and len(parte) >= 3 and parte in v]
            v = vistos.get((str(d), c), [])
            linhas.append([f"D{d}", c, ",".join(map(str, fins)), tit, str(n_lista), " || ".join(cit) or "—",
                           ",".join(v) or "não", "sim" if c in conta47 else ("extra (_JDAI)" if c.startswith("_JDAI") else "NÃO")])
    cab = ["disco", "cena_705", "blocos_705", "titulo_jp", "n_lista_cenas_guia", "mencao_final_paginas_guia", "partida_normal",
           "na_contagem_47_do_E11"]
    SAIDA.write_text("\t".join(cab) + "\n" + "\n".join("\t".join(x) for x in linhas) + "\n", encoding="utf-8")
    for d in ("D1", "D2"):
        sub = [x for x in linhas if x[0] == d]
        print(f"{d}: cenas com 705 {len(sub)} (blocos {sum(len(x[2].split(',')) for x in sub)}); na lista de cenas do guia "
              f"{sum(1 for x in sub if x[4])}; citadas como final nas páginas {sum(1 for x in sub if x[5] != '—')}; "
              f"em partida normal {sum(1 for x in sub if x[6] != 'não')}; fora da contagem 47 (E11) "
              f"{[x[1] for x in sub if x[7] == 'NÃO']}")
    print("saída:", SAIDA)


if __name__ == "__main__":
    main()
