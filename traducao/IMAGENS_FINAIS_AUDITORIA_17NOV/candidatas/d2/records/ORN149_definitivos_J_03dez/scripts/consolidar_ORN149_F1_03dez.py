#!/usr/bin/env python3
"""ORN149 PODRE — nova pasta de consolidação da MATRIZ FINAL F1 (aprovada definitivamente pelo Mike em 03/12). Só COPIA; nada é
regerado, requantizado ou filtrado. Não sobrescreve nada: a pasta de destino não pode existir. As consolidações anteriores
(ORN149_definitivos_03dez/, ORN149_definitivos_anexo24_03dez/) ficam intocadas.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, scripts (fecho dos imports), referências, folhas, histórico
  etapa 2: documentos (escritos à mão), conferir_ORN149_definitivos_F1_03dez.py → conferencia_tecnica.json
  etapa 3: `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_F1_03dez.py [--somas]"""
import hashlib, json, shutil, sys, tarfile
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; R = IF.parents[1]; REC = IF / "candidatas/d2/records"; SC = IF / "scripts"
D = REC / "ORN149_definitivos_F1_03dez"; DER = REC / "podre_derivados_F1_03dez"; ANT = REC / "ORN149_definitivos_anexo24_03dez"
F1 = REC / "podre_lettering_F1_03dez"; MATRIZ = F1 / "ORN149_ornament_F1.png"
SHA_MATRIZ = "0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a"; MD5_MATRIZ = "e063d6939ba237588f2124bb437bb9de"
RF, RT = REC / "podre_lettering_rodada_final_03dez", REC / "podre_lettering_revisao_total_03dez"
# pastas criadas depois da consolidação do anexo 24 (13:35 de 03/12), em ordem cronológica
NOVAS = ["podre_lettering_anexo25_03dez", "_RASCUNHO_podre_lettering_rodada_final_03dez_iteracao1_letras_cc4b",
         "_RASCUNHO_podre_lettering_rodada_final_03dez_iteracao2_redesenho_cc4b", "podre_lettering_rodada_final_03dez",
         "podre_lettering_revisao_total_03dez", "podre_lettering_F1_03dez", "podre_derivados_F1_03dez"]
SCRIPTS_RAIZ = ["podre_derivados_F1_03dez.py", "folha_podre_derivados_F1_03dez.py", "conferir_ORN149_definitivos_F1_03dez.py",
                "consolidar_ORN149_F1_03dez.py", "podre_lettering_anexo25_03dez.py", "folha_podre_lettering_anexo25_03dez.py",
                "podre_lettering_rodada_final_03dez.py", "folha_podre_lettering_rodada_final_03dez.py", "auditoria_podre_C_03dez.py",
                "podre_lettering_revisao_total_03dez.py", "folha_podre_lettering_revisao_total_03dez.py", "podre_lettering_F1_03dez.py",
                "folha_podre_lettering_F1_03dez.py",
                # cadeia anterior (anexo 24), para o fecho ficar completo nesta pasta
                "podre_derivados_anexo24_03dez.py", "folha_podre_derivados_anexo24_03dez.py", "conferir_ORN149_definitivos_anexo24_03dez.py",
                "consolidar_ORN149_anexo24_03dez.py"]
