#!/usr/bin/env python3
"""Camadas do plano de otimização de espaço (06/12). SÓ LEITURA: calcula, a partir de ESPACO_06DEZ/ARQUIVOS.tsv.gz, quanto cada
camada liberaria, sem sobreposição (cada arquivo conta numa camada só, a primeira que o pega). Não apaga nada.
Grava ESPACO_06DEZ/CAMADAS.tsv (resumo) e CAMADAS_ARQUIVOS.tsv.gz (arquivo → camada/item)."""
import collections
import csv
import gzip
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ"
RAIZES = ["build/fase10/raiz", "build/fase11/raiz", "build/fase13/raiz", "build/fase14/raiz", "build/d1final/raiz_candidata",
          "build/d1final/raiz_oficial", "build/d1retomada/raiz"]
SAIDAS_EXP = ["build/saida21/", "build/saida20/", "build/saida_exp/", "build/saida_img/", "build/saida_semnum/", "build/saida_sem_en/",
              "build/saida_G_x60_520/", "build/saida_F_078_520/", "build/saida_E_largura520/", "build/saida_D_escala075/",
              "build/saida_inspecao/", "build/saida_inspecao_d2/", "build/saida_inspecao_f7/", "build/saida_d2/", "build/saida_base_jp/"]
ISOS_SUPERADAS = ["build/iso_teste/estavel_", "build/grafica/T_", "build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso",
                  "build/iso_teste/Oreimo_Disco2_PTBR_V4_TESTE.iso", "build/iso_teste/Oreimo_Disco2_PTBR_CANDIDATA_TESTE.iso",
                  "build/iso_teste/Oreimo_D2_cand_insp_CKUR0018A.iso", "build/iso_teste/Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso",
                  "build/iso_teste/base_jp_fonte_aprovada_995c9a3e.iso", "build/d1final/raiz_candidata/build/iso_teste/D1_candidata_final.iso",
                  "build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso", "build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso",
                  "build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso",
                  "backups/disco1/Oreimo_Disco1_PTBR_BACKUP_2026-10-31_md5-55305fb6.iso"]
# taxa medida por amostragem (tar | zstd -3 --long=27): 14 das 40 maiores execuções 55 %; 10 pequenas sorteadas 21 %
# testes/gravacao + inspecao_grafica + inspecao_v4_f7 medidos inteiros: 3,998 GB -> 1,985 GB (50 %)
TAXA_VISUAIS_GRANDES, TAXA_VISUAIS_PEQ, TAXA_INSPECAO = 0.55, 0.21, 0.50


