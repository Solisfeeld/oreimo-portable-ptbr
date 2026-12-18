#!/usr/bin/env python3
"""Retomada 13/11 — auditoria estrutural de um RES.DAT do Disco 1 contra o RES.DAT JP original (somente leitura).

  estrutura_d1.py <raiz> <RES.DAT JP> <RES.DAT alvo> <saida.tsv> [<RES.DAT referência p/ diff de texto>]

Mapa JP→alvo: para cada unidade de fala (100) com PT nas cenas da <raiz>, nº de caixas = layout do construtor da própria
<raiz> (ferramentas/construir.py, com os nomes de traducao/nomes.tsv); cada caixa a mais = 1 bloco inserido logo depois.
(A marca de continuação 0xFFFF também existe em 403 blocos originais da JP, por isso não serve para alinhar.) O mapa é
então conferido contra o OBJ emitido, sem confiar nele:
  * nº de blocos JP + inseridos = nº de blocos do alvo; tipos na mesma ordem; blocos inseridos são tipo 100;
  * blocos que não são texto: bytes idênticos à JP fora dos campos de índice (702 +6; 1400 +14/+18; 1301 +14+12k/+18+12k);
  * 702 e 1400: valor = m(valor JP);
  * 1301, cada opção k: Record igual; destino = m(destino JP); contagem = 0 se JP 0, senão nº de falas (100/104) emitidas
    desde o 1301 até cobrir as c falas originais da janela, incluindo as continuações delas (regra confirmada no jogo,
    Fase 8 do Disco 2);
  * opcional: blocos de texto cujo conteúdo difere do RES.DAT de referência (para explicar diferenças entre ISOs).
Saída: uma linha por campo conferido + linhas de resumo por cena (tipo RESUMO) e de texto diferente (tipo TEXTO).
"""
import collections
import csv
import struct
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RAIZ / "ferramentas"))
import oreimo_script as osc  # noqa: E402
import construir  # noqa: E402  (só layout/width; nada é gravado)
import tradfile  # noqa: E402

u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]
u16 = lambda b, o: struct.unpack_from("<H", b, o)[0]
FALA = (100, 104)