REF_MIKE_NOVAS = ["ORN149_ref_lettering_anexo25_03dez.png", "ORN149_ref_tipografica_limpa_anexo26_03dez.png",
                  "ORN149_ref_tipografica_desgastada_anexo26_03dez.png", "ORN149_ref_tipografica_desenho_anexo26_03dez.webp"]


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
    assert sha(MATRIZ) == SHA_MATRIZ and hashlib.md5(MATRIZ.read_bytes()).hexdigest() == MD5_MATRIZ
    assert not D.exists(); D.mkdir()
    # canônicos (A na raiz; B em alternativa_B/)
    cp(MATRIZ, D / "ORN149_ornament.png"); cp(DER / "ORN149_main.png", D / "ORN149_main.png"); cp(DER / "A/CUT_ORN149.png", D / "CUT_ORN149.png")
    cp(DER / "B/CUT_ORN149.png", D / "alternativa_B/CUT_ORN149.png")
    assert (D / "ORN149_ornament.png").read_bytes() == MATRIZ.read_bytes()
    # camadas
    cm = D / "camadas"
    cp(REC / "podre_pegou_limpo_02dez/camada_pegou.npz", cm / "camada_pegou.npz")
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    cp(ANT / "camadas/camadas_polidas_149.npz", cm / "camadas_polidas_149.npz")
    for n in ("letras_8x.npz", "P_8x.npz", "lettering_letras_brancas.png", "contorno_fumaca.png", "px_alterados_vs_C.png", "px_alterados_vs_F.png",
              "mascara_regiao.png", "mascara_oclusao_regioes_protegidas.png"):
        cp(F1 / n, cm / f"F1_{n}")
    cp(RF / "letras_redesenho_8x.npz", cm / "rodada_final_letras_redesenho_8x.npz"); cp(RT / "P_8x.npz", cm / "revisao_total_P_8x.npz")
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for f in sorted((DER / "mapas").glob("*.png")):
        cp(f, D / "mapas" / f.name)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_F1.json"); cp(F1 / "medidas.json", pr / "medidas_matriz_F1.json")
    cp(F1 / "auditoria_defeitos.json", pr / "auditoria_defeitos_F1.json")
    for d, n in (("podre_lettering_anexo25_03dez", "medidas.json"), ("podre_lettering_rodada_final_03dez", "medidas.json"),
                 ("podre_lettering_rodada_final_03dez/auditoria_C", "auditoria.json"), ("podre_lettering_revisao_total_03dez", "medidas.json"),
                 ("podre_lettering_revisao_total_03dez", "auditoria_defeitos.json")):
        cp(REC / d / n, pr / f"{d.replace('/', '__')}__{n}")
    for n in "ABCDE":
        cp(RF / n / "medidas.json", pr / f"podre_lettering_rodada_final_03dez__{n}__medidas.json")
    for n in "CFG":
        cp(RT / n / "medidas.json", pr / f"podre_lettering_revisao_total_03dez__{n}__medidas.json")
    for f in sorted((ANT / "parametros").iterdir()):       # parâmetros da consolidação do anexo 24 (cadeia anterior)
        cp(f, pr / "anexo24" / f.name)
    par = dict(matriz=dict(arquivo="podre_lettering_F1_03dez/ORN149_ornament_F1.png", sha256=SHA_MATRIZ, md5=MD5_MATRIZ,
                           estado="APROVADA definitivamente pelo Mike em 03/12 (matriz final; trabalho artístico encerrado)"),
               cadeia_da_matriz=["ORN149_definitivos_anexo24_03dez/ORN149_ornament.png (96185d67…, anexo 24; cadeia anterior em parametros/anexo24/)",
                                 "podre_lettering_anexo25_03dez (anexo 25: O e D; 2ecd399e…) = proposta A da rodada final",
                                 "podre_lettering_rodada_final_03dez A–E (anexo 26; C 414c0c37… escolhida pelo Mike; auditoria_C sem defeito)",
                                 "podre_lettering_revisao_total_03dez C/F/G (P redesenhada; F 40ff51e6… escolhida pelo Mike)",
                                 "podre_lettering_F1_03dez (F + P com folga da personagem; 0d41f666… — APROVADA DEFINITIVAMENTE)"],
               lettering_F1=dict(letras=json.loads((F1 / "medidas.json").read_text(encoding="utf-8"))["letras"],
                                 vaos=json.loads((F1 / "medidas.json").read_text(encoding="utf-8"))["vaos"],
                                 P_ajuste=dict(altura=32.6, italico=8, rotacao=-3, traco=5.0, dy_8x=16, dx_8x=-12, fixo_px=1.6, rampa_px=1.4,
                                               protegidas="fumaça do anexo 22, pé do P, cópia EN, junção e (F1) personagem"),
                                 kerning=dict(alvo_vao_medio=3.55, piso_menor=1.3, margem_dir=3.5, vao_por_linha_max=5)),
               pequeno=dict(metodo="records_pequenos.pequeno + na_paleta (base e paleta EN) + valores da redução linear BICUBIC só no miolo",
                            caixa_letras="[0:80, 50:128]", limiar_cobertura=0.65, enquadramento="48×48 em x 0; colunas 48–63 transparentes"),
               cutin=dict(camada="podre_pegou_limpo_02dez/camada_pegou.npz (sha256 3ea7cb81…)", composicao="cut_pm = Pegou_pm + (1 − alfa)·matriz_pm",
                          opacos="bytes do cut aprovado (lote_final_c_30nov/D2/CUT_ORN149.png)", quantizacao="paleta_refinada; cores dos opacos fixas",
                          transparente=[221, 0, 0, 0],
                          B=dict(seis_px=[[127, 57, 58], [119, 125, 110], [117, 126, 110], [127, 67, 58], [127, 68, 19], [87, 127, 19]],
                                 quantizacao="cinza-sombra (129,127,126,α) da paleta de A mais próximo; empate mantém")))
    (pr / "parametros_composicao_F1.json").write_text(json.dumps(par, ensure_ascii=False, indent=1), encoding="utf-8"); (pr / "parametros_composicao_F1.json").chmod(0o444)
    # scripts
    fs = fecho(); dis = R / "ferramentas/disco2_imagens.py"
    for f in fs:
        assert not (D / "scripts" / f.name).exists(), f
        cp(f, D / "scripts" / f.name)
    if dis.exists() and not (D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py").exists():
        cp(dis, D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py")
    # referências
    for sub in ("jp", "en", "mike"):
        for f in sorted((ANT / "referencias" / sub).iterdir()):
            cp(f, D / "referencias" / sub / f.name)
    for n in REF_MIKE_NOVAS:
        cp(IF / "referencias_mike" / n, D / "referencias/mike" / n)
    # folhas: as dos derivados da F1 + as das candidatas posteriores ao anexo 24 (as anteriores estão em ANT/folhas e no histórico)
    for f in sorted((DER / "folhas").glob("*.png")):
        cp(f, D / "folhas" / f.name)
    for d in NOVAS[:-1]:
        if d.startswith("_RASCUNHO"):
            continue
        for f in sorted((REC / d).rglob("ORN149_*_03dez.png")):
            if not (D / "folhas" / f.name).exists():
                cp(f, D / "folhas" / f.name)
    # histórico: tar das pastas novas + consolidação do anexo 24 inteira (que contém o tar das anteriores). Originais ficam no lugar.
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_candidatas_F1_03dez_e_consolidacao_anexo24.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + [ANT.name]:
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
