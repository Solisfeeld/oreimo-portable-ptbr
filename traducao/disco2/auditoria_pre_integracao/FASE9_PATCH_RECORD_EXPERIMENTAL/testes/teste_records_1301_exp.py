#!/usr/bin/env python3
"""Fase 9 — testes de regressão R0–R5 e R7 do patch experimental do 1301 (somente leitura; tudo em memória).

Compara o construtor OFICIAL (ferramentas/oreimo_script.py, sem alteração) com a CÓPIA EXPERIMENTAL
(../patch/oreimo_script_exp.py). O oráculo (saída esperada) é montado byte a byte a partir do OBJ japonês por fórmulas
declarativas, sem usar o código experimental:
  posição nova  P(j) = j + nº de blocos inseridos depois de pais < j          (continuação entra logo após a fala-pai)
  702 / 1400    campo' = P(campo)
  1301          destino' = P(destino) em todas as opções;
                contagem' = 0 se 0; senão c + nº de continuações das c primeiras falas (100/104) após o 1301
  demais blocos  bytes inalterados

Entradas: build/extraido/disco{1,2}_{jp,en} (conferidos = ISOs originais), traducao/disco{1,2}/cenas (oficiais, só leitura;
usados só se o construtor oficial reproduz byte a byte o OBJ das ISOs de referência da Fase 8), entrega do Disco 1 e ISO V4.
Uso: python3 teste_records_1301_exp.py   -> resultados em ../resultados/ ; sai 1 se algum teste do EXPERIMENTAL falhar.
"""
import importlib.util
import json
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
F9 = Path(__file__).resolve().parents[1]
OUT = F9 / "resultados"
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import oreimo_script as OF  # noqa: E402  (oficial)
import construir  # noqa: E402
import tradfile  # noqa: E402

_spec = importlib.util.spec_from_file_location("oreimo_script_exp", F9 / "patch" / "oreimo_script_exp.py")
EX = importlib.util.module_from_spec(_spec)
sys.modules["oreimo_script_exp"] = EX
_spec.loader.exec_module(EX)

