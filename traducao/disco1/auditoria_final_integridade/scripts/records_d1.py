#!/usr/bin/env python3
"""Auditoria final do Disco 1: conferência independente dos Records (1301), 702 e 1400 — somente leitura.

  records_d1.py <RES.DAT JP> <RES.DAT a conferir> <saida.tsv>

Mapa JP→PT tirado da tradução (inventário: nº de caixas por unidade; cada caixa a mais = 1 bloco inserido logo após a
unidade) e conferido contra o OBJ emitido: todo bloco JP i tem de aparecer em m(i) com o mesmo tipo e, se não for texto,
com os mesmos bytes fora dos campos de índice. Para cada opção k de cada 1301 (Record +10, destino +14, contagem +18, +12k):
  destino esperado  = m(destino JP)
  contagem esperada = 0 se a JP é 0; senão nº de falas (100/104) após o 1301 no OBJ emitido até cobrir as c falas
                      originais da janela, contando as continuações delas (interpretação confirmada no jogo, Fase 8 §2).
702 (+6) e 1400 (+14, +18): esperado = m(valor JP).
"""
import collections, csv, struct, sys
from pathlib import Path

R = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(R / "ferramentas"))
import oreimo_script as osc  # noqa: E402

A = Path(__file__).resolve().parents[1]
csv.field_size_limit(10 ** 8)
FALA = (100, 104)
u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]


def main(jp_res, pt_res, saida):
    inv = collections.defaultdict(dict)
    for u in csv.DictReader(open(A / "_trabalho/inventario_d1.tsv", encoding="utf-8"), delimiter="\t"):
        inv[u["cena"]][int(u["idx"])] = int(u["caixas"] or 1)
    J, P = osc.ResDat.load(jp_res), osc.ResDat.load(pt_res)
    linhas, problemas_mapa = [], []
    for cena in J.scene_names():
        oj, op = osc.parse_obj(J.obj(cena)), osc.parse_obj(P.obj(cena))
        extra = inv.get(cena, {})
        m, desl = [], 0
        for i in range(len(oj.blocks)):
            m.append(i + desl)
            desl += max(0, extra.get(i, 1) - 1)
        m.append(len(oj.blocks) + desl)          # índice "fim"
        mp = lambda v: m[v] if v < len(m) else v + desl
        if len(op.blocks) != len(oj.blocks) + desl:
            problemas_mapa.append(f"{cena}: blocos PT {len(op.blocks)} ≠ JP {len(oj.blocks)} + inseridos {desl}")
            continue
        for i, bj in enumerate(oj.blocks):
            bp = op.blocks[m[i]]
            if bp.type != bj.type:
                problemas_mapa.append(f"{cena}@{i}: tipo JP {bj.type} ≠ PT {bp.type} em {m[i]}")
        for i, bj in enumerate(oj.blocks):
            rj, rp = bj.raw, op.blocks[m[i]].raw
            if bj.type == 1301:
                n = u32(rj, 6)
                for k in range(n):
                    rec, dj, cj = u32(rj, 10 + 12 * k), u32(rj, 14 + 12 * k), u32(rj, 18 + 12 * k)
                    dp, cp = u32(rp, 14 + 12 * k), u32(rp, 18 + 12 * k)
                    ce = 0
                    if cj:
                        vistos = 0
                        for jj in range(i + 1, len(oj.blocks)):
                            if oj.blocks[jj].type in FALA:
                                vistos += 1
                                ce += extra.get(jj, 1)
                                if vistos == cj:
                                    break
                    antiga = (mp(dj + cj) - mp(dj)) if cj else 0
                    linhas.append({"cena": cena, "tipo": 1301, "idx_jp": i, "idx_pt": m[i], "opcao": k + 1, "record": rec,
                                   "destino_jp": dj, "destino_emitido": dp, "destino_esperado": mp(dj),
                                   "contagem_jp": cj, "contagem_emitida": cp, "contagem_esperada": ce,
                                   "contagem_regra_antiga": antiga,
                                   "situacao": "OK" if (dp, cp) == (mp(dj), ce) else "DIVERGE"})
            elif bj.type in (702, 1400):
                for off in ((6,) if bj.type == 702 else (14, 18)):
                    vj, vp = u32(rj, off), u32(rp, off)
                    linhas.append({"cena": cena, "tipo": bj.type, "idx_jp": i, "idx_pt": m[i], "opcao": f"+{off}", "record": "",
                                   "destino_jp": vj, "destino_emitido": vp, "destino_esperado": mp(vj),
                                   "contagem_jp": "", "contagem_emitida": "", "contagem_esperada": "", "contagem_regra_antiga": "",
                                   "situacao": "OK" if vp == mp(vj) else "DIVERGE"})
    with open(saida, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n")
        w.writeheader(); w.writerows(linhas)
    c = collections.Counter((l["tipo"], l["situacao"]) for l in linhas)
    print("campos conferidos:", dict(c))
    print("problemas de mapa:", len(problemas_mapa), problemas_mapa[:10])
    for l in linhas:
        if l["situacao"] != "OK":
            print("DIVERGE", {k: l[k] for k in ("cena", "tipo", "idx_jp", "idx_pt", "opcao", "destino_jp", "destino_emitido",
                                                "destino_esperado", "contagem_jp", "contagem_emitida", "contagem_esperada")})


if __name__ == "__main__":
    main(*sys.argv[1:4])
