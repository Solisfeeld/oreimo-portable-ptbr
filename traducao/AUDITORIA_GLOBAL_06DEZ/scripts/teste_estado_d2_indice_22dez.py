#!/usr/bin/env python3
"""`testes/teste_estado_d2_pos_A6.py` completo, com o índice das falas corrigido na comparação dos OBJ (22/12/2026). Só leitura.

Por quê: o v_obj histórico usa a posição do bloco no OBJ MONTADO como se fosse o @N do arquivo de cena (posição no OBJ JP). Cada caixa
de continuação criada pelo construtor desloca as posições seguintes; o D2 tem 47, e as falas editadas depois delas seriam acusadas
como "sem registro" sem haver erro. O teste histórico NÃO é alterado: este script o importa, troca só a função v_obj e roda o main dele.
Aqui cada fala é comparada inteira (todas as caixas juntas), pelo @N, e o PT registrado tem de ser IGUAL ao montado (não só contido).
Mudança no número de caixas só é aceita em CAIXAS_AUT.

Uso (etapa local, com RES.DAT): python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/teste_estado_d2_indice_22dez.py
     (nuvem, sem arquivo do jogo): ... --sintetico   → OBJ JP fabricado a partir dos arquivos de cena; prova só a lógica da comparação"""
import copy, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "testes"), str(ROOT / "ferramentas")]
import construir  # noqa: E402
import teste_estado_d2_pos_A6 as T  # noqa: E402

osc = T.osc
V_OBJ_HISTORICO = T.v_obj
# (cena, @N): (caixas na 22NOV_ap, caixas novas) — _GSEN_0022A@52 pré-aprovada pelo Mike em 22/12/2026 (como no JP)
CAIXAS_AUT = {("_GSEN_0022A", 52): (2, 1)}


def extras(ents):
    """{@N: nº de caixas} das falas que ocupam mais de uma caixa."""
    n = {i: len(construir.layout(e.pt, e.speaker_jp is not None)) for i, e in ents.items() if e.type in (100, 104) and e.pt}
    return {i: k for i, k in n.items() if k > 1}


def falas(blocos, jp_blocos, cx):
    """Reagrupa os blocos montados por @N: [(tipo, texto inteiro)]; None se as contagens não fecham."""
    out, j = [], 0
    for i, b in enumerate(jp_blocos):
        g = blocos[j:j + cx.get(i, 1)]; j += cx.get(i, 1)
        if not g or g[0].type != b.type or any(x.type != 100 for x in g[1:]):
            return None
        partes = [osc.split_speaker(x.text) if x.text else (None, x.text) for x in g]
        if len(g) == 1:
            out.append((b.type, g[0].text))
        elif len({p[0] for p in partes}) != 1:
            return None
        else:
            out.append((b.type, osc.join_speaker(partes[0][0], " ".join(p[1] for p in partes))))
    return out if j == len(blocos) else None


def v_obj(R, objs, ap):
    p, sq = [], T._sem_quebra
    permit = {("_AKYO_0000A", i) for i in R["E2B_res"]["traducoes_postas"]}
    ag19 = set(R["AG19"]); t5 = {r["cena"] for r in R["EDIT_rows"] if r["item"] == "T-5"}
    hoje = R.setdefault("_hoje", T.atual()[0])
    for c, ob in objs.items():
        if ob == ap[c]:
            continue
        jp = osc.parse_obj(R["JP_OBJ"][c]).blocks
        cn = extras(hoje[c]); ca = dict(cn)
        for (cena, i), (a, d) in CAIXAS_AUT.items():
            if cena == c and cn.get(i, 1) == d and R["EDIT"].get((c, i)):
                ca[i] = a
        n, a = falas(osc.parse_obj(ob).blocks, jp, cn), falas(osc.parse_obj(ap[c]).blocks, jp, ca)
        if n is None or a is None:
            p.append(f"OBJ {c}: caixas {'montadas' if n is None else 'da 22NOV_ap'} não fecham com os arquivos de cena"); continue
        for i, ((tx, x), (ty, y)) in enumerate(zip(n, a)):
            if tx == ty and x == y:
                continue
            k = (c, i); corpo = osc.split_speaker(x)[1] if x else x
            if k in permit or (tx == ty and k in ag19 and sq(x) == sq(y)):
                continue
            if tx == ty and k in R["EDIT"] and sq(R["EDIT"][k]["PT_depois"]) in (sq(corpo), sq(x)):
                continue
            if tx == ty and c in t5 and sq(re.sub(r"｛\d+：|｝", "", y or "")) == sq(x or ""):
                continue
            p.append(f"OBJ {c} @{i}: diferente da 22NOV_ap sem registro")
    return p