u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]  # noqa: E731
FALA = (100, 104)
RES = "/PSP_GAME/INSDIR/RES.DAT"
EMIT = {"1": ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "2": ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"}
MODS = {"oficial": OF, "experimental": EX}
MARCA = "［continuação de teste F9］"
falhas_exp = []


def log(*a):
    print(*a, flush=True)


def opcoes(raw):
    return [(u32(raw, 10 + 12 * k), u32(raw, 14 + 12 * k), u32(raw, 18 + 12 * k)) for k in range(u32(raw, 6))]


def falas_apos(tipos, i):
    return [j for j in range(i + 1, len(tipos)) if tipos[j] in FALA]


# ----------------------------------------------------------------------------------------------- oráculo
def esperado(jp: bytes, pais: list) -> bytes:
    o = OF.parse_obj(jp)
    B, tipos = o.blocks, [b.type for b in o.blocks]
    pais = sorted(pais)
    P = lambda j: j + sum(1 for p in pais if p < j)  # noqa: E731
    ins = OF.new_dialogue_block(MARCA).raw
    out = bytearray(o.header)
    for j, b in enumerate(B):
        raw = bytearray(b.raw)
        if b.type == 702:
            struct.pack_into("<I", raw, 6, P(u32(raw, 6)))
        elif b.type == 1400:
            for f in (14, 18):
                struct.pack_into("<I", raw, f, P(u32(raw, f)))
        elif b.type == 1301:
            F = falas_apos(tipos, j)
            for k in range(u32(raw, 6)):
                struct.pack_into("<I", raw, 14 + 12 * k, P(u32(raw, 14 + 12 * k)))
                c = u32(raw, 18 + 12 * k)
                if c:
                    struct.pack_into("<I", raw, 18 + 12 * k, c + sum(1 for p in pais if p in F[:c]))
        out += raw
        if j in pais:
            out += ins
    struct.pack_into("<I", out, 0, len(B) + len(pais))
    return bytes(out)


def construir_sintetico(M, jp: bytes, pais: list) -> bytes:
    o = M.parse_obj(jp)
    nova = []
    for j, b in enumerate(o.blocks):
        nova.append(b)
        if j in pais:
            nova.append(M.new_dialogue_block(MARCA))
    o.blocks = nova
    return M.build_obj(o)


def reverter(M, emb: bytes) -> bytes:
    q = M.parse_obj(emb)
    q.blocks = [b for b in q.blocks if not (b.type == 100 and b.text == MARCA)]
    return M.build_obj(q)


# ----------------------------------------------------------------------------------------------- dados
def carregar():
    D = {}
    for d in ("1", "2"):
        rj = OF.ResDat.load(ROOT / f"build/extraido/disco{d}_jp/RES.DAT")
        ren = OF.ResDat.load(ROOT / f"build/extraido/disco{d}_en/RES.DAT")
        rem = OF.ResDat(isofs.read_file(str(EMIT[d]), RES))
        D[d] = dict(jp=rj, en=ren, em=rem, nomes=construir.load_names(disco=d), cenas=ROOT / "traducao" / f"disco{d}" / "cenas")
    return D


# ----------------------------------------------------------------------------------------------- R0
def r0(D):
    res = {}
    for d, X in D.items():
        rj = X["jp"]
        r = {m: dict(build_obj=0, build_scene_sem_pt=0, total=0, dif=[]) for m in MODS}
        for sc in rj.scene_names():
            jp = rj.obj(sc)
            arq = X["cenas"] / f"{sc}.txt"
            ent = []
            if arq.exists():
                _s, ent = tradfile.parse(arq)
                for e in ent:
                    e.pt = ""          # objetos em memória; o arquivo não é tocado
            for nome, M in MODS.items():
                r[nome]["total"] += 1
                a = M.build_obj(M.parse_obj(jp)) == jp
                construir.osc, construir.SEM_INGLES = M, True
                rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                           nome_sem_traducao=set())
                b = construir.build_scene(jp, ent, X["nomes"], rep) == jp
                construir.osc = OF
                r[nome]["build_obj"] += a
                r[nome]["build_scene_sem_pt"] += b
                if not (a and b):
                    r[nome]["dif"].append(sc)
        res[d] = r
        for nome in MODS:
            log(f"R0 disco {d} {nome:12s}: build_obj {r[nome]['build_obj']}/{r[nome]['total']}, "
                f"build_scene sem PT {r[nome]['build_scene_sem_pt']}/{r[nome]['total']} idênticas à JP {r[nome]['dif'][:5]}")
        if r["experimental"]["dif"]:
            falhas_exp.append(f"R0 disco {d}")
    return res


# ----------------------------------------------------------------------------------------------- R1
def r1(D):
    res = {}
    for d, X in D.items():
        st = Counter()
        prob = []
        for sc in X["jp"].scene_names():
            jp = X["jp"].obj(sc)
            o = OF.parse_obj(jp)
            pos = len(o.header)
            for i, b in enumerate(o.blocks):
                if b.type == 1301:
                    n = u32(b.raw, 6)
                    st[f"n={n}"] += 1
                    st[f"tamanho={len(b.raw)}"] += 1
                    fim = 10 + 12 * n
                    ok = n >= 1 and fim <= len(b.raw) and not any(b.raw[fim:]) and jp[pos:pos + len(b.raw)] == b.raw
                    ok &= all(0 <= dst <= len(o.blocks) for _, dst, _ in opcoes(b.raw))
                    if not ok:
                        prob.append((sc, i))
                    for _, _, c in opcoes(b.raw):
                        st["contagem 0" if c == 0 else "contagem >0"] += 1
                pos += len(b.raw)
        res[d] = dict(estatistica=dict(st), problemas=prob)
        log(f"R1 disco {d}: {dict(st)}; problemas de formato: {prob}")
        if prob:
            falhas_exp.append(f"R1 disco {d}")
    return res


# ----------------------------------------------------------------------------------------------- R2
SOBREPOSTAS = {("1", "BKIR_0120A", 42, 47), ("1", "DSAO_0037A", 21, 26), ("1", "DSAO_0087A", 105, 112),
               ("1", "DSAO_0087A", 295, 301), ("1", "AASTARTPOINT", 837, 840)}


