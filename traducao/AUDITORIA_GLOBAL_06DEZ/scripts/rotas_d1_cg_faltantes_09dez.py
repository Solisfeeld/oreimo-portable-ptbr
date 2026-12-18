#!/usr/bin/env python3
"""D1 (09/12/2026): roteiros para as variações do Álbum que faltam (ROTAS_D1_CG_VISTAS_09DEZ.tsv).

Parte de planos JÁ JOGADOS que passam pela cena, acrescenta a decisão que leva ao bloco da imagem e reexecuta no simulador com o
progresso de sistema atual do cartão (todas as 26 partidas concluídas; é o estado do checkpoint D1_ROTAS_08dez_d1_24_HKYM_0000E).
Só grava o roteiro se a reexecução for possível (Record em mãos), chegar a um fim e exibir a imagem que falta.
Uso: rotas_d1_cg_faltantes_09dez.py SAIDA_ROTEIROS.tsv"""
import csv, json, struct, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import rotas_estatico_08dez as R          # noqa: E402
import rotas_resumo_08dez as RS           # noqa: E402
from rotas_d1_cg_vistas_09dez import Lista  # noqa: E402

RT = AQUI.parent / "ROTAS_08DEZ"
# (nome, plano-base jogado, decisões a acrescentar/trocar: (cena, bloco_jp, Record))
CANDIDATOS = [
    ("cg_BKIR_0109E_rec27_0070A_rec1", "d1_16_AG21_EXP_BKIR_0107A_rec28", [("BKIR_0070A", 38, 1), ("BKIR_0107A", 217, None), ("BKIR_0107A", 214, 27)]),
    ("cg_BKIR_0109E_rec27", "d1_16_AG21_EXP_BKIR_0107A_rec28", [("BKIR_0107A", 217, None), ("BKIR_0107A", 214, 27)]),
    ("cg_BKIR_0160E_0070A_rec1_0120A_rec11", "d1_01_BKIR_0160E_via_0130G", [("BKIR_0070A", 38, 1), ("BKIR_0120A", 42, 11)]),
    ("cg_BKIR_0160E_0120A_rec11", "d1_01_BKIR_0160E_via_0130G", [("BKIR_0120A", 42, 11)]),
    ("cg_BKIR_0160E_0070A_rec1", "d1_01_BKIR_0160E_via_0130G", [("BKIR_0070A", 38, 1)]),
    ("cg_CKUR_0170A_rec37_d1_07", "d1_07_CKUR_0210E", [("CKUR_0170A", 190, 37)]),
    ("cg_CKUR_0170A_rec37_d1_04", "d1_04_CKUR_0195E_via_0165G", [("CKUR_0170A", 190, 37)]),
    ("cg_CKUR_0170A_rec37_d1_15", "d1_15_CKUR_0195E_via_0106G", [("CKUR_0170A", 190, 37)]),
    ("cg_CKUR_0170A_rec37_d1_13", "d1_13_CKUR_0200E", [("CKUR_0170A", 190, 37)]),
    ("cg_DSAO_0087A_rec44_d1_05", "d1_05_DSAO_0110E", [("DSAO_0087A", 105, 44)]),
    ("cg_DSAO_0087A_rec44_d1_14", "d1_14_DSAO_0090E_via_0088G", [("DSAO_0087A", 105, 44)]),
    ("cg_DSAO_0087A_rec44_d1_11", "d1_11_DSAO_0102E_via_0009G", [("DSAO_0087A", 105, 44)]),
]


def reexec(cenas0, dec, G, img_bloco):
    log = []
    cenas = {sc: Lista(sc, bl, log) for sc, bl in cenas0.items()}
    s = R.Simulador(1, cenas, dict(G), {}, frozenset())
    st = (R.INICIO[1], 0, (), frozenset(), tuple(sorted(G.items())), "")
    fila, fim, usadas = list(dec), None, []
    for _ in range(100000):
        s.ultimo = None
        f0 = set(s.fins)
        succ = s.rodar(*st)
        nv = set(s.fins) - f0
        if nv:
            fim = sorted(nv)[0]; break
        if not succ:
            break
        u = s.ultimo
        if u and u[2] in (1301, 1400) and fila and (fila[0][0], fila[0][1]) == (u[0], u[1]):
            c, b, d, txt = fila.pop(0)
            nx = next((x for x in succ if x[0] == u[0] and x[1] == d), None)
            if nx is None:
                return f"decisão impossível {u[0]}@{u[1]} ({txt})", set(), [], usadas
            usadas.append(txt); st = nx
        elif u and u[2] == 1301:
            st = next(x for x in succ if x[1] == u[1] + 1)
        elif u and u[2] == 1400:
            st = next(x for x in succ if x[1] == cenas0[u[0]][u[1]][1][1])
        elif len(succ) == 1:
            st = succ[0]
        else:
            return f"ramo inesperado {u}", set(), [], usadas
    vistas = {img_bloco[(sc, k)] for sc, k, _ in log if (sc, k) in img_bloco}
    ordem = []
    for sc, k, _ in log:
        if k == 0 and (not ordem or ordem[-1] != sc):
            ordem.append(sc)
    if fila:
        fim = f"{fim} (decisões não alcançadas: {[f[3] for f in fila]})"
    return fim, vistas, ordem, usadas


