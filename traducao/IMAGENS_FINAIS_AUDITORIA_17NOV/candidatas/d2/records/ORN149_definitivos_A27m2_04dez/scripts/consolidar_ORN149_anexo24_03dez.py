#!/usr/bin/env python3
"""ORN149 PODRE — nova pasta de consolidação da matriz do anexo 24 (03/12). Só COPIA; nada é regerado, requantizado ou filtrado.
Não sobrescreve nada: a pasta de destino não pode existir. A consolidação anterior (ORN149_definitivos_03dez/) fica intocada.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, scripts (fecho dos imports), referências, folhas, histórico
  etapa 2: documentos (escritos à mão), conferir_ORN149_definitivos_anexo24_03dez.py → conferencia_tecnica.json
  etapa 3: `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_anexo24_03dez.py [--somas]"""
import hashlib, json, shutil, sys, tarfile
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; R = IF.parents[1]; REC = IF / "candidatas/d2/records"; SC = IF / "scripts"
D = REC / "ORN149_definitivos_anexo24_03dez"; DER = REC / "podre_derivados_anexo24_03dez"; ANT = REC / "ORN149_definitivos_03dez"
A24 = REC / "podre_lettering_anexo24_03dez"; MATRIZ = A24 / "ORN149_ornament_anexo24.png"
SHA_MATRIZ = "96185d67667e882da57a85cd8c041ebc6205175ad8c8ed95505d2218430b3b83"
NOVAS = ["podre_E_posicao_03dez", "podre_vermelho_03dez", "podre_lado_esquerdo_03dez", "podre_fumaca_P_03dez", "podre_fumaca_pe_P_anexo22_03dez",
         "podre_pe_P_R_rotten_03dez", "podre_E_desce_03dez", "podre_lettering_anexo23_03dez", "podre_lettering_anexo24_03dez",
         "ORN149_sombra_borda_03dez", "podre_derivados_anexo24_03dez"]
SCRIPTS_RAIZ = ["podre_derivados_anexo24_03dez.py", "folha_podre_derivados_anexo24_03dez.py", "conferir_ORN149_definitivos_anexo24_03dez.py",
                "consolidar_ORN149_anexo24_03dez.py", "podre_E_posicao_03dez.py", "folha_podre_E_posicao_03dez.py", "auditoria_cromatica_ORN149_03dez.py",
                "podre_cor_vermelho_03dez.py", "podre_lado_esquerdo_pe_P_03dez.py", "folha_podre_lado_esquerdo_03dez.py", "podre_fumaca_P_03dez.py",
                "folha_podre_fumaca_P_03dez.py", "podre_fumaca_pe_P_anexo22_03dez.py", "folha_podre_fumaca_pe_P_anexo22_03dez.py",
                "podre_pe_P_R_rotten_03dez.py", "folha_podre_pe_P_R_rotten_03dez.py", "podre_E_desce_03dez.py", "folha_podre_E_desce_03dez.py",
                "podre_lettering_anexo23_03dez.py", "folha_podre_lettering_anexo23_03dez.py", "podre_lettering_anexo24_03dez.py",
                "folha_podre_lettering_anexo24_03dez.py", "podre_sombra_borda_03dez.py", "conferir_ORN149_sombra_borda_03dez.py",
                "folha_ORN149_sombra_borda_03dez.py", "conferir_ORN149_definitivos_03dez.py", "folha_ORN149_definitivo_03dez.py"]
REF_MIKE_NOVAS = ["ORN149_ref_E_posicao_anexo20_03dez.png", "ORN149_ref_P_pe_e_lado_esquerdo_anexo21_03dez.png",
                  "ORN149_ref_fumaca_P_e_pe_anexo22_03dez.png", "ORN149_ref_lettering_anexo23_03dez.png", "ORN149_ref_lettering_anexo24_03dez.png"]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cp(src, dst):
    dst = Path(dst); dst.parent.mkdir(parents=True, exist_ok=True)
    assert not dst.exists(), dst
    shutil.copy2(src, dst); dst.chmod(0o444); assert sha(dst) == sha(src)


