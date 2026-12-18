#!/usr/bin/env python3
"""ORN149 PODRE — nova pasta de consolidação da MATRIZ K3.2 (aprovada definitivamente pelo Mike em 03/12 como nova matriz artística,
em substituição à J). Só COPIA; nada é regerado, requantizado ou filtrado. Não sobrescreve nada: a pasta de destino não pode existir.
As consolidações anteriores (ORN149_definitivos_03dez/, _anexo24_03dez/, _F1_03dez/, _J_03dez/ — esta formalizada no 22NOV_ao) ficam
intocadas.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, scripts (fecho dos imports), referências, folhas, histórico
  etapa 2: conferir_ORN149_definitivos_K3_2_03dez.py → conferencia_tecnica.json; documentos (escritos à mão)
  etapa 3: `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_K3_2_03dez.py [--somas]"""
import hashlib, json, shutil, sys, tarfile
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; R = IF.parents[1]; REC = IF / "candidatas/d2/records"; SC = IF / "scripts"
D = REC / "ORN149_definitivos_K3.2_03dez"; DER = REC / "podre_derivados_K3.2_03dez"; ANT = REC / "ORN149_definitivos_J_03dez"
K32R = REC / "podre_lettering_K3.2_03dez"; DK = K32R / "K3.2"; K311 = K32R / "K3.1.1"; K31 = REC / "podre_lettering_K3.1_03dez"
KR = REC / "podre_lettering_K_03dez"; CONF = REC / "podre_lettering_K3.2_conferencia_03dez"
MATRIZ = DK / "ORN149_ornament_K3.2.png"
SHA_MATRIZ = "ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855"; MD5_MATRIZ = "176641e30ca0b90020081c66e1f058a6"
# pastas criadas depois da consolidação da J (19:13 de 03/12), em ordem cronológica
NOVAS = ["podre_lettering_K_03dez_v1_rascunho", "podre_lettering_K_03dez", "podre_lettering_K3.1_03dez", "podre_lettering_K3.2_03dez",
         "podre_lettering_K3.2_conferencia_03dez", "podre_derivados_K3.2_03dez"]
