#!/usr/bin/env python3
"""ORN149 PODRE — pasta de consolidação da MATRIZ A27m2 (aprovada definitivamente pelo Mike em 04/12 como matriz artística FINAL, em
substituição à J — formalizada no 22NOV_ao — e à K3.2 — aprovada em 03/12, consolidada, nunca formalizada). Só COPIA; nada é regerado,
requantizado ou filtrado. Não sobrescreve nada: a pasta de destino não pode existir. As consolidações anteriores (…, _J_03dez/,
_K3.2_03dez/) ficam intocadas.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, scripts (fecho dos imports), referências, folhas, histórico
  etapa 2: conferir_ORN149_definitivos_A27m2_04dez.py → conferencia_tecnica.json; folha_ORN149_definitivos_A27m2_04dez.py → folhas;
           prevalidacao_ORN149_A27m2_04dez.py → preparacao_formalizacao/; documentos (escritos à mão)
  etapa 3: `--scripts` copia o fecho dos imports (versões finais); `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_A27m2_04dez.py [--scripts | --somas]"""
import hashlib, json, sys, tarfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import consolidar_ORN149_K3_2_03dez as CK  # noqa: E402   (sha, cp, fecho reusados sem alteração)

IF, R, REC, SC = CK.IF, CK.R, CK.REC, CK.SC
D = REC / "ORN149_definitivos_A27m2_04dez"; DER = REC / "podre_derivados_A27m2_04dez"
K32 = REC / "ORN149_definitivos_K3.2_03dez"; JD = REC / "ORN149_definitivos_J_03dez"
DM2 = REC / "podre_lettering_J_A27m2_04dez/A27m2"; MATRIZ = DM2 / "ORN149_ornament_J_A27m2.png"
SHA_MATRIZ = "cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca"; MD5_MATRIZ = "af4c623f9fef0055314d02c35f377d48"
# rodadas de 04/12 (criadas depois da consolidação K3.2, 23:00 de 03/12), em ordem cronológica: (pasta, rótulo)
RODADAS = [("podre_lettering_J_desce_04dez", "J_desce"), ("podre_lettering_J_refino_04dez", "J_refino"), ("podre_lettering_J_anexo27_04dez", "anexo27"),
           ("podre_lettering_J_A27_peP_04dez", "A27_peP"), ("podre_lettering_J_A27r_04dez", "A27r"), ("podre_lettering_J_A27m_04dez", "A27m"),
           ("podre_lettering_J_A27m2_04dez", "A27m2")]
NOVAS = [p for p, _ in RODADAS] + ["podre_derivados_A27m2_04dez"]
REFS_MIKE = ["ORN149_ref_J_posicao_anexo27_04dez.png", "ORN149_ref_A27peP_branco_P_04dez.png", "ORN149_ref_A27m_D_topo_O_base_04dez.png"]
SCRIPTS_NOVOS = ["podre_lettering_J_desce_04dez.py", "folha_podre_J_desce_04dez.py", "podre_lettering_J_refino_04dez.py", "folha_podre_J_refino_04dez.py",
                 "podre_lettering_J_anexo27_04dez.py", "folha_podre_J_anexo27_04dez.py", "podre_lettering_J_A27_peP_04dez.py", "folha_podre_J_A27_peP_04dez.py",
                 "podre_lettering_J_A27r_04dez.py", "folha_podre_J_A27r_04dez.py", "podre_lettering_J_A27m_04dez.py", "folha_podre_J_A27m_04dez.py",
                 "podre_lettering_J_A27m2_04dez.py", "folha_podre_J_A27m2_04dez.py", "podre_derivados_A27m2_04dez.py",
                 "conferir_ORN149_definitivos_A27m2_04dez.py", "folha_ORN149_definitivos_A27m2_04dez.py", "prevalidacao_ORN149_A27m2_04dez.py",
                 "consolidar_ORN149_A27m2_04dez.py"]
cp, sha = CK.cp, CK.sha


