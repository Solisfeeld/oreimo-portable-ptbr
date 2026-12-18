#!/usr/bin/env python3
"""Auditoria de fidelidade do Disco 1 (JP × PT publicado) — SÓ LEITURA das cenas.

As cenas de traducao/disco1/cenas/ são o texto publicado (nenhuma alterada depois da ISO de 01/11; reconstrução byte a
byte igual à entregue, md5 53eab298…). Esta ferramenta nunca grava nelas: grava só em traducao/disco1/auditoria_fidelidade/.

Arquivos:
  registro_auditoria.tsv   uma linha por unidade (18.852): estado, lote, classificação, nota — dá a abrangência exata.
  ocorrencias.tsv          unidades CONFIRMADA / SUSPEITA / FORA DO ESCOPO, com JP, EN, ES, PT_ATUAL, MOTIVO, FALANTE,
                           OUVINTE, CONTEXTO, CLASSIFICACAO, ESTADO, PT_CORRIGIDO (preservado se já preenchido).

Estados: NÃO EXAMINADA · VERIFICADA (comparada com o JP, sem problema) · CONFIRMADA (divergência comprovada) ·
SUSPEITA — REVISÃO NECESSÁRIA · FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA (romance/intimidade/sexualidade com
personagem menor ou entre irmãos: o Claude não faz revisão semântica nem propõe correção; só triagem mecânica).

Uso:
  python3 ferramentas/auditoria_disco1.py iniciar            # cria o registro (não sobrescreve um existente)
  python3 ferramentas/auditoria_disco1.py aplicar LOTE.py     # aplica um lote de revisão (ver lotes/)
  python3 ferramentas/auditoria_disco1.py ocorrencias         # regera ocorrencias.tsv
  python3 ferramentas/auditoria_disco1.py resumo              # contagens por estado/rota/classificação
  python3 ferramentas/auditoria_disco1.py ler CENA [CENA...]  # imprime JP/PT completos das unidades NÃO EXAMINADAS
"""
import collections
import csv
import re
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import humana_disco2 as h  # noqa: E402  (mesma lógica de falante/ouvinte/contexto do Disco 2; só leitura)
import tradfile  # noqa: E402

CENAS = ROOT / "traducao" / "disco1" / "cenas"
DIR = ROOT / "traducao" / "disco1" / "auditoria_fidelidade"
REGISTRO = DIR / "registro_auditoria.tsv"
OCORR = DIR / "ocorrencias.tsv"

NE, VER, CONF, SUSP = "NÃO EXAMINADA", "VERIFICADA", "CONFIRMADA", "SUSPEITA — REVISÃO NECESSÁRIA"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
ESTADOS = (NE, VER, CONF, SUSP, FORA)
CAMPOS_REG = ["cena", "idx", "tipo", "rota", "estado", "lote", "classificacao", "nota"]
CAMPOS_OC = ["CENA", "IDX", "JP", "EN", "ES", "PT_ATUAL", "MOTIVO", "FALANTE", "OUVINTE", "CONTEXTO", "CLASSIFICACAO",
             "ESTADO", "PT_CORRIGIDO", "ALINHAMENTO_EN", "ALINHAMENTO_ES", "LOTE"]
ROTAS = {"AKYO": "comum/abertura", "BKIR": "rota Kirino", "CKUR": "rota Kuroneko", "DSAO": "rota Saori",
         "EMAN": "rota Manami", "FAYA": "rota Ayase", "GIFG": "rota IF (outras)", "HKYM": "IF", "IYAN": "IF",
         "JROC": "IF Rock", "KIFK": "IF Kanako", "LAKA": "IF", "MGIM": "IF"}
# marcadores de romance/intimidade/sexualidade no JP (escopo: o Disco 1 inteiro tem heroínas menores e rota de irmãos)
MARCADORES = ["好き", "大好き", "愛し", "愛して", "キス", "ちゅー", "チュー", "口づけ", "唇", "付き合", "つきあ", "恋人",
              "彼氏", "デート", "告白", "抱き", "抱いて", "胸", "おっぱい", "水着", "結婚", "惚れ", "膝枕", "手を繋",
              "手をつな", "恋", "いちゃ", "イチャ", "エッチ", "えっち", "エロ", "夫婦", "下着", "パンツ", "裸", "風呂",
              "妹萌え", "シスコン", "ブラコン", "セクハラ"]