# saídas intermediárias descartadas (erros corrigidos durante as rodadas K3.1/K3.2), guardadas só no scratchpad da sessão
SCRATCH = Path("/tmp/claude-1000/s/522754439241/scratchpad/k")
DESCARTADOS = ["K3.1_v0_miolo_errado", "K3.1_v1_texto_metrica", "K3.2_v0_alvo185", "K3.2_v1_poscheck", "K3.2_v2_conect4"]
SCRIPTS_NOVOS = ["podre_lettering_K_03dez.py", "folha_podre_lettering_K_03dez.py", "podre_lettering_K3_1_03dez.py", "auditoria_canais_K3_1_03dez.py",
                 "folha_podre_K3_1_03dez.py", "podre_lettering_K3_2_03dez.py", "canais_podre_03dez.py", "folha_podre_K3_2_03dez.py",
                 "folha_podre_K3_2_conferencia_03dez.py", "podre_derivados_K3_2_03dez.py", "folha_podre_derivados_K3_2_03dez.py",
                 "conferir_ORN149_definitivos_K3_2_03dez.py", "consolidar_ORN149_K3_2_03dez.py",
                 # cadeia da J e da sua formalização (só referência; NÃO executar nesta etapa)
                 "conferencia_final_ORN149_J_03dez.py", "manifesto_ORN149_22nov_ao.py", "comparar_manifestos_22nov_an_ao.py",
                 "validacao_tecnica_ORN149_22nov_ao.py"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cp(src, dst):
    dst = Path(dst); dst.parent.mkdir(parents=True, exist_ok=True)
    assert not dst.exists(), dst
    shutil.copy2(src, dst); dst.chmod(0o444); assert sha(dst) == sha(src)


def fecho(raizes):
    import ast
    bases = [SC, R / "ferramentas", R / "ferramentas/oreimo_core", R / "ferramentas/ppsspp"]
    def acha(nome):
        for b in bases:
            q = b / (nome.split(".")[0] + ".py")
            if q.exists():
                return q.resolve()
    fila = [(SC / s).resolve() for s in raizes if (SC / s).exists()]; achados = set()
    while fila:
        f = fila.pop()
        if f in achados:
            continue
        achados.add(f)
        for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
            nomes = [a.name for a in n.names] if isinstance(n, ast.Import) else ([n.module] if isinstance(n, ast.ImportFrom) and n.module else [])
            if isinstance(n, ast.ImportFrom) and n.module and n.module.endswith("oreimo_core"):
                nomes += [a.name for a in n.names]
            for nm in nomes:
                q = acha(nm.split(".")[-1]) if "oreimo_core" in nm else acha(nm)
                if q and q not in achados:
                    fila.append(q)
    return sorted(achados)


def etapa1():
    assert sha(MATRIZ) == SHA_MATRIZ and hashlib.md5(MATRIZ.read_bytes()).hexdigest() == MD5_MATRIZ
    assert not D.exists(); D.mkdir()
    # canônicos (A na raiz; B em alternativa_B/)
    cp(MATRIZ, D / "ORN149_ornament.png"); cp(DER / "ORN149_main.png", D / "ORN149_main.png"); cp(DER / "A/CUT_ORN149.png", D / "CUT_ORN149.png")
    cp(DER / "B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png")
    assert (D / "ORN149_ornament.png").read_bytes() == MATRIZ.read_bytes()
    # camadas: as da consolidação J (mesmos nomes) + as da K3.2
    cm = D / "camadas"
    for f in sorted((ANT / "camadas").iterdir()):
        if f.name not in ("pegou_isolado_A.png", "pegou_isolado_B.png", "pequeno_ORN149_main_base_records.png", "pequeno_ORN149_main_linear_integral_DESCARTADO.png"):
            cp(f, cm / f.name)
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for f in sorted(DK.iterdir()):
        if f.name not in ("ORN149_ornament_K3.2.png", "medidas.json"):
            cp(f, cm / f"K3.2_{f.name}")
    for n in ("letras_8x.npz", "mascara_regiao.png", "ORN149_ornament_K3.1.1.png"):
        cp(K311 / n, cm / f"K3.1.1_{n}")
    for f in sorted(K31.glob("*.npz")) + sorted(K31.glob("ORN149_ornament_K3.1.png")):
        cp(f, cm / f"K3.1_{f.name}")
    for k in ("K1", "K2", "K3"):
        for f in sorted((KR / k).glob("*.npz")) + sorted((KR / k).glob("ORN149_ornament_*.png")):
            cp(f, cm / f"{k}_{f.name}")
    for f in sorted((DER / "mapas").glob("*.png")):
        cp(f, D / "mapas" / f.name)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_K3.2.json"); cp(DK / "medidas.json", pr / "medidas_matriz_K3.2.json")
    cp(K32R / "medidas.json", pr / "podre_lettering_K3.2_03dez__medidas.json"); cp(K311 / "medidas.json", pr / "podre_lettering_K3.2_03dez__K3.1.1__medidas.json")
    cp(K31 / "medidas.json", pr / "podre_lettering_K3.1_03dez__medidas.json")
    for extra in ("auditoria_canais.json",):
        if (K31 / extra).exists():
            cp(K31 / extra, pr / f"podre_lettering_K3.1_03dez__{extra}")
    cp(KR / "medidas.json", pr / "podre_lettering_K_03dez__medidas.json")
    for k in ("K1", "K2", "K3", "J"):
        if (KR / k / "medidas.json").exists():
            cp(KR / k / "medidas.json", pr / f"podre_lettering_K_03dez__{k}__medidas.json")
    cp(CONF / "perfis.json", pr / "podre_lettering_K3.2_conferencia_03dez__perfis.json")
    for f in sorted((ANT / "parametros").rglob("*")):        # parâmetros da consolidação J (inclui F1/ e F1/anexo24/)
        if f.is_file():
            cp(f, pr / "J" / f.relative_to(ANT / "parametros"))
    mk = json.loads((DK / "medidas.json").read_text(encoding="utf-8"))
    par = dict(matriz=dict(arquivo="podre_lettering_K3.2_03dez/K3.2/ORN149_ornament_K3.2.png", sha256=SHA_MATRIZ, md5=MD5_MATRIZ, bytes=MATRIZ.stat().st_size,
                           estado="APROVADA definitivamente pelo Mike em 03/12 como nova matriz artística do ORN149, em substituição à J; trabalho artístico encerrado"),
               cadeia_da_matriz=["… cadeia até a J: ver parametros/J/parametros_composicao_J.json",
                                 "podre_lettering_desenho_03dez/J (cb832959…; aprovada e formalizada no 22NOV_ao)",
                                 "podre_lettering_K_03dez K1/K2/K3 (retoque do Mike: preencher o miolo; K3 b68f1e19…)",
                                 "podre_lettering_K3.1_03dez (K3 + correção só do px (23,70); a024256e…)",
                                 "podre_lettering_K3.2_03dez/K3.1.1 (K3.1 + correção dos canais pela régua do ROTTEN; 60d389d9…)",
                                 "podre_lettering_K3.2_03dez/K3.2 (D menor + correção dos canais; ae50a9f4… — APROVADA DEFINITIVAMENTE)"],
               lettering_K3_2=dict(spec=mk["spec"], escolha_D=mk["escolha_D"], letras=mk["letras"], hierarquia_P_D=mk["hierarquia_P_D"], vaos=mk["vaos"],
                                   contraformas_px2=mk["contraformas_px2"], proximidade_px=mk["proximidade_px"], ocupacao_miolo=mk["ocupacao_miolo"],
                                   colocacao="PK.layout_miolo: letras a FOLGA 1,25 px da personagem e da caveira, acima de y 77; score = |vão médio − alvo| + "
                                             "1,5·|menor − alvo_menor| (D: alvo_menor 2,1); UMA reamostragem afim por letra (σ = 1/8 px)",
                                   render="RF.render a partir da base do anexo 25 (sem render em cadeia); espacos_confinados (02/12); tapa_furos; paleta_refinada; "
                                          "transparente (255,255,255,0)",
                                   canais=dict(regra="canais_podre_03dez.py (régua do ROTTEN: w<3 → α≥191; 3≤w<4 → α≥104; w≥4 fios naturais; MARGEM 24; 8-conexo)",
                                               resumo_antes=mk["canais"]["resumo_antes"], correcoes=mk["canais"]["correcoes"], resumo_depois=mk["canais"]["resumo_depois"]),
                                   P_identico_a_J=mk["P_identico_a_J"], regioes_protegidas_identicas_a_J=mk["regioes_protegidas_identicas_a_J"],
                                   fora_das_regioes_identico_a_J=mk["fora_das_regioes_identico_a_J"]),
               pequeno=dict(metodo="records_pequenos.pequeno + na_paleta (base e paleta EN) + valores da redução linear BICUBIC só no miolo",
                            caixa_letras="[0:80, 50:128]", limiar_cobertura=0.65, enquadramento="48×48 em x 0; colunas 48–63 transparentes"),
               cutin=dict(camada="podre_pegou_limpo_02dez/camada_pegou.npz (sha256 3ea7cb81…)", composicao="cut_pm = Pegou_pm + (1 − alfa)·matriz_pm",
                          opacos="bytes do cut aprovado (lote_final_c_30nov/D2/CUT_ORN149.png)", quantizacao="paleta_refinada; cores dos opacos fixas",
                          transparente=[221, 0, 0, 0],
                          B=dict(seis_px=[[127, 57, 58], [119, 125, 110], [117, 126, 110], [127, 67, 58], [127, 68, 19], [87, 127, 19]],
                                 quantizacao="cinza-sombra (129,127,126,α) da paleta de A mais próximo; empate mantém")))
    (pr / "parametros_composicao_K3.2.json").write_text(json.dumps(par, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (pr / "parametros_composicao_K3.2.json").chmod(0o444)
    # scripts: fecho dos novos + os da consolidação J que ainda existem em scripts/
    raizes = SCRIPTS_NOVOS + [f.name for f in sorted((ANT / "scripts").glob("*.py")) if (SC / f.name).exists()]
    fs = fecho(raizes)
    for f in fs:
        cp(f, D / "scripts" / f.name)
    for f in sorted((ANT / "scripts").iterdir()):           # o que a J guardou e não está mais em scripts/ (ex.: REFERENCIA_*)
        if not (D / "scripts" / f.name).exists():
            cp(f, D / "scripts" / f.name)
    # referências: as da J + o retoque do Mike da rodada K
    for f in sorted((ANT / "referencias").rglob("*")):
        if f.is_file():
            cp(f, D / "referencias" / f.relative_to(ANT / "referencias"))
    cp(IF / "referencias_mike/ORN149_retoque_K_Mike_03dez.png", D / "referencias/mike/ORN149_retoque_K_Mike_03dez.png")
    for n in ("retoque_Mike_alinhado_384.png", "retoque_Mike_na_grade_128.png"):
        cp(KR / n, D / "referencias/mike" / f"K_{n}")
    # folhas: derivados K3.2 + rodadas K, K3.1, K3.2 e conferência (as da J ficam em ../ORN149_definitivos_J_03dez/folhas)
    for f in sorted((DER / "folhas").glob("*.png")):
        cp(f, D / "folhas" / f.name)
    for d in (KR, K31, K32R, CONF):
        for f in sorted(d.glob("ORN149_*.png")):
            cp(f, D / "folhas" / f.name)
    # histórico: tar das pastas novas + descartados do scratchpad + a consolidação J inteira MENOS o tar dela (33 MB, que já contém as
    # anteriores e fica no lugar: caminho e sha256 no índice). Originais ficam no lugar.
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_candidatas_K_03dez_e_consolidacao_J.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + [ANT.name]:
            for f in sorted((REC / d).rglob("*")):
                if not f.is_file():
                    continue
                arc = str(f.relative_to(REC))
                if f.parent == ANT / "historico" and f.suffix == ".tar":
                    linhas.append(f"{arc}\t{sha(f)}\tNAO_INCLUIDO_NO_TAR (fica no lugar; já contém as pastas anteriores)"); continue
                t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar")
        for d in DESCARTADOS:
            for f in sorted((SCRATCH / d).rglob("*")):
                if f.is_file():
                    arc = f"_descartados_scratchpad_03dez/{f.relative_to(SCRATCH)}"
                    t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar (saída intermediária DESCARTADA; ver LEIA-ME §histórico)")
    tp.chmod(0o444)
    (h / "INDICE_HISTORICO.tsv").write_text("caminho_relativo_a_records\tsha256\tsituacao\n" + "\n".join(linhas) + "\n", encoding="utf-8"); (h / "INDICE_HISTORICO.tsv").chmod(0o444)
    print("ok", len(fs), "scripts;", len(linhas), "arquivos no índice do histórico")


def somas():
    fs = sorted(p for p in D.rglob("*") if p.is_file() and p.name not in ("SHA256SUMS", "MD5SUMS"))
    for nome, fn in (("SHA256SUMS", hashlib.sha256), ("MD5SUMS", hashlib.md5)):
        q = D / nome
        assert not q.exists(), q
        q.write_text("".join(f"{fn(p.read_bytes()).hexdigest()}  {p.relative_to(D)}\n" for p in fs)); q.chmod(0o444)
    print(len(fs), "arquivos nas somas")


if __name__ == "__main__":
    somas() if "--somas" in sys.argv else etapa1()