def main():
    saida = Path(sys.argv[1])
    ext = R.ROOT / "build" / "extraido" / "disco1_jp"
    b = (ext / "RES.DAT").read_bytes()
    rd = R.osc.ResDat(b)
    cenas0 = R.decodificar(rd, R.script_names((ext / "first.dat").read_bytes()))
    img_ent = {i: t for t, ids in RS.album(b) for i in ids}
    img_bloco = {}
    for sc in cenas0:
        if "AASTART" in sc:
            continue
        for k, bl in enumerate(R.osc.parse_obj(rd.obj(sc)).blocks):
            if bl.type in (212, 213, 218, 219) and len(bl.raw) >= 10:
                v = struct.unpack_from("<I", bl.raw, 6)[0]
                if v in img_ent:
                    img_bloco[(sc, k)] = v
    faltam = {int(l.split("\t")[1]) for l in (RT / "ROTAS_D1_CG_VISTAS_09DEZ.tsv").read_text(encoding="utf-8").splitlines()
              if l.startswith("FALTA\t")}
    # progresso de sistema atual = o acumulado das 26 partidas (mesma regra do rotas_d1_cg_vistas_09dez.py)
    G = {}
    for r in csv.DictReader(open(RT / "PARTIDAS_JOGO_NORMAL.tsv", encoding="utf-8"), delimiter="\t"):
        if r["disco"] != "1" or "interromp" in r["fim"].lower():
            continue
        p = json.loads((RT / "planos_piloto" / f"{r['sessao'].split('/', 1)[1]}.json").read_text(encoding="utf-8"))
        dec = [(a["cena"], a["bloco_jp"], *dest(cenas0, a)) for a in p["acoes"]]
        log = []
        cen = {sc: Lista(sc, bl, log) for sc, bl in cenas0.items()}
        _ = reexec_simples(cen, cenas0, dec, G)
        for sc, k, (t, a) in log:
            if t == 0 and a[0] == 1:
                G[a[1]] = a[3] if a[2] == 0 else G.get(a[1], 0) + a[3]
    print("progresso de sistema (simulado):", dict(sorted(G.items())))
    out = ["fim\tcusto(acoes)\tdecisoes_com_acao\tcenas_percorridas\tnome\tplano_base\timagens_que_faltavam_exibidas"]
    for nome, base, extra in CANDIDATOS:
        p = json.loads((RT / "planos_piloto" / f"{base}.json").read_text(encoding="utf-8"))
        acoes = {(a["cena"], a["bloco_jp"]): a for a in p["acoes"]}
        dec = [(a["cena"], a["bloco_jp"], *dest(cenas0, a)) for a in p["acoes"]]
        for c, bb, rec in extra:
            if rec is None:                      # retirar a decisão do plano-base
                dec = [x for x in dec if (x[0], x[1]) != (c, bb)]
                continue
            d = next(dd for r_, dd, _n in cenas0[c][bb][1] if r_ == rec)
            novo = (c, bb, d, f"{c}@{bb}:usar Record {rec}")
            dec = [x for x in dec if (x[0], x[1]) != (c, bb)]
            dec.append(novo)
        dec.sort(key=lambda x: (p_ordem(p, x[0]), x[1]))
        fim, vistas, ordem, usadas = reexec(cenas0, dec, G, img_bloco)
        ganho = sorted(vistas & faltam)
        print(f"{nome}: fim={fim} imagens_faltantes_exibidas={ganho} cenas={len(ordem)}")
        if ganho and isinstance(fim, str) and "_" in fim and "impossível" not in fim and "não alcançadas" not in fim:
            out.append(f"{fim}\t{len(usadas)}\t{' | '.join(usadas)}\t{' '.join(ordem)}\t{nome}\t{base}\t{' '.join(map(str, ganho))}")
    saida.write_text("\n".join(out) + "\n", encoding="utf-8")


def dest(cenas0, a):
    t, arg = cenas0[a["cena"]][a["bloco_jp"]]
    if a["tipo"] == "record":
        d = next(dd for rec, dd, _n in arg if rec == a["record"])
        return d, f"{a['cena']}@{a['bloco_jp']}:usar Record {a['record']}"
    return arg[0], f"{a['cena']}@{a['bloco_jp']}:réplica (□)"


def p_ordem(p, cena):
    cs = p.get("cenas_esperadas", [])
    return cs.index(cena) if cena in cs else 10 ** 6


def reexec_simples(cenas, cenas0, dec, G):
    s = R.Simulador(1, cenas, dict(G), {}, frozenset())
    st = (R.INICIO[1], 0, (), frozenset(), tuple(sorted(G.items())), "")
    fila = list(dec)
    for _ in range(100000):
        s.ultimo = None
        f0 = set(s.fins)
        succ = s.rodar(*st)
        if set(s.fins) - f0 or not succ:
            return
        u = s.ultimo
        if u and u[2] in (1301, 1400) and fila and (fila[0][0], fila[0][1]) == (u[0], u[1]):
            d = fila.pop(0)[2]
            st = next((x for x in succ if x[0] == u[0] and x[1] == d), None)
            if st is None:
                return
        elif u and u[2] == 1301:
            st = next(x for x in succ if x[1] == u[1] + 1)
        elif u and u[2] == 1400:
            st = next(x for x in succ if x[1] == cenas0[u[0]][u[1]][1][1])
        elif len(succ) == 1:
            st = succ[0]
        else:
            return


if __name__ == "__main__":
    main()