def sintetico():
    vazio = struct.pack("<IH", 16, 1) + b"\0" * 10

    class Falso:
        def scene_names(self):
            return []
    T.osc.ResDat.load = classmethod(lambda c, p: Falso())
    R = T.carregar(); A, _ = T.atual(); R["JP_OBJ"] = {}
    for c, es in A.items():
        bl = []
        for i in range(max(es) + 3):
            e = es.get(i)
            if e is None:
                bl.append(osc.Block(1, vazio, i)); continue
            off = osc.TEXT_LAYOUT[e.type][0]; pre = struct.pack("<H", e.type) + b"\0" * (off - 6)
            bl.append(osc.Block(e.type, osc.encode_text_block(e.type, pre, osc.join_speaker(e.speaker_jp, e.jp)), i))
        R["JP_OBJ"][c] = b"".join([struct.pack("<II", len(bl), osc.OBJ_HEADER_LEN) + b"\0" * (osc.OBJ_HEADER_LEN - 8), *(b.raw for b in bl)])
    antes = copy.deepcopy(A)
    for r in reversed(R["EDIT_rows"]):
        antes[r["cena"]][int(r["idx"])].pt = r["PT_antes"]
    ap, objs = T.montar_objs(R, antes), T.montar_objs(R, A)
    print(f"sintético: {len(objs)} cenas, {sum(objs[c] != ap[c] for c in objs)} com diferença")
    velho = V_OBJ_HISTORICO(R, objs, ap)
    print(f"      v_obj histórico: {len(velho)} acusações falsas {velho[:2]}")
    T.ok(not (pr := v_obj(R, objs, ap)), f"v_obj com o índice corrigido: nenhuma acusação {pr[:4] or ''}")
    # negativos: em cada cena com caixa extra, mudar uma fala NÃO registrada depois da caixa extra
    n = 0
    for c in sorted(A):
        cx = extras(A[c])
        alvo = next((i for i, e in sorted(A[c].items()) if cx and i > min(cx) and e.type == 100 and e.pt and (c, i) not in R["EDIT"] and i not in cx), None)
        if alvo is None:
            continue
        m = {c: copy.deepcopy(A[c])}; m[c][alvo].pt = m[c][alvo].pt[:-1] + "x"
        n += 1; pr = v_obj(R, T.montar_objs(R, m), ap)
        if pr != [f"OBJ {c} @{alvo}: diferente da 22NOV_ap sem registro"]:
            T.ok(False, f"negativo não detectado em {c}@{alvo}: {pr[:2]}")
    T.ok(n > 0, f"negativos: {n} falas alteradas depois de caixa extra, cada uma acusada pelo @N certo")
    k = next(k for k in sorted(R["EDIT"]) if k[0] == "_GSEN_0022A" and k[1] > 52)
    m = {k[0]: copy.deepcopy(A[k[0]])}; m[k[0]][k[1]].pt = R["EDIT"][k]["PT_depois"] + " Sim."
    T.ok(bool(v_obj(R, T.montar_objs(R, m), ap)), f"negativo: fala registrada com texto a mais {k}")
    R["_tmp"].cleanup()
    print(f"RESUMO SINTÉTICO: {'OK' if not T.FALHAS else str(len(T.FALHAS)) + ' FALHA(S)'}")
    return 1 if T.FALHAS else 0


if __name__ == "__main__":
    if "--sintetico" in sys.argv:
        sys.exit(sintetico())
    T.v_obj = v_obj
    T.main()