def fecho():
    """arquivos .py do projeto importados (recursivamente) pelos scripts da cadeia: análise dos `import`/`from … import` (ast) contra
    scripts/, ferramentas/ e ferramentas/oreimo_core/"""
    import ast
    bases = [SC, R / "ferramentas", R / "ferramentas/oreimo_core", R / "ferramentas/ppsspp"]
    def acha(nome):
        for b in bases:
            q = b / (nome.split(".")[0] + ".py")
            if q.exists():
                return q.resolve()
    fila = [(SC / s).resolve() for s in SCRIPTS_RAIZ]; achados = set()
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
    assert sha(MATRIZ) == SHA_MATRIZ
    D.mkdir(exist_ok=False)
    # canônicos (A na raiz; B em alternativa_B/)
    cp(MATRIZ, D / "ORN149_ornament.png"); cp(DER / "ORN149_main.png", D / "ORN149_main.png"); cp(DER / "A/CUT_ORN149.png", D / "CUT_ORN149.png")
    cp(DER / "B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png")
    # camadas
    cm = D / "camadas"
    for n in ("camada_pegou.npz",):
        cp(REC / "podre_pegou_limpo_02dez" / n, cm / n)
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    cp(ANT / "camadas/camadas_polidas_149.npz", cm / "camadas_polidas_149.npz")
    for n in ("letras_8x.npz", "lettering_novo.png", "contorno_fumaca_novo.png", "px_alterados.png", "mascara_regiao.png", "anexo24_na_grade_128.png"):
        cp(A24 / n, cm / f"anexo24_{n}" if not n.startswith("anexo24") else cm / n)
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for n in ("mapa_pequeno_novo_x_anterior.png", "mapa_pequeno_refino_x_base.png", "mapa_cut_A_x_anterior.png", "mapa_cut_B_x_A.png", "mapa_icone_novo_x_anterior.png"):
        cp(DER / "mapas" / n, D / "mapas" / n)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_anexo24.json"); cp(A24 / "medidas.json", pr / "medidas_matriz_anexo24.json")
    for n in ("composicao_pegou_limpo.json", "pequeno_refino.json"):
        cp(ANT / "parametros" / n, pr / n)
    for d, n in (("podre_vermelho_03dez", "auditoria_cromatica.json"), ("podre_vermelho_03dez", "medidas_correcao.json"), ("podre_lado_esquerdo_03dez", "medidas.json"),
                 ("podre_fumaca_P_03dez", "medidas.json"), ("podre_fumaca_pe_P_anexo22_03dez", "medidas.json"), ("podre_pe_P_R_rotten_03dez", "medidas.json"),
                 ("podre_E_posicao_03dez", "medidas.json"), ("podre_lettering_anexo23_03dez", "medidas.json"), ("ORN149_sombra_borda_03dez", "medidas.json")):
        cp(REC / d / n, pr / f"{d}__{n}")
    m = json.loads((A24 / "medidas.json").read_text(encoding="utf-8"))
    par = dict(matriz=dict(arquivo="podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png", sha256=SHA_MATRIZ),
               cadeia_da_matriz=["ORN149_definitivos_03dez/ORN149_ornament.png (7bb141d7…, matriz de 02/12)", "podre_E_posicao_03dez (anexo 20; 9d5f15b5…)",
                                 "podre_vermelho_03dez (vermelho 239,0,0; 9147d7e1…)", "podre_lado_esquerdo_03dez (anexo 21; personagem do EN + pé do P; 60848853…)",
                                 "podre_fumaca_P_03dez/B (pluma do R do ROTTEN; 09128248…)", "podre_fumaca_pe_P_anexo22_03dez (anexo 22; bdb751b0…)",
                                 "podre_pe_P_R_rotten_03dez (pé do P pelo R do ROTTEN; cc4b2865…)", "podre_lettering_anexo23_03dez (e93fae7e…)",
                                 "podre_lettering_anexo24_03dez (96185d67… — APROVADA)"],
               transformacao_anexo24={k: m.get(k) for k in ("registro_anexo", "medida_relativa_a_candidata_anexo23", "medida_a_partir_das_mascaras_aprovadas", "aplicado_sobre_as_mascaras_aprovadas", "limiares", "geometria", "area_8x", "espacos", "letra_ate_borda_direita_px")},
               pequeno=dict(metodo="records_pequenos.pequeno + na_paleta (base e paleta EN) + valores da redução linear BICUBIC só no miolo",
                            caixa_letras="[0:80, 50:128]", limiar_cobertura=0.65, enquadramento="48×48 em x 0; colunas 48–63 transparentes"),
               cutin=dict(camada="podre_pegou_limpo_02dez/camada_pegou.npz (sha256 3ea7cb81…)", composicao="cut_pm = Pegou_pm + (1 − alfa)·matriz_pm",
                          opacos="bytes do cut aprovado (lote_final_c_30nov/D2/CUT_ORN149.png)", quantizacao="paleta_refinada; cores dos opacos fixas",
                          transparente=[221, 0, 0, 0],
                          B=dict(seis_px=[[127, 57, 58], [119, 125, 110], [117, 126, 110], [127, 67, 58], [127, 68, 19], [87, 127, 19]],
                                 quantizacao="cinza-sombra (129,127,126,α) da paleta de A mais próximo; empate mantém")))
    (pr / "parametros_composicao_anexo24.json").write_text(json.dumps(par, ensure_ascii=False, indent=1), encoding="utf-8"); (pr / "parametros_composicao_anexo24.json").chmod(0o444)
    # scripts
    fs = fecho(); dis = R / "ferramentas/disco2_imagens.py"
    for f in fs:
        assert not (D / "scripts" / f.name).exists(), f
        cp(f, D / "scripts" / f.name)
    if dis.exists() and not (D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py").exists():
        cp(dis, D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py")
    # referências
    for lg in ("jp", "en"):
        for f in sorted((ANT / "referencias" / lg).iterdir()):
            cp(f, D / "referencias" / lg / f.name)
    for f in sorted((ANT / "referencias/mike").iterdir()):
        cp(f, D / "referencias/mike" / f.name)
    for n in REF_MIKE_NOVAS:
        cp(IF / "referencias_mike" / n, D / "referencias/mike" / n)
    # folhas: as novas + as das candidatas de 03/12 (as de 02/12 estão em ORN149_definitivos_03dez/folhas e no histórico)
    for f in sorted((DER / "folhas").glob("*.png")):
        cp(f, D / "folhas" / f.name)
    for d in NOVAS[:-1]:
        for f in sorted((REC / d).rglob("ORN149_*_03dez.png")):
            if f.parent == REC / d or f.parent.name == "folhas":
                if not (D / "folhas" / f.name).exists():
                    cp(f, D / "folhas" / f.name)
    # histórico: tar das pastas de 03/12 + consolidação anterior inteira (originais ficam no lugar)
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_candidatas_03dez_e_consolidacao_anterior.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + ["ORN149_definitivos_03dez"]:
            for f in sorted((REC / d).rglob("*")):
                if f.is_file():
                    arc = str(f.relative_to(REC)); t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}")
    tp.chmod(0o444)
    (h / "INDICE_HISTORICO.tsv").write_text("caminho_relativo_a_records\tsha256\n" + "\n".join(linhas) + "\n", encoding="utf-8"); (h / "INDICE_HISTORICO.tsv").chmod(0o444)
    print("ok", len(fs), "scripts;", len(linhas), "arquivos no histórico")


def somas():
    fs = sorted(p for p in D.rglob("*") if p.is_file() and p.name not in ("SHA256SUMS", "MD5SUMS"))
    for nome, fn in (("SHA256SUMS", hashlib.sha256), ("MD5SUMS", hashlib.md5)):
        q = D / nome
        assert not q.exists(), q
        q.write_text("".join(f"{fn(p.read_bytes()).hexdigest()}  {p.relative_to(D)}\n" for p in fs)); q.chmod(0o444)
    print(len(fs), "arquivos nas somas")


if __name__ == "__main__":
    somas() if "--somas" in sys.argv else etapa1()