def cenarios(tipos, B, i):
    ops = opcoes(B[i].raw)
    F = falas_apos(tipos, i)
    cmax = max(c for _, _, c in ops)
    cs = {}
    if F and cmax:
        cs["dentro_inicio"] = [F[0]]
        cs["dentro_fim"] = [F[min(cmax, len(F)) - 1]]
    antes = [j for j in range(i) if tipos[j] in FALA]
    if antes:
        cs["antes_da_janela"] = [antes[-1]]
    if len(F) > cmax:
        cs["logo_apos_janela"] = [F[cmax]]
    for k, (_, dst, _) in enumerate(ops):
        f = next((j for j in range(dst, len(tipos)) if tipos[j] in FALA), None)
        if f is not None:
            cs[f"no_ramo_op{k + 1}"] = [f]
    todos = sorted({p for v in cs.values() for p in v})
    if len(todos) > 1:
        cs["combinado"] = todos
    return cs


def r2(D):
    tot = {m: Counter() for m in MODS}
    det = []
    for d, X in D.items():
        for sc in X["jp"].scene_names():
            jp = X["jp"].obj(sc)
            o = OF.parse_obj(jp)
            B, tipos = o.blocks, [b.type for b in o.blocks]
            idx = [i for i, b in enumerate(B) if b.type == 1301]
            for i in idx:
                ops = opcoes(B[i].raw)
                rot = dict(n_opcoes=len(ops), contagem_zero=any(c == 0 for *_, c in ops),
                           record_repetido=len({r for r, *_ in ops}) < len(ops))
                cs = cenarios(tipos, B, i)
                for (dd, s2, a1, a2) in SOBREPOSTAS:
                    if dd == d and s2 == sc and a1 == i:
                        cs["sobreposicao"] = [falas_apos(tipos, a2)[0]]
                        rot["janela_sobreposta"] = True
                for nome_c, pais in cs.items():
                    esp = esperado(jp, pais)
                    linha = dict(disco=d, cena=sc, jp=i, cenario=nome_c, pais=pais, **rot)
                    for m, M in MODS.items():
                        out = construir_sintetico(M, jp, pais)
                        ok = out == esp
                        try:
                            rv = reverter(M, out) == jp
                        except Exception as e:  # noqa: BLE001
                            rv = f"ERRO {e}"
                        linha[m] = ok
                        linha[m + "_reversao"] = rv
                        for chave in ("todos", "n_opcoes=%d" % len(ops), "cenario=" + nome_c.split("_op")[0]) + \
                                tuple(k for k in ("contagem_zero", "record_repetido", "janela_sobreposta") if rot.get(k)):
                            tot[m][chave + " total"] += 1
                            tot[m][chave + " ok"] += ok
                            tot[m][chave + " reversão ok"] += (rv is True)
                    if nome_c == "sobreposicao":
                        a2 = next(a for (dd, s2, a1, a) in SOBREPOSTAS if dd == d and s2 == sc and a1 == i)
                        e = OF.parse_obj(construir_sintetico(EX, jp, pais))
                        Pn = lambda j: j + sum(1 for p in pais if p < j)  # noqa: E731
                        r1_, r2_ = opcoes(e.blocks[Pn(i)].raw), opcoes(e.blocks[Pn(a2)].raw)
                        falas_entre = sum(1 for b in e.blocks[Pn(i) + 1:Pn(a2)] if b.type in FALA)
                        soma = []
                        for (rec, _, c1) in r1_:
                            c2 = next((c for (r, _, c) in r2_ if r == rec), None)
                            if c1 and c2:
                                soma.append(c1 == falas_entre + c2)
                        linha["regra_da_soma"] = soma
                    det.append(linha)
                    if not (linha["experimental"] and linha["experimental_reversao"] is True):
                        falhas_exp.append(f"R2 {d} {sc}@{i} {nome_c}")
    for m in MODS:
        chaves = sorted({k.rsplit(" ", 1)[0].replace(" reversão", "") for k in tot[m]})
        log(f"R2 {m}:")
        for k in chaves:
            log(f"    {k:28s} {tot[m][k + ' ok']}/{tot[m][k + ' total']} byte a byte · reversão {tot[m][k + ' reversão ok']}/{tot[m][k + ' total']}")
    soma = [x for l in det if "regra_da_soma" in l for x in l["regra_da_soma"]]
    log(f"R2 janelas sobrepostas (experimental): regra da soma {sum(soma)}/{len(soma)}")
    return dict(totais={m: dict(t) for m, t in tot.items()}, detalhes=det)


