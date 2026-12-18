#!/usr/bin/env python3
"""Etapa gráfica (consolidação): INVENTARIO_FINAL.tsv (os dois discos, uma linha por recurso: situação ao fim da
etapa, candidata, alternativas, teste) e RECURSOS_AINDA_EM_JAPONES.tsv. Junta os inventários, o manifesto das
candidatas e as decisões registradas. Só leitura dos recursos."""
import csv
from collections import Counter
from pathlib import Path

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
man = {}
for r in csv.DictReader(open(E / "MANIFESTO_CANDIDATAS.tsv", encoding="utf-8"), delimiter="\t"):
    for d in r["disco"].replace(" e ", ",").split(","):
        for nome in r["recurso"].split(" / "):
            man[(d, nome.split(" (")[0])] = r
JP_MOTIVO = {  # recursos que ficam em japonês ao fim da etapa (disco, prefixo do recurso) → (motivo, alternativa)
    ("2", "CG301A"): ("não é usado por nenhum bloco do jogo (Fase 14)", "—"),
    ("2", "CG306A"): ("não é usado por nenhum bloco do jogo (Fase 14)", "—"),
    ("1", "bd_gbg"): ("HUD 'block/残' do minijogo do Disco 1: o minijogo não tem acesso pelo jogo; círculo menor que o do Disco 2; fica como na entrega", "aplicar a solução do Disco 2 se o Mike pedir"),
}
linhas, jp = [], []
for d in ("1", "2"):
    for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{d}.tsv", encoding="utf-8"), delimiter="\t"):
        nome, cat = r["recurso"], r["categoria"]
        m = man.get((d, nome))
        if m:
            sit, cand, alt, pps = "CANDIDATA PROVISÓRIA desta etapa (aguarda a avaliação geral do Mike)", m["candidata"], m["alternativas_guardadas"], m["ppsspp"]
            trat = m["tratamento"]
        elif cat.startswith("3") or cat.startswith("4"):
            mot = next((v for (dd, p), v in JP_MOTIVO.items() if dd == d and nome.startswith(p)), None)
            if "balão" in r["tipo"]:
                mot = ("fala de referência de conteúdo reservado (Fase 14): fora do escopo desta etapa", "decisão de conteúdo do Mike")
            elif "Record" in r["tipo"]:
                mot = ("ícone/nome de Record em imagem: mantido em JP por analogia à decisão do Disco 1 (25/10: ícones de palavra-chave ficam originais); o EN traduziu 12", "traduzir os 12 que o EN traduziu, se o Mike decidir")
            mot = mot or (r["situacao_registrada"], "—")
            sit, cand, alt, pps, trat = "PERMANECE EM JAPONÊS", "", mot[1], "—", mot[0]
            jp.append([d, nome, r["tipo"], r["copias"], mot[0], mot[1]])
        elif cat.startswith("5") and d == "2":
            mot = next((v for (dd, p), v in JP_MOTIVO.items() if dd == d and nome.startswith(p)), (r["situacao_registrada"], "—"))
            sit, cand, alt, pps, trat = "PERMANECE EM JAPONÊS", "", mot[1], "—", mot[0]
            jp.append([d, nome, r["tipo"], r["copias"], mot[0], mot[1]])
        else:
            sit, cand, alt, pps, trat = "PT da candidata/entrega, sem alteração nesta etapa", "", "", "—", r["situacao_registrada"]
        linhas.append([d, nome, r["tipo"], r["caminho_exemplo"], r["copias"], r["formato"], r["dimensoes"], sit, trat, cand, alt, pps])
# recursos com candidata que não estão nos inventários (ex.: bd_mstart já estava; conferência)
inv = {(l[0], l[1]) for l in linhas}
for (d, nome), m in man.items():
    if (d, nome) not in inv and (d, nome + ".gz") not in inv:
        linhas.append([d, nome, m["grupo"], "", "", "", "", "CANDIDATA PROVISÓRIA desta etapa (aguarda a avaliação geral do Mike)", m["tratamento"], m["candidata"], m["alternativas_guardadas"], m["ppsspp"]])
# fora dos inventários, registrados à mão
extra_jp = [["1", "bd_gbg.gim (HUD 'block' / 「残」)", "minijogo (quebra-blocos)", "1", "o minijogo do Disco 1 não tem acesso pelo jogo (os Extras dele não têm o ícone) e o círculo das vidas é menor; fica como na entrega", "aplicar a solução do Disco 2 se o Mike pedir"],
            ["2", "os08–os14.gim.gz", "cartões bloqueados dos Cenários extras", "7", "silhuetas com '???' (igual em qualquer idioma); nada a traduzir", "—"],
            ["2", "os_bg.gim.gz", "fundo dos Cenários extras", "1", "marca-d'água 'Omake Scenario' já em inglês no JP: mantida (como as marcas-d'água Backlog/Save/Option do Disco 1)", "—"],
            ["1 e 2", "bd_tbg.gim (logotipo)", "título do minijogo", "1", "logotipo 着せ替えブロック崩し mantido (decisão do Disco 1: só a linha em romaji foi traduzida)", "—"],
            ["1", "ORN01–ORN64 (ícones de palavra-chave)", "ícones da Lista O.R.E.", "64", "decisão final do Mike (25/10): ícones de palavra-chave ficam originais (exceto ORN99 CUIDADO!)", "—"],
            ["2", "títulos do Álbum (13)", "texto de sistema (não é imagem)", "13", "títulos do Álbum do Disco 2 em JP; nunca vistos no jogo (save sem CGs do Disco 2) — pendência de texto, fora das imagens", "tratar com os textos de sistema"]]
jp += extra_jp
with open(E / "INVENTARIO_FINAL.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "tipo", "caminho_exemplo", "copias", "formato", "dimensoes", "situacao_ao_fim_da_etapa", "tratamento_ou_motivo", "candidata", "alternativas", "ppsspp"])
    w.writerows(linhas)
with open(E / "RECURSOS_AINDA_EM_JAPONES.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "tipo", "copias", "motivo", "alternativa_ou_proximo_passo"])
    w.writerows(jp)
print(len(linhas), sorted(Counter((l[0], l[7][:22]) for l in linhas).items()))
print("JP:", len(jp), sorted(Counter((l[0], l[2][:28]) for l in jp).items()))