PAT = re.compile("|".join(map(re.escape, MARCADORES)))
# triagem mecânica (só aponta onde conferir): termo do JP → raízes esperadas no PT
CORRESP = {("キス", "ちゅー", "チュー", "口づけ"): ("beij", "selinho", "smack", "chu"),
           ("付き合", "つきあ"): ("namor", "sair com", "saindo", "relacion", "ficar com"),
           ("恋人",): ("namorad", "amante", "casal", "par "),
           ("結婚",): ("cas", "noiv", "matrimôn"),
           ("告白",): ("declar", "confess", "confiss")}


def _ler(arq):
    texto = open(arq, encoding="utf-8").read().lstrip("﻿")
    return list(csv.DictReader(texto.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


def _gravar(arq, campos, linhas):
    with open(arq, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n", extrasaction="ignore",
                           restval="", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows({k: str(v).replace("\t", " ").replace("\n", " ") for k, v in r.items()} for r in linhas)


def _cenas():
    for f in sorted(CENAS.glob("*.txt")):
        yield f.stem, tradfile.parse(f)[1]


def iniciar():
    if REGISTRO.exists():
        print(f"{REGISTRO} já existe — nada feito.")
        return
    DIR.mkdir(parents=True, exist_ok=True)
    linhas = []
    for cena, ents in _cenas():
        for e in ents:
            fora = bool(PAT.search(e.jp))
            linhas.append(dict(cena=cena, idx=e.idx, tipo=e.kind, rota=ROTAS.get(cena[:4], cena[:4]),
                               estado=FORA if fora else NE, lote="triagem" if fora else "",
                               classificacao="romance/intimidade (marcador no JP)" if fora else "",
                               nota=_mecanica(e) if fora else ""))
    _gravar(REGISTRO, CAMPOS_REG, linhas)
    print(f"registro criado: {len(linhas)} unidades")


def _mecanica(e):
    """Triagem mecânica (não é conclusão): para cada termo do JP com equivalente esperado, diz se o PT o contém."""
    notas, pt = [], e.pt.lower()
    for termos, raizes in CORRESP.items():
        achados = [t for t in termos if t in e.jp]
        if achados:
            ok = any(r in pt for r in raizes)
            notas.append(f"JP tem {'/'.join(achados)}; PT {'contém' if ok else 'NÃO contém'} equivalente esperado")
    return "triagem mecânica: " + "; ".join(notas) if notas else ""


def aplicar(lote):
    """LOTE.py define DECISOES = {(cena, idx): (estado, classificacao, motivo)} e VERIFICADAS = [(cena, [idx...] | None)]
    (None = todas as unidades NÃO EXAMINADAS da cena), além de LOTE = 'nome'. Nunca toca nas cenas."""
    d = runpy.run_path(lote)
    nome = d.get("LOTE", Path(lote).stem)
    reg = _ler(REGISTRO)
    pos = {(r["cena"], int(r["idx"])): r for r in reg}
    n = collections.Counter()
    for cena, idxs in d.get("VERIFICADAS", []):
        for (c, i), r in pos.items():
            if c == cena and (idxs is None or i in idxs) and r["estado"] == NE:
                r.update(estado=VER, lote=nome)
                n[VER] += 1
    for (c, i), (estado, cls, motivo) in d.get("DECISOES", {}).items():
        assert estado in ESTADOS, estado
        r = pos[(c, int(i))]
        r.update(estado=estado, lote=nome, classificacao=cls, nota=motivo)
        n[estado] += 1
    _gravar(REGISTRO, CAMPOS_REG, reg)
    print(f"lote {nome}: {dict(n)}")
    ocorrencias()


def ocorrencias():
    reg = {(r["cena"], int(r["idx"])): r for r in _ler(REGISTRO)}
    antigos = {(r["CENA"], int(r["IDX"])): r for r in _ler(OCORR)} if OCORR.exists() else {}
    nomes = construir.load_names(disco="1")
    linhas = []
    for cena, ents in _cenas():
        for i, e in enumerate(ents):
            r = reg[(cena, e.idx)]
            if r["estado"] not in (CONF, SUSP, FORA):
                continue
            L = h.linha(cena, ents, i, nomes, {})
            if e.type in (700, 302):
                fal, ouv = f"{h.NSA} ({e.kind})", h.NSA
            elif e.speaker_jp:
                fal = f"{h._pessoa(e.speaker_jp)} — fala"
                d_jp = h._destinatario(ents, i)[0]
                ouv = h._pessoa(d_jp) if d_jp in h.PERSONAGENS else (h.NSA if d_jp == "—" else h.ND_)
            else:
                narr = h._narrador_jp(cena, ents)[0]
                fal = f"{h._pessoa(narr)} — narração/pensamento" if narr else f"{h.ND_} (narração)"
                ouv = h.NSA + " (narração/pensamento)"
            al_en = "CONFIRMADO (id de voz)" if e.method == "id" else "ALINHAMENTO NÃO CONFIRMADO"
            al_es = ("NÃO DISPONÍVEL" if not e.es else
                     "casado pelo texto EN" + ("" if e.method == "id" else " — ALINHAMENTO NÃO CONFIRMADO"))
            ctx = [f"{ROTAS.get(cena[:4], cena[:4])}, cena {cena} @{e.idx}", L["situacao_cena"],
                   f"forma: {L['forma_enunciado']}" if L["forma_enunciado"] else "",
                   f"relação: {L['relacao']}" if L["relacao"] else "",
                   f"personagens da cena: {L['personagens_cena']}" if L["personagens_cena"] else "",
                   f"antes: {L['contexto_antes']}", f"depois: {L['contexto_depois']}"]
            velho = antigos.get((cena, e.idx), {})
            linhas.append(dict(CENA=cena, IDX=e.idx, JP=e.jp, EN=" ".join(e.en) or "NÃO DISPONÍVEL",
                               ES=" ".join(e.es) or "NÃO DISPONÍVEL", PT_ATUAL=e.pt, MOTIVO=r["nota"], FALANTE=fal,
                               OUVINTE=ouv, CONTEXTO=" | ".join(x for x in ctx if x), CLASSIFICACAO=r["classificacao"],
                               ESTADO=r["estado"], PT_CORRIGIDO=velho.get("PT_CORRIGIDO", ""), ALINHAMENTO_EN=al_en,
                               ALINHAMENTO_ES=al_es, LOTE=r["lote"]))
    _gravar(OCORR, CAMPOS_OC, linhas)
    print(f"ocorrencias.tsv: {len(linhas)} linhas")


def resumo():
    reg = _ler(REGISTRO)
    print("unidades:", len(reg))
    print("por estado:", dict(collections.Counter(r["estado"] for r in reg)))
    por_rota = collections.defaultdict(collections.Counter)
    for r in reg:
        por_rota[r["rota"]][r["estado"]] += 1
    for k, v in sorted(por_rota.items()):
        print(f"  {k}: {dict(v)}")
    cls = collections.Counter(r["classificacao"] for r in reg if r["estado"] in (CONF, SUSP))
    print("classificações (confirmadas/suspeitas):", dict(cls))


def ler(cenas):
    reg = {(r["cena"], int(r["idx"])): r["estado"] for r in _ler(REGISTRO)}
    for cena in cenas:
        _, ents = tradfile.parse(CENAS / f"{cena}.txt")
        print(f"== {cena}")
        for e in ents:
            est = reg[(cena, e.idx)]
            marca = "" if est == NE else f" [{est.split(' —')[0]}]"
            if est == FORA:
                print(f"@{e.idx}{marca}")
                continue
            print(f"@{e.idx} {e.speaker_jp or e.kind}{marca}\n  JP: {e.jp}\n  PT: {e.pt}")


if __name__ == "__main__":
    acao = sys.argv[1] if len(sys.argv) > 1 else "resumo"
    {"iniciar": iniciar, "ocorrencias": ocorrencias, "resumo": resumo}.get(acao, lambda: None)()
    if acao == "aplicar":
        aplicar(sys.argv[2])
    elif acao == "ler":
        ler(sys.argv[2:])
