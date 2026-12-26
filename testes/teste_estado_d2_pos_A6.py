#!/usr/bin/env python3
"""Teste de AUDITORIA do estado atual do Disco 2 (criado em 07/12/2026, autorização do Mike, item 4).

NÃO substitui o teste histórico `testes/teste_auditoria_d2.py` (linha de base de 07/11, preservado intacto): aquele mede a
ferramenta de auditoria PRÉ-integração e, por definição, acusa as unidades integradas depois (2.610 + 4 trocas F13). Este teste
verifica o estado PÓS-integração e NÃO aceita o conteúdo atual como correto por si: ele RECONSTRÓI o estado esperado a partir
de instantâneos e registros independentes, gravados ANTES de cada etapa, e exige igualdade unidade a unidade.

Cadeia de custódia (cada elo conferido contra o anterior pelo registro da etapa):
  S0  cenas antes da A6 — `PF/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/*.tar.gz` + SHA256_ANTES_A6.txt
  A6  2.567 unidades importadas (`importacao_A6_oficial_06dez.tsv`) + 24 alterações previstas de PT preexistente (17 editoriais
      da F13, por troca condicionada + 7 truncadas restauradas; `RESULTADO_IMPORTACAO_OFICIAL.json`)
  S1  cenas depois da A6 = backup antes do tipo 104 (`E2B_TIPO104_OFICIAL_06DEZ/disco2_cenas`) + SHA256_DEPOIS_A6.txt
  E2B 18 falas do tipo 104 no `_AKYO_0000A` (PT = `PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv`) + 2 do `_AASTARTPOINT`
      (depuração, sem PT); `RESULTADO_E2B_OFICIAL.json`
  REG 43 unidades da V4 sem ST → ST rev1 + NT (backup `REGULARIZACAO_43_ST_07DEZ/`, SHA256_ANTES/DEPOIS)
  AG19 3 quebras de linha (backup `AG19_QUEBRAS_OFICIAL_07DEZ/`, `APLICACAO_AG19.tsv`)
  EDIT alterações editoriais APROVADAS pelo Mike (elo acrescentado em 17/12/2026, T-1): `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`
       (cena, idx, sha256 antes/depois do arquivo, backup, PT/ST/NT antes e depois, pedido de aprovação); o backup tem de ter o
       sha256_antes, o sha256_antes tem de ser o último estado registrado, e o estado atual, o sha256_depois; no OBJ, só o texto
       aprovado pode diferir da 22NOV_ap
Relações independentes adicionais:
  - linha de base de 07/11 (`testes/auditoria_d2/base_original/COBERTURA_AUDITORIA.tsv`): as 2.610 unidades = A6 ∪ V4/43;
    das 438 da CONFERENCIA_438, só mudaram de PT as 4 trocas F13 (K13, K14, K15, M1) — exatamente a falha 3 do teste histórico;
  - JP original (`build/extraido/disco2_jp/RES.DAT`): chaves @N e texto JP de cada unidade;
  - ISO 22NOV_ap (OBJs da F14, construída em 04/12, antes de E2B/REG/AG19): os OBJs montados agora em memória só podem diferir
    nos 18 blocos 104 e nas 3 quebras do AG19 (texto idêntico sem o ＿);
  - códigos especiais: as escalas ｛N：…｝ do JP aparecem no PT com os mesmos N; chaves balanceadas;
  - estados editoriais: todo PT tem ST; ST "ok" só com registro de aprovação humana (`traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`;
    hoje não existe → 0 "ok").
Testes NEGATIVOS controlados (em memória, sobre cópias): perda de PT, alteração de PT preexistente, reversão de troca F13, código
de escala removido, ST promovido a ok sem registro, unidade apagada, JP alterado, AG19 revertido, fala 104 alterada, byte de
arquivo alterado e OBJ divergente — cada um TEM de ser detectado pela verificação correspondente.

Uso: python3 testes/teste_estado_d2_pos_A6.py [--sem-obj]   (--sem-obj pula a montagem dos 269 OBJs, ~2 min)
"""
import argparse
import copy
import csv
import hashlib
import json
import re
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import oreimo_script as osc  # noqa: E402

H = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO"
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
CEN = ROOT / "traducao/disco2/cenas"
A6_TAR = H / "A6_IMPORTACAO_OFICIAL_06DEZ/disco2_cenas_envpsp_album_ANTES_A6.tar.gz"
A6_SHA0 = H / "A6_IMPORTACAO_OFICIAL_06DEZ/SHA256_ANTES_A6.txt"
A6_TAB = H / "A6_IMPORTACAO_OFICIAL_06DEZ/importacao_A6_oficial_06dez.tsv"
A6_RES = AG / "AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/RESULTADO_IMPORTACAO_OFICIAL.json"
A6_SHA1 = AG / "AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/SHA256_DEPOIS_A6.txt"
S1_DIR = H / "E2B_TIPO104_OFICIAL_06DEZ/disco2_cenas"
E2B_RES = AG / "P07_falas_tipo104/integracao_oficial_06dez/RESULTADO_E2B_OFICIAL.json"
E2B_TAB = AG / "P07_falas_tipo104/PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv"
REG_DIR = H / "REGULARIZACAO_43_ST_07DEZ"
AG19_DIR = H / "AG19_QUEBRAS_OFICIAL_07DEZ"
AG19_TAB = AG / "AG19_linhas_largas_07dez/aplicacao_oficial/APLICACAO_AG19.tsv"
BASE0711 = ROOT / "testes/auditoria_d2/base_original"
JP_RES = ROOT / "build/extraido/disco2_jp/RES.DAT"
AP_RES = ROOT / "build/trabalho_07dez/RES_d2_isoap.DAT"     # RES.DAT da ISO 22NOV_ap (extraído; md5 da ISO 0bd94f1d…)
AP_ISO = ROOT / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"
APROV = ROOT / "traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv"
CAMPOS = ("type", "speaker_jp", "jp", "en", "pt", "st")
ESCALA = re.compile(r"｛(\d+)：")
MARCA_A6, MARCA_REG = "A6 06/12", "regularizado como rev1 em 07/12"

FALHAS = []


def ok(cond, msg):
    print(("OK    " if cond else "FALHA ") + msg)
    if not cond:
        FALHAS.append(msg)
    return cond


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def ler_sha(p: Path) -> dict:
    out = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            h, nome = ln.split(None, 1)
            out[Path(nome.strip()).name] = h
    return out


def ler_dir(d: Path) -> tuple[dict, dict]:
    """{cena: {idx: Entry}}, {arquivo: sha256}"""
    est, hs = {}, {}
    for f in sorted(d.glob("_*.txt")):
        est[f.stem] = {e.idx: e for e in tradfile.parse(f)[1]}
        hs[f.name] = sha(f.read_bytes())
    return est, hs