def caixas_por_cena():
    nomes = {}
    for l in (RAIZ / "traducao/nomes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if len(c) >= 2 and c[1]:
            nomes[c[0]] = c[1]
    out = {}
    for p in (RAIZ / "traducao/disco1/cenas").glob("*.txt"):
        d = {}
        for u in tradfile.parse(p)[1]:
            if u.type == 100 and u.pt:
                d[u.idx] = len(construir.layout(u.pt, bool(u.speaker_jp)))
        out[p.stem] = d
    return out


def campos_indice(t, raw):
    if t == 702:
        return [6]
    if t == 1400:
        return [14, 18]
    if t == 1301:
        n = u32(raw, 6)
        return [o for k in range(n) for o in (14 + 12 * k, 18 + 12 * k)]
    return []


def mascarar(t, raw):
    b = bytearray(raw)
    for o in campos_indice(t, raw):
        b[o:o + 4] = b"\0\0\0\0"
    return bytes(b)


def main(jp_res, alvo_res, saida, ref_res=None):
    J, A = osc.ResDat.load(jp_res), osc.ResDat.load(alvo_res)
    F = osc.ResDat.load(ref_res) if ref_res else None
    CX = caixas_por_cena()
    linhas, resumo = [], collections.Counter()
    assert J.scene_names() == A.scene_names(), "conjunto de cenas diferente"
    for cena in J.scene_names():
        oj, oa = osc.parse_obj(J.obj(cena)), osc.parse_obj(A.obj(cena))
        cx = CX.get(cena, {})
        m, desl, prob = [], 0, []
        for i in range(len(oj.blocks)):
            m.append(i + desl)
            desl += max(0, cx.get(i, 1) - 1) if oj.blocks[i].type == 100 else 0
        if len(oa.blocks) != len(oj.blocks) + desl:
            prob.append(f"blocos alvo {len(oa.blocks)} ≠ JP {len(oj.blocks)} + inseridos previstos {desl}")
            m = m[:0]
        inseridas = set(range(len(oa.blocks))) - set(m)
        for i, bj in enumerate(oj.blocks[:len(m)]):
            ba = oa.blocks[m[i]]
            if ba.type != bj.type:
                prob.append(f"tipo JP@{i} {bj.type} ≠ alvo@{m[i]} {ba.type}")
            elif bj.type not in osc.TEXT_LAYOUT and mascarar(bj.type, bj.raw) != mascarar(ba.type, ba.raw):
                prob.append(f"bytes JP@{i} ≠ alvo@{m[i]} (tipo {bj.type})")
        for x in inseridas:
            if oa.blocks[x].type != 100:
                prob.append(f"inserido @{x} não é fala")
        ins = len(oa.blocks) - len(oj.blocks)
        fim = len(oa.blocks)
        mp = lambda v: m[v] if v < len(m) else fim + (v - len(m))
        inv_m = {v: k for k, v in enumerate(m)}
        nerr = 0
        for i, bj in enumerate(oj.blocks):
            if i >= len(m):
                break
            rj, ra = bj.raw, oa.blocks[m[i]].raw
            if bj.type in (702, 1400):
                for o in campos_indice(bj.type, rj):
                    vj, va = u32(rj, o), u32(ra, o)
                    ok = va == mp(vj)
                    nerr += not ok
                    linhas.append({"cena": cena, "tipo": bj.type, "idx_jp": i, "idx_alvo": m[i], "campo": f"+{o}",
                                   "record": "", "jp": vj, "alvo": va, "esperado": mp(vj), "situacao": "OK" if ok else "DIVERGE"})
            elif bj.type == 1301:
                n = u32(rj, 6)
                for k in range(n):
                    rec_j, rec_a = u32(rj, 10 + 12 * k), u32(ra, 10 + 12 * k)
                    dj, da = u32(rj, 14 + 12 * k), u32(ra, 14 + 12 * k)
                    cj, ca = u32(rj, 18 + 12 * k), u32(ra, 18 + 12 * k)
                    ce = 0
                    if cj:
                        falas = [x for x in range(i + 1, len(oj.blocks)) if oj.blocks[x].type in FALA]
                        ultimo = falas[cj - 1] if len(falas) >= cj else len(oj.blocks) - 1
                        for x in range(m[i] + 1, len(oa.blocks)):
                            b = oa.blocks[x]
                            # bloco original depois do fim da janela -> para
                            io = inv_m.get(x)
                            if io is not None and io > ultimo:
                                break
                            if b.type in FALA:
                                ce += 1
                        ce += max(0, cj - len(falas))
                    for campo, vj, va, ve in (("destino", dj, da, mp(dj)), ("contagem", cj, ca, ce)):
                        ok = va == ve and rec_j == rec_a
                        nerr += not ok
                        linhas.append({"cena": cena, "tipo": 1301, "idx_jp": i, "idx_alvo": m[i], "campo": f"opção {k + 1} {campo}",
                                       "record": rec_j, "jp": vj, "alvo": va, "esperado": ve, "situacao": "OK" if ok else "DIVERGE"})
        ntxt = 0
        if F is not None:
            of = osc.parse_obj(F.obj(cena))
            ta = [(x, b.text) for x, b in enumerate(oa.blocks) if b.text is not None]
            tf = [(x, b.text) for x, b in enumerate(of.blocks) if b.text is not None]
            if len(ta) != len(tf) or any(a[1] != f[1] for a, f in zip(ta, tf)):
                fa = {x: t for x, t in ta}
                ff = {x: t for x, t in tf}
                for x in sorted(set(fa) | set(ff)):
                    if fa.get(x) != ff.get(x):
                        ntxt += 1
                        linhas.append({"cena": cena, "tipo": "TEXTO", "idx_jp": inv_m.get(x, "inserida"), "idx_alvo": x,
                                       "campo": "texto", "record": "", "jp": "", "alvo": (fa.get(x) or "")[:300],
                                       "esperado": "ref: " + (ff.get(x) or "")[:300], "situacao": "DIFERE DA REFERÊNCIA"})
        linhas.append({"cena": cena, "tipo": "RESUMO", "idx_jp": len(oj.blocks), "idx_alvo": len(oa.blocks), "campo": f"inseridos {ins}",
                       "record": "", "jp": "", "alvo": "; ".join(prob)[:300], "esperado": f"texto≠ref {ntxt}" if F else "",
                       "situacao": "OK" if not prob and not nerr else f"PROBLEMA ({len(prob)} mapa, {nerr} campos)"})
        resumo["cenas"] += 1
        resumo["cenas com problema"] += bool(prob or nerr)
        resumo["blocos inseridos"] += ins
        resumo["campos divergentes"] += nerr
        resumo["blocos de texto ≠ ref"] += ntxt
    with open(saida, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    c = collections.Counter((str(l["tipo"]), l["situacao"]) for l in linhas if l["tipo"] not in ("RESUMO",))
    print(dict(resumo))
    print(dict(c))
    for l in linhas:
        if l["situacao"] not in ("OK",) and l["tipo"] != "TEXTO":
            print("  ", {k: l[k] for k in ("cena", "tipo", "idx_jp", "idx_alvo", "campo", "jp", "alvo", "esperado", "situacao")})


if __name__ == "__main__":
    main(*sys.argv[2:6])
