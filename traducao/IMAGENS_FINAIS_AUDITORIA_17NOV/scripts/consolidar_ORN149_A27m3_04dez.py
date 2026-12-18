#!/usr/bin/env python3
"""ORN149 PODRE — pasta de consolidação da MATRIZ A27m3 = A27m2 (aprovada artisticamente pelo Mike em 04/12) com os 5 px de canal vermelho
corrigidos (opção B autorizada pelo Mike em 04/12). A27m3 e derivados = CANDIDATOS (aguardam a aprovação final do Mike). Só COPIA; nada é
regerado, requantizado ou filtrado. Não sobrescreve nada: a pasta de destino não pode existir. As consolidações anteriores (_J_03dez/,
_K3.2_03dez/, _A27m2_04dez/) ficam intocadas.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, referências, folhas da rodada, histórico
  etapa 2: conferir_ORN149_definitivos_A27m3_04dez.py → conferencia_tecnica.json; folha_ORN149_definitivos_A27m3_04dez.py → folhas;
           prevalidacao_ORN149_A27m3_04dez.py → preparacao_formalizacao/; documentos
  etapa 3: `--scripts` copia o fecho dos imports (versões finais); `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_A27m3_04dez.py [--scripts | --somas]"""
import hashlib, json, sys, tarfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import consolidar_ORN149_K3_2_03dez as CK  # noqa: E402   (sha, cp, fecho reusados sem alteração)

IF, R, REC, SC = CK.IF, CK.R, CK.REC, CK.SC
D = REC / "ORN149_definitivos_A27m3_04dez"; DER = REC / "podre_derivados_A27m3_04dez"
A2C = REC / "ORN149_definitivos_A27m2_04dez"; RODADA = REC / "podre_lettering_J_A27m3_04dez"
DM3 = RODADA / "A27m3"; MATRIZ = DM3 / "ORN149_ornament_J_A27m3.png"
SHA_MATRIZ = "84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90"; MD5_MATRIZ = "871a5a95e091a44653685500787c518a"
SHA_A27M2 = "cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca"
NOVAS = [RODADA.name, DER.name]
SCRIPTS_NOVOS = ["podre_lettering_J_A27m3_04dez.py", "podre_derivados_A27m3_04dez.py", "conferir_ORN149_definitivos_A27m3_04dez.py",
                 "folha_ORN149_definitivos_A27m3_04dez.py", "prevalidacao_ORN149_A27m3_04dez.py", "consolidar_ORN149_A27m3_04dez.py"]
cp, sha = CK.cp, CK.sha


