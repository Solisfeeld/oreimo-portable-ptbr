#!/usr/bin/env python3
"""Fase 11, etapa 4: verificações obrigatórias do ensaio (somente leitura).

Compara a base corrigida da Fase 10 (build/fase10/raiz/traducao/disco2/cenas) com o resultado do ensaio
(build/fase11/raiz/traducao/disco2/cenas), arquivo a arquivo e unidade a unidade. Também constrói em memória o OBJ das
269 cenas com o construtor experimental (o mesmo da Fase 10) nas duas versões e compara bloco a bloco.
Saídas: RESULTADO_ENSAIO.tsv, PROTECAO_43_E_7.tsv, ALTERACOES_ESTRUTURAIS.tsv, evidencias/verificacao_ensaio.{txt,json}.
"""
import csv
import hashlib
import json
import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F11 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AP / "FASE10_TESTE_CONJUNTO/scripts"))
import verificar_pre_build as PB  # noqa: E402  (construir, tradfile, OF, T9 com o módulo experimental EX)

construir, tradfile, OF, T9 = PB.construir, PB.tradfile, PB.OF, PB.T9
EX = T9.EX
BASE = ROOT / "build/fase10/raiz/traducao/disco2/cenas"
ENS = ROOT / "build/fase11/raiz/traducao/disco2/cenas"
COPIA = AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv"
LB = construir.LINE_BREAK
TXT = (100, 700, 302)


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def ler(p):
    return list(csv.DictReader(Path(p).read_text(encoding="utf-8").lstrip("﻿").splitlines(), delimiter="\t",
                               quoting=csv.QUOTE_NONE))


def gravar(p, linhas):
    with open(p, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0].keys()), delimiter="\t", lineterminator="\n",
                           quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)


def sha(s):
    return hashlib.sha256(s.encode("utf-8") if isinstance(s, str) else s).hexdigest()


def palavras(s):
    s = re.sub(r"｛\d+：", "", s).replace("｝", "")
    return s.replace("＿", " ").replace("¶", " ").replace(LB, " ").split()


def build(jp, ent, nomes):
    orig, cap = EX.build_obj, {}

    def f(o):
        cap["b"] = list(o.blocks)
        return orig(o)
    EX.build_obj = f
    construir.osc, construir.SEM_INGLES = EX, True
    try:
        rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                   nome_sem_traducao=set())
        out = construir.build_scene(jp, ent, nomes, rep)
    finally:
        EX.build_obj = orig
        construir.osc = OF
    mp = {b.orig_index: k for k, b in enumerate(cap["b"]) if b.orig_index is not None}
    return out, mp, len(cap["b"]), rep


def campos_indice(b):
    if b.type == 702:
        return [("destino +6", 6)]
    if b.type == 1400:
        return [("+14", 14), ("+18", 18)]
    if b.type == 1301:
        c = []
        for k in range(u32(b.raw, 6)):
            c += [(f"opção {k + 1} destino", 14 + 12 * k), (f"opção {k + 1} contagem", 18 + 12 * k)]
        return c
    return []


def mascarar(raw, campos):
    r = bytearray(raw)
    for _, off in campos:
        r[off:off + 4] = b"\0\0\0\0"
    return bytes(r)


