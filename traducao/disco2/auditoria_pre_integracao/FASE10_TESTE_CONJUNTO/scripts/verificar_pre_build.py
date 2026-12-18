#!/usr/bin/env python3
"""Fase 10 — verificação ANTES do build da ISO conjunta (somente leitura; tudo em memória).

Variantes construídas em memória para as 269 cenas do Disco 2 (mesma configuração da V4: --base-jp => SEM_INGLES):
  V4  = construtor oficial + cenas oficiais           (tem de ser byte a byte o OBJ da ISO V4)
  R   = construtor experimental (Fase 9) + cenas oficiais
  T   = construtor oficial + cenas com as 7 falas restauradas (cópias da sandbox)
  RT  = construtor experimental + cenas restauradas   (= o que vai para a ISO de teste)
Saídas (../): DIFERENCAS_BUILD.tsv e evidencias/verificacao_pre_build.json/.txt
"""
import csv
import hashlib
import importlib.util
import json
import struct
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
F10 = Path(__file__).resolve().parents[1]
SANDBOX = ROOT / "build/fase10/raiz"
P7 = ROOT / "traducao/disco2/auditoria_pre_integracao/PATCH_RESTAURACAO_7_09NOV"
F9T = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE9_PATCH_RECORD_EXPERIMENTAL/testes"
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(F9T))
import isofs  # noqa: E402
import construir  # noqa: E402
import tradfile  # noqa: E402
import oreimo_script as OF  # noqa: E402
import teste_records_1301_exp as T9  # noqa: E402  (oráculo da Fase 9; carrega o módulo experimental)

EX = T9.EX
u32 = T9.u32
V4ISO = ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"
CONS = ROOT / "traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv"
saida_txt = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    saida_txt.append(s)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def construir_cena(M, jp, ent, nomes):
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    out, mp, n = T9.build_capturando(M, jp, ent, nomes, True)
    blocos = T9._capt["blocos"]
    return out, mp, n, blocos


