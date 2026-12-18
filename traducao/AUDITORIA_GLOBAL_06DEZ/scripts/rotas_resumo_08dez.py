#!/usr/bin/env python3
"""Resumo por rota (08/12/2026): junta ROTAS_D{1,2}_CENAS.tsv (simulador estático) com os OBJ do JP para contar, por grupo de cenas
(prefixo do nome: BKIR, CKUR…): cenas, cenas da 1ª partida × só com progresso, fins (705), Conversas a Dois (cenas T), janelas de
Record (1301), réplicas (1400), Records obtidos e CGs do Álbum exibidas (blocos 212/213/218/219 com id do AlbumList.txt).
Saída: ROTAS_RESUMO_D{1,2}.tsv e ROTAS_CG_D{1,2}.tsv (cada imagem do Álbum: entrada, cenas que a exibem, se há cena da 1ª partida).
Só leitura. Uso: python3 rotas_resumo_08dez.py PASTA_ROTAS
"""
import struct
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import oreimo_script as osc  # noqa: E402
from oreimo_core import gpda  # noqa: E402


def grupo(c):
    return c.lstrip("_").split("_")[0]


def album(b):
    off, sz = gpda.find_path(b, ["omake", "omake_cg", "data", "AlbumList.txt"])
    ent = []
    for l in b[off:off + sz].decode("cp932", "replace").splitlines():
        if l.startswith('"'):
            tit = l.split('"')[1]
            partes = l.split('"')[2].split(",")[1:8]
            ent.append((tit, [int(x.strip("()")) for x in partes if x.strip("()").strip()]))
    return ent


def main():
    pasta = Path(sys.argv[1])
    for d in (1, 2):
        tab = {}
        for l in (pasta / f"ROTAS_D{d}_CENAS.tsv").read_text(encoding="utf-8").splitlines()[1:]:
            c = l.split("\t")
            tab[c[0]] = c
        b = (ROOT / "build" / "extraido" / f"disco{d}_jp" / "RES.DAT").read_bytes()
        rd = osc.ResDat(b)
        ent = album(b)
        img_ent = {i: t for t, ids in ent for i in ids}
        onde = defaultdict(set)
        G = defaultdict(lambda: defaultdict(int))
        for sc in rd.scene_names():
            if "AASTART" in sc:
                continue
            g = grupo(sc)
            o = osc.parse_obj(rd.obj(sc))
            G[g]["cenas"] += 1
            G[g]["conversa_a_dois"] += sc.endswith("T")
            linha = tab.get(sc)
            if linha:
                G[g]["primeira_partida"] += linha[3] == "sim"
                G[g]["so_com_progresso"] += (linha[3] != "sim" and bool(linha[2]))
                G[g]["inalcancavel_por_script"] += not linha[2]
                G[g]["fins_705"] += linha[4] == "sim"
                G[g]["records_obtidos"] += len(linha[6].split()) if len(linha) > 6 and linha[6] else 0
            for bl in o.blocks:
                if bl.type == 1301:
                    G[g]["janelas_record"] += 1
                elif bl.type == 1400:
                    G[g]["replicas"] += 1
                elif bl.type in (212, 213, 218, 219) and len(bl.raw) >= 10:
                    v = struct.unpack_from("<I", bl.raw, 6)[0]
                    if v in img_ent:
                        onde[v].add(sc)
        for v, scs in onde.items():
            for g in {grupo(s) for s in scs}:
                G[g]["imagens_album"] += 1
        cols = ["cenas", "primeira_partida", "so_com_progresso", "inalcancavel_por_script", "fins_705", "conversa_a_dois",
                "janelas_record", "replicas", "records_obtidos", "imagens_album"]
        linhas = ["grupo\t" + "\t".join(cols)]
        tot = defaultdict(int)
        for g in sorted(G):
            linhas.append(g + "\t" + "\t".join(str(G[g][k]) for k in cols))
            for k in cols:
                if k != "imagens_album":
                    tot[k] += G[g][k]
        tot["imagens_album"] = len(onde)
        linhas.append("TOTAL\t" + "\t".join(str(tot[k]) for k in cols))
        (pasta / f"ROTAS_RESUMO_D{d}.tsv").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        cl = ["imagem\tentrada_album\tcenas\tha_cena_da_1a_partida\tso_progresso"]
        for t, ids in ent:
            for i in ids:
                scs = sorted(onde.get(i, ()))
                p1 = any(tab.get(s, [""] * 4)[3] == "sim" for s in scs)
                cl.append(f"{i}\t{t}\t{' '.join(scs) or '(nenhuma: prêmio do Álbum completo)'}\t{'sim' if p1 else 'nao'}\t"
                          f"{'sim' if scs and not p1 else ''}")
        (pasta / f"ROTAS_CG_D{d}.tsv").write_text("\n".join(cl) + "\n", encoding="utf-8")
        print(f"D{d}: álbum {len(ent)} entradas, {sum(len(x) for _, x in ent)} imagens; exibidas em cena: {len(onde)}")
        print("\n".join(linhas))


if __name__ == "__main__":
    main()
