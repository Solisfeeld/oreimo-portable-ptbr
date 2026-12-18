#!/usr/bin/env python3
"""Tabela das ISOs do projeto (auditoria de espaço, 06/12). SÓ LEITURA. Lê ESPACO_06DEZ/ISOS.tsv (md5, referências) e
backups/C0_21nov/ISOS.sha256 (sha256 de 21/11) e acrescenta o conhecimento do projeto (finalidade, fase, aprovação, dependência,
reprodutibilidade, classificação). Grava ESPACO_06DEZ/TABELA_ISOS.tsv e TABELA_ISOS.md."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ"

# (trecho do caminho) -> disco, fase/manifesto, finalidade, aprovação, dependências, reprodutível, preservar, classe, possibilidade
K = [
    ("raiz/Ore no Imouto (Japan) Disc 2/", "2", "cópia na raiz de fase", "cópia da ISO JP original para a raiz isolada",
     "= original (mesmo md5)", "construir da raiz de fase (só para reproduzir a fase)", "sim (é o original)", "não (cópia exata)",
     "5-duplicata exata", "SUBSTITUÍDA em 07/12 por link simbólico para o original (camada 2)"),
    ("Ore no Imouto (English v1) Disc 1/", "1", "original EN", "referência EN (fonte do texto EN e base do D1 antigo)", "original",
     "alinhar.py, construir.py sem --base-jp, testes do D1", "não (original)", "SIM (regra 1)", "1-essencial", "nenhuma"),
    ("Ore no Imouto (English v1) Disc 2/", "2", "original EN", "referência EN do D2", "original", "alinhar.py --disco 2",
     "não (original)", "SIM (regra 1)", "1-essencial", "nenhuma"),
    ("Ore no Imouto (Japan) Disc 1/Ore", "1", "original JP", "base do D1 (--base-jp)", "original", "construir.py, A3, testes",
     "não (original)", "SIM (regra 1)", "1-essencial", "nenhuma"),
    ("Ore no Imouto (Japan) Disc 2/Ore", "2", "original JP", "base do D2 (--base-jp)", "original", "construir.py --disco 2, A3",
     "não (original)", "SIM (regra 1)", "1-essencial", "nenhuma"),
    ("entrega/Oreimo_Disco1_PTBR.iso", "1", "entrega D1", "ISO final do Disco 1", "APROVADA (entregue)", "documentação, comparações",
     "parcial (ferramentas mudaram; ver OREIMO_ANEL_LEGADO)", "SIM (intocável)", "1-essencial", "nenhuma"),
    ("build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso", "2", "22NOV_ap sobre F14 (04/12)", "teste do ORN149 A27m4 e referência da "
     "etapa D/E", "teste técnico OK; PPSSPP do Mike NÃO realizado", "checkpoints D2_22NOV_ap_*, auditoria 06/12 (P01–P11, AG)",
     "sim (A3 + F14, comando registrado)", "SIM até o teste do ORN149 / ISO nova", "2-teste em uso", "nenhuma agora"),
    ("fase14/raiz/build/iso_teste/F14", "2", "Fase 14", "candidata de recursos; base da 22NOV_ap", "candidata (não aprovada)",
     "A3 (--iso-base), scripts folha_sistema/enumerar_pt/e2b_tipo104, ISO 22NOV_ap", "sim (raiz isolada fase14)", "SIM", "2-base em uso",
     "nenhuma agora"),
    ("d1retomada/raiz/build/iso_teste/D1_candidata_retomada", "1", "retomada D1 13/11", "candidata do D1 com as 119 correções "
     "não autorizadas", "candidata (não aprovada)", "enumerar_pt.py, manifesto_texto.py, comparações do D1", "sim (raiz isolada)",
     "SIM enquanto o D1 tiver correções pendentes", "2-base em uso", "nenhuma agora"),
    ("Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso", "1", "01/11", "cópia de teste da ISO que virou a entrega",
     "= entrega (mesmo md5)", "só documentos", "sim (é a entrega)", "não (cópia exata da entrega)", "5-duplicata exata",
     "REMOVIDA em 07/12 (camada 2; conteúdo = entrega)"),
    ("base_jp_fonte_aprovada_995c9a3e", "1", "01/11", "D1 base JP com a fonte aprovada (antes da entrega final)",
     "superada pela entrega", "só documentos", "parcial", "não", "6-teste superado", "camada 3/4 (decisão do Mike)"),
    ("estavel_", "1", "30–31/10", "builds estáveis do D1 sobre a ISO EN (antes de --base-jp)", "superadas",
     "só documentos", "não com as ferramentas atuais", "não, salvo valor histórico", "6-teste superado", "camada 4 (decisão do Mike)"),
    ("Oreimo_Disco1_PTBR_TESTE_sem_ingles", "1", "31/10", "teste do D1 sem arquivos EN", "superada",
     "só documentos; única cópia do RES.DAT da build/saida_sem_en (removida 07/12)", "parcial", "não",
     "6-teste superado", "camada 4"),
    ("backups/disco1/Oreimo_Disco1_PTBR_BACKUP_2026-10-31", "1", "31/10", "backup da entrega anterior do D1 (base EN)",
     "versão entregue antes da atual", "só documentos", "não", "a decidir (histórico de entrega)", "7-backup histórico",
     "camada 4 (decisão do Mike)"),
    ("d1final/raiz_candidata/build/iso_teste/D1_candidata_final", "1", "10/11", "candidata final do D1 (antes da retomada)",
     "superada pela retomada", "só documentos", "sim (raiz isolada)", "não", "6-teste superado", "camada 3/4"),
    ("Oreimo_D2_cand_insp_CKUR0018A", "2", "08/11", "ISO de inspeção de uma cena", "descartável",
     "só documentos; única cópia do RES.DAT da build/saida_inspecao (removida 07/12)", "sim", "não",
     "6-teste superado", "camada 3"),
    ("Oreimo_Disco2_PTBR_TESTE_04", "2", "04/11", "teste do D2 (pré-V4)", "superada",
     "testes_a3.py caso N4 (recusa 'já existe'); única cópia do RES.DAT da build/saida_d2 (removida 07/12)", "não (ferramentas antigas)",
     "SIM enquanto o teste N4 da A3 depender dela", "2-base em uso", "só depois de ajustar o testes_a3.py"),
    ("Oreimo_Disco2_PTBR_V4_TESTE", "2", "08/11", "teste V4", "superada", "só documentos", "parcial", "não", "6-teste superado",
     "camada 3/4"),
    ("Oreimo_Disco2_PTBR_V4_INTEG_TESTE", "2", "08/11", "V4 integrada", "superada (F10–F14)",
     "auditoria_bd_thelp01.py (pendência E12) + 42 documentos", "parcial", "SIM até fechar o bd_thelp01 (ou trocar a ISO do script)",
     "2-base em uso", "depois do E12"),
    ("Oreimo_Disco2_PTBR_CANDIDATA_TESTE", "2", "08/11", "candidata D2 de 08/11", "superada", "só documentos", "parcial", "não",
     "6-teste superado", "camada 3/4"),
    ("fase10/raiz/build/iso_teste/F10", "2", "Fase 10", "teste conjunto", "superada pela F14", "documentos da F10", "sim (raiz isolada)",
     "não, salvo auditoria", "6-teste superado", "camada 3"),
    ("fase11/raiz/build/iso_teste/F11", "2", "Fase 11", "ensaio de importação", "superada", "documentos da F11", "sim (raiz isolada)",
     "não", "6-teste superado", "camada 3"),
    ("fase13/raiz/build/iso_teste/F13", "2", "Fase 13", "candidata editorial", "superada pela F14", "documentos da F13",
     "sim (raiz isolada)", "não, salvo auditoria", "6-teste superado", "camada 3"),
    ("grafica/T_", "1/2", "13/11", "ISOs de teste gráfico (acento, fonte, imagens lote 1, números)", "superadas (manifesto 22NOV_ap)",
     "só documentos", "não com as ferramentas atuais", "não", "6-teste superado", "camada 3/4"),
]


def info(rel):
    for k in K:
        if k[0] in rel:
            return k[1:]
    return ("?",) * 9


def main():
    c0 = {}
    for ln in (ROOT / "backups/C0_21nov/ISOS.sha256").read_text().splitlines():
        h, p = ln.split("  ", 1)
        c0[p.replace(str(ROOT) + "/", "")] = h
    linhas = list(csv.DictReader(open(SAI / "ISOS.tsv", encoding="utf-8"), delimiter="\t"))
    md5s = {}
    for l in linhas:
        md5s.setdefault(l["md5"], []).append(l["caminho"])
    cab = ["caminho", "GB", "md5", "sha256_C0_21nov", "disco", "fase_manifesto", "finalidade", "aprovacao", "dependencias",
           "reprodutivel", "precisa_preservar", "classe", "possibilidade", "copias_identicas", "citado_em_n"]
    out = []
    for l in linhas:
        i = info(l["caminho"])
        iguais = [p for p in md5s[l["md5"]] if p != l["caminho"]]
        out.append([l["caminho"], f"{int(l['aparente_bytes']) / 2**30:.2f}", l["md5"], c0.get(l["caminho"], "(não estava no C0)")[:16],
                    *i, "; ".join(iguais), l["citado_em_n"]])
    with open(SAI / "TABELA_ISOS.tsv", "w", encoding="utf-8") as f:
        f.write("\t".join(cab) + "\n")
        for o in out:
            f.write("\t".join(o) + "\n")
    tot = sum(int(l["aparente_bytes"]) for l in linhas)
    with open(SAI / "TABELA_ISOS.md", "w", encoding="utf-8") as f:
        f.write(f"# ISOs do projeto ({len(linhas)} arquivos, {tot / 2**30:.1f} GB) — 06/12, só leitura\n\n")
        f.write("| caminho | GB | md5 | disco | fase | finalidade | aprovação | dependências | reprodutível | preservar | classe | "
                "possibilidade | cópias idênticas |\n|" + "---|" * 13 + "\n")
        for o in out:
            f.write("| " + " | ".join([o[0], o[1], o[2][:8], *o[4:13], o[13] or "—"]) + " |\n")
    print(len(out), "ISOs;", f"{tot / 2**30:.1f} GB")


if __name__ == "__main__":
    main()