def main():
    out, R = [], {}

    def log(*a):
        print(*a, flush=True)
        out.append(" ".join(str(x) for x in a))

    def ok(n, cond, det=""):
        R[n] = dict(ok=bool(cond), detalhe=det)
        log(f"{'OK   ' if cond else 'FALHA'} {n}" + (f" — {det}" if det else ""))

    fonte = {(r["cena"], int(r["idx"])): r for r in ler(F11 / "IMPORTACAO_SEGURA_2567.tsv")}
    cop = {(r["cena"], int(r["idx"])): r["pt-br"] for r in ler(COPIA)}
    k43 = [(r["cena"], int(r["idx"])) for r in ler(AP / "INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv")]
    p7 = {(r["cena"], int(r["idx"])): r for r in ler(AP / "PATCH_RESTAURACAO_7_09NOV/PATCH_RESTAURACAO_7.tsv")}
    nomes = construir.load_names(disco="2")
    rj = OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")

    # ---------- arquivos de cena: base × ensaio
    alter, nao_prev, cab_dif, ent_base, ent_ens = {}, [], [], {}, {}
    for p in sorted(BASE.glob("*.txt")):
        sb, eb = tradfile.parse(p)
        se, ee = tradfile.parse(ENS / p.name)
        ent_base[p.stem], ent_ens[p.stem] = eb, ee
        if sb != se:
            cab_dif.append(p.stem)
        if [e.idx for e in eb] != [e.idx for e in ee]:
            nao_prev.append((p.stem, "lista de unidades diferente"))
            continue
        for a, b in zip(eb, ee):
            dif = sorted(k for k, v in vars(a).items() if v != vars(b).get(k))
            if dif:
                alter[(p.stem, a.idx)] = (dif, a, b)
    ok("arquivos: mesmas 269 cenas, cabeçalhos e lista de unidades iguais",
       len(ent_base) == 269 and set(p.name for p in ENS.glob("*.txt")) == set(p.name for p in BASE.glob("*.txt"))
       and not cab_dif and not nao_prev, f"cabeçalhos diferentes {cab_dif}; {nao_prev}")
    # 1. exatamente 2.567 receberam PT
    receberam = {k for k, (d, a, b) in alter.items() if not a.pt and b.pt}
    ok("1. exatamente 2.567 unidades receberam PT, e são as chaves da fonte", len(receberam) == 2567 and receberam == set(fonte),
       f"{len(receberam)}")
    campos_mud = Counter(tuple(d) for d, _, _ in alter.values())
    so_campos = all(set(d) <= {"pt", "st", "nt"} for d, _, _ in alter.values())
    ok("9a. nas cenas, só mudaram pt/st/nt das 2.567 (nenhuma outra unidade ou campo)", set(alter) == set(fonte) and so_campos,
       f"campos alterados {dict(campos_mud)}; fora da fonte {sorted(set(alter) - set(fonte))[:5]}")
    # 8a. PT gravado = fonte = cópia restaurada
    igual_fonte = [k for k in fonte if alter.get(k) and alter[k][2].pt == fonte[k]["pt"] == cop[k]
                   and sha(alter[k][2].pt) == fonte[k]["sha256_pt"]]
    ok("8a. PT gravado = fonte = cópia restaurada (SHA-256 por chave)", len(igual_fonte) == 2567, f"{len(igual_fonte)}")
    # 2. as 43 intactas
    intactas = [k for k in k43 if k not in alter]
    ok("2. as 43 integradas: unidade idêntica (todos os campos) à base da Fase 10", len(intactas) == 43, f"{len(intactas)}")

    # ---------- builds em memória: base × ensaio, 269 cenas
    linhas_res, protec, estrut_tsv = [], [], []
    erros_oraculo, estrut_err, cond_err, cond_base, nao_class = [], [], [], [], []
    fallback = Counter()
    st = Counter()
    for sc in rj.scene_names():
        jp = rj.obj(sc)
        if sc not in ent_base:
            continue
        ob_b, mp_b, n_b, rep_b = build(jp, ent_base[sc], nomes)
        ob_e, mp_e, n_e, rep_e = build(jp, ent_ens[sc], nomes)
        fallback["base"] += rep_b["fallback_jp"]
        fallback["ensaio"] += rep_e["fallback_jp"]
        e_or, _ = T9.conferir_emitido(jp, ob_e, mp_e, n_e)
        erros_oraculo += [(sc,) + x for x in e_or]
        oj, Bo, Eo = OF.parse_obj(jp), OF.parse_obj(ob_b), OF.parse_obj(ob_e)
        mpb, mpe = dict(mp_b), dict(mp_e)
        mpb[len(oj.blocks)], mpe[len(oj.blocks)] = n_b, n_e
        ins_e = [k for k in range(n_e) if k not in set(mp_e.values())]
        if not all(Eo.blocks[k].type == 100 and Eo.blocks[k].msg_id == 0xFFFF for k in ins_e):
            estrut_err.append((sc, "bloco inserido que não é continuação 100/FFFF"))
        st["blocos JP"] += len(oj.blocks)
        st["caixas de continuação (base)"] += n_b - len(oj.blocks)
        st["caixas de continuação (ensaio)"] += n_e - len(oj.blocks)
        ents = {e.idx: e for e in ent_ens[sc]}
        for i, b in enumerate(oj.blocks):
            rb, re_ = Bo.blocks[mpb[i]], Eo.blocks[mpe[i]]
            if re_.type != b.type:
                estrut_err.append((sc, i, "tipo"))
                continue
            k = (sc, i)
            if b.type == 1:          # condicional: o bloco controlado (i+1) e o seguinte não podem ter caixa inserida entre eles
                if mpe[i + 1] != mpe[i] + 1 or (i + 2 <= len(oj.blocks) and mpe[i + 2] != mpe[i + 1] + 1 and oj.blocks[i + 1].type in TXT):
                    (cond_base if (mpb[i + 1] != mpb[i] + 1 or mpb.get(i + 2, 0) != mpb[i + 1] + 1) else cond_err).append((sc, i))
            if b.type in TXT:
                ub = [Bo.blocks[j].raw for j in range(mpb[i], mpb[i + 1])]
                ue = [Eo.blocks[j].raw for j in range(mpe[i], mpe[i + 1])]
                if k in fonte:
                    e = ents[i]
                    textos = [Eo.blocks[j].text for j in range(mpe[i], mpe[i + 1])]
                    if b.type == 100:
                        spk = OF.split_speaker(b.text)[0]
                        loc = (nomes.get(spk) or spk) if spk else None
                        esper = [OF.join_speaker(loc, LB.join(ls)) for ls in construir.layout(e.pt, loc is not None)]
                        corpos = [OF.split_speaker(t)[1] if loc else t for t in textos]
                        lns = [ln for c in corpos for ln in c.split(LB)]
                        larg = max(construir.width(ln, loc is not None) for ln in lns)
                        acima = [ln for ln in lns if construir.width(ln, loc is not None) > 480]
                        cat_larg = ("≤ 480" if not acima else "ESCALA ｛N：｝ > 484: conferir na tela" if any(
                            "｛" in ln and construir.width(ln, loc is not None) > 484 for ln in acima) else
                            "481–484 (área segura do construtor)" if all(construir.width(ln, loc is not None) <= 484 for ln in acima)
                            else "ACIMA DE 484 SEM ESCALA")
                    else:
                        esper, corpos, loc = None, textos, None
                        larg = max(construir.width(ln, False) for c in corpos for ln in c.split(LB))
                        cat_larg = "título/aviso (sem caixa de fala)"
                    emit_ok = (textos == esper) if esper is not None else (len(textos) == 1 and palavras(textos[0]) == palavras(e.pt))
                    pal_ok = palavras(" ".join(corpos)) == palavras(e.pt)
                    pt_n, jp_n = re.sub(r"｛\d+：|｝", "", e.pt).strip(), re.sub(r"｛\d+：|｝", "", e.jp).lstrip("　 ")
                    reticencia = (pt_n.startswith(("...", "…")) and not jp_n.startswith(("…", "‥"))
                                  and k not in {("_FAYA_0009T", 127), ("_KIFK_0012A", 382)})
                    cod_jp = Counter(re.findall(r"｛\d+：", e.jp))
                    cod_ok = all(e.pt.count(c) >= n for c, n in cod_jp.items()) and e.pt.count("｛") == e.pt.count("｝") \
                        and all(c in e.pt for c in "①♪" if c in e.jp) and \
                        len(re.findall("【", e.jp)) == len(re.findall("【", e.pt))
                    tudo = all([emit_ok, pal_ok, not reticencia, cod_ok, e.pt == fonte[k]["pt"], cat_larg != "ACIMA DE 484 SEM ESCALA"])
                    linhas_res.append(dict(
                        cena=sc, idx=i, tipo=fonte[k]["tipo"], recebeu_pt="SIM", pt_igual_fonte="SIM" if e.pt == fonte[k]["pt"] else "NÃO",
                        sha256_pt=sha(e.pt), bloco_emitido=mpe[i], caixas=len(textos),
                        emitido_igual_ao_layout="SIM" if emit_ok else "NÃO", inicio_e_fim_preservados="SIM" if pal_ok else "NÃO",
                        sem_reticencia_de_resumo="SIM" if not reticencia else "NÃO", codigos_e_marcadores="OK" if cod_ok else "PROBLEMA",
                        maior_linha_u=larg, largura=cat_larg, aviso_de_caixa="", resultado="OK" if tudo else "PROBLEMA",
                        classificacao_editorial=fonte[k]["classificacao_editorial"], aprovacao_humana="NÃO REGISTRADA"))
                    st["unidades emitidas da fonte"] += 1
                else:
                    if ub != ue:
                        nao_class.append((sc, i, "texto fora da fonte mudou"))
                    if k in set(k43):
                        e = ents[i]
                        protec.append(dict(cena=sc, idx=i, n_patch7=p7[k]["n"] if k in p7 else "", restaurada="SIM" if k in p7 else "NÃO",
                                           unidade_identica_a_base="SIM" if k not in alter else "NÃO",
                                           pt_igual_copia_restaurada="SIM" if e.pt == cop[k] else "NÃO",
                                           sha256_pt=sha(e.pt), caixas_base_f10=len(ub), caixas_ensaio=len(ue),
                                           caixas_identicas="SIM" if ub == ue else "NÃO", bloco_base_f10=mpb[i], bloco_ensaio=mpe[i],
                                           resultado="OK" if (k not in alter and e.pt == cop[k] and ub == ue) else "PROBLEMA"))
                continue
            cps = campos_indice(b)
            if mascarar(rb.raw, cps) != mascarar(re_.raw, cps):
                nao_class.append((sc, i, f"bloco {b.type} mudou fora dos campos de índice"))
            if cps and rb.raw != re_.raw:
                for nome, off in cps:
                    vb, ve, vj = u32(rb.raw, off), u32(re_.raw, off), u32(b.raw, off)
                    if vb == ve:
                        continue
                    causa = "contagem recontada: caixa nova dentro da janela" if "contagem" in nome else \
                        "remapeamento: caixas novas antes do destino"
                    estrut_tsv.append(dict(cena=sc, tipo_linha="campo de índice", bloco_jp=i, bloco_base_f10=mpb[i], bloco_ensaio=mpe[i],
                                           tipo=b.type, campo=nome, valor_jp=vj, valor_base_f10=vb, valor_ensaio=ve,
                                           confere_oraculo="SIM" if not any(x[0] == sc and x[1] == i for x in [(sc,) + y for y in e_or]) else "NÃO",
                                           causa=causa))
            elif rb.raw != re_.raw:
                nao_class.append((sc, i, f"bloco {b.type} alterado"))
            st["blocos não-texto conferidos"] += 1
        # caixas de continuação novas (as que não existiam na base): por fala
        for i, b in enumerate(oj.blocks):
            if b.type == 100:
                nb, ne = mpb[i + 1] - mpb[i] - 1, mpe[i + 1] - mpe[i] - 1
                if ne != nb:
                    estrut_tsv.append(dict(cena=sc, tipo_linha="caixa de continuação nova", bloco_jp=i, bloco_base_f10=mpb[i],
                                           bloco_ensaio=mpe[i], tipo=100, campo="caixas da fala", valor_jp=1, valor_base_f10=nb + 1,
                                           valor_ensaio=ne + 1, confere_oraculo="—",
                                           causa="fala importada maior que uma caixa" if (sc, i) in fonte else "INESPERADO"))

    # avisos de caixa do importador
    av = {(r["cena"], int(r["idx"])): r["aviso"] for r in ler(F11 / "evidencias/ensaio_B_avisos_de_caixa.tsv")}
    for r in linhas_res:
        r["aviso_de_caixa"] = av.get((r["cena"], r["idx"]), "")[:160]

    ok("3. as 7 restauradas: unidade, texto e caixas (incluindo as de continuação) idênticos à Fase 10",
       all(r["resultado"] == "OK" for r in protec if r["restaurada"] == "SIM") and sum(r["restaurada"] == "SIM" for r in protec) == 7,
       f"{[(r['cena'], r['idx'], r['caixas_ensaio']) for r in protec if r['restaurada'] == 'SIM']}")
    ok("2b. as 43: caixas emitidas idênticas às da Fase 10 e PT = cópia restaurada",
       len(protec) == 43 and all(r["resultado"] == "OK" for r in protec), f"{sum(r['resultado'] == 'OK' for r in protec)}/43")
    ok("4. nenhum texto virou resumo com reticências (regra anti-truncamento)", all(r["sem_reticencia_de_resumo"] == "SIM" for r in linhas_res))
    ok("5. códigos ｛N：｝, ①, ♪ e 【】 corretos em relação ao JP", all(r["codigos_e_marcadores"] == "OK" for r in linhas_res))
    ok("6. nenhuma unidade perdeu começo ou fim (palavras emitidas = palavras da fonte)",
       all(r["inicio_e_fim_preservados"] == "SIM" for r in linhas_res))
    ok("8b. emitido = layout da fonte em todas as 2.567", len(linhas_res) == 2567 and all(r["emitido_igual_ao_layout"] == "SIM" for r in linhas_res),
       f"{sum(r['emitido_igual_ao_layout'] == 'SIM' for r in linhas_res)}/{len(linhas_res)}")
    ok("8c. sem fallback para japonês no ensaio (todas as unidades de texto com PT)", fallback["ensaio"] == 0,
       f"base F10 {fallback['base']}, ensaio {fallback['ensaio']}")
    ok("7a. oráculo: todos os 702, 1400 e opções dos 1301 coerentes (destino e contagem)", not erros_oraculo, f"{erros_oraculo[:5]}")
    ok("7b. estrutura: sequência JP, tipos e blocos especiais preservados; inseridos só continuações", not estrut_err, f"{estrut_err[:5]}")
    ok("7c. condicionais: nenhuma caixa nova entre a condicional e o bloco que ela controla", not cond_err,
       f"novos {cond_err}; já existentes na base {cond_base}")
    ok("9b. nenhuma alteração fora dos textos da fonte e dos campos de índice", not nao_class, f"{nao_class[:5]}")
    cl = Counter(r["largura"] for r in linhas_res)
    ok("largura: nenhuma linha sem escala acima de 484 u (limites do construtor: 480; área segura 484)",
       cl["ACIMA DE 484 SEM ESCALA"] == 0, f"{dict(cl)}; com escala acima de 484 (conferir na tela): "
       f"{[(r['cena'], r['idx'], r['maior_linha_u']) for r in linhas_res if r['largura'].startswith('ESCALA')]}")

    estr = Counter((r["tipo_linha"], r["causa"]) for r in estrut_tsv)
    cenas_rec = sorted({r["cena"] for r in estrut_tsv if r["tipo"] in (1301, 1400)})
    log(f"estatística: {dict(st)}")
    log(f"alterações estruturais: {len(estrut_tsv)} linhas; {dict(estr)}")
    log(f"cenas com campo de Record (1301) ou réplica (1400) remapeado: {len(cenas_rec)} {cenas_rec}")

    gravar(F11 / "RESULTADO_ENSAIO.tsv", linhas_res)
    gravar(F11 / "PROTECAO_43_E_7.tsv", protec)
    gravar(F11 / "ALTERACOES_ESTRUTURAIS.tsv", estrut_tsv if estrut_tsv else [dict(cena="", tipo_linha="nenhuma")])
    res = dict(resultado=all(v["ok"] for v in R.values()), verificacoes=R, estatistica=dict(st), estrutural=
               {f"{a} | {b}": n for (a, b), n in estr.items()}, cenas_com_record_ou_replica_remapeado=cenas_rec,
               condicionais_ja_na_base=cond_base)
    log("RESULTADO: " + ("OK" if res["resultado"] else "DIVERGÊNCIA"))
    (F11 / "evidencias/verificacao_ensaio.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    (F11 / "evidencias/verificacao_ensaio.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    sys.exit(0 if res["resultado"] else 1)


if __name__ == "__main__":
    main()
