#!/usr/bin/env python3
"""Matriz de cobertura v5 (12/12/2026) = v4 (PARTE 1–3 da v3 + PARTE 4 recalculada com o PARTIDAS_JOGO_NORMAL.tsv atual)
+ PARTE 5: cobertura por FALA das partidas normais, por disco e rota (ROTAS_08DEZ/COBERTURA_FALAS_12DEZ, gerada por
rotas_cobertura_blocos_12dez.py), com as lacunas por motivo de entrada do trecho. Só leitura.
Uso: rotas_matriz_v5_12dez.py SAIDA.tsv"""
import sys, re, subprocess, tempfile
from collections import defaultdict, Counter
from pathlib import Path

AG = Path(__file__).resolve().parents[1]
CF = AG / "ROTAS_08DEZ" / "COBERTURA_FALAS_12DEZ"


def tsv(p):
    ls = Path(p).read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in ls[1:] if l.strip()]


def motivo(entrada):
    e = entrada or ""
    for chave, nome in (("réplica", "réplica não dada"), ("janela", "janela de Record não usada"), ("condição", "condição"),
                        ("salto", "salto/variante"), ("1900", "consulta de save anterior")):
        if chave in e:
            return nome
    return "sem entrada direta (continuação)" if e else "sem entrada registrada"


def main():
    saida = Path(sys.argv[1])
    with tempfile.NamedTemporaryFile(suffix=".tsv") as t:
        subprocess.run([sys.executable, str(AG / "scripts" / "rotas_matriz_v4_08dez.py"), t.name], check=True)
        v4 = Path(t.name).read_text(encoding="utf-8").rstrip("\n")
    # a observação da v4 sobre os _JDAI é de 08/12; desde 11/12 (s99 Conexão de dados + s100–s103) os 7 foram percorridos
    v4 = v4.replace("bloqueado: exige Bônus de conexão (save do D1 com CGs completas ou do Portable 2011) + final bom da heroína",
                    "aberto em jogo normal desde 11/12 (Conexão de dados com o save do D1 de Álbum completo, s99); cada um exige o "
                    "Bônus de conexão + o final bom da heroína; só pelo menu Extras")
    lin = ["# PARTE 5 — cobertura por FALA das partidas normais (v5, 12/12/2026; repetição das partidas sobre os OBJ do JP validada pelo "
           "traço do piloto; 'alcançável' = mapa estático; os _JDAI do D2 abrem só pelo menu e ficam fora do mapa; detalhe em "
           "ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/LEIA-ME.md)",
           "disco\trota\tfalas_jp\texibidas_jogo_normal\tpct_exibidas\tnao_exibidas\tnao_exibidas_alcancaveis\tmotivos_das_lacunas"]
    for d in (1, 2):
        pc = tsv(CF / f"por_cena_D{d}.tsv")
        lac = tsv(CF / f"lacunas_D{d}.tsv")
        tot, fora, alc = defaultdict(int), defaultdict(int), defaultdict(int)
        mot = defaultdict(Counter)
        for r in pc:
            g = r["cena"].lstrip("_")[:4]
            tot[g] += int(r["falas"]); fora[g] += int(r["fora"])
        for r in lac:
            g = r["cena"].lstrip("_")[:4]
            alc[g] += int(r["alcancaveis_no_mapa"] or 0)
            mot[g][motivo(r["entrada_do_trecho"])] += int(r["falas"])
        for g in sorted(tot) + ["TOTAL"]:
            if g == "TOTAL":
                T, F, A = sum(tot.values()), sum(fora.values()), sum(alc.values())
                M = sum(mot.values(), Counter())
            else:
                T, F, A, M = tot[g], fora[g], alc[g], mot[g]
            ms = "; ".join(f"{k} {v}" for k, v in M.most_common())
            lin.append(f"{d}\t{g}\t{T}\t{T-F}\t{100*(T-F)/T:.1f}\t{F}\t{A}\t{ms}")
    saida.write_text(v4 + "\n" + "\n".join(lin) + "\n", encoding="utf-8")
    print("PARTE 5:", *[l for l in lin if "\tTOTAL\t" in l], sep="\n")


main()
