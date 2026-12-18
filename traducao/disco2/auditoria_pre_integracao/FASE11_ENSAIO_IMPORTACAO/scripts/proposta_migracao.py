#!/usr/bin/env python3
"""Fase 11, etapa 5: proposta de migração das planilhas de controle (NADA é aplicado ao projeto oficial).

Problema: o motivo de reserva de cada unidade ("depende de tradução humana: …") hoje só existe em humana/pendentes.tsv
(reservadas.tsv está no formato CAMPOS_RES, sem a coluna motivo). `exportar` regenera pendentes.tsv só com as unidades
ainda sem PT; depois de uma importação, essas unidades deixam de existir e o motivo se perderia.

Proposta: devolver o motivo a reservadas.tsv no formato que a ferramenta já lê (CAMPOS_RES_ANTIGO, com `motivo`), e
arquivar, sem perda, todos os campos manuais de pendentes.tsv. Este script:
  1. lê o pendentes.tsv e o reservadas.tsv oficiais (somente leitura) e classifica cada campo e cada observação;
  2. grava em PROPOSTA_MIGRACAO/: reservadas_com_motivo_PROPOSTA.tsv, pendentes_registro_manual.tsv, COMPARACAO_CAMPOS.tsv;
  3. demonstra na raiz isolada (build/fase11/raiz), com as cenas do ensaio: (a) `exportar` regenera um pendentes.tsv vazio
     (perda dos motivos, se nada for feito); (b) com o reservadas.tsv proposto, a própria ferramenta recupera os motivos.
"""
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
SB = ROOT / "build/fase11/raiz"
F11 = Path(__file__).resolve().parents[1]
OUT = F11 / "PROPOSTA_MIGRACAO"
PEND = ROOT / "traducao/disco2/humana/pendentes.tsv"
RES = ROOT / "traducao/disco2/humana/reservadas.tsv"
PREF = "depende de tradução humana"
AUTO = ("depende de tradução humana", "EN ", "o EN ", "o mesmo EN", "locutor sem nome PT")
CAMPOS_RES_ANTIGO = ["cena", "idx", "motivo", "tipo", "falante", "ouvinte", "jp", "en", "es", "contexto"]
CALCULADOS = ["tipo", "locutor_jp", "locutor_pt", "genero_locutor", "destinatario", "genero_destinatario",
              "evidencia_destinatario", "relacao", "personagens_cena", "situacao_cena", "forma_enunciado",
              "notas_linguisticas", "jp", "en", "alinhamento_en", "es", "alinhamento_es", "contexto_antes",
              "contexto_depois", "codigos"]


def ler_puro(p):
    return list(csv.DictReader(Path(p).read_text(encoding="utf-8").lstrip("﻿").splitlines(), delimiter="\t",
                               quoting=csv.QUOTE_NONE))


def gravar(p, campos, linhas):
    with open(p, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE,
                           quotechar=None, escapechar=None, extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)