def tsv(p: Path):
    with open(p, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


# ---------------------------------------------------------------------------------------------------------------------------
# carga dos registros (independentes do estado atual)
# ---------------------------------------------------------------------------------------------------------------------------
def carregar():
    R = {}
    tmp = tempfile.TemporaryDirectory()
    R["_tmp"] = tmp
    with tarfile.open(A6_TAR) as t:
        membros = [m for m in t.getmembers() if m.isfile() and "/cenas/" in m.name and m.name.endswith(".txt")]
        for m in membros:
            dst = Path(tmp.name) / Path(m.name).name
            dst.write_bytes(t.extractfile(m).read())
    R["S0"], R["S0_sha"] = ler_dir(Path(tmp.name))
    R["SHA0"] = ler_sha(A6_SHA0)
    R["A6"] = {(r["cena"], int(r["idx"])): r for r in tsv(A6_TAB)}
    R["A6_res"] = json.loads(A6_RES.read_text(encoding="utf-8"))
    R["SHA1"] = ler_sha(A6_SHA1)
    R["S1"], R["S1_sha"] = ler_dir(S1_DIR)
    R["E2B_res"] = json.loads(E2B_RES.read_text(encoding="utf-8"))
    R["E2B"] = {(r["cena"], int(r["bloco_jp"])): r for r in tsv(E2B_TAB)}
    R["REG_pre"], R["REG_pre_sha"] = ler_dir(REG_DIR)
    R["REG_SHA_ANTES"], R["REG_SHA_DEPOIS"] = ler_sha(REG_DIR / "SHA256_ANTES.txt"), ler_sha(REG_DIR / "SHA256_DEPOIS.txt")
    R["AG19_pre"], R["AG19_pre_sha"] = ler_dir(AG19_DIR)
    R["AG19"] = {(r["cena"], int(r["idx"])): r for r in tsv(AG19_TAB)}
    R["cob0711"] = {(r["cena"], int(r["idx"])) for r in tsv(BASE0711 / "COBERTURA_AUDITORIA.tsv")}
    R["c438"] = {(r["cena"], int(r["idx"])) for r in tsv(BASE0711 / "CONFERENCIA_438.tsv")}
    R["EDIT_rows"] = list(tsv(APROV)) if APROV.exists() else []          # em ordem de aplicação (uma unidade pode ter várias)
    R["EDIT"] = {(r["cena"], int(r["idx"])): r for r in R["EDIT_rows"]}  # último registro de cada unidade
    R["aprov"] = {k for k, r in R["EDIT"].items() if r["ST_depois"] == "ok"}
    R["EDIT_bk_sha"] = {r["backup"]: sha((ROOT / r["backup"]).read_bytes()) for r in R["EDIT_rows"]}
    rd = osc.ResDat.load(JP_RES)
    R["JP_OBJ"] = {n: rd.obj(n) for n in rd.scene_names()}
    return R


def atual():
    return ler_dir(CEN)


# ---------------------------------------------------------------------------------------------------------------------------
# verificações (funções puras: estado → lista de problemas), usadas no teste real e nos negativos
# ---------------------------------------------------------------------------------------------------------------------------
def v_cadeia_hash(R, hs_atual):
    p = []
    for f, h in R["S0_sha"].items():
        if R["SHA0"].get(f) != h:
            p.append(f"S0 (tar) {f} ≠ SHA256_ANTES_A6")
    for f, h in R["S1_sha"].items():
        if R["SHA1"].get(f) != h:
            p.append(f"S1 (backup E2B) {f} ≠ SHA256_DEPOIS_A6")
    for f, h in R["REG_SHA_ANTES"].items():
        if R["REG_pre_sha"].get(f) != h:
            p.append(f"backup REG {f} ≠ SHA256_ANTES da regularização")
    ag19_antes = {f"{c}.txt": r["sha256_antes"] for (c, _), r in R["AG19"].items()}
    ag19_depois = {f"{c}.txt": r["sha256_depois"] for (c, _), r in R["AG19"].items()}
    for f, h in ag19_antes.items():
        if R["AG19_pre_sha"].get(f) != h:
            p.append(f"backup AG19 {f} ≠ sha256_antes da aplicação")
        esperado = R["REG_SHA_DEPOIS"].get(f, R["SHA1"].get(f))
        if f not in ("_AKYO_0000A.txt", "_AASTARTPOINT.txt") and h != esperado:
            p.append(f"elo AG19 {f}: sha antes da AG19 ≠ estado anterior registrado")
    e2b = {"_AKYO_0000A.txt", "_AASTARTPOINT.txt"}
    # elo EDIT: por arquivo, aplicações em ordem (sha_antes → sha_depois); a 1ª parte do último estado registrado
    edit_seq = {}
    for r in R["EDIT_rows"]:
        c = r["cena"]
        par = (r["sha256_antes"], r["sha256_depois"], r["backup"])
        if par not in edit_seq.setdefault(f"{c}.txt", []):
            edit_seq[f"{c}.txt"].append(par)
    edit_depois = {}
    for f, seq in edit_seq.items():
        ant = ag19_depois.get(f, R["REG_SHA_DEPOIS"].get(f, R["SHA1"].get(f)))
        for a, d, bk in seq:
            if R["EDIT_bk_sha"].get(bk) != a:
                p.append(f"backup EDIT {f} ≠ sha256_antes da aplicação")
            if f not in e2b and a != ant:
                p.append(f"elo EDIT {f}: sha antes ≠ estado anterior registrado")
            ant = d
        edit_depois[f] = ant
    for f, h in hs_atual.items():
        if f in edit_depois:
            esp = edit_depois[f]
        elif f in ag19_depois:
            esp = ag19_depois[f]
        elif f in R["REG_SHA_DEPOIS"]:
            esp = R["REG_SHA_DEPOIS"][f]
        elif f in e2b:
            continue                     # conteúdo conferido unidade a unidade (v_estado)
        else:
            esp = R["SHA1"].get(f)
        if h != esp:
            p.append(f"cadeia: {f} atual ≠ último registro ({'EDIT' if f in edit_depois else 'AG19' if f in ag19_depois else 'REG' if f in R['REG_SHA_DEPOIS'] else 'A6'})")
    if set(hs_atual) != set(R["S1_sha"]):
        p.append(f"conjunto de cenas mudou: {sorted(set(hs_atual) ^ set(R['S1_sha']))[:5]}")
    return p


def v_a6(R):
    """S0 → S1: só as 2.567 importadas e as 24 alterações previstas; nada mais."""
    p = []
    prev = {tuple(x) for x in R["A6_res"]["validacao"]["pt_preexistente_alterado_previsto"]}
    S0, S1, A6 = R["S0"], R["S1"], R["A6"]
    n0 = sum(1 for c in S0.values() for e in c.values() if e.pt)
    n1 = sum(1 for c in S1.values() for e in c.values() if e.pt)
    if (n0, n1) != (R["A6_res"]["validacao"]["com_pt_antes"], R["A6_res"]["validacao"]["com_pt_depois"]):
        p.append(f"contagem de PT S0/S1 {n0}/{n1} ≠ registro")
    for c in S1:
        for i, e1 in S1[c].items():
            e0 = S0.get(c, {}).get(i)
            if e0 is None:
                p.append(f"A6: unidade nova inesperada {c}@{i}"); continue
            k = (c, i)
            for f in ("type", "speaker_jp", "jp", "en"):
                if getattr(e0, f) != getattr(e1, f):
                    p.append(f"A6: {c}@{i} campo {f} mudou")
            if k in A6:
                if e0.pt:
                    p.append(f"A6: {c}@{i} importada mas já tinha PT")
                if e1.pt != A6[k]["pt"] or e1.st != "rev1" or MARCA_A6 not in e1.nt:
                    p.append(f"A6: {c}@{i} ≠ tabela da importação (PT/ST/NT)")
            elif k in prev:
                if not e0.pt or e1.pt == e0.pt or e1.st != e0.st:
                    p.append(f"A6: {c}@{i} alteração prevista ausente ou ST mudou")
            elif (e0.pt, e0.st) != (e1.pt, e1.st):
                p.append(f"A6: {c}@{i} PT/ST preexistente alterado sem previsão")
    falt = set(A6) - {(c, i) for c in S1 for i in S1[c]}
    if falt:
        p.append(f"A6: {len(falt)} linhas da tabela sem unidade")
    return p


def esperado(R):
    """estado esperado hoje = S1 + E2B + REG + AG19, construído só dos registros."""
    E = copy.deepcopy(R["S1"])
    nt_reg = set()
    for c, i, tipo in R["E2B_res"]["cenas_d2"]["novas"]:
        e = tradfile.Entry(idx=i, type=tipo)
        r = R["E2B"].get((c, i))
        e.pt = r["pt_revisado_06dez"] if r else ""
        e.st = "rev1" if r else ""
        e.jp = None                                    # JP/EN/locutor dos novos: conferidos contra o OBJ JP (v_jp)
        E.setdefault(c, {})[i] = e
    reg = []
    for c in R["REG_pre"]:
        for i, e in E[c].items():
            if e.pt and not e.st:
                e.st = "rev1"; reg.append((c, i)); nt_reg.add((c, i))
    for (c, i), r in R["AG19"].items():
        if E[c][i].pt != r["PT_antes"]:
            raise AssertionError(f"registro AG19 incoerente em {c}@{i}")
        E[c][i].pt = r["PT_depois"]
    for r in R["EDIT_rows"]:                           # aplicações em ordem: cada uma parte do estado deixado pela anterior
        c, i = r["cena"], int(r["idx"])
        e = E[c][i]
        # NT antes: igual ao esperado; numa unidade regularizada (REG 07/12), a NT esperada + a marca da regularização (mesma regra do v_estado)
        nt_coerente = e.nt == r["NT_antes"] or ((c, i) in nt_reg and r["NT_antes"].startswith(e.nt) and MARCA_REG in r["NT_antes"])
        if not nt_coerente and e.jp is None:           # fala 104 (E2B): o registro da E2B não traz a NT → tem de ser a do backup (sha256 na cadeia)
            nt_coerente = r["NT_antes"] == {x.idx: x for x in tradfile.parse(ROOT / r["backup"])[1]}[i].nt
        if (e.pt, e.st) != (r["PT_antes"], r["ST_antes"]) or not nt_coerente:
            raise AssertionError(f"registro EDIT incoerente em {c}@{i}")
        e.pt, e.st, e.nt = r["PT_depois"], r["ST_depois"], r["NT_depois"]
    return E, reg, nt_reg


def v_estado(R, A, E, nt_reg):
    p = []
    if set(A) != set(E):
        p.append(f"cenas: {sorted(set(A) ^ set(E))[:5]}")
    for c in E:
        a, e = A.get(c, {}), E[c]
        if set(a) != set(e):
            p.append(f"{c}: chaves diferentes {sorted(set(a) ^ set(e))[:5]}"); continue
        for i in e:
            x, y = a[i], e[i]
            for f in CAMPOS:
                if f in ("jp", "en", "speaker_jp") and y.jp is None:
                    continue
                if getattr(x, f) != getattr(y, f):
                    p.append(f"{c}@{i}: {f} atual ≠ esperado")
            if y.jp is not None and (c, i) not in nt_reg and x.nt != y.nt:
                p.append(f"{c}@{i}: NT mudou")
            if (c, i) in nt_reg and not (x.nt.startswith(y.nt) and MARCA_REG in x.nt):
                p.append(f"{c}@{i}: NT da regularização ausente")
    return p


def v_relacoes_0711(R, reg):
    p = []
    a6 = set(R["A6"])
    if R["cob0711"] != a6 | set(reg):
        p.append(f"2.610 de 07/11 ≠ A6 ∪ V4/43 (dif {len(R['cob0711'] ^ (a6 | set(reg)))})")
    if len(a6) != 2567 or len(reg) != 43 or a6 & set(reg):
        p.append(f"tamanhos A6/REG {len(a6)}/{len(reg)}")
    prev = {tuple(x) for x in R["A6_res"]["validacao"]["pt_preexistente_alterado_previsto"]}
    f13 = {tuple(x[:2]) for x in R["A6_res"]["passo4_editoriais"]["lista"]}
    q = R["c438"] & prev
    if q != {("_CKUR_0000A", 330), ("_CKUR_0003A", 197), ("_CKUR_0013A", 137), ("_DSAO_0019A", 124)} or not q <= f13:
        p.append(f"438 × alterações previstas ≠ as 4 trocas F13 K13/K14/K15/M1: {sorted(q)}")
    return p


def v_jp(R, A):
    """chaves e JP de cada unidade = OBJ JP original."""
    p = []
    for c, ents in A.items():
        obj = R["JP_OBJ"].get(c)
        if obj is None:
            p.append(f"{c}: sem OBJ JP"); continue
        blocos = osc.parse_obj(obj).blocks
        textos = {i: b for i, b in enumerate(blocos) if b.type in osc.GAME_TEXT_TYPES}
        if set(textos) != set(ents):
            p.append(f"{c}: chaves ≠ blocos de texto do OBJ JP ({len(set(textos) ^ set(ents))})"); continue
        for i, e in ents.items():
            b = textos[i]
            spk, body = osc.split_speaker(b.text) if b.type in (100, 104) else (None, b.text)
            if e.type != b.type or e.jp != body or (e.speaker_jp or None) != spk:
                p.append(f"{c}@{i}: JP/tipo/locutor ≠ OBJ JP")
    return p


def v_codigos_estados(R, A):
    p = []
    for c, ents in A.items():
        for i, e in ents.items():
            if not e.pt:
                continue
            # T-5 (17/12/2026, PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md): diálogo PT sempre em 100 %, sem ｛N：｝
            # (até 17/12 a regra era "escalas do PT = escalas do JP")
            if ESCALA.search(e.pt):
                p.append(f"{c}@{i}: escala ｛N：｝ no PT {ESCALA.findall(e.pt)} (padrão T-5: diálogo em 100 %)")
            if e.pt.count("｛") != e.pt.count("｝"):
                p.append(f"{c}@{i}: chaves ｛｝ desbalanceadas")
            if e.st not in ("rev1", "duvida", "ok"):
                p.append(f"{c}@{i}: PT sem ST válido ({e.st!r})")
            if e.st == "ok" and (c, i) not in R["aprov"]:
                p.append(f"{c}@{i}: ST ok sem registro de aprovação humana")
    sem = sorted((c, i) for c in A for i, e in A[c].items() if not e.pt)
    if sem != [("_AASTARTPOINT", 8), ("_AASTARTPOINT", 19)]:
        p.append(f"unidades sem PT ≠ as 2 linhas de depuração: {sem[:6]}")
    return p


def montar_objs(R, A, cenas=None):
    import construir as C
    import contextlib, io
    names = C.load_names(disco="2")
    out = {}
    for c in (cenas or sorted(A)):
        rep = dict(fallback_en=0, fallback_jp=0, caixas_extras=0, unidades_pt=0, linha_max=0, sem_unidade=[],
                   nome_sem_traducao=set())
        with contextlib.redirect_stdout(io.StringIO()):
            out[c] = C.build_scene(R["JP_OBJ"][c], list(A[c].values()), names, rep)
    return out


def _sem_quebra(t: str) -> str:
    """texto sem as quebras de linha: o construtor reabre a escala em cada linha (｛N：a｝＿｛N：b｝ = ｛N：a＿b｝)."""
    return re.sub(r"｝＿｛\d+：", "＿", t).replace("＿", "").replace(" ", "")


def v_obj(R, objs, ap):
    """OBJs atuais × OBJs da ISO 22NOV_ap (F14): só os 18 blocos 104 e as 3 quebras do AG19 podem diferir."""
    p = []
    permit = {("_AKYO_0000A", i) for i in R["E2B_res"]["traducoes_postas"]}
    ag19 = set(R["AG19"])
    t5 = {r["cena"] for r in R["EDIT_rows"] if r["item"] == "T-5"}
    for c, ob in objs.items():
        if ob == ap[c]:
            continue
        bn, ba = osc.parse_obj(ob).blocks, osc.parse_obj(ap[c]).blocks
        if len(bn) != len(ba):
            p.append(f"OBJ {c}: nº de blocos {len(bn)} ≠ 22NOV_ap {len(ba)}"); continue
        for j, (x, y) in enumerate(zip(bn, ba)):
            if x.type != y.type or (x.text != y.text):
                if (c, j) in permit:
                    continue
                if (c, j) in ag19 and _sem_quebra(x.text) == _sem_quebra(y.text):
                    continue
                if x.type == y.type and (c, j) in R["EDIT"] and _sem_quebra(R["EDIT"][(c, j)]["PT_depois"]) in _sem_quebra(x.text):
                    continue
                # T-5: nas cenas padronizadas, o texto atual = texto da 22NOV_ap sem os comandos ｛N：｝ (só quebras/espaços podem mudar)
                if x.type == y.type and c in t5 and _sem_quebra(re.sub(r"｛\d+：|｝", "", y.text or "")) == _sem_quebra(x.text or ""):
                    continue
                p.append(f"OBJ {c} bloco {j}: diferente da 22NOV_ap sem registro")
    return p


# ---------------------------------------------------------------------------------------------------------------------------
def main():
    ap_ = argparse.ArgumentParser(); ap_.add_argument("--sem-obj", action="store_true"); args = ap_.parse_args()
    R = carregar()
    A, hsA = atual()
    E, reg, nt_reg = esperado(R)
    print(f"registros: S0 {len(R['S0'])} cenas, A6 {len(R['A6'])} linhas, E2B {len(R['E2B'])} falas, REG {len(reg)}, "
          f"AG19 {len(R['AG19'])}, base 07/11 {len(R['cob0711'])}; aprovações humanas registradas no D2: {len(R['aprov'])}")
    print("\n# 1. verificações sobre o estado ATUAL")
    for nome, pr in [("cadeia de hashes S0 → A6 → E2B → REG → AG19 → EDIT → atual", v_cadeia_hash(R, hsA)),
                     ("A6: S0 → S1 só com as 2.567 importadas e as 24 alterações previstas", v_a6(R)),
                     (f"estado atual = esperado (S1 + 18/2 do E2B + 43 REG + 3 AG19 + {len(R['EDIT'])} EDIT), unidade a unidade", v_estado(R, A, E, nt_reg)),
                     ("relações com a linha de base de 07/11 (2.610 = A6 ∪ 43; 438 ∩ previstas = 4 trocas F13)", v_relacoes_0711(R, reg)),
                     ("chaves, tipo, locutor e JP = OBJ JP original", v_jp(R, A)),
                     ("códigos de escala, ST e aprovações; sem PT só as 2 de depuração", v_codigos_estados(R, A))]:
        ok(not pr, f"{nome}" + (f" — {len(pr)} problema(s): {pr[:4]}" if pr else ""))
    st = {}
    for c in A:
        for e in A[c].values():
            st[e.st or ("(sem ST, sem PT)" if not e.pt else "(sem ST)")] = st.get(e.st or ("(sem ST, sem PT)" if not e.pt else "(sem ST)"), 0) + 1
    print(f"      estados editoriais reais: {st}")
    objs = ap = None
    if not args.sem_obj:
        rd = osc.ResDat.load(AP_RES)
        ap = {n: rd.obj(n) for n in rd.scene_names()}
        objs = montar_objs(R, A)
        pr = v_obj(R, objs, ap)
        dif = sum(1 for c in objs if objs[c] != ap[c])
        ok(not pr, f"OBJs montados agora × ISO 22NOV_ap: {len(objs)} cenas, {dif} com diferença, todas registradas" +
           (f" — {pr[:4]}" if pr else ""))

    print("\n# 2. testes NEGATIVOS controlados (cada mutação TEM de ser detectada)")

    def neg(nome, fn, verif):
        A2 = copy.deepcopy(A); hs2 = dict(hsA)
        fn(A2, hs2)
        pr = verif(A2, hs2)
        ok(bool(pr), f"detecta: {nome}" + (f" → {pr[0]}" if pr else " → NÃO DETECTADO"))

    est = lambda A2, hs2: v_estado(R, A2, E, nt_reg)
    k_a6 = sorted(R["A6"])[100]
    k_pre = next((c, i) for c in sorted(A) for i, e in sorted(A[c].items())
                 if e.pt and (c, i) not in R["A6"] and (c, i) not in nt_reg and c != "_AKYO_0000A")
    neg(f"PT apagado (perda de tradução) em {k_a6}", lambda A2, h: setattr(A2[k_a6[0]][k_a6[1]], "pt", ""), est)
    neg(f"PT preexistente alterado em {k_pre}", lambda A2, h: setattr(A2[k_pre[0]][k_pre[1]], "pt", A2[k_pre[0]][k_pre[1]].pt + " x"), est)
    neg("troca F13 K13 revertida (_CKUR_0000A@330 → '...... só isso.')",
        lambda A2, h: setattr(A2["_CKUR_0000A"][330], "pt", "...... só isso."), est)
    k_esc = next((c, i) for c in sorted(A) for i, e in sorted(A[c].items()) if e.pt and ESCALA.search(e.jp or ""))
    neg(f"escala ｛150：｝ reinserida no PT em {k_esc} (T-5)",
        lambda A2, h: setattr(A2[k_esc[0]][k_esc[1]], "pt", "｛150：" + A2[k_esc[0]][k_esc[1]].pt + "｝"),
        lambda A2, h: v_codigos_estados(R, A2))
    neg(f"escala ｛80：｝ (redução) reinserida no PT em {k_esc} (T-5)",
        lambda A2, h: setattr(A2[k_esc[0]][k_esc[1]], "pt", "｛80：" + A2[k_esc[0]][k_esc[1]].pt + "｝"),
        lambda A2, h: v_codigos_estados(R, A2))
    k_rev1 = next((c, i) for c in sorted(A) for i, e in sorted(A[c].items()) if e.st == "rev1")
    neg(f"ST promovido a ok sem registro em {k_rev1}", lambda A2, h: setattr(A2[k_rev1[0]][k_rev1[1]], "st", "ok"),
        lambda A2, h: v_codigos_estados(R, A2))
    neg("unidade apagada (_GSEN_0003A@52)", lambda A2, h: A2["_GSEN_0003A"].pop(52), est)
    neg("JP alterado (_GSEN_0003A@52)", lambda A2, h: setattr(A2["_GSEN_0003A"][52], "jp", A2["_GSEN_0003A"][52].jp + "。"),
        lambda A2, h: v_jp(R, A2))
    neg("AG19 revertido (_KIFK_0015A@108)",
        lambda A2, h: setattr(A2["_KIFK_0015A"][108], "pt", R["AG19"][("_KIFK_0015A", 108)]["PT_antes"]), est)
    if R["EDIT"]:
        k_ed = next((k for k in sorted(R["EDIT"]) if R["EDIT"][k]["PT_antes"] != R["EDIT"][k]["PT_depois"]), None)
        if k_ed:
            neg(f"alteração editorial aprovada revertida {k_ed}",
                lambda A2, h: setattr(A2[k_ed[0]][k_ed[1]], "pt", R["EDIT"][k_ed]["PT_antes"]), est)
    neg("fala 104 alterada (_AKYO_0000A@240)", lambda A2, h: setattr(A2["_AKYO_0000A"][240], "pt", "Ei, cadê o save?"), est)
    neg("ST da regularização perdido", lambda A2, h: setattr(A2[sorted(nt_reg)[0][0]][sorted(nt_reg)[0][1]], "st", ""), est)
    neg("arquivo de cena alterado fora do registro (hash)", lambda A2, h: h.__setitem__("_BKIR_0000A.txt", "0" * 64),
        lambda A2, h: v_cadeia_hash(R, h))
    if objs is not None:
        def obj_mut(A2, h):
            A2["_BKIR_0000A"][next(i for i, e in sorted(A2["_BKIR_0000A"].items()) if e.pt)].pt += " (alterado)"
        neg("OBJ divergente da 22NOV_ap", obj_mut, lambda A2, h: v_obj(R, montar_objs(R, A2, ["_BKIR_0000A"]), ap))

    print(f"\nRESUMO: {'TUDO OK' if not FALHAS else f'{len(FALHAS)} FALHA(S)'}")
    R["_tmp"].cleanup()
    sys.exit(1 if FALHAS else 0)


if __name__ == "__main__":
    main()