def main():
    res = {}
    rj = OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    rv = OF.ResDat(isofs.read_file(str(V4ISO), "/PSP_GAME/INSDIR/RES.DAT"))
    nomes = construir.load_names(disco="2")
    tab7 = list(csv.DictReader(open(P7 / "PATCH_RESTAURACAO_7.tsv", encoding="utf-8"), delimiter="\t"))
    sha7 = {r["cena"]: r for r in csv.DictReader(open(P7 / "SHA256_CENAS_ANTES_DEPOIS.tsv", encoding="utf-8"), delimiter="\t")}
    chaves7 = {(r["cena"], int(r["idx"])): r for r in tab7}

    # ---- 1. arquivos de cena: oficial x sandbox
    of_dir, sb_dir = ROOT / "traducao/disco2/cenas", SANDBOX / "traducao/disco2/cenas"
    difs_arq = sorted(p.name for p in of_dir.glob("*.txt") if p.read_bytes() != (sb_dir / p.name).read_bytes())
    extra = sorted({p.name for p in sb_dir.glob("*.txt")} ^ {p.name for p in of_dir.glob("*.txt")})
    hashes_ok = all(sha(sb_dir / f"{c}.txt") == r["sha256_depois_do_patch"] and sha(of_dir / f"{c}.txt") == r["sha256_oficial_esperado_antes"]
                    for c, r in sha7.items())
    log(f"1. arquivos de cena diferentes (oficial × sandbox): {len(difs_arq)} {difs_arq}; arquivos a mais/a menos: {extra}; "
        f"hashes antes/depois do patch conferem: {hashes_ok}")
    unid_tot, unid_dif, campos_dif = 0, [], Counter()
    for p in sorted(of_dir.glob("*.txt")):
        so, eo = tradfile.parse(p)
        ss, es = tradfile.parse(sb_dir / p.name)
        if len(eo) != len(es) or so != ss:
            unid_dif.append((p.stem, "ESTRUTURA"))
            continue
        lo, ls = p.read_text(encoding="utf-8").split("\n"), (sb_dir / p.name).read_text(encoding="utf-8").split("\n")
        if len(lo) != len(ls):
            unid_dif.append((p.stem, "Nº DE LINHAS"))
        for a, b in zip(eo, es):
            unid_tot += 1
            ca = {k: v for k, v in vars(a).items()}
            cb = {k: v for k, v in vars(b).items()}
            dif = [k for k in ca if ca[k] != cb.get(k)]
            if dif:
                unid_dif.append((p.stem, a.idx, dif))
                for k in dif:
                    campos_dif[k] += 1
    so_pt = all(d[2] == ["pt"] for d in unid_dif if len(d) == 3)
    k_dif = {(d[0], d[1]) for d in unid_dif if len(d) == 3}
    log(f"   unidades comparadas: {unid_tot}; alteradas: {len(unid_dif)} (campos {dict(campos_dif)}); só o PT: {so_pt}; "
        f"= as 7 do patch: {k_dif == set(chaves7)}")
    res["arquivos"] = dict(diferentes=difs_arq, unidades=unid_tot, alteradas=[list(map(str, d)) for d in unid_dif], so_pt=so_pt,
                           iguais_patch=k_dif == set(chaves7), hashes_patch=hashes_ok)

    # ---- 2. consolidado (2.610): PT das cenas oficial × sandbox
    cons = list(csv.DictReader(open(CONS, encoding="utf-8"), delimiter="\t"))
    pt_of, pt_sb = {}, {}
    for p in of_dir.glob("*.txt"):
        for e in tradfile.parse(p)[1]:
            pt_of[(p.stem, e.idx)] = e.pt
        for e in tradfile.parse(sb_dir / p.name)[1]:
            pt_sb[(p.stem, e.idx)] = e.pt
    kc = [(r["cena"], int(r["idx"])) for r in cons]
    mud = [k for k in kc if pt_of.get(k) != pt_sb.get(k)]
    log(f"2. consolidado: {len(kc)} chaves; PT alterado na sandbox: {len(mud)} {sorted(mud)}; idênticas: {len(kc) - len(mud)}; "
        f"as alteradas são as 7 do patch: {set(mud) == set(chaves7)}; consolidado sha256 {sha(CONS)[:16]}…")
    res["consolidado"] = dict(chaves=len(kc), alteradas=sorted(mud), identicas=len(kc) - len(mud))

    # ---- 3. builds em memória (4 variantes) + oráculo + estrutura
    def entradas(cena, restaurada):
        base = sb_dir if (restaurada and cena in sha7) else of_dir
        arq = base / f"{cena}.txt"
        return tradfile.parse(arq)[1] if arq.exists() else None

    linhas_tsv = []
    st = Counter()
    err_or = {"V4": [], "R": [], "T": [], "RT": []}
    estrut = []
    continuidade = []
    for sc in rj.scene_names():
        jp, v4 = rj.obj(sc), rv.obj(sc)
        ent_o, ent_r = entradas(sc, False), entradas(sc, True)
        if ent_o is None:
            st["cenas sem arquivo"] += 1
            if jp != v4:
                estrut.append((sc, "sem arquivo e V4 ≠ JP"))
            continue
        var = {}
        for nome, M, ent in (("V4", OF, ent_o), ("R", EX, ent_o), ("T", OF, ent_r), ("RT", EX, ent_r)):
            var[nome] = construir_cena(M, jp, ent, nomes)
        if var["V4"][0] != v4:
            estrut.append((sc, "V4 em memória ≠ ISO V4"))
        st["V4 em memória = ISO V4"] += var["V4"][0] == v4
        for nome, (ob, mp, n, bl) in var.items():
            e, _ = T9.conferir_emitido(jp, ob, mp, n)
            err_or[nome] += [(sc,) + x for x in e]
        # estrutura RT: sequência JP preservada; blocos não-texto e não-índice idênticos ao JP; extras só continuações 100/FFFF
        ob, mp, n, bl = var["RT"]
        oj, orr = OF.parse_obj(jp), OF.parse_obj(ob)
        extras = [k for k, b in enumerate(bl) if b.orig_index is None]
        if not all(orr.blocks[k].type == 100 and orr.blocks[k].msg_id == 0xFFFF for k in extras):
            estrut.append((sc, "bloco inserido que não é continuação 100/FFFF"))
        for i, b in enumerate(oj.blocks):
            r = orr.blocks[mp[i]]
            if r.type != b.type:
                estrut.append((sc, i, "tipo"))
            elif b.type not in OF.TEXT_LAYOUT and b.type not in (702, 1301, 1400) and r.raw != b.raw:
                estrut.append((sc, i, "bloco especial alterado", b.type))
        st["blocos especiais conferidos"] += sum(1 for b in oj.blocks if b.type not in OF.TEXT_LAYOUT)
        # diferenças V4 -> RT
        ov = OF.parse_obj(v4)
        mp4 = var["V4"][1]
        mp4n = dict(mp4); mp4n[len(oj.blocks)] = var["V4"][2]  # noqa: E702
        mprt = dict(mp); mprt[len(oj.blocks)] = n  # noqa: E702
        ins_v4 = {k for k, b in enumerate(var["V4"][3]) if b.orig_index is None}
        ins_rt = set(extras)
        if ob == v4:
            continue
        st["cenas que mudam (V4 → RT)"] += 1
        for i, b in enumerate(oj.blocks):
            a_, c_ = ov.blocks[mp4n[i]], orr.blocks[mprt[i]]
            if a_.raw == c_.raw:
                continue
            if b.type in (100, 104, 700, 302):
                causa = f"texto restaurado (#{chaves7[(sc, i)]['n']})" if (sc, i) in chaves7 else "TEXTO ALTERADO NÃO PREVISTO"
                linhas_tsv.append(dict(cena=sc, bloco_jp=i, bloco_v4=mp4n[i], bloco_rt=mprt[i], tipo=b.type, campo="texto",
                                       v4=a_.text, rt=c_.text, causa=causa))
                continue
            campos = []
            if b.type == 702:
                campos = [("destino +6", 6)]
            elif b.type == 1400:
                campos = [("+14", 14), ("+18", 18)]
            elif b.type == 1301:
                for k in range(u32(b.raw, 6)):
                    campos += [(f"opção {k + 1} destino +{14 + 12 * k}", 14 + 12 * k), (f"opção {k + 1} contagem +{18 + 12 * k}", 18 + 12 * k)]
            alterado = False
            for nomec, off in campos:
                va, vc = u32(a_.raw, off), u32(c_.raw, off)
                if va == vc:
                    continue
                alterado = True
                vj = u32(b.raw, off)
                rec_fix = var["R"][0] != v4 and b.type == 1301 and \
                    u32(OF.parse_obj(var["R"][0]).blocks[var["R"][1][i]].raw, off) != va
                if rec_fix and u32(OF.parse_obj(var["T"][0]).blocks[var["T"][1][i]].raw, off) == va:
                    causa = "correção do Record (construtor experimental)"
                elif "destino" in nomec or b.type != 1301:
                    causa = "remapeamento por caixa de continuação recriada"
                else:
                    causa = "contagem recontada por caixa de continuação recriada na janela"
                linhas_tsv.append(dict(cena=sc, bloco_jp=i, bloco_v4=mp4n[i], bloco_rt=mprt[i], tipo=b.type, campo=nomec,
                                       v4=va, rt=vc, causa=f"{causa} (JP {vj})"))
            if not alterado:
                linhas_tsv.append(dict(cena=sc, bloco_jp=i, bloco_v4=mp4n[i], bloco_rt=mprt[i], tipo=b.type, campo="?",
                                       v4=a_.raw.hex(), rt=c_.raw.hex(), causa="DIFERENÇA NÃO CLASSIFICADA"))
        for k in sorted(ins_rt):
            pai = max(j for j, b in enumerate(bl[:k]) if b.orig_index is not None)
            pai_jp = bl[pai].orig_index
            if k - (len([x for x in ins_rt if x < k])) in [x - len([y for y in ins_v4 if y < x]) for x in ins_v4] and False:
                pass
        n_v4, n_rt = len(ins_v4), len(ins_rt)
        if n_rt != n_v4:
            for k in sorted(ins_rt):
                pai_jp = next(bl[j].orig_index for j in range(k, -1, -1) if bl[j].orig_index is not None)
                if (sc, pai_jp) in chaves7:
                    linhas_tsv.append(dict(cena=sc, bloco_jp=f"(continuação de {pai_jp})", bloco_v4="—", bloco_rt=k, tipo=100,
                                           campo="caixa de continuação", v4="", rt=orr.blocks[k].text,
                                           causa=f"caixa recriada (#{chaves7[(sc, pai_jp)]['n']})"))
        # continuidade das caixas das 7 falas
        for (c7, i7), r7 in chaves7.items():
            if c7 != sc:
                continue
            ini = mprt[i7]
            fim = mprt[i7 + 1]
            caixas = [orr.blocks[k].text for k in range(ini, fim) if orr.blocks[k].type == 100]
            spk = OF.split_speaker(oj.blocks[i7].text)[0]
            locutor = nomes.get(spk) if spk else None
            pt = next(e.pt for e in ent_r if e.idx == i7)
            esperado = [OF.join_speaker(locutor, construir.LINE_BREAK.join(ls)) for ls in construir.layout(pt, locutor is not None)]
            corpos = [OF.split_speaker(t)[1] if locutor else t for t in caixas]
            linhas = [ln for c in corpos for ln in c.split(construir.LINE_BREAK)]
            larg = max(construir.width(ln, locutor is not None) for ln in linhas)
            continuidade.append(dict(n=r7["n"], cena=sc, idx=i7, bloco_rt=ini, caixas=len(caixas), caixas_previstas=r7["caixas"],
                                     igual_ao_layout=caixas == esperado, linhas_por_caixa=[len(c.split(construir.LINE_BREAK)) for c in corpos],
                                     maior_linha=larg, texto_v4=OF.split_speaker(ov.blocks[mp4n[i7]].text)[1] if locutor else ov.blocks[mp4n[i7]].text,
                                     texto_rt=" | ".join(caixas), pt=pt, v4_e_trecho=None))
    log(f"3. builds em memória: {dict(st)}")
    for nome, e in err_or.items():
        log(f"   oráculo (702/1400/todas as opções do 1301) — {nome}: {len(e)} inconsistências {e}")
    log(f"   estrutura RT (sequência JP, blocos especiais/variáveis/condições/comandos idênticos, extras só continuações): "
        f"{'OK' if not estrut else estrut}")
    causas = Counter(l["causa"].split(" (")[0] for l in linhas_tsv)
    log(f"4. diferenças V4 → RT: {len(linhas_tsv)} linhas; por causa: {dict(causas)}")
    for l in linhas_tsv:
        log(f"   {l['cena']} JP@{l['bloco_jp']} V4@{l['bloco_v4']} RT@{l['bloco_rt']} t{l['tipo']} {l['campo']}: "
            f"{str(l['v4'])[:45]!r} → {str(l['rt'])[:45]!r} | {l['causa']}")
    log("5. continuidade das 7 falas no OBJ RT:")
    for c in continuidade:
        log(f"   #{c['n']} {c['cena']}@{c['idx']} (RT@{c['bloco_rt']}): {c['caixas']} caixa(s) (previsto {c['caixas_previstas']}); "
            f"= layout do construtor: {c['igual_ao_layout']}; linhas/caixa {c['linhas_por_caixa']}; maior linha {c['maior_linha']}u")
    nao_prev = [l for l in linhas_tsv if "NÃO" in l["causa"]]
    res.update(estatistica=dict(st), oraculo={k: v for k, v in err_or.items()}, estrutura=estrut, diferencas=linhas_tsv,
               continuidade=continuidade, nao_previstas=nao_prev)
    cab = ["cena", "bloco_jp", "bloco_v4", "bloco_rt", "tipo", "campo", "v4", "rt", "causa"]
    (F10 / "DIFERENCAS_BUILD.tsv").write_text("\t".join(cab) + "\n" + "".join(
        "\t".join(str(l[c]).replace("\t", " ").replace("\n", " ") for c in cab) + "\n" for l in linhas_tsv), encoding="utf-8")
    (F10 / "evidencias" / "verificacao_pre_build.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    (F10 / "evidencias" / "verificacao_pre_build.txt").write_text("\n".join(saida_txt) + "\n", encoding="utf-8")
    ok = (difs_arq and so_pt and k_dif == set(chaves7) and hashes_ok and set(mud) == set(chaves7) and not err_or["RT"]
          and not estrut and not nao_prev and all(c["igual_ao_layout"] for c in continuidade))
    log(f"\nRESULTADO PRÉ-BUILD: {'OK' if ok else 'PROBLEMA'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