def obs_decodificada(obs):
    """Como humana_disco2._motivos_historicos: célula salva por planilha com aspas de CSV ("…""…") é decodificada."""
    obs = obs or ""
    if len(obs) > 1 and obs[0] == obs[-1] == '"':
        obs = next(csv.reader([obs], delimiter="\t"))[0]
    return obs


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    OUT.mkdir(exist_ok=True)
    sha_ini = {str(p): sha(p) for p in (PEND, RES)}
    pend = ler_puro(PEND)
    res_txt = RES.read_text(encoding="utf-8").lstrip("﻿").splitlines()
    cab_res = res_txt[0].split("\t")
    res = ler_puro(RES)
    assert [[r["cena"], r["idx"]] for r in res] == [ln.split("\t")[:2] for ln in res_txt[1:] if ln], "reservadas: leitura instável"
    kp = {(r["cena"], r["idx"]): r for r in pend}
    assert len(kp) == len(pend) == len(res) and set(kp) == {(r["cena"], r["idx"]) for r in res}

    tipos_obs, manual, linhas_reg, linhas_res = Counter(), [], [], []
    for r in pend:
        itens = [x for x in obs_decodificada(r["observacoes"]).split("; ") if x]
        motivo = [x.split(": ", 1)[1] if ": " in x else "" for x in itens if x.startswith(PREF)]
        auto = [x for x in itens if x.startswith(AUTO) and not x.startswith(PREF)]
        man = [x for x in itens if not x.startswith(AUTO)]
        tipos_obs["motivo de reserva"] += len(motivo)
        tipos_obs["nota automática (recalculada)"] += len(auto)
        tipos_obs["nota manual"] += len(man)
        if man:
            manual.append((r["cena"], r["idx"], man))
        linhas_reg.append(dict(cena=r["cena"], idx=r["idx"], estado=r["estado"], pt=r["pt"], motivo=motivo[0] if motivo else "",
                               notas_manuais="; ".join(man), notas_automaticas="; ".join(auto), observacoes_integrais=r["observacoes"]))
    for r in res:
        p = kp[(r["cena"], r["idx"])]
        mot = next((x.split(": ", 1)[1] for x in obs_decodificada(p["observacoes"]).split("; ") if x.startswith(PREF + ": ")), "")
        linhas_res.append(dict(r, motivo=mot))
    gravar(OUT / "reservadas_com_motivo_PROPOSTA.tsv", CAMPOS_RES_ANTIGO, linhas_res)
    gravar(OUT / "pendentes_registro_manual.tsv", list(linhas_reg[0].keys()), linhas_reg)
    # conferência da proposta: mesmas chaves e ordem; todas as outras células idênticas ao reservadas.tsv oficial
    prop = ler_puro(OUT / "reservadas_com_motivo_PROPOSTA.tsv")
    iguais = all(all(a[c] == b[c] for c in cab_res) for a, b in zip(res, prop)) and len(prop) == len(res)
    com_motivo = sum(1 for r in prop if r["motivo"])
    # comparação de campos
    comp = [dict(campo=c, origem="calculado por humana_disco2.linha() a partir das cenas e de humana/*.tsv",
                 na_regeneracao="recalculado; nada a preservar", valores_distintos=len({r[c] for r in pend})) for c in CALCULADOS]
    comp += [dict(campo="cena, idx", origem="chave", na_regeneracao="a linha SOME quando a unidade passa a ter PT na cena",
                  valores_distintos=len(pend)),
             dict(campo="pt", origem="manual (tradução provisória)", na_regeneracao="lido da planilha de revisão",
                  valores_distintos=len({r["pt"] for r in pend})),
             dict(campo="estado", origem="manual/derivado", na_regeneracao="recalculado", valores_distintos=len({r["estado"] for r in pend})),
             dict(campo="observacoes: motivo de reserva", origem="registro histórico (única cópia no projeto)",
                  na_regeneracao="PERDIDO para as unidades que ganharem PT (proposta: coluna motivo em reservadas.tsv)",
                  valores_distintos=len({x["motivo"] for x in linhas_reg})),
             dict(campo="observacoes: notas manuais", origem="manual", na_regeneracao="PERDIDAS para as unidades que ganharem PT "
                  "(proposta: pendentes_registro_manual.tsv)", valores_distintos=len(manual)),
             dict(campo="observacoes: notas automáticas", origem="calculadas", na_regeneracao="recalculadas",
                  valores_distintos=tipos_obs["nota automática (recalculada)"])]
    gravar(OUT / "COMPARACAO_CAMPOS.tsv", list(comp[0].keys()), comp)

    # demonstração na raiz isolada (cenas do ensaio)
    env = dict(os.environ, OREIMO_CENAS_D2=str(SB / "traducao/disco2/cenas"))
    sb_pend, sb_res = SB / "traducao/disco2/humana/pendentes.tsv", SB / "traducao/disco2/humana/reservadas.tsv"
    assert sha(sb_pend) == sha(PEND) and sha(sb_res) == sha(RES), "a cópia isolada das planilhas difere da oficial"
    r = subprocess.run([sys.executable, str(SB / "ferramentas/humana_disco2.py"), "exportar"], capture_output=True, text=True,
                       env=env, cwd=SB)
    regen = ler_puro(sb_pend)
    demo_a = dict(saida=(r.stdout + r.stderr).strip()[-300:], linhas_antes=len(pend), linhas_depois=len(regen),
                  motivos_que_sobram=sum(1 for x in regen if PREF in (x["observacoes"] or "")))
    shutil.copyfile(OUT / "reservadas_com_motivo_PROPOSTA.tsv", sb_res)
    cod = ("import sys; sys.path.insert(0, %r); import humana_disco2 as h; m = h._reservadas(); "
           "print(len(m), sum(1 for v in m.values() if v))" % str(SB / "ferramentas"))
    r2 = subprocess.run([sys.executable, "-c", cod], capture_output=True, text=True, env=env, cwd=SB)
    demo_b = dict(saida=(r2.stdout + r2.stderr).strip()[-300:])
    escapadas = sum(1 for r in pend if obs_decodificada(r["observacoes"]) != (r["observacoes"] or ""))
    resumo = dict(pendentes_linhas=len(pend), celulas_observacoes_com_escape_csv=escapadas, observacoes=dict(tipos_obs), unidades_com_nota_manual=len(manual),
                  exemplos_nota_manual=[[c, i, m[:3]] for c, i, m in manual[:10]],
                  proposta_reservadas=dict(linhas=len(prop), com_motivo=com_motivo, demais_celulas_identicas=iguais,
                                           formato="CAMPOS_RES_ANTIGO (lido nativamente por humana_disco2._reservadas)"),
                  demonstracao_a_exportar_sem_migracao=demo_a, demonstracao_b_ferramenta_le_motivos=demo_b,
                  oficiais_inalterados=all(sha(Path(p)) == h for p, h in sha_ini.items()))
    (OUT / "RESUMO_MIGRACAO.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
