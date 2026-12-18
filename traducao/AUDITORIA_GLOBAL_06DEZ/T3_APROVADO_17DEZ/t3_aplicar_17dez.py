#!/usr/bin/env python3
"""T-3 (17/12/2026) — aplica a alternativa A APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md):
nome 『ＣＧコメンタリーその２』 padronizado como "Comentários de CG 2" — altera SÓ o D1 3213 e o D2 3253 (pt + NT) nos envpsp.tsv
oficiais; as outras 4 ocorrências (D1 4714/4716, D2 4765/4767) já estão assim e não são tocadas. Sem ISO.
Validação por disco: (1) só 1 linha muda (bytes); (2) envpsp.dat montado em memória como no construtor (D1 com fallback EN; D2 --base-jp,
sem fallback; com o envpsp_numeros.tsv) antes × depois: mesma estrutura, só o token alterado difere, e as 6 ocorrências ficam iguais;
(3) T-2: D1 3215/4545 continuam "Pressione um botão"; (4) T-8: token fora das Dicas; integração simulada = v4 nos tokens das Dicas e
mantém T-2/T-3; (5) informativo: antes, com o patch do HUD, × envpsp de uma ISO de referência (D1 entrega; D2 EXP de 07/12).
Falha → restaura os backups. Saída: AG/T3_COMENTARIOS_CG2_17DEZ/RESULTADO_T3_APLICACAO.json."""
import csv, hashlib, json, shutil, sys, tempfile
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import envpsp, isofs  # noqa: E402
import sobrepor_manifesto as A3  # noqa: E402

H = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/T3_ENVPSP_D1_D2_17DEZ"
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T3_COMENTARIOS_CG2_17DEZ"; T8 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V4_17DEZ"
EXT = ROOT / "build/extraido"; SCR = Path("/tmp/claude-1000/s/122299682802/scratchpad")
REF_ISO = {"1": ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "2": ROOT / "build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso"}
ALVO = {"1": "3213", "2": "3253"}; OUTRAS = {"1": ("4714", "4716"), "2": ("4765", "4767")}
JP = "イベントＣＧをコンプリートしたので_『ＣＧコメンタリーその２』が開放されました。"
RAW_ANTES, RAW_DEPOIS = '""Comentários das CGs 2""', '""Comentários de CG 2""'
PT_DEPOIS = 'Você completou as CGs de evento:_"Comentários de CG 2" foi liberado.'
NT = " | T-3 17/12: alternativa A APROVADA pelo Mike (PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md); antes: 'Comentários das CGs 2'"


def tsv(d):
    return ROOT / f"traducao/disco{d}/sistema/envpsp.tsv"


def montar(d, t):
    with tempfile.TemporaryDirectory(dir=SCR) as x:
        shutil.copy2(t, Path(x) / "envpsp.tsv"); shutil.copy2(tsv(d).with_name("envpsp_numeros.tsv"), Path(x) / "envpsp_numeros.tsv")
        b, _ = envpsp.construir(EXT / f"disco{d}_jp/envpsp.dat", EXT / f"disco{d}_en/envpsp.dat", Path(x) / "envpsp.tsv", fallback_en=(d == "1"))
    return b, envpsp.tokenize(b)[1]


def pts(p):
    return {r["token"]: r["pt"] for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}


