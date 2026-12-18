#!/usr/bin/env python3
"""D1 (09/12/2026): que imagens do Álbum cada partida normal CONCLUÍDA exibiu, por reexecução exata no simulador, bloco a bloco.

Motivo: no jogo (s92, 09/12) a entrada 87 「こんぷりーと」 continua bloqueada; o guia (GUIAS_09DEZ/game-kouryaku/disc1_album.txt l.107)
diz "他のＣＧを全回収（差分含む）" → falta alguma variação (差分) dentro das 86 entradas, embora todas as cenas tenham sido percorridas.
Método: para cada linha do D1 em PARTIDAS_JOGO_NORMAL.tsv que chegou a um fim (na ordem), reexecuta o plano (Records/réplicas do plano;
no resto, neutro) com as variáveis de sistema acumuladas pelas partidas anteriores e registra os blocos de fato executados
(lista instrumentada). Imagem exibida = bloco 212/213/218/219 com id do AlbumList.txt (mesma regra do rotas_resumo_08dez.py).
É reexecução estática (o jogo é a prova); serve para apontar QUAL variação falta e onde ela aparece.
Uso: rotas_d1_cg_vistas_09dez.py SAIDA.tsv"""
import csv, json, struct, sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import rotas_estatico_08dez as R          # noqa: E402
import rotas_resumo_08dez as RS           # noqa: E402

RT = AQUI.parent / "ROTAS_08DEZ"


class Lista(list):
    def __init__(self, sc, it, log):
        super().__init__(it); self.sc, self.log = sc, log

    def __getitem__(self, i):
        v = super().__getitem__(i)
        if isinstance(i, int):
            self.log.append((self.sc, i, v))
        return v


def main():
    saida = Path(sys.argv[1])
    ext = R.ROOT / "build" / "extraido" / "disco1_jp"
    b = (ext / "RES.DAT").read_bytes()
    rd = R.osc.ResDat(b)
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas0 = R.decodificar(rd, nomes)
    ent = RS.album(b)
    img_ent = {i: t for t, ids in ent for i in ids}
    img_bloco = {}                                    # (cena, bloco) -> id da imagem
    for sc in cenas0:
        if "AASTART" in sc:
            continue
        for k, bl in enumerate(R.osc.parse_obj(rd.obj(sc)).blocks):
            if bl.type in (212, 213, 218, 219) and len(bl.raw) >= 10:
                v = struct.unpack_from("<I", bl.raw, 6)[0]
                if v in img_ent:
                    img_bloco[(sc, k)] = v
    onde = defaultdict(set)
    for (sc, k), v in img_bloco.items():
        onde[v].add(f"{sc}@{k}")
    G = {}
    vistas_tot = set()
    linhas = ["partida\tfim_registrado\tfim_reexecucao\timagens_exibidas\timagens_novas\tids_novos"]
    for r in csv.DictReader(open(RT / "PARTIDAS_JOGO_NORMAL.tsv", encoding="utf-8"), delimiter="\t"):
        if r["disco"] != "1" or "interromp" in r["fim"].lower():
            continue
        plano = r["sessao"].split("/", 1)[1]
        f = RT / "planos_piloto" / f"{plano}.json"
        if not f.exists():
            linhas.append(f"{r['sessao']}\t{r['fim']}\t(plano {plano}.json não encontrado)\t\t\t"); continue
        p = json.loads(f.read_text(encoding="utf-8"))
        log = []
        cenas = {sc: Lista(sc, bl, log) for sc, bl in cenas0.items()}
        dec = []
        for a in p["acoes"]:
            t, arg = cenas0[a["cena"]][a["bloco_jp"]]
            if a["tipo"] == "record":
                d = next((dd for rec, dd, _n in arg if rec == a["record"]), None)
            else:
                d = arg[0]
            dec.append((a["cena"], a["bloco_jp"], d))
        s = R.Simulador(1, cenas, dict(G), {}, frozenset())
        st = (R.INICIO[1], 0, (), frozenset(), tuple(sorted(G.items())), "")
        fila, fim = list(dec), None
        for _ in range(100000):
            s.ultimo = None
            f0 = set(s.fins)
            succ = s.rodar(*st)
            novos = set(s.fins) - f0
            if novos:
                fim = sorted(novos)[0]; break
            if not succ:
                break
            u = s.ultimo
            if u and u[2] in (1301, 1400) and fila and (fila[0][0], fila[0][1]) == (u[0], u[1]):
                _c, _b, d = fila.pop(0)
                nx = next((x for x in succ if x[0] == u[0] and x[1] == d), None)
                if nx is None:
                    fim = f"decisão impossível {u[0]}@{u[1]}"; break
                st = nx
            elif u and u[2] == 1301:
                st = next(x for x in succ if x[1] == u[1] + 1)
            elif u and u[2] == 1400:
                st = next(x for x in succ if x[1] == cenas0[u[0]][u[1]][1][1])
            elif len(succ) == 1:
                st = succ[0]
            else:
                fim = f"ramo inesperado {u}"; break
        vistas = set()
        for sc, k, (t, a) in log:
            if (sc, k) in img_bloco:
                vistas.add(img_bloco[(sc, k)])
            if t == 0 and a[0] == 1:                  # variável de sistema (acumula para a próxima partida)
                _e, var, op, v = a
                G[var] = v if op == 0 else G.get(var, 0) + v
        novas = vistas - vistas_tot
        vistas_tot |= vistas
        linhas.append(f"{r['sessao']}\t{r['fim']}\t{fim}\t{len(vistas)}\t{len(novas)}\t{' '.join(map(str, sorted(novas)))}")
    faltam = sorted(set(img_ent) - vistas_tot)
    linhas.append("")
    linhas.append(f"# variáveis de sistema acumuladas (reexecução): {dict(sorted(G.items()))}")   # 11/12: conferir G_ATUAL da busca
    linhas.append(f"# imagens do Álbum (AlbumList): {len(img_ent)}; exibidas nas partidas concluídas (reexecução): {len(vistas_tot)}; "
                  f"faltam {len(faltam)}")
    for v in faltam:
        linhas.append(f"FALTA\t{v}\t{img_ent[v]}\t{' '.join(sorted(onde[v])) or '(sem bloco: prêmio)'}")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas[-(len(faltam) + 3):]))


if __name__ == "__main__":
    main()
