#!/usr/bin/env python3
"""T-2 (17/12/2026) — aplica a alternativa A APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md) no envpsp oficial do D1:
tokens 3215 e 4545: "Aperte um botão." → "Pressione um botão" (+ NT). Nada mais muda (as outras 12 ocorrências e as instruções com
botão específico ficam intactas). Sem ISO; a entrega do D1 não muda (só um build novo do D1).
Validação: (1) só as 2 linhas mudam (bytes); (2) envpsp.dat montado em memória (envpsp.construir, como no construtor) antes × depois:
mesma estrutura, só os tokens 3215/4545 diferentes; o "antes" comparado com o envpsp.dat da entrega do D1; (3) T-8: 3215/4545 fora dos
285 tokens das Dicas; integração do T-8 simulada em memória sobre o TSV novo = v4 aprovada nos 285 e mantém 3215/4545.
Falha → restaura o backup. Saída: AG/T2_APERTE_PRESSIONE_17DEZ/RESULTADO_T2_APLICACAO.json."""
import csv, hashlib, json, shutil, sys
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
import envpsp, isofs  # noqa: E402

TSV = ROOT / "traducao/disco1/sistema/envpsp.tsv"; BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T2_ENVPSP_D1_17DEZ"
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T2_APERTE_PRESSIONE_17DEZ"; T8 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V4_17DEZ"
EXT = ROOT / "build/extraido"; ENTREGA = ROOT / "entrega/Oreimo_Disco1_PTBR.iso"
TOK = ("3215", "4545"); ANTES, DEPOIS = "Aperte um botão.", "Pressione um botão"
NT = " | T-2 17/12: alternativa A APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md); antes: 'Aperte um botão.'"


def montar(tsv):
    """como o construtor: o envpsp.construir lê o envpsp_numeros.tsv da MESMA pasta do TSV → monta numa pasta temporária
    com o TSV dado + o envpsp_numeros.tsv oficial"""
    import tempfile
    with tempfile.TemporaryDirectory(dir="/tmp/claude-1000/s/122299682802/scratchpad") as d:
        shutil.copy2(tsv, Path(d) / "envpsp.tsv"); shutil.copy2(TSV.with_name("envpsp_numeros.tsv"), Path(d) / "envpsp_numeros.tsv")
        b, _ = envpsp.construir(EXT / "disco1_jp/envpsp.dat", EXT / "disco1_en/envpsp.dat", Path(d) / "envpsp.tsv", fallback_en=True)
    return b, envpsp.tokenize(b)[1]


def main():
    OUT.mkdir(parents=True, exist_ok=True); BK.mkdir(parents=True, exist_ok=True)
    bk = BK / "envpsp.tsv"; raw = TSV.read_bytes()
    if bk.exists():
        assert bk.read_bytes() == raw, "backup existente ≠ TSV oficial atual"     # backup da 1ª tentativa (restaurada), idêntico
    else:
        shutil.copy2(TSV, bk)
    linhas = raw.decode("utf-8").split("\n"); hdr = linhas[0].split("\t"); ip, inn = hdr.index("pt"), hdr.index("nt")
    mud = []
    for k, ln in enumerate(linhas):
        c = ln.split("\t")
        if c[0] in TOK:
            assert c[ip] == ANTES and c[1] == "ボタンを押してください" and '"' not in ln, ln
            c[ip] = DEPOIS; c[inn] = c[inn] + NT; linhas[k] = "\t".join(c); mud.append(c[0])
    assert sorted(mud) == sorted(TOK), mud
    TSV.write_bytes("\n".join(linhas).encode("utf-8"))
    novo = TSV.read_bytes()
    dif_linhas = [i for i, (a, b) in enumerate(zip(raw.decode().split("\n"), novo.decode().split("\n"))) if a != b]
    rel = dict(tsv=str(TSV.relative_to(ROOT)), backup=str(bk.relative_to(ROOT)), sha256_antes=hashlib.sha256(raw).hexdigest(),
               sha256_depois=hashlib.sha256(novo).hexdigest(), linhas_mudadas=len(dif_linhas), mesmas_n_linhas=raw.count(b"\n") == novo.count(b"\n"))
    # (2) envpsp.dat em memória
    b0, t0 = montar(bk); b1, t1 = montar(TSV)
    ent = isofs.read_file(str(ENTREGA), "/PSP_GAME/USRDIR/envpsp.dat")
    dt = [i for i, (x, y) in enumerate(zip(t0, t1)) if x != y]
    rel.update(envpsp_n_tokens=(len(t0), len(t1)), envpsp_tokens_diferentes=dt, envpsp_textos_depois=[str(t1[i])[:80] for i in dt],
               envpsp_antes_igual_entrega_D1=b0 == ent, envpsp_sha_antes=hashlib.sha256(b0).hexdigest(), envpsp_sha_depois=hashlib.sha256(b1).hexdigest())
    # (3) T-8
    dic = {r["token"] for r in csv.DictReader(open(T8 / "TOKENS_DICAS.tsv", encoding="utf-8"), delimiter="\t") if r["disco"] == "1"}
    v4 = {r["token"]: r for r in csv.DictReader(open(T8 / "envpsp_D1_T8_v4.tsv", encoding="utf-8"), delimiter="\t")}
    of = {r["token"]: r for r in csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t")}
    sim = {t: (v4[t]["pt"] if t in dic else r["pt"]) for t, r in of.items()}
    rel.update(t8_tokens_dicas=len(dic), t2_fora_das_dicas=not (set(TOK) & dic),
               t8_simulado_preserva_T2=all(sim[t] == DEPOIS for t in TOK),
               t8_simulado_igual_v4_nos_285=all(sim[t] == v4[t]["pt"] for t in dic))
    ok = (rel["linhas_mudadas"] == 2 and rel["mesmas_n_linhas"] and len(t0) == len(t1) and len(dt) == 2
          and all(DEPOIS in str(t1[i]) for i in dt) and rel["t2_fora_das_dicas"] and rel["t8_simulado_preserva_T2"] and rel["t8_simulado_igual_v4_nos_285"])
    rel["resultado"] = "OK" if ok else "FALHA — restaurado do backup"
    if not ok:
        shutil.copy2(bk, TSV)
    (OUT / "RESULTADO_T2_APLICACAO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rel, ensure_ascii=False, indent=1))
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
