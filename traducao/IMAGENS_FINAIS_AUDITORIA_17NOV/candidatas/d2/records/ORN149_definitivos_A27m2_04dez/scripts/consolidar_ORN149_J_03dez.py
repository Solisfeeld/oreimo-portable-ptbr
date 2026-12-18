#!/usr/bin/env python3
"""ORN149 PODRE — nova pasta de consolidação da MATRIZ FINAL J (família condensada; aprovada definitivamente pelo Mike em 03/12).
Só COPIA; nada é regerado, requantizado ou filtrado. Não sobrescreve nada: a pasta de destino não pode existir. As consolidações
anteriores (ORN149_definitivos_03dez/, ORN149_definitivos_anexo24_03dez/, ORN149_definitivos_F1_03dez/) ficam intocadas.
  etapa 1 (este script): canônicos, alternativa_B, camadas, parâmetros, scripts (fecho dos imports), referências, folhas, histórico
  etapa 2: documentos (escritos à mão), conferir_ORN149_definitivos_J_03dez.py → conferencia_tecnica.json
  etapa 3: `--somas` grava SHA256SUMS e MD5SUMS de todos os arquivos da pasta
  build/venv/bin/python consolidar_ORN149_J_03dez.py [--somas]"""
import hashlib, json, shutil, sys, tarfile
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; R = IF.parents[1]; REC = IF / "candidatas/d2/records"; SC = IF / "scripts"
D = REC / "ORN149_definitivos_J_03dez"; DER = REC / "podre_derivados_J_03dez"; ANT = REC / "ORN149_definitivos_F1_03dez"
F1 = REC / "podre_lettering_F1_03dez"; DES = REC / "podre_lettering_desenho_03dez"; CMP = REC / "podre_lettering_composicao_03dez"
J = DES / "J"; MATRIZ = J / "ORN149_ornament_J.png"
SHA_MATRIZ = "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"; MD5_MATRIZ = "8582ff1100e9c6888ec4dfb19e163815"
RF, RT = REC / "podre_lettering_rodada_final_03dez", REC / "podre_lettering_revisao_total_03dez"
# pastas criadas depois da consolidação da F1 (16:21 de 03/12), em ordem cronológica
NOVAS = ["podre_lettering_composicao_03dez", "podre_lettering_desenho_03dez", "podre_derivados_J_03dez"]
SCRIPTS_RAIZ = ["podre_derivados_J_03dez.py", "folha_podre_derivados_J_03dez.py", "conferir_ORN149_definitivos_J_03dez.py",
                "consolidar_ORN149_J_03dez.py", "podre_lettering_desenho_03dez.py", "folha_podre_lettering_desenho_03dez.py",
                "podre_lettering_composicao_03dez.py", "folha_podre_lettering_composicao_03dez.py",
                # cadeias anteriores (F1 e anexo 24), para o fecho ficar completo nesta pasta
                "podre_derivados_F1_03dez.py", "folha_podre_derivados_F1_03dez.py", "conferir_ORN149_definitivos_F1_03dez.py",
                "consolidar_ORN149_F1_03dez.py", "podre_lettering_anexo25_03dez.py", "folha_podre_lettering_anexo25_03dez.py",
                "podre_lettering_rodada_final_03dez.py", "folha_podre_lettering_rodada_final_03dez.py", "auditoria_podre_C_03dez.py",
                "podre_lettering_revisao_total_03dez.py", "folha_podre_lettering_revisao_total_03dez.py", "podre_lettering_F1_03dez.py",
                "folha_podre_lettering_F1_03dez.py", "podre_derivados_anexo24_03dez.py", "folha_podre_derivados_anexo24_03dez.py",
                "conferir_ORN149_definitivos_anexo24_03dez.py", "consolidar_ORN149_anexo24_03dez.py"]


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
    # camadas: as da consolidação F1 (mesmos nomes) + as da J
    cm = D / "camadas"
    for f in sorted((ANT / "camadas").iterdir()):
        if f.name not in ("pegou_isolado_A.png", "pegou_isolado_B.png", "pequeno_ORN149_main_base_records.png", "pequeno_ORN149_main_linear_integral_DESCARTADO.png"):
            cp(f, cm / f.name)
    for n in ("pegou_isolado_A.png", "pegou_isolado_B.png"):
        cp(DER / "camadas" / n, cm / n)
    for n in ("ORN149_main_base_records.png", "ORN149_main_linear_integral_DESCARTADO.png"):
        cp(DER / n, cm / f"pequeno_{n}")
    for n in ("letras_8x.npz", "mascaras_letras_8x.png", "mascara_regiao.png", "px_alterados_vs_F1.png"):
        cp(J / n, cm / f"J_{n}")
    for n in ("I", "H"):
        cp(CMP / n / "letras_8x.npz", cm / f"{n}_letras_8x.npz")
    for f in sorted((DER / "mapas").glob("*.png")):
        cp(f, D / "mapas" / f.name)
    # parâmetros
    pr = D / "parametros"
    cp(DER / "medidas.json", pr / "medidas_derivados_J.json"); cp(J / "medidas.json", pr / "medidas_matriz_J.json")
    cp(DES / "medidas.json", pr / "podre_lettering_desenho_03dez__medidas.json"); cp(CMP / "medidas.json", pr / "podre_lettering_composicao_03dez__medidas.json")
    for n in ("H", "I"):
        cp(CMP / n / "medidas.json", pr / f"podre_lettering_composicao_03dez__{n}__medidas.json")
    for f in sorted((ANT / "parametros").rglob("*")):        # parâmetros da consolidação F1 (inclui anexo24/)
        if f.is_file():
            cp(f, pr / "F1" / f.relative_to(ANT / "parametros"))
    mj = json.loads((J / "medidas.json").read_text(encoding="utf-8")); md = json.loads((DES / "medidas.json").read_text(encoding="utf-8"))
    par = dict(matriz=dict(arquivo="podre_lettering_desenho_03dez/J/ORN149_ornament_J.png", sha256=SHA_MATRIZ, md5=MD5_MATRIZ,
                           estado="APROVADA definitivamente pelo Mike em 03/12 (matriz final; trabalho artístico encerrado)"),
               cadeia_da_matriz=["ORN149_definitivos_anexo24_03dez/ORN149_ornament.png (96185d67…, anexo 24)",
                                 "podre_lettering_anexo25_03dez (anexo 25: O e D; 2ecd399e…) — BASE DE RENDER da F1, da I e da J",
                                 "podre_lettering_rodada_final_03dez A–E (anexo 26; C 414c0c37…)",
                                 "podre_lettering_revisao_total_03dez C/F/G (P redesenhada; F 40ff51e6…)",
                                 "podre_lettering_F1_03dez (0d41f666…; aprovada em 03/12, consolidada em ORN149_definitivos_F1_03dez)",
                                 "podre_lettering_composicao_03dez F1/H/I (reavaliação composicional; I 8b4b1120…)",
                                 "podre_lettering_desenho_03dez F1/I/J (desenho das letras; J cb832959… — APROVADA DEFINITIVAMENTE)"],
               lettering_J=dict(spec=mj["spec"], letras=mj["letras"], vaos=mj["vaos"], menores_distancias_nao_adjacentes=mj["menores_distancias_nao_adjacentes"],
                                fonte_das_letras="O, R, E = redesenho cc4b de letras_redesenho_8x (rodada final); D = referencia_D; P = P da F1 (intacto)",
                                colocacao="RF.coloca(máscara de origem, s, asp, th, cy, cx): UMA reamostragem afim por letra (σ = 1/8 px); peso por distância; "
                                          "kerning óptico (alvo 3,55; piso 1,3 ou por letra; margem dir. 3,5)",
                                render="RF.render a partir da base do anexo 25 (sem render em cadeia); paleta_refinada; transparente (255,255,255,0)",
                                furo_de_alfa_tapado=md["furos_tapados"]["J"],
                                P_personagem=mj["P_personagem"], regioes_protegidas_identicas_a_F1=mj["regioes_protegidas_identicas_a_F1"]),
               pequeno=dict(metodo="records_pequenos.pequeno + na_paleta (base e paleta EN) + valores da redução linear BICUBIC só no miolo",
                            caixa_letras="[0:80, 50:128]", limiar_cobertura=0.65, enquadramento="48×48 em x 0; colunas 48–63 transparentes"),
               cutin=dict(camada="podre_pegou_limpo_02dez/camada_pegou.npz (sha256 3ea7cb81…)", composicao="cut_pm = Pegou_pm + (1 − alfa)·matriz_pm",
                          opacos="bytes do cut aprovado (lote_final_c_30nov/D2/CUT_ORN149.png)", quantizacao="paleta_refinada; cores dos opacos fixas",
                          transparente=[221, 0, 0, 0],
                          B=dict(seis_px=[[127, 57, 58], [119, 125, 110], [117, 126, 110], [127, 67, 58], [127, 68, 19], [87, 127, 19]],
                                 quantizacao="cinza-sombra (129,127,126,α) da paleta de A mais próximo; empate mantém")))
    (pr / "parametros_composicao_J.json").write_text(json.dumps(par, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (pr / "parametros_composicao_J.json").chmod(0o444)
    # scripts
    fs = fecho(); dis = R / "ferramentas/disco2_imagens.py"
    for f in fs:
        assert not (D / "scripts" / f.name).exists(), f
        cp(f, D / "scripts" / f.name)
    if dis.exists() and not (D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py").exists():
        cp(dis, D / "scripts/REFERENCIA_ferramentas_disco2_imagens.py")
    # referências (nenhuma referência nova do Mike depois da F1)
    for f in sorted((ANT / "referencias").rglob("*")):
        if f.is_file():
            cp(f, D / "referencias" / f.relative_to(ANT / "referencias"))
    # folhas: derivados da J + rodadas de composição e de desenho (as da F1 e anteriores ficam em ANT/folhas e no histórico)
    for f in sorted((DER / "folhas").glob("*.png")):
        cp(f, D / "folhas" / f.name)
    for d in (CMP, DES):
        for f in sorted(d.glob("ORN149_*_03dez.png")):
            cp(f, D / "folhas" / f.name)
    # histórico: tar das 3 pastas novas + a consolidação F1 inteira MENOS o tar dela (historico/, 108 MB, que já contém as anteriores
    # e fica no lugar: caminho e sha256 no índice). Originais ficam no lugar.
    h = D / "historico"; h.mkdir(); tp = h / "ORN149_candidatas_J_03dez_e_consolidacao_F1.tar"; linhas = []
    with tarfile.open(tp, "w") as t:
        for d in NOVAS + [ANT.name]:
            for f in sorted((REC / d).rglob("*")):
                if not f.is_file():
                    continue
                arc = str(f.relative_to(REC))
                if f.parent == ANT / "historico" and f.suffix == ".tar":
                    linhas.append(f"{arc}\t{sha(f)}\tNAO_INCLUIDO_NO_TAR (fica no lugar; já contém as pastas anteriores)"); continue
                t.add(f, arcname=arc); linhas.append(f"{arc}\t{sha(f)}\tno_tar")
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
