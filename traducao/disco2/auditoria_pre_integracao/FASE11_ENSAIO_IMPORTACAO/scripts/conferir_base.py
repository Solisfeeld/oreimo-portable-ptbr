#!/usr/bin/env python3
"""Fase 11, etapa 1: confere a base do ensaio chave a chave (somente leitura).

Fontes:
  consolidado  RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv (SHA-256 registrado na sua VERIFICACAO.json)
  43           INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv
  7            PATCH_RESTAURACAO_7_09NOV/PATCH_RESTAURACAO_7.tsv (texto completo) e cenas_restauradas/
  base F10     build/fase10/raiz/traducao/disco2/cenas (cenas da ISO conjunta da Fase 10), conferida contra
               FASE10_TESTE_CONJUNTO/evidencias/entradas_build.tsv
  oficial      traducao/disco2/cenas
  JP original  build/extraido/disco2_jp/RES.DAT (texto do bloco idx, sem nome e sem 「」)
Saída: evidencias/conferencia_base.json e .txt; sai 1 se houver divergência.
"""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import oreimo_script as osc  # noqa: E402

AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F11 = Path(__file__).resolve().parents[1]
COPIA = AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv"
L43 = AP / "INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv"
P7 = AP / "PATCH_RESTAURACAO_7_09NOV/PATCH_RESTAURACAO_7.tsv"
BASE = ROOT / "build/fase10/raiz/traducao/disco2/cenas"
OFIC = ROOT / "traducao/disco2/cenas"
ENTR = AP / "FASE10_TESTE_CONJUNTO/evidencias/entradas_build.tsv"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ler_tsv(p):
    return list(csv.DictReader(Path(p).read_text(encoding="utf-8").lstrip("﻿").splitlines(), delimiter="\t",
                               quoting=csv.QUOTE_NONE))


def cenas(d):
    out = {}
    for p in sorted(Path(d).glob("*.txt")):
        out[p.stem] = {e.idx: e for e in tradfile.parse(p)[1]}
    return out