# ----------------------------------------------------------------------------------------------- R3
def alinhar(oj, ov):
    J, V = oj.blocks, ov.blocks
    mapa, i, j = {}, 0, 0
    fala = lambda t: bool(t) and t.endswith("」") and "「" in t  # noqa: E731
    while i < len(J) and j < len(V):
        bj, bv = J[i], V[j]
        if bj.type == bv.type and (bj.type not in FALA or bj.msg_id == bv.msg_id) and \
                not (bj.type == 100 and bj.msg_id == 0xFFFF and fala(bj.text) != fala(bv.text)):
            mapa[i] = j; i += 1; j += 1  # noqa: E702
            continue
        if bv.type == 100 and bv.msg_id == 0xFFFF:
            j += 1
            continue
        raise ValueError("desalinhado")
    if i != len(J):
        raise ValueError("faltam")
    return mapa


def r3(D):
    X = D["1"]
    res = {m: Counter() for m in MODS}
    div = defaultdict(list)
    cenas = nao_alinh = 0
    for sc in X["jp"].scene_names():
        jp, en = X["jp"].obj(sc), X["en"].obj(sc)
        oj, oe = OF.parse_obj(jp), OF.parse_obj(en)
        if len(oj.blocks) == len(oe.blocks):
            continue
        try:
            mp = alinhar(oj, oe)
        except ValueError:
            nao_alinh += 1
            continue
        cenas += 1
        inv = {v: k for k, v in mp.items()}
        for m, M in MODS.items():
            o = M.parse_obj(jp)
            e = M.parse_obj(en)
            nova = []
            for j, be in enumerate(e.blocks):
                if j in inv:
                    nova.append(o.blocks[inv[j]])
                else:
                    be.orig_index = None
                    nova.append(be)
            o.blocks = nova
            out = OF.parse_obj(M.build_obj(o))
            for i, b in enumerate(oj.blocks):
                if b.type not in (702, 1301, 1400):
                    continue
                ok = out.blocks[mp[i]].raw == oe.blocks[mp[i]].raw
                chave = f"{b.type} deslocado" if any(v != mp.get(v, v) for v in [i]) or b.type == 1301 else f"{b.type}"
                res[m][f"{b.type} total"] += 1
                res[m][f"{b.type} = EN"] += ok
                if not ok:
                    div[m].append(dict(cena=sc, jp=i, tipo=b.type, en=oe.blocks[mp[i]].raw[:34].hex(),
                                       gerado=out.blocks[mp[i]].raw[:34].hex(), jp_raw=b.raw[:34].hex()))
    log(f"R3 gabarito EN (Disco 1): {cenas} cenas em que o EN só inseriu continuações; {nao_alinh} reestruturadas (fora)")
    for m in MODS:
        log(f"    {m:12s} " + " · ".join(f"{t}: {res[m][f'{t} = EN']}/{res[m][f'{t} total']}" for t in (702, 1301, 1400)))
    return dict(cenas=cenas, nao_alinhaveis=nao_alinh, totais={m: dict(c) for m, c in res.items()}, divergencias=div)


# ----------------------------------------------------------------------------------------------- R4 / R5 / R7
_capt = {}


def build_capturando(M, jp, ent, nomes, sem_ingles):
    orig = M.build_obj

    def cap(o):
        _capt["blocos"] = list(o.blocks)
        return orig(o)
    M.build_obj = cap
    construir.osc, construir.SEM_INGLES = M, sem_ingles
    try:
        rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                   nome_sem_traducao=set())
        out = construir.build_scene(jp, ent, nomes, rep)
    finally:
        M.build_obj = orig
        construir.osc = OF
    mp = {b.orig_index: k for k, b in enumerate(_capt["blocos"]) if b.orig_index is not None}
    return out, mp, len(_capt["blocos"])