def aplicar(d, rel):
    t = tsv(d); bk = H / f"disco{d}_envpsp.tsv"; raw = t.read_bytes()
    if bk.exists():
        assert bk.read_bytes() == raw, f"backup existente ≠ TSV oficial do D{d}"
    else:
        shutil.copy2(t, bk)
    linhas = raw.decode("utf-8").split("\n"); hdr = linhas[0].split("\t"); ip, inn = hdr.index("pt"), hdr.index("nt")
    k = [i for i, ln in enumerate(linhas) if ln.split("\t")[0] == ALVO[d]]; assert len(k) == 1
    c = linhas[k[0]].split("\t"); assert c[1] == JP and c[ip].count(RAW_ANTES) == 1, c
    c[ip] = c[ip].replace(RAW_ANTES, RAW_DEPOIS); c[inn] += NT; linhas[k[0]] = "\t".join(c)
    t.write_bytes("\n".join(linhas).encode("utf-8")); novo = t.read_bytes()
    dl = [i for i, (a, b) in enumerate(zip(raw.decode().split("\n"), novo.decode().split("\n"))) if a != b]
    p = pts(t)
    r = dict(tsv=str(t.relative_to(ROOT)), backup=str(bk.relative_to(ROOT)), sha256_antes=hashlib.sha256(raw).hexdigest(),
             sha256_depois=hashlib.sha256(novo).hexdigest(), linhas_mudadas=len(dl), mesmas_n_linhas=raw.count(b"\n") == novo.count(b"\n"),
             pt_lido_pelo_construtor=p[ALVO[d]], pt_ok=p[ALVO[d]] == PT_DEPOIS,
             seis_ocorrencias_iguais=all('"Comentários de CG 2"' in p[x] and "das CGs" not in p[x] for x in (ALVO[d],) + OUTRAS[d]))
    b0, t0 = montar(d, bk); b1, t1 = montar(d, t)
    dt = [i for i, (x, y) in enumerate(zip(t0, t1)) if x != y]
    r.update(envpsp_n_tokens=(len(t0), len(t1)), envpsp_tokens_diferentes=dt, envpsp_texto_depois=[t1[i][1] for i in dt],
             envpsp_sha_antes=hashlib.sha256(b0).hexdigest(), envpsp_sha_depois=hashlib.sha256(b1).hexdigest())
    # (5) informativo: antes + HUD × ISO de referência
    if REF_ISO[d].exists():
        off = b0.find(A3.HUD_ANTES); bh = b0[:off] + A3.HUD_DEPOIS + b0[off + len(A3.HUD_ANTES):] if b0.count(A3.HUD_ANTES) == 1 else b0
        te = envpsp.tokenize(isofs.read_file(str(REF_ISO[d]), "/PSP_GAME/USRDIR/envpsp.dat"))[1]
        r["info_antes_mais_hud_x_iso_referencia"] = dict(iso=str(REF_ISO[d].relative_to(ROOT)), n=len(te),
                                                         tokens_diferentes=[i for i, (x, y) in enumerate(zip(envpsp.tokenize(bh)[1], te)) if x != y][:50])
    # (3)/(4)
    dic = {x["token"] for x in csv.DictReader(open(T8 / "TOKENS_DICAS.tsv", encoding="utf-8"), delimiter="\t") if x["disco"] == d}
    v4 = pts(T8 / f"envpsp_D{d}_T8_v4.tsv"); sim = {k2: (v4[k2] if k2 in dic else v) for k2, v in p.items()}
    r.update(t8_tokens_dicas=len(dic), fora_das_dicas=ALVO[d] not in dic, t8_simulado_igual_v4=all(sim[x] == v4[x] for x in dic),
             t8_simulado_preserva_T3=sim[ALVO[d]] == PT_DEPOIS)
    if d == "1":
        r["t2_preservado"] = all(p[x] == "Pressione um botão" and sim[x] == "Pressione um botão" for x in ("3215", "4545"))
    ok = (r["linhas_mudadas"] == 1 and r["mesmas_n_linhas"] and r["pt_ok"] and r["seis_ocorrencias_iguais"] and len(t0) == len(t1)
          and dt and all(PT_DEPOIS.replace("_", "\n") == t1[i][1] or PT_DEPOIS == t1[i][1] for i in dt) and len(dt) == 1
          and r["fora_das_dicas"] and r["t8_simulado_igual_v4"] and r["t8_simulado_preserva_T3"] and r.get("t2_preservado", True))
    r["resultado"] = "OK" if ok else "FALHA"
    rel[f"D{d}"] = r
    return ok


def main():
    OUT.mkdir(parents=True, exist_ok=True); H.mkdir(parents=True, exist_ok=True); rel = {}
    ok = all([aplicar("1", rel), aplicar("2", rel)])
    rel["resultado"] = "OK" if ok else "FALHA — restaurados os backups"
    if not ok:
        for d in "12":
            if (H / f"disco{d}_envpsp.tsv").exists():
                shutil.copy2(H / f"disco{d}_envpsp.tsv", tsv(d))
    (OUT / "RESULTADO_T3_APLICACAO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rel, ensure_ascii=False, indent=1))
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
