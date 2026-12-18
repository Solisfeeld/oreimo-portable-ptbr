#!/usr/bin/env python3
"""Consolidação das 232 unidades externas do Disco 2 (pasta "AS 232 FALAS") no consolidado de 2.610 unidades.

Operação de ORGANIZAÇÃO: não traduz, não reescreve, não revisa semanticamente e não toca no jogo.

Entradas (somente leitura; SHA-256 conferido antes/depois):
  traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_RECUPERADAS.tsv  (base estrutural)
  traducao/disco2/humana/reservadas.tsv                                      (metadados originais)
  AS 232 FALAS/notebook2550157370.ipynb               (log do Kaggle: 1ºs 60 caracteres de cada PT)
  AS 232 FALAS/Traducao_PT-BR_REVISADA_com_cena_idx.xlsx
  AS 232 FALAS/TRADUCAO_FINAL_COM_FRESCURA_ptbr.tsv   (arquivo que o notebook grava: texto integral da versão do notebook)
Saídas (novas):
  traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv
  traducao/disco2/humana/ORIGEM_TRADUCOES_232.tsv

Convenção do TSV final = a do arquivo-base: as linhas das 2.378 PT anteriores são copiadas byte a byte; nas 232 linhas
só a célula pt-br (antes vazia) é preenchida, em texto puro (como a maioria das pt-br do base); os demais campos
ficam byte a byte como no base (= reservadas.tsv, com escape CSV de aspas nos metadados).
"""
import ast
import collections
import csv
import difflib
import hashlib
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
H = ROOT / "traducao" / "disco2" / "humana"
P = ROOT / "AS 232 FALAS"
BASE = H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_RECUPERADAS.tsv"
RES = H / "reservadas.tsv"
NB = P / "notebook2550157370.ipynb"
XLSX = P / "Traducao_PT-BR_REVISADA_com_cena_idx.xlsx"
FRES = P / "TRADUCAO_FINAL_COM_FRESCURA_ptbr.tsv"
FINAL = H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv"
ORIGEM = H / "ORIGEM_TRADUCOES_232.tsv"
COLS = ["cena", "idx", "jp", "en", "es", "pt-br", "falante", "ouvinte", "contexto", "codigos"]
META = ["jp", "en", "es", "falante", "ouvinte", "contexto"]
csv.field_size_limit(10 ** 9)

N_NB, N_XL, N_FR = "notebook2550157370", "Traducao_PT-BR_REVISADA_com_cena_idx", "TRADUCAO_FINAL_COM_FRESCURA_ptbr"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def linhas_brutas(p):
    """TSV sem BOM/CR, terminado em \\n → (cabeçalho, [campos]) com split simples por tab."""
    raw = Path(p).read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf") and b"\r" not in raw and raw.endswith(b"\n"), p
    ls = raw.decode("utf-8").split("\n")[:-1]
    cab = ls[0].split("\t")
    rows = [l.split("\t") for l in ls[1:]]
    assert all(len(r) == len(cab) for r in rows), p
    return ls, cab, rows


def des_csv(campo):
    """Decodifica um campo com escape CSV ("…""…") → texto; campo sem aspas externas volta igual."""
    if len(campo) >= 2 and campo[0] == campo[-1] == '"':
        return next(csv.reader([campo], delimiter="\t"))[0]
    return campo


# ---------- xlsx (biblioteca padrão; lê o conteúdo integral de cada célula) ----------
_X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def _txt(el):
    """Concatena os <t> da célula (inclui runs <r>), sem os de furigana <rPh>."""
    if el is None:
        return ""
    if el.tag == _X + "t":
        return el.text or ""
    return "".join(_txt(c) for c in el if c.tag != _X + "rPh")