def conferir_emitido(jp, emb, mp, n_novo):
    """oráculo: confere 702, 1400 e todas as opções de todos os 1301 de um OBJ emitido."""
    o, e = OF.parse_obj(jp), OF.parse_obj(emb)
    tipos = [b.type for b in o.blocks]
    mp = dict(mp)
    mp[len(o.blocks)] = n_novo
    cont = lambda f: mp[f + 1] - mp[f] - 1  # noqa: E731  continuações inseridas logo após a fala f
    erros, n = [], Counter()
    for i, b in enumerate(o.blocks):
        if b.type not in (702, 1301, 1400):
            continue
        r = e.blocks[mp[i]].raw
        if b.type == 702:
            n["702"] += 1
            if u32(r, 6) != mp[u32(b.raw, 6)]:
                erros.append((i, "702", u32(r, 6), mp[u32(b.raw, 6)]))
        elif b.type == 1400:
            n["1400"] += 1
            for f in (14, 18):
                if u32(r, f) != mp[u32(b.raw, f)]:
                    erros.append((i, f"1400+{f}", u32(r, f), mp[u32(b.raw, f)]))
        else:
            F = falas_apos(tipos, i)
            for k, (rec, dst, c) in enumerate(opcoes(b.raw)):
                n["1301 opções"] += 1
                ed = mp[dst]
                ec = 0 if c == 0 else c + sum(cont(f) for f in F[:c])
                gd, gc = u32(r, 14 + 12 * k), u32(r, 18 + 12 * k)
                if gd != ed:
                    erros.append((i, f"1301 op{k + 1} destino", gd, ed))
                if gc != ec:
                    erros.append((i, f"1301 op{k + 1} contagem", gc, ec))
    return erros, n