def main():
    arqs = []
    with gzip.open(SAI / "ARQUIVOS.tsv.gz", "rt", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            arqs.append(r)
    por_sha = collections.defaultdict(list)
    for a in arqs:
        if a["sha256(se comparado)"]:
            por_sha[a["sha256(se comparado)"]].append(a["arquivo"])

    def tem_copia_fora(a, prefixo):
        h = a["sha256(se comparado)"]
        return bool(h) and any(not p.startswith(prefixo) for p in por_sha[h] if p != a["arquivo"])

    tam_exec = collections.Counter()
    for a in arqs:
        m = re.match(r"testes/visuais/([^/]+)/", a["arquivo"])
        if m:
            tam_exec[m.group(1)] += int(a["alocado"])
    grandes = {k for k, v in tam_exec.items() if v >= 150 * 2**20}

    def camada(a):
        p, ext = a["arquivo"], Path(a["arquivo"]).suffix.lower()
        # protegidos: nunca entram em camada nenhuma
        if p.startswith(("Ore no Imouto (", "entrega/", "oreimo-es-main/", "traducao/", "ferramentas/", "backups/C0_21nov/")) \
                or re.match(r"[^/]+\.(csv|zip|py)$", p) or p.startswith("build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap") \
                or p.startswith("build/checkpoints/") or "F14_candidata_recursos.iso" in p or "D1_candidata_retomada.iso" in p \
                or "V4_INTEG_TESTE.iso" in p:
            return None
        # camada 1 — conservadora: saídas experimentais regeneráveis e caches de bytecode
        if any(p.startswith(s) for s in SAIDAS_EXP):
            return ("1", "build/saida_* experimentais (out–nov), regeneráveis")
        if "/__pycache__/" in p:
            return ("1", "__pycache__")
        # camada 2 — deduplicação exata (conteúdo idêntico preservado em outro lugar)
        if p == "build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso":
            return ("2", "ISO de teste idêntica à entrega D1 (md5 53eab298)")
        for r in RAIZES:
            if p.startswith(r + "/"):
                if p.startswith(r + "/Ore no Imouto (Japan) Disc 2/") and ext == ".iso":
                    return ("2", "cópias da ISO JP D2 nas raízes de fase (= original)")
                if p.startswith(r + "/build/venv/") and tem_copia_fora(a, r + "/"):
                    return ("2", "venv copiado nas raízes de fase (idêntico a outro venv)")
                if p.startswith(r + "/build/extraido/") and tem_copia_fora(a, r + "/"):
                    return ("2", "extrações das ISOs nas raízes de fase (idênticas a build/extraido)")
        if p.startswith("build/ppsspp/config/ppsspp/PSP/") and ext in (".wav", ".avi") and tem_copia_fora(a, "build/ppsspp/"):
            return ("2", "gravações do PPSSPP já copiadas para testes/gravacao")
        # camada 3 — arquivamento sem perdas (.tar.zst + manifesto sha256), ganho estimado
        m = re.match(r"testes/visuais/([^/]+)/", p)
        if m:
            return ("3", "testes/visuais: execuções " + ("grandes (≥150 MB)" if m.group(1) in grandes else "pequenas"))
        if p.startswith(("testes/inspecao_", "testes/gravacao/")):
            return ("3", "testes/inspecao_* e testes/gravacao")
        # camada 4 — ampla: exige decisão do Mike (artefato não reprodutível byte a byte ou ferramenta)
        if any(p.startswith(s) for s in ISOS_SUPERADAS):
            return ("4", "ISOs de teste superadas (hash registrado)")
        if p.startswith("build/ollama/"):
            return ("4", "modelos do Ollama (tradutor_contextual, sem uso desde 07/11; baixáveis de novo)")
        if p.startswith(("build/ppsspp/config/ppsspp/PSP/VIDEO/", "build/ppsspp/config/ppsspp/PSP/AUDIO/")):
            return ("4", "gravações do PPSSPP sem cópia (conferir referências)")
        if p.startswith(("build/sondagem_ram/", "build/avisos_estudo/", "build/gravacao_t2/", "build/rec_")):
            return ("4", "pastas de estudo de outubro sem referência")
        return None

    res = collections.defaultdict(lambda: [0, 0])
    with gzip.open(SAI / "CAMADAS_ARQUIVOS.tsv.gz", "wt", encoding="utf-8") as f:
        f.write("arquivo\talocado\tcamada\titem\n")
        for a in arqs:
            c = camada(a)
            if c:
                res[c][0] += int(a["alocado"])
                res[c][1] += 1
                f.write(f"{a['arquivo']}\t{a['alocado']}\t{c[0]}\t{c[1]}\n")
    with open(SAI / "CAMADAS.tsv", "w", encoding="utf-8") as f:
        f.write("camada\titem\tarquivos\talocado_bytes\talocado_GB\tganho_estimado_GB\tobs\n")
        tot = collections.Counter()
        for (cam, item), (b, n) in sorted(res.items()):
            if cam == "3":
                taxa = TAXA_INSPECAO if "inspecao" in item else TAXA_VISUAIS_GRANDES if "grandes" in item else TAXA_VISUAIS_PEQ
                ganho, obs = b * taxa, f"estimativa por amostragem ({int(taxa * 100)} %)"
            else:
                ganho, obs = b, "remoção"
            tot[cam] += ganho
            f.write(f"{cam}\t{item}\t{n}\t{b}\t{b / 2**30:.2f}\t{ganho / 2**30:.2f}\t{obs}\n")
        for cam in sorted(tot):
            f.write(f"{cam}\tTOTAL DA CAMADA\t\t\t\t{tot[cam] / 2**30:.2f}\t\n")
    print(open(SAI / "CAMADAS.tsv", encoding="utf-8").read())


if __name__ == "__main__":
    main()
