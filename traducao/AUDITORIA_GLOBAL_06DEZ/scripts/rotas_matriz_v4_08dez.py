#!/usr/bin/env python3
"""Matriz de cobertura v4 (08/12/2026) = v3 inalterada + PARTE 4 (rotas, finais, decisões, CGs por disco e rota). Só leitura.
Universo (denominadores): ROTAS_08DEZ/ROTAS_D{1,2}_*.tsv (mapa estático do JP; mesma estrutura das EXPs, E11 = 0 erro).
Numeradores de jogo: ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv (partidas normais registradas; cada linha diz de onde vem a lista de cenas).
"Imagens do Álbum em cenas percorridas" é cálculo pelo mapa de CGs, não conferência do Álbum na tela (coluna separada).
Uso: rotas_matriz_v4_08dez.py SAIDA.tsv"""
import sys
from collections import defaultdict
from pathlib import Path

AG = Path(__file__).resolve().parents[1]
RT = AG / "ROTAS_08DEZ"


def tsv(p):
    ls = Path(p).read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in ls[1:] if l.strip()]


def grupo(c):
    g = c.lstrip("_")[:4]
    return g


def main():
    saida = Path(sys.argv[1])
    partidas = tsv(RT / "PARTIDAS_JOGO_NORMAL.tsv")
    linhas = ["# PARTE 4 — rotas, finais e conteúdos desbloqueáveis (v4, 08/12/2026; universo = mapa estático ROTAS_08DEZ; numeradores = "
              "PARTIDAS_JOGO_NORMAL.tsv; 'inspeção' e 'teste de função' NÃO contam como percorrido; tentativas INTERROMPIDAS também não)",
              "disco\trota\tcenas_existentes\tcenas_1a_partida\tcenas_so_com_progresso\tcenas_so_menu\tcenas_percorridas_jogo_normal\t"
              "fins_705_existentes\tfins_vistos_jogo_normal\tjanelas_record\tjanelas_com_record_usado_jogo_normal\treplicas\t"
              "replicas_dadas_jogo_normal\timagens_album_existentes(por grupo; uma imagem pode estar em 2 grupos)\timagens_em_cenas_percorridas(calculo)\tbloqueio_ou_observacao"]
    for d in (2, 1):
        cenas = tsv(RT / f"ROTAS_D{d}_CENAS.tsv")
        jan = tsv(RT / f"ROTAS_D{d}_JANELAS.tsv")
        cg = tsv(RT / f"ROTAS_CG_D{d}.tsv")
        res = {r["grupo"]: r for r in tsv(RT / f"ROTAS_RESUMO_D{d}.tsv") if r["grupo"] != "TOTAL"}
        perc, fins_v, jan_u, rep_d = set(), set(), set(), set()
        for p in partidas:
            if int(p["disco"]) != d:
                continue
            if "interrompida" in p["fim"].lower():   # tentativa sem fim: não conta (as partidas completas repetem as cenas)
                continue
            perc |= set(p["cenas_percorridas"].split())
            fins_v.add(p["fim"])
            for a in p["acoes_feitas"].split(";"):
                a = a.strip()
                if "Record" in a and "não usado" not in a and "@" in a:
                    c, b = a.split()[0].split("@")
                    jan_u.add((c if c.startswith("_") or d == 1 else "_AKYO_0000A", b))
                if a.startswith("réplica") and "NÃO" not in a and "não usado" not in a:
                    c, b = a.split()[1].split("@")
                    rep_d.add((c, b))
        por = defaultdict(lambda: defaultdict(int))
        for r in cenas:
            g = grupo(r["cena"])
            por[g]["cen"] += 1
            if r["cena"] in perc:
                por[g]["perc"] += 1
            if r["final_705"] and r["cena"] in fins_v:
                por[g]["finv"] += 1
        for r in jan:
            g = grupo(r["cena"])
            if (r["cena"], r["bloco"]) in jan_u:
                por[g]["janu"] += 1
        for c, b in rep_d:
            por[grupo(c)]["repd"] += 1
        img_p = 0
        for r in cg:
            cs = r["cenas"].split()
            for g in {grupo(c) for c in cs if c in perc}:
                por[g]["imgp"] += 1
            img_p += bool(cs and any(c in perc for c in cs))
        obs = {"JDAI": "bloqueado: exige Bônus de conexão (save do D1 com CGs completas ou do Portable 2011) + final bom da heroína",
               "LTAM": "exige o Record 46 (rota Kanako, _KIFK_0007A) de partida anterior",
               "GIFG": "exige os 5 finais verdadeiros (BKIR_0160E, CKUR_0210E, DSAO_0110E, EMAN_0090E, FAYA_0120E)",
               "AKYO": "prólogo/rota comum"}
        for g in sorted(res):
            r = res[g]
            n_menu = r["cenas"] if g == "JDAI" else "0"
            linhas.append("\t".join(map(str, [d, g, r["cenas"], r["primeira_partida"], r["so_com_progresso"], n_menu, por[g]["perc"],
                                              r["fins_705"], por[g]["finv"], r["janelas_record"], por[g]["janu"], r["replicas"],
                                              por[g]["repd"], r["imagens_album"], por[g]["imgp"], obs.get(g, "")])))
        tot = lambda k: sum(int(res[g][k]) for g in res)  # noqa: E731
        linhas.append("\t".join(map(str, [d, "TOTAL", tot("cenas"), tot("primeira_partida"), tot("so_com_progresso"),
                                          res.get("JDAI", {}).get("cenas", 0), len(perc & {r["cena"] for r in cenas}), tot("fins_705"),
                                          sum(por[g]["finv"] for g in por), tot("janelas_record"), len(jan_u), tot("replicas"),
                                          len(rep_d), f"{len(cg)} distintas", img_p,
                                          "D1: nenhuma partida normal registrada ainda" if d == 1 and not perc else ""])))
    v3 = (AG / "COBERTURA_JOGO_D1_D2_v3_07dez.tsv").read_text(encoding="utf-8").rstrip("\n")
    saida.write_text(v3 + "\n" + "\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