def localizar(emb, novo, sc):
    """campos alterados entre dois OBJ: bloco, tipo, campo, offsets, valores e bytes."""
    o = OF.parse_obj(emb)
    dif = [i for i in range(len(emb)) if emb[i] != novo[i]] if len(emb) == len(novo) else None
    if dif is None:
        return [dict(cena=sc, erro="tamanhos diferentes")]
    out, pos = [], len(o.header)
    for bi, b in enumerate(o.blocks):
        L = len(b.raw)
        dd = [x for x in dif if pos <= x < pos + L]
        if dd:
            campos = set()
            for x in dd:
                off = x - pos
                if b.type == 1301 and off >= 10:
                    k, r = divmod(off - 10, 12)
                    campos.add((k, ("record", "destino", "contagem")[r // 4], 10 + 12 * k + 4 * (r // 4)))
                else:
                    campos.add((None, f"tipo {b.type} offset {off}", off - off % 4))
            for k, nome, fo in sorted(campos, key=str):
                out.append(dict(cena=sc, bloco_emitido=bi, tipo=b.type, opcao=None if k is None else k + 1, campo=nome,
                                offset_no_bloco=fo, offset_no_obj=pos + fo, antigo=u32(emb, pos + fo), novo=u32(novo, pos + fo),
                                bytes_antigos=emb[pos + fo:pos + fo + 4].hex(), bytes_novos=novo[pos + fo:pos + fo + 4].hex(),
                                bytes_diferentes=sum(1 for x in dd if pos + fo <= x < pos + fo + 4)))
        pos += L
    return out


def r4_r5_r7(D):
    res = {}
    todas_mud = []
    for d, X in D.items():
        st = Counter()
        erros = {"oficial": [], "experimental": []}
        n_tot = Counter()
        for sc in X["jp"].scene_names():
            jp, emb = X["jp"].obj(sc), X["em"].obj(sc)
            arq = X["cenas"] / f"{sc}.txt"
            if not arq.exists():
                st["sem arquivo de cena"] += 1
                if jp != emb:
                    st["sem arquivo e OBJ ≠ JP"] += 1
                    falhas_exp.append(f"R4 {d} {sc} sem arquivo e OBJ diferente da JP")
                continue
            _s, ent = tradfile.parse(arq)
            ref = None
            for si in (True, False):
                o_of, mp_of, n_of = build_capturando(OF, jp, ent, X["nomes"], si)
                if o_of == emb:
                    ref = si
                    break
            if ref is None:
                st["NÃO reproduz o emitido (entrada mudou?)"] += 1
                falhas_exp.append(f"R4 {d} {sc}: o construtor oficial não reproduz o OBJ emitido")
                continue
            st["reproduz o emitido com o oficial"] += 1
            o_ex, mp_ex, n_ex = build_capturando(EX, jp, ent, X["nomes"], ref)
            if mp_ex != mp_of or n_ex != n_of:
                falhas_exp.append(f"R4 {d} {sc}: lista de blocos difere entre oficial e experimental")
            for nome, ob, mp, nn in (("oficial", emb, mp_of, n_of), ("experimental", o_ex, mp_ex, n_ex)):
                er, n = conferir_emitido(jp, ob, mp, nn)
                n_tot[nome] += sum(n.values())
                for x in er:
                    erros[nome].append((sc,) + x)
                if nome == "oficial":
                    for k, v in n.items():
                        st["campos conferidos: " + k] += v
            if o_ex != emb:
                todas_mud += [dict(disco=d, **x) for x in localizar(emb, o_ex, sc)]
                st["cenas que mudam"] += 1
        res[d] = dict(estatistica=dict(st), erros={k: v for k, v in erros.items()})
        log(f"R4 disco {d}: {dict(st)}")
        for nome in MODS:
            log(f"    {nome:12s} inconsistências: {len(erros[nome])} {erros[nome]}")
        if erros["experimental"]:
            falhas_exp.append(f"R4 disco {d}: {len(erros['experimental'])} inconsistências")
    previsto = {("2", "_GSEN_0024A", "destino", 251), ("1", "BKIR_0107A", "destino", 466), ("1", "CKUR_0178A", "contagem", 3),
                ("1", "EMAN_0015A", "contagem", 6), ("1", "EMAN_0041A", "contagem", 7)}
    achado = {(x["disco"], x["cena"], x["campo"], x["novo"]) for x in todas_mud}
    log("R5 campos alterados (experimental × emitido hoje):")
    for x in todas_mud:
        log(f"    disco {x['disco']} {x['cena']} bloco emitido {x['bloco_emitido']} (tipo {x['tipo']}) opção {x['opcao']} "
            f"{x['campo']}: {x['antigo']} → {x['novo']} | offset no bloco +{x['offset_no_bloco']}, no OBJ {x['offset_no_obj']} | "
            f"bytes {x['bytes_antigos']} → {x['bytes_novos']} ({x['bytes_diferentes']} byte(s) diferente(s))")
    extra, falta = achado - previsto, previsto - achado
    log(f"R5 previsto 5 campos; encontrados {len(achado)}; não previstos: {sorted(extra)}; faltando: {sorted(falta)}")
    if extra or falta:
        falhas_exp.append("R5 alcance diferente do previsto")
    # R7: o OBJ experimental de _GSEN_0024A tem de ser exatamente o testado no PPSSPP na Fase 8 (V4 + 1 byte em 18122)
    X = D["2"]
    _s, ent = tradfile.parse(X["cenas"] / "_GSEN_0024A.txt")
    jp, emb = X["jp"].obj("_GSEN_0024A"), X["em"].obj("_GSEN_0024A")
    ref = next(si for si in (True, False) if build_capturando(OF, jp, ent, X["nomes"], si)[0] == emb)
    o_ex = build_capturando(EX, jp, ent, X["nomes"], ref)[0]
    f8 = bytearray(emb)
    assert f8[18122] == 0xFA
    f8[18122] = 0xFB
    r7 = o_ex == bytes(f8)
    log(f"R7 _GSEN_0024A experimental == OBJ da ISO experimental testada no PPSSPP (Fase 8): {r7}")
    if not r7:
        falhas_exp.append("R7")
    return dict(por_disco=res, campos_alterados=todas_mud, r7_identico_fase8=r7)


def main():
    OUT.mkdir(exist_ok=True)
    D = carregar()
    resultado = {}
    log("== R0 identidade sem PT"); resultado["R0"] = r0(D)  # noqa: E702
    log("== R1 formato do 1301"); resultado["R1"] = r1(D)  # noqa: E702
    log("== R2 inserções sintéticas"); resultado["R2"] = r2(D)  # noqa: E702
    log("== R3 gabarito EN"); resultado["R3"] = r3(D)  # noqa: E702
    log("== R4/R5/R7 emitido, alcance e identidade com a Fase 8"); resultado["R4_R5_R7"] = r4_r5_r7(D)  # noqa: E702
    resultado["falhas_experimental"] = falhas_exp
    (OUT / "resultados_R0_R5_R7.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    cm = resultado["R4_R5_R7"]["campos_alterados"]
    cab = ["disco", "cena", "bloco_emitido", "tipo", "opcao", "campo", "offset_no_bloco", "offset_no_obj", "antigo", "novo",
           "bytes_antigos", "bytes_novos", "bytes_diferentes"]
    (OUT / "campos_alterados.tsv").write_text("\t".join(cab) + "\n" + "".join("\t".join(str(x[c]) for c in cab) + "\n" for x in cm),
                                             encoding="utf-8")
    log(f"\nFALHAS DO EXPERIMENTAL: {len(falhas_exp)} {falhas_exp[:10]}")
    sys.exit(1 if falhas_exp else 0)


if __name__ == "__main__":
    main()