def etapa1():
    assert sha(MATRIZ) == SHA_MATRIZ and hashlib.md5(MATRIZ.read_bytes()).hexdigest() == MD5_MATRIZ
    assert not D.exists(); D.mkdir()
    cp(MATRIZ, D / "ORN149_ornament.png"); cp(DER / "ORN149_main.png", D / "ORN149_main.png"); cp(DER / "A/CUT_ORN149.png", D / "CUT_ORN149.png")
    cp(DER / "B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png")
    assert (D / "ORN149_ornament.png").read_bytes() == MATRIZ.read_bytes()
    # camadas: as da consolidação K3.2 (que já inclui as da J) + as das rodadas de 04/12 + as dos derivados A27m2
    cm = D / "camadas"; trocar = {"pegou_isolado_A.png", "pegou_isolado_B.png", "pequeno_ORN149_main_base_records.png", "pequeno_ORN149_main_linear_integral_DESCARTADO.png"}
    for f in sorted((K32 / "camadas").iterdir()):
        cp(f, cm / (f"K3.2cons_{f.name}" if f.name in trocar else f.name))
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for pasta, rot in RODADAS:
        for f in sorted((REC / pasta).rglob("*")):
            if f.is_file() and f.parent.name not in ("folhas", "scripts") and f.suffix in (".npz", ".npy", ".png") and not f.name.startswith("REFERENCIA_"):
                rel = f.relative_to(REC / pasta); cp(f, cm / "rodadas_04dez" / rot / rel)
    for f in sorted((DER / "mapas").glob("*.png")):
        cp(f, D / "mapas" / f.name)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_A27m2.json"); cp(DM2 / "medidas.json", pr / "medidas_matriz_A27m2.json")
    for pasta, rot in RODADAS:
        for f in sorted((REC / pasta).rglob("medidas.json")):
            rel = f.relative_to(REC / pasta); cp(f, pr / "rodadas_04dez" / rot / rel)
    for f in sorted((K32 / "parametros").rglob("*")):        # parâmetros da consolidação K3.2 (inclui J/, F1/, anexo24/)
        if f.is_file():
            cp(f, pr / "K3.2" / f.relative_to(K32 / "parametros"))
    m2 = json.loads((DM2 / "medidas.json").read_text(encoding="utf-8"))
    par = dict(matriz=dict(arquivo="podre_lettering_J_A27m2_04dez/A27m2/ORN149_ornament_J_A27m2.png", sha256=SHA_MATRIZ, md5=MD5_MATRIZ, bytes=MATRIZ.stat().st_size,
                           estado="APROVADA definitivamente pelo Mike em 04/12 como matriz artística FINAL do ORN149, em substituição à J e à K3.2; trabalho artístico encerrado"),
               cadeia_da_matriz=["… cadeia até a J: ver parametros/K3.2/J/parametros_composicao_J.json",
                                 "podre_lettering_desenho_03dez/J (cb832959…; aprovada e formalizada no 22NOV_ao)",
                                 "[ramo K: K1/K2/K3 → K3.1 → K3.1.1 → K3.2 (ae50a9f4…, aprovada 03/12, consolidada, NUNCA formalizada; substituída pela A27m2)]",
                                 "podre_lettering_J_desce_04dez J_d2/J_d3/J_d4 (J descida 2/3/4 px com a caveira; retorno à composição da J)",
                                 "podre_lettering_J_refino_04dez R1/R2/R3 (descida + deslocamento horizontal para não morder o P)",
                                 "podre_lettering_J_anexo27_04dez A27 (29b63e90…) / A27b — posição medida no Paint do Mike (anexo 27): letras (3, 1), caveira (1, −1)",
                                 "podre_lettering_J_A27_peP_04dez A27_peP (03e90f80…) — pé do P refeito pelo pé do R do EN",
                                 "podre_lettering_J_A27r_04dez A27r (f00effbb…) — O regularizado (elipse própria, área mantida); pé em U e faixa J (NÃO adotados)",
                                 "podre_lettering_J_A27m_04dez A27m (cc82f7d1…) — A27_peP + O da A27r + 19 px do Mike + fundo limpo acima do P + contorno cabeça×P",
                                 "podre_lettering_J_A27m2_04dez A27m2 (cbe8a72b…) — A27m + 4 px do Mike (topo do D, base do O) — APROVADA DEFINITIVAMENTE"],
               posicao=dict(letras_dy_dx_em_relacao_a_J=[3, 1], caveira_dy_dx_em_relacao_a_J=[1, -1], letras=m2["letras"], caveira=m2["caveira"], vaos=m2["vaos"],
                            margem_direita_E=m2["margem_direita_E"], miolo=m2["miolo"]),
               retoques_do_Mike_aplicados=dict(A27m=json.loads((REC / "podre_lettering_J_A27m_04dez/A27m/medidas.json").read_text(encoding="utf-8"))["correcoes"]["retoque_Mike"],
                                              A27m2=m2["retoque_Mike"]),
               pequeno=dict(metodo="records_pequenos.pequeno + na_paleta (base e paleta EN) + valores da redução linear BICUBIC só no miolo",
                            caixa_letras="[0:80, 50:128]", limiar_cobertura=0.65, enquadramento="48×48 em x 0; colunas 48–63 transparentes"),
               cutin=dict(camada="podre_pegou_limpo_02dez/camada_pegou.npz (sha256 3ea7cb81…)", composicao="cut_pm = Pegou_pm + (1 − alfa)·matriz_pm",
                          opacos="bytes do cut aprovado (lote_final_c_30nov/D2/CUT_ORN149.png)", quantizacao="paleta_refinada; cores dos opacos fixas",
                          transparente=[221, 0, 0, 0],
                          B=dict(seis_px=[[127, 57, 58], [119, 125, 110], [117, 126, 110], [127, 67, 58], [127, 68, 19], [87, 127, 19]],
                                 quantizacao="cinza-sombra (129,127,126,α) da paleta de A mais próximo; empate mantém")))
    (pr / "parametros_composicao_A27m2.json").write_text(json.dumps(par, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (pr / "parametros_composicao_A27m2.json").chmod(0o444)
    # referências: as da K3.2 (inclui as da J) + os três Paint do Mike de 04/12
    for f in sorted((K32 / "referencias").rglob("*")):
        if f.is_file():
            cp(f, D / "referencias" / f.relative_to(K32 / "referencias"))
    for n in REFS_MIKE:
        cp(IF / "referencias_mike" / n, D / "referencias/mike" / n)
    # folhas: derivados A27m2 + todas as rodadas de 04/12 (prefixadas pela rodada); as da K3.2/J ficam nas consolidações delas
    for f in sorted((DER / "folhas").glob("*.png")) if (DER / "folhas").exists() else []:
        cp(f, D / "folhas" / f.name)
    for pasta, rot in RODADAS:
        for f in sorted((REC / pasta / "folhas").glob("*.png")):
            cp(f, D / "folhas/rodadas_04dez" / f"{rot}__{f.name}")
    # histórico: tar das pastas de 04/12 + a consolidação K3.2 inteira MENOS o tar dela (fica no lugar; caminho e sha256 no índice)
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_rodadas_04dez_e_consolidacao_K3.2.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + [K32.name]:
            for f in sorted((REC / d).rglob("*")):
                if not f.is_file():
                    continue
                arc = str(f.relative_to(REC))
                if f.parent == K32 / "historico" and f.suffix == ".tar":
                    linhas.append(f"{arc}\t{sha(f)}\tNAO_INCLUIDO_NO_TAR (fica no lugar; já contém as pastas anteriores)"); continue
                t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar")
        for n in REFS_MIKE:
            f = IF / "referencias_mike" / n; arc = f"_referencias_mike/{n}"; t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar (referência pintada pelo Mike)")
    tp.chmod(0o444)
    (h / "INDICE_HISTORICO.tsv").write_text("caminho_relativo_a_records\tsha256\tsituacao\n" + "\n".join(linhas) + "\n", encoding="utf-8"); (h / "INDICE_HISTORICO.tsv").chmod(0o444)
    print("ok;", len(linhas), "arquivos no índice do histórico")


def scripts():
    """fecho dos imports dos scripts novos (depois da auditoria e das folhas, para copiar a versão final de cada um)"""
    # scripts: fecho dos novos + os da consolidação K3.2 que ainda existem em scripts/; o resto da K3.2 é copiado de lá
    raizes = SCRIPTS_NOVOS + [f.name for f in sorted((K32 / "scripts").glob("*.py")) if (SC / f.name).exists()]
    fs = CK.fecho(raizes)
    for f in fs:
        cp(f, D / "scripts" / f.name)
    for f in sorted((K32 / "scripts").iterdir()):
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