def ler_xlsx(p):
    z = zipfile.ZipFile(p)
    folhas = [n for n in z.namelist() if n.startswith("xl/worksheets/sheet")]
    assert folhas == ["xl/worksheets/sheet1.xml"], folhas
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        shared = [_txt(si) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(_X + "si")]
    linhas = []
    for row in ET.fromstring(z.read(folhas[0])).iter(_X + "row"):
        vals = {}
        for c in row.findall(_X + "c"):
            col = 0
            for ch in re.match(r"[A-Z]+", c.get("r")).group(0):
                col = col * 26 + ord(ch) - 64
            t = c.get("t")
            if t == "inlineStr":
                v = _txt(c.find(_X + "is"))
            else:
                ve = c.find(_X + "v")
                v = ve.text if ve is not None and ve.text is not None else ""
                if t == "s":
                    v = shared[int(v)]
            vals[col - 1] = v
        linhas.append([vals.get(i, "") for i in range(max(vals) + 1)] if vals else [])
    return linhas


# ---------- conferência técnica dos códigos (JP × PT); não altera nada ----------
def conferir_codigos(jp, pt):
    """→ (erros, avisos, info). Erros = mesma regra do validador humana_disco2._conferir + extras estruturais."""
    erros, avisos, info = [], [], []
    if "\t" in pt or "\n" in pt or "\r" in pt:
        erros.append("tab/quebra de linha literal no PT")
    if len(pt) > 1 and pt[0] == pt[-1] == '"' and '""' in pt:
        erros.append("PT com escape CSV")
    if "「" in pt or "」" in pt:
        erros.append("PT com 「」 (nome/aspas de fala do EN)")
    cj, cp = collections.Counter(re.findall(r"｛\d+：", jp)), collections.Counter(re.findall(r"｛\d+：", pt))
    falt = [c for c in cj if cp[c] < cj[c]]
    if falt:
        erros.append("｛N： ausente no PT: " + " ".join(falt))
    if pt.count("｛") != pt.count("｝"):
        erros.append("｛｝ desbalanceado no PT")
    elif cj != cp and not falt:
        avisos.append("｛N： a mais no PT: " + " ".join(f"{c}×{cp[c]}" for c in cp if cp[c] > cj[c]))
    for c in "①♪":
        if c in jp and c not in pt:
            erros.append(f"{c} do JP ausente no PT")
        elif jp.count(c) != pt.count(c):
            avisos.append(f"{c}: JP {jp.count(c)} × PT {pt.count(c)}")
    if pt.count("【") != pt.count("】"):
        erros.append("【】 desbalanceado no PT")
    elif jp.count("【") != pt.count("【"):
        avisos.append(f"【】: JP {jp.count('【')} × PT {pt.count('【')}")
    if "《" in pt or "》" in pt:
        avisos.append("《》 no PT (rubi do JP não deve ir para o PT)")
    if "＿" in pt:
        info.append(f"＿ no PT ({pt.count('＿')}; JP {jp.count('＿')})")
    if "¶" in pt:
        info.append(f"¶ no PT ({pt.count('¶')})")
    return erros, avisos, info