def etapa1():
    assert sha(MATRIZ) == SHA_MATRIZ and hashlib.md5(MATRIZ.read_bytes()).hexdigest() == MD5_MATRIZ
    assert sha(A2C / "ORN149_ornament.png") == SHA_A27M2
    assert not D.exists(); D.mkdir()
    cp(MATRIZ, D / "ORN149_ornament.png"); cp(DER / "ORN149_main.png", D / "ORN149_main.png"); cp(DER / "A/CUT_ORN149.png", D / "CUT_ORN149.png")
    cp(DER / "B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png")
    assert (D / "ORN149_ornament.png").read_bytes() == MATRIZ.read_bytes()
    # a matriz aprovada artisticamente (A27m2), para referência e comparação
    cp(A2C / "ORN149_ornament.png", D / "referencias/A27m2_aprovada_artisticamente/ORN149_ornament_A27m2.png")
    for n in ("ORN149_main.png", "CUT_ORN149.png"):
        cp(A2C / n, D / "referencias/A27m2_aprovada_artisticamente" / f"{n[:-4]}_derivado_A27m2.png")
    # camadas: as da consolidação A27m2 (inclui K3.2, J e rodadas de 04/12) + as dos derivados A27m3 + as da rodada A27m3
    cm = D / "camadas"; trocar = {"pegou_isolado_A.png", "pegou_isolado_B.png", "pequeno_ORN149_main_base_records.png", "pequeno_ORN149_main_linear_integral_DESCARTADO.png"}
    for f in sorted((A2C / "camadas").rglob("*")):
        if f.is_file():
            rel = f.relative_to(A2C / "camadas")
            cp(f, cm / (rel.parent / f"A27m2cons_{f.name}" if str(rel) in trocar else rel))
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for f in sorted(DM3.glob("*")):
        if f.suffix in (".png", ".npz", ".npy"):
            cp(f, cm / "rodadas_04dez/A27m3/A27m3" / f.name)
    for f in sorted((DER / "mapas").glob("*.png")):
        cp(f, D / "mapas" / f.name)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_A27m3.json"); cp(DM3 / "medidas.json", pr / "medidas_matriz_A27m3.json")
    cp(RODADA / "medidas.json", pr / "rodadas_04dez/A27m3/medidas.json"); cp(DM3 / "medidas.json", pr / "rodadas_04dez/A27m3/A27m3/medidas.json")
    for f in sorted((A2C / "parametros").rglob("*")):
        if f.is_file():
            cp(f, pr / "A27m2cons" / f.relative_to(A2C / "parametros"))
    cp(A2C / "conferencia_tecnica.json", pr / "A27m2cons/conferencia_tecnica_A27m2.json")
    m3 = json.loads((DM3 / "medidas.json").read_text(encoding="utf-8"))
    par = json.loads((A2C / "parametros/parametros_composicao_A27m2.json").read_text(encoding="utf-8"))
    par["matriz"] = dict(arquivo="podre_lettering_J_A27m3_04dez/A27m3/ORN149_ornament_J_A27m3.png", sha256=SHA_MATRIZ, md5=MD5_MATRIZ, bytes=MATRIZ.stat().st_size,
                         estado="CANDIDATA — A27m2 (aprovada artisticamente em 04/12) com os 5 px de canal corrigidos (opção B autorizada pelo Mike em 04/12); aguarda a aprovação final do Mike")
    par["matriz_aprovada_artisticamente"] = dict(arquivo="podre_lettering_J_A27m2_04dez/A27m2/ORN149_ornament_J_A27m2.png", sha256=SHA_A27M2, md5="af4c623f9fef0055314d02c35f377d48")
    par["cadeia_da_matriz"] = par["cadeia_da_matriz"][:-1] + [
        "podre_lettering_J_A27m2_04dez A27m2 (cbe8a72b…) — A27m + 4 px do Mike (topo do D, base do O) — APROVADA artisticamente (04/12)",
        "podre_lettering_J_A27m3_04dez A27m3 (84d36b9c…) — A27m2 + 5 px de canal vermelho (critério K3.2, régua do ROTTEN) — CANDIDATA"]
    par["correcao_canais"] = dict(criterio="canais_podre_03dez.corrige (o da K3.2, sem alteração): média ponderada por alfa dos vizinhos 8-conexos de contorno vermelho puro "
                                           "(R ≥ 200, G e B ≤ 16, α ≥ 128), fora das letras e dos outros defeitos; cor existente mais próxima",
                                  regua_ROTTEN={"w < 3": 191, "3 ≤ w < 4": 104, "margem": 24}, px=m3["correcao_canais"], canais=m3["canais"])
    (pr / "parametros_composicao_A27m3.json").write_text(json.dumps(par, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (pr / "parametros_composicao_A27m3.json").chmod(0o444)
    # referências: as da consolidação A27m2 (JP, EN, Mike)
    for f in sorted((A2C / "referencias").rglob("*")):
        if f.is_file():
            cp(f, D / "referencias" / f.relative_to(A2C / "referencias"))
    # histórico: tar da rodada A27m3, dos derivados A27m3 e da consolidação A27m2 inteira MENOS o tar dela (fica no lugar; sha256 no índice)
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_A27m3_e_consolidacao_A27m2.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + [A2C.name]:
            for f in sorted((REC / d).rglob("*")):
                if not f.is_file():
                    continue
                arc = str(f.relative_to(REC))
                if f.parent == A2C / "historico" and f.suffix == ".tar":
                    linhas.append(f"{arc}\t{sha(f)}\tNAO_INCLUIDO_NO_TAR (fica no lugar; já contém as rodadas de 04/12 e a consolidação K3.2)"); continue
                t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar")
    tp.chmod(0o444)
    (h / "INDICE_HISTORICO.tsv").write_text("caminho_relativo_a_records\tsha256\tsituacao\n" + "\n".join(linhas) + "\n", encoding="utf-8"); (h / "INDICE_HISTORICO.tsv").chmod(0o444)
    print("ok;", len(linhas), "arquivos no índice do histórico")


def scripts():
    raizes = SCRIPTS_NOVOS + [f.name for f in sorted((A2C / "scripts").glob("*.py")) if (SC / f.name).exists()]
    fs = CK.fecho(raizes)
    for f in fs:
        cp(f, D / "scripts" / f.name)
    for f in sorted((A2C / "scripts").iterdir()):
        if not (D / "scripts" / f.name).exists():
            cp(f, D / "scripts" / f.name)
    print(len(fs), "scripts")


def somas():
    fs = sorted(p for p in D.rglob("*") if p.is_file() and p.name not in ("SHA256SUMS", "MD5SUMS"))
    for nome, fn in (("SHA256SUMS", hashlib.sha256), ("MD5SUMS", hashlib.md5)):
        q = D / nome
        assert not q.exists(), q
        q.write_text("".join(f"{fn(p.read_bytes()).hexdigest()}  {p.relative_to(D)}\n" for p in fs)); q.chmod(0o444)
    print(len(fs), "arquivos nas somas")


if __name__ == "__main__":
    somas() if "--somas" in sys.argv else (scripts() if "--scripts" in sys.argv else etapa1())