def main():
    R, log = {}, []

    def ok(nome, cond, det=""):
        R[nome] = {"ok": bool(cond), "detalhe": det}
        log.append(f"{'OK   ' if cond else 'FALHA'} {nome}" + (f" — {det}" if det else ""))

    # consolidado
    ver = json.loads((COPIA.parent / "COPIA_RESTAURADA_2610_VERIFICACAO.json").read_text(encoding="utf-8"))
    sha_cop = sha(COPIA)
    reg = json.dumps(ver)
    ok("consolidado: SHA-256 = o registrado na verificação da recuperação", sha_cop in reg, sha_cop)
    cop = ler_tsv(COPIA)
    chaves = [(r["cena"], int(r["idx"])) for r in cop]
    dup = [k for k, n in Counter(chaves).items() if n > 1]
    ok("consolidado: 2.610 linhas, sem chave duplicada", len(cop) == 2610 and not dup, f"{len(cop)} linhas; duplicadas {dup}")
    vazias = [k for k, r in zip(chaves, cop) if not r["pt-br"].strip()]
    ok("consolidado: nenhum PT vazio", not vazias, f"{len(vazias)}")

    # base F10 = registrada na Fase 10; oficial = base exceto as 6 cenas do patch
    entr = {r["caminho_na_raiz_isolada"]: r for r in ler_tsv(ENTR)}
    base_files = sorted(BASE.glob("*.txt"))
    dif_reg = [p.name for p in base_files if sha(p) != entr[f"traducao/disco2/cenas/{p.name}"]["sha256"]]
    ok("base F10: cada cena = hash registrado no build da Fase 10", not dif_reg and len(base_files) == len(
        [k for k in entr if k.startswith("traducao/disco2/cenas/")]), f"{len(base_files)} cenas; diferentes {dif_reg}")
    dif_of = sorted(p.stem for p in base_files if sha(p) != sha(OFIC / p.name))
    ok("base F10 × oficial: só as 6 cenas do patch das 7 diferem", dif_of == sorted(
        ["_GSEN_0003A", "_GSEN_0013T", "_GSEN_0022A", "_GSEN_0023A", "_GSEN_0025A", "_GSEN_0027E"]), f"{dif_of}")

    B = cenas(BASE)
    O = cenas(OFIC)
    rj = osc.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")

    # chaves do consolidado existem nas cenas; JP = cena = OBJ JP original
    aus, jp_cena, jp_obj = [], [], []
    objs = {}
    for k, r in zip(chaves, cop):
        c, i = k
        e = B.get(c, {}).get(i)
        if e is None:
            aus.append(k)
            continue
        if e.jp != r["jp"]:
            jp_cena.append(k)
        if c not in objs:
            objs[c] = osc.parse_obj(rj.obj(c)).blocks
        b = objs[c][i]
        body = osc.split_speaker(b.text)[1] if b.type == 100 else b.text
        if body != r["jp"]:
            jp_obj.append(k)
    ok("consolidado: todas as chaves existem nas cenas (nenhuma ausente)", not aus, f"{aus[:5]}")
    ok("consolidado: JP = JP do arquivo de cena (nenhuma chave deslocada)", not jp_cena, f"{jp_cena[:5]}")
    ok("consolidado: JP = texto do bloco no OBJ JP original", not jp_obj, f"{jp_obj[:5]}")

    # 43
    k43 = [(r["cena"], int(r["idx"])) for r in ler_tsv(L43)]
    ok("43: 43 chaves distintas, todas no consolidado", len(set(k43)) == 43 and set(k43) <= set(chaves), f"{len(set(k43))}")
    com_pt_base = {k for k in chaves if B[k[0]][k[1]].pt}
    ok("43: são exatamente as chaves do consolidado com PT na base F10", com_pt_base == set(k43),
       f"com PT {len(com_pt_base)}; fora das 43 {sorted(com_pt_base - set(k43))[:5]}")
    com_pt_of = {k for k in chaves if O[k[0]][k[1]].pt}
    ok("43: idem no oficial", com_pt_of == set(k43), f"{len(com_pt_of)}")

    # 7
    p7 = ler_tsv(P7)
    k7 = [(r["cena"], int(r["idx"])) for r in p7]
    ok("7: chaves distintas e todas dentro das 43", len(set(k7)) == 7 and set(k7) <= set(k43), f"{k7}")
    comp = [k for k, r in zip(k7, p7) if B[k[0]][k[1]].pt != r["pt_depois (restaurado)"]]
    ok("7: na base F10, PT = texto completo restaurado", not comp, f"{comp}")
    trunc = [k for k, r in zip(k7, p7) if O[k[0]][k[1]].pt != r["pt_antes (cena oficial / ISO V4)"]]
    ok("7: no oficial, PT = o texto truncado (patch ainda não aplicado)", not trunc, f"{trunc}")
    cop_d = {k: r for k, r in zip(chaves, cop)}
    dif7 = [k for k, r in zip(k7, p7) if cop_d[k]["pt-br"] != r["pt_depois (restaurado)"]]
    ok("7: consolidado (cópia restaurada) = texto completo", not dif7, f"{dif7}")

    # 43 na base F10 = consolidado (cópia restaurada)
    d43 = [k for k in k43 if B[k[0]][k[1]].pt != cop_d[k]["pt-br"]]
    ok("43: PT da base F10 = PT da cópia restaurada", not d43, f"{d43}")

    # 2.567
    k2567 = [k for k in chaves if not B[k[0]][k[1]].pt]
    ok("2.567: chaves do consolidado sem PT na base F10", len(k2567) == 2567, f"{len(k2567)}")
    sem_pt_cena = {(c, i) for c, d in B.items() for i, e in d.items() if not e.pt}
    extra = sorted(sem_pt_cena - set(k2567))
    ok("2.567 = todas as unidades sem PT nas cenas (nenhuma unidade sem PT fora do consolidado)", not extra and
       sem_pt_cena == set(k2567), f"sem PT nas cenas: {len(sem_pt_cena)}; fora do consolidado: {extra[:5]}")
    ok("partição: 43 + 2.567 = 2.610, sem sobreposição", len(set(k43) | set(k2567)) == 2610 and not (set(k43) & set(k2567)))

    res = {"resultado": all(v["ok"] for v in R.values()), "verificacoes": R, "sha256_copia_restaurada": sha_cop,
           "k43": k43, "k7": k7, "n2567": len(k2567)}
    (F11 / "evidencias/conferencia_base.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    log.append("RESULTADO: " + ("OK" if res["resultado"] else "DIVERGÊNCIA"))
    (F11 / "evidencias/conferencia_base.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))
    sys.exit(0 if res["resultado"] else 1)


if __name__ == "__main__":
    main()
