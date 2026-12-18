#!/usr/bin/env python3
"""Comparação completa 22NOV_ao × 22NOV_ap (04/12), somente leitura dos manifestos.
Confere: mesmo nº de linhas e de colunas; cabeçalho igual; toda linha fora de {482, 550, 551} idêntica byte a byte; nessas 3 linhas,
recurso/grupo/original_jp/destino_integracao iguais e os arquivos novos com md5/sha256 conferidos no disco; nenhuma palavra de
TEXTO_PENDENTE da A3 em aprovacao_visual das 3 linhas; contagem de linhas pendentes da A3 (ao × ap) por disco.
Saídas (não sobrescreve): IF/COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.tsv (uma linha por célula alterada) e .md (resumo).
  build/venv/bin/python comparar_manifestos_22nov_ao_ap.py"""
import hashlib, json, re
from pathlib import Path
IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
AN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv"; AO = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv"
SHA = {AN: "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d", AO: "293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b"}
OUT_TSV = IF / "COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.tsv"; OUT_MD = OUT_TSV.with_suffix(".md")
AUTORIZADAS = {482: "CUT_ORN149.gim", 550: "image_ornament/ORN149.gim", 551: "image_main/ORN149.gim"}
FIXAS = ["disco", "recurso", "grupo", "original_jp", "destino_integracao"]
TEXTO_PENDENTE = re.compile(r"CANDIDATA|aguarda|conferir|pendente|derivado")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert not OUT_TSV.exists() and not OUT_MD.exists()
for p, s in SHA.items(): assert sha(p) == s, p
la, lo = AN.read_text(encoding="utf-8").split("\n"), AO.read_text(encoding="utf-8").split("\n")
assert len(la) == len(lo) == 578 and la[0] == lo[0]
cab = la[0].split("\t"); assert len(cab) == 12
celulas, linhas_dif = [], []
pend = {"ao": {}, "ap": {}}
for i, (a, o) in enumerate(zip(la, lo), 1):
    for nome, l in (("ao", a), ("ap", o)):
        c = l.split("\t")
        if i > 1 and len(c) >= 12 and TEXTO_PENDENTE.search(c[8]): pend[nome][c[0]] = pend[nome].get(c[0], 0) + 1
    if a == o: continue
    linhas_dif.append(i)
    ca, co = a.split("\t"), o.split("\t"); assert len(ca) == len(co) == 12, i
    for k, (x, y) in enumerate(zip(ca, co)):
        if x != y: celulas.append((i, co[1], cab[k], x, y))
assert linhas_dif == sorted(AUTORIZADAS), linhas_dif
verif = {}
for n, rec in AUTORIZADAS.items():
    ca, co = la[n - 1].split("\t"), lo[n - 1].split("\t"); d = dict(zip(cab, co))
    assert co[0] == "2" and co[1] == rec
    for f in FIXAS: assert ca[cab.index(f)] == co[cab.index(f)], (n, f)
    b = (ROOT / d["caminho_completo"]).read_bytes() if not d["caminho_completo"].startswith("/") else Path(d["caminho_completo"]).read_bytes()
    assert hashlib.md5(b).hexdigest() == d["md5"] and hashlib.sha256(b).hexdigest() == d["sha256"], n
    assert (ROOT / d["candidata_escolhida"]).resolve() == Path(d["caminho_completo"]).resolve(), n
    assert "ORN149_definitivos_A27m4_04dez" in d["candidata_escolhida"] and not TEXTO_PENDENTE.search(d["aprovacao_visual"]), n
    verif[n] = dict(recurso=rec, destino=d["destino_integracao"], md5_ao=ca[cab.index("md5")], md5_ap=d["md5"],
                    colunas_alteradas=[c[2] for c in celulas if c[0] == n])
with OUT_TSV.open("w", encoding="utf-8") as f:
    f.write("linha\trecurso\tcoluna\tvalor_22NOV_ao\tvalor_22NOV_ap\n")
    for c in celulas: f.write("\t".join(map(str, c)) + "\n")
res = dict(ao=str(AN.relative_to(ROOT)), sha256_ao=SHA[AN], ap=str(AO.relative_to(ROOT)), sha256_ap=SHA[AO], linhas=len(la),
           linhas_alteradas=linhas_dif, celulas_alteradas=len(celulas), verificacao=verif,
           pendentes_texto_A3={k: dict(sorted(v.items())) for k, v in pend.items()}, ok=True)
md = ["# Comparação completa dos manifestos 22NOV_ao × 22NOV_ap (04/12)", "",
      f"- ao: `{res['ao']}` sha256 {SHA[AN]} (intocado)", f"- ap: `{res['ap']}` sha256 {SHA[AO]}",
      f"- {len(la)} linhas nos dois (cabeçalho igual, 12 colunas); **linhas alteradas: {linhas_dif}** — só as 3 do ORN149 autorizadas; as outras "
      f"{len(la) - 3} linhas são idênticas byte a byte.",
      f"- {len(celulas)} células alteradas (detalhe em `{OUT_TSV.name}`). Inalterados nas 3 linhas: {', '.join(FIXAS)}.",
      f"- Linhas com texto pendente da A3 (coluna aprovacao_visual), por disco: ao {res['pendentes_texto_A3']['ao']} → ap {res['pendentes_texto_A3']['ap']}.", "",
      "| linha | recurso | destino | md5 ao | md5 ap | colunas alteradas |", "|---|---|---|---|---|---|"]
md += [f"| {n} | {v['recurso']} | {v['destino']} | {v['md5_ao'][:8]}… | {v['md5_ap'][:8]}… | {', '.join(v['colunas_alteradas'])} |" for n, v in verif.items()]
md += ["", "Arquivos novos conferidos no disco (md5 e sha256) e caminho relativo = caminho absoluto. Gerado por "
       "`scripts/comparar_manifestos_22nov_ao_ap.py` (somente leitura dos manifestos).", "", "```json", json.dumps(res, ensure_ascii=False, indent=1), "```", ""]
OUT_MD.write_text("\n".join(md), encoding="utf-8")
for p in (OUT_TSV, OUT_MD): p.chmod(0o444)
print(json.dumps(res, ensure_ascii=False, indent=1))