def main():
    entradas = [BASE, RES, NB, XLSX, FRES]
    h_antes = {str(p): sha(p) for p in entradas}

    # ---- base e reservadas (split bruto; campos comparados byte a byte) ----
    bl, bc, brows = linhas_brutas(BASE)
    _rl, rc, rrows = linhas_brutas(RES)
    assert bc == COLS, bc
    bk = collections.OrderedDict(((r[0], r[1]), r) for r in brows)
    rk = {(r[0], r[1]): dict(zip(rc, r)) for r in rrows}
    assert len(bk) == len(brows) == 2610 and len(rk) == len(rrows) == 2610 and set(bk) == set(rk)
    for k, r in bk.items():
        for c in META:
            assert r[COLS.index(c)] == rk[k][c], ("metadado base≠reservadas", k, c)
    lac = [k for k, r in bk.items() if not r[5].strip()]
    assert len(lac) == 232, len(lac)

    # códigos: reservadas.tsv não tem a coluna; a do base deve ser a gerada por humana_disco2.codigos(jp)
    import humana_disco2 as hd
    cod_dif = [k for k, r in bk.items() if r[9] != hd.codigos(des_csv(r[2]))]

    # ---- fonte 3: TSV gravado pelo notebook (TSV puro, sem escape CSV) ----
    _fl, fc, frows = linhas_brutas(FRES)
    fr = {(r[0], r[1]): dict(zip(fc, r)) for r in frows}
    assert len(fr) == len(frows)
    # ---- fonte 2: xlsx ----
    X = ler_xlsx(XLSX)
    xc = X[0]
    assert all(len(r) == len(xc) for r in X[1:]), "xlsx com nº de colunas variável"
    xl = {}
    for r in X[1:]:
        d = dict(zip(xc, r))
        assert (d["cena"], d["idx"]) not in xl
        xl[(d["cena"], d["idx"])] = d
    # ---- fonte 1: log do notebook ----
    nb = json.loads(NB.read_text(encoding="utf-8"))
    saida = "".join("".join(o.get("text", "")) for c in nb["cells"] for o in c.get("outputs", [])
                    if o.get("output_type") == "stream")
    m = re.search(r"Arquivo: (.+)\nColunas: .*\nLinhas reaproveitadas: (\d+) \| Textos pendentes: (\d+)", saida)
    nb_arq_entrada, nb_reap, nb_pend = m.group(1), int(m.group(2)), int(m.group(3))
    nb_saida = re.search(r"CONCLUIDO! Arquivo traduzido: (.+)", saida).group(1)
    nb_falhas = int(re.search(r"Falhas para revisar: (\d+)", saida).group(1))
    log = []
    for l in saida.split("\n"):
        mm = re.match(r"^(\d+)/(\d+) \| (.*) -> (.*)$", l)
        if mm:
            log.append((int(mm.group(1)), ast.literal_eval(mm.group(3)), ast.literal_eval(mm.group(4))))
    problemas_log = [l for l in saida.split("\n") if l.startswith(("Problema no lote", "Falhou esta linha"))]
    assert len(log) == nb_pend
    # casamento log → chave: pelo JP (35 primeiros caracteres) E pelo PT (60 primeiros); nunca pela posição
    nb_log, usados, log_sem = {}, set(), []
    for n, jp35, pt60 in log:
        cands = [k for k in fr if k not in usados and fr[k]["jp"][:35] == jp35 and fr[k]["pt"][:60] == pt60]
        if not cands:
            log_sem.append(n)
            continue
        jps = {fr[k]["jp"] for k in cands}
        k = cands[0]
        usados.add(k)
        nb_log[k] = (n, len(cands) > 1 and len(jps) == 1)   # (nº no log, JP idêntico em mais de uma chave)

    # ---- montagem ----
    regs, final_linhas = [], [bl[0]]
    conf_rows = []
    escolhido = {}
    for i, (k, r) in enumerate(bk.items()):
        if r[5].strip():
            final_linhas.append(bl[i + 1])          # linha do base, byte a byte
            continue
        cena, idx = k
        res_jp = des_csv(rk[k]["jp"])
        f, x = fr.get(k), xl.get(k)
        alin = []
        fontes = []
        # notebook: o texto integral só existe no TSV que ele gravou; o log confirma os 60 primeiros caracteres
        if f is not None:
            if f["jp"] != res_jp:
                alin.append(f"{N_FR}: JP diferente")
            for c in ("en", "es", "falante", "ouvinte"):
                if f[c] != des_csv(rk[k][c]):
                    alin.append(f"{N_FR}: {c} diferente")
            # o TSV ampliou o contexto com falas vizinhas; às vezes copiou o original com o escape CSV de reservadas
            if not f["contexto"].startswith((des_csv(rk[k]["contexto"]), rk[k]["contexto"])):
                alin.append(f"{N_FR}: contexto não contém o original")
            if f["codigos"] != r[9]:
                alin.append(f"{N_FR}: codigos diferente")
        if x is not None:
            if x["jp"] != res_jp:
                alin.append(f"{N_XL}: JP diferente")
            for c in ("en", "es", "falante", "ouvinte"):
                if x[c] != des_csv(rk[k][c]):
                    alin.append(f"{N_XL}: {c} diferente")
            if not x["contexto"].startswith((des_csv(rk[k]["contexto"]), rk[k]["contexto"])):
                alin.append(f"{N_XL}: contexto não contém o original")
            if x["codigos"] != r[9]:
                alin.append(f"{N_XL}: codigos diferente")
        pt_nb = f["pt"] if f is not None and k in nb_log else ""
        pt_fr = f["pt"] if f is not None else ""
        pt_xl = x["pt-br"] if x is not None else ""
        if k in nb_log:
            fontes.append(f"{N_NB} (log nº {nb_log[k][0]}/{nb_pend}: 60 caracteres conferidos; texto integral no "
                          f"{N_FR}.tsv)")
        elif f is not None and f["pt"]:
            fontes.append(f"{N_NB}: sem linha no log (uma das {nb_reap} 'reaproveitadas' do cache de execução anterior)")
        if x is not None:
            fontes.append(N_XL + ".xlsx")
        if f is not None:
            fontes.append(N_FR + ".tsv")

        # escolha: prioridade notebook > xlsx > frescura. O texto integral do notebook só existe no TSV que ele
        # gravou (FRESCURA_ptbr); as "reaproveitadas" foram postas nesse TSV pelo próprio notebook (cache).
        jp_ok = not any(a.endswith("JP diferente") for a in alin)
        if pt_fr.strip() and jp_ok and (k in nb_log or nb_reap):
            usado, pt = N_NB, pt_fr
            via = (f"texto integral de {N_FR}.tsv (arquivo de saída do notebook); 60 caracteres conferidos no log"
                   if k in nb_log else
                   f"texto integral de {N_FR}.tsv (arquivo de saída do notebook); linha reaproveitada do cache, "
                   "sem trecho no log para conferir")
        elif pt_xl.strip() and x["jp"] == res_jp:
            usado, pt, via = N_XL, pt_xl, "xlsx"
        elif pt_fr.strip() and jp_ok:
            usado, pt, via = N_FR, pt_fr, "TSV"
        else:
            usado, pt, via = "", "", ""
        escolhido[k] = pt

        e_, a_, i_ = conferir_codigos(res_jp, pt) if pt else (["sem PT"], [], [])
        # versões alternativas
        alt = []
        if pt and pt_xl and usado != N_XL:
            if pt_xl == pt:
                alt.append(f"{N_XL}: idêntica")
            else:
                def nrm(s):
                    s = re.sub(r"^[^「」]{1,30}「", "", s)
                    s = re.sub(r"」$", "", s)
                    return re.sub(r"\s+", " ", s.replace("＿", " ")).strip()
                if nrm(pt_xl) == nrm(pt):
                    alt.append(f"{N_XL}: mesmo texto, só difere na forma (nome do falante + 「」 e/ou ＿ copiados do EN)")
                else:
                    sim = difflib.SequenceMatcher(None, nrm(pt), nrm(pt_xl)).ratio()
                    alt.append(f"{N_XL}: DIFERENTE (semelhança {sim:.2f})")
        if pt and pt_fr and usado != N_NB and pt_fr != pt:
            alt.append(f"{N_FR}: DIFERENTE")
        if usado == N_NB and pt_fr == pt:
            alt.append(f"{N_FR}: é o próprio arquivo de saída do notebook (mesmo texto, não é versão independente)")
        e_x, _a, _i = conferir_codigos(res_jp, pt_xl) if pt_xl else ([], [], [])

        if k in nb_log and nb_log[k][1]:
            alin.append("JP idêntico em outra chave da mesma lista: log casado pelos 60 caracteres do PT")
        rev = ["tradução automática (Gemma-4-31B-abliterated via Ollama, notebook Kaggle), nunca revisada"
               if usado == N_NB else "origem/revisão da versão não documentada"] if pt else []
        rev.append("unidade reservada para tradução humana: " + f["observacoes"] if f is not None and f["observacoes"]
                   else "unidade reservada para tradução humana")
        if alt and any("DIFERENTE" in a for a in alt):
            rev.append("há versão alternativa diferente: comparar com o JP")
        if e_:
            rev.append("problema técnico de códigos: " + "; ".join(e_))
        if a_:
            rev.append("conferir códigos: " + "; ".join(a_))
        if alin and any("JP" in a and "idêntico" not in a for a in alin):
            rev.append("alinhamento")
        regs.append(dict(
            cena=cena, idx=idx,
            fontes_encontradas=" | ".join(fontes) or "nenhuma",
            pt_notebook=("sim (60 caracteres no log)" if pt_nb.strip() else
                         "sim (reaproveitada do cache; sem trecho no log)" if pt_fr.strip() and nb_reap else "não"),
            pt_revisada_xlsx="sim" if pt_xl.strip() else "não",
            pt_frescura_tsv="sim" if pt_fr.strip() else "não",
            fonte_utilizada=f"{usado} — {via}" if usado else "NENHUMA (célula mantida vazia)",
            versoes_alternativas=" | ".join(alt) or "nenhuma",
            problemas_alinhamento=" | ".join(dict.fromkeys(alin)) or
            "nenhum (chave e JP idênticos nas 3 fontes; en/es/falante/ouvinte/codigos iguais a reservadas/base)",
            problemas_tecnicos=" | ".join(e_ + a_ + i_) or "nenhum",
            problemas_tecnicos_alternativa_xlsx=" | ".join(e_x) or "nenhum",
            revisao_humana="SIM: " + "; ".join(rev),
            pt_alternativa_xlsx=pt_xl,
        ))
        if pt:
            conf_rows.append(dict(cena=cena, idx=idx, jp=res_jp, pt=pt))
        novo = list(r)
        novo[5] = pt
        final_linhas.append("\t".join(novo))

    # ---- validador do projeto (mesmo usado na recuperação das 224; só lê os arquivos de cena) ----
    _por, erros_v, avisos_v = hd._conferir(conf_rows, False)
    por_chave = collections.defaultdict(list)
    for cena, idx, msg in erros_v:
        por_chave[(cena, str(idx))].append("ERRO validador humana_disco2: " + msg)
    for cena, idx, msg in avisos_v:
        por_chave[(cena, str(idx))].append("aviso de caixa do validador: " + msg.split(" → ")[0])
    for d in regs:
        extra = por_chave.get((d["cena"], d["idx"]))
        if extra:
            d["problemas_tecnicos"] = " | ".join(([] if d["problemas_tecnicos"] == "nenhum"
                                                  else [d["problemas_tecnicos"]]) + extra)

    # ---- grava ----
    for p in (FINAL, ORIGEM):
        assert not p.exists(), f"{p} já existe: não sobrescrevo"
    FINAL.write_bytes(("\n".join(final_linhas) + "\n").encode("utf-8"))
    campos = list(regs[0])
    for d in regs:
        assert all("\t" not in v and "\n" not in v and "\r" not in v for v in d.values())
    ORIGEM.write_bytes(("\n".join(["\t".join(campos)] + ["\t".join(d[c] for c in campos) for d in regs]) + "\n")
                       .encode("utf-8"))

    # ---- validação do resultado ----
    raw = FINAL.read_bytes()
    txt = raw.decode("utf-8")      # UTF-8 válido (lança se não for)
    fl = txt.split("\n")[:-1]
    frs = [l.split("\t") for l in fl[1:]]
    fk = [(r[0], r[1]) for r in frs]
    lac_set = set(lac)
    v = collections.OrderedDict()
    v["cabecalho"] = fl[0].split("\t") == COLS
    v["linhas"] = len(frs)
    v["dez_colunas_todas"] = all(len(r) == 10 for r in frs)
    v["chaves_distintas"] = len(set(fk))
    v["duplicadas"] = len(fk) - len(set(fk))
    v["ausentes"] = len(set(rk) - set(fk))
    v["desconhecidas"] = len(set(fk) - set(rk))
    v["ordem_igual_base"] = fk == list(bk)
    v["linhas_2378_byte_a_byte"] = sum(1 for i, k in enumerate(fk) if k not in lac_set and fl[i + 1] == bl[i + 1])
    v["linhas_232_so_ptbr_mudou"] = sum(1 for i, k in enumerate(fk) if k in lac_set and
                                        [c for j, c in enumerate(frs[i]) if j != 5] ==
                                        [c for j, c in enumerate(brows[i]) if j != 5])
    v["metadados_iguais_reservadas"] = all(frs[i][COLS.index(c)] == rk[k][c] for i, k in enumerate(fk) for c in META)
    v["codigos_iguais_base"] = all(frs[i][9] == brows[i][9] for i in range(len(frs)))
    v["codigos_base_diferentes_de_codigos(jp)"] = len(cod_dif)
    v["pt_preenchido"] = sum(1 for r in frs if r[5].strip())
    v["pt_vazio"] = sum(1 for r in frs if not r[5].strip())
    v["pt_232_identico_a_fonte"] = sum(1 for i, k in enumerate(fk) if k in lac_set and escolhido[k] and
                                       frs[i][5] == escolhido[k])
    v["validador_humana_disco2_erros"] = len(erros_v)
    v["validador_humana_disco2_avisos_caixa"] = len(avisos_v)
    h_depois = {str(p): sha(p) for p in entradas}
    v["entradas_intactas"] = h_antes == h_depois

    rel = collections.OrderedDict(
        notebook=dict(arquivo_entrada_kaggle=nb_arq_entrada, saida_kaggle=nb_saida, reaproveitadas=nb_reap,
                      pendentes=nb_pend, falhas=nb_falhas, linhas_log=len(log), log_casado=len(nb_log),
                      log_sem_casamento=log_sem, problemas_no_log=problemas_log),
        pt_por_fonte={N_NB + " (log)": len(nb_log), N_XL: sum(1 for k in lac if xl.get(k, {}).get("pt-br", "").strip()),
                      N_FR: sum(1 for k in lac if fr.get(k, {}).get("pt", "").strip())},
        chaves={"xlsx==lacunas": set(xl) == lac_set, "frescura==lacunas": set(fr) == lac_set},
        fonte_utilizada=collections.Counter(d["fonte_utilizada"].split(" — ")[0] for d in regs),
        alternativas=collections.Counter(a.split(" (")[0] for d in regs for a in d["versoes_alternativas"].split(" | ")),
        tecnicos_escolhida=collections.Counter(p for d in regs for p in d["problemas_tecnicos"].split(" | ")),
        tecnicos_xlsx=collections.Counter(p.split(":")[0] for d in regs for p in
                                          d["problemas_tecnicos_alternativa_xlsx"].split(" | ")),
        alinhamento=collections.Counter(d["problemas_alinhamento"][:60] for d in regs),
        revisao_humana=sum(1 for d in regs if d["revisao_humana"].startswith("SIM")),
        validacao=v, erros_validador=erros_v, avisos_validador=avisos_v,
        sha256={"final": sha(FINAL), "origem": sha(ORIGEM), **{Path(k).name: h for k, h in h_depois.items()}},
    )
    print(json.dumps(rel, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main()
