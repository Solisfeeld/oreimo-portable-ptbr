#!/usr/bin/env python3
"""D1 (08/12/2026): plano de partidas para ver todas as imagens do Álbum ("CG completo", condição do ramo C no D2). Só leitura.
Entrada: os roteiros CONFERIDOS (reexecução exata) de ROTAS_08DEZ/ROTAS_D1_ROTEIROS_*.tsv (fins e --passar) e ROTAS_CG_D1.tsv.
Cobertura gulosa das imagens (cada roteiro = uma partida; imagem coberta se alguma cena dela está no caminho), depois ordenação pelas
dependências de progresso (variáveis de sistema; um roteiro calculado com --sistema=... só vale depois das partidas que as gravam).
É um PLANO (estimativa por cima): a ordem real pode juntar partidas; nada aqui foi jogado.
Uso: rotas_d1_plano_cg_08dez.py SAIDA.txt"""
import glob
import sys
from pathlib import Path

A = Path(__file__).resolve().parents[1] / "ROTAS_08DEZ"
# variável de sistema -> fim que a grava (ROTAS_08DEZ/LEIA-ME.md §7)
GRAVA = {0: "BKIR_0160E", 1: "CKUR_0210E", 2: "DSAO_0110E", 3: "EMAN_0090E", 4: "FAYA_0120E", 6: "BKIR_0000A (2ª rota Kirino)",
         7: "MGIM_0000", 8: "EMAN_0070E", 9: "BKIR_0160E", 10: "LAKA_0000", 11: "LAKA_0000", 15: "FAYA_0110E"}


def main():
    cg = [l.split("\t") for l in (A / "ROTAS_CG_D1.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    img = {r[0]: set(r[2].split()) for r in cg if r[2] and not r[2].startswith("(")}
    premio = [r[0] for r in cg if r[0] not in img]
    cam = {}
    for f in sorted(glob.glob(str(A / "ROTAS_D1_ROTEIROS_*.tsv"))):
        tag = Path(f).stem.replace("ROTAS_D1_ROTEIROS_", "")
        ls = Path(f).read_text(encoding="utf-8").splitlines()
        cab = ls[0].split("\t")
        ic = {h.split("(")[0]: i for i, h in enumerate(cab)}
        for l in ls[1:]:
            x = l.split("\t")
            if x[ic["reexecucao_exata"]] != "conferido":
                continue
            fim = x[ic["fim"]]
            alvo = x[ic["alvo"]] if "alvo" in ic else ""
            sis = sorted({int(p.split("-")[0]) for p in tag.split("_SIS_")[1].split("_")} if "_SIS_" in tag else set())
            cam[(fim, alvo, tag)] = (int(x[ic["custo"]]), set(x[ic["cenas_percorridas"]].split()), sis, x[ic["decisoes_com_acao"]])
    falta = {i for i, c in img.items() if c}
    esc = []
    while falta:
        k = max(cam, key=lambda k: (len([i for i in falta if img[i] & cam[k][1]]), -len(cam[k][2]), -cam[k][0]))
        g = {i for i in falta if img[i] & cam[k][1]}
        if not g:
            break
        esc.append((k, g))
        falta -= g
    # fins de progresso necessários (dependências) que ainda não estão no plano
    fins_plano = {k[0] for k, _ in esc}
    precisa = set()
    for k, _ in esc:
        for v in cam[k][2]:
            precisa.add(GRAVA[v])
    linhas = [f"Imagens do Álbum com cena: {len(img)}; prêmio sem cena: {premio}",
              f"Partidas escolhidas para cobrir as imagens: {len(esc)}; imagens não cobertas: {sorted(falta, key=int)}",
              "Dependências de progresso usadas pelos roteiros escolhidos (fim que grava cada variável): "
              + ", ".join(sorted(precisa)), ""]
    sem_dep = [(k, g) for k, g in esc if not cam[k][2]]
    com_dep = [(k, g) for k, g in esc if cam[k][2]]
    n = 0
    for titulo, grupo in (("1ª fase — sem progresso (qualquer ordem)", sem_dep), ("2ª fase — exige progresso", com_dep)):
        linhas.append(titulo)
        for (fim, alvo, tag), g in grupo:
            n += 1
            c, cen, sis, dec = cam[(fim, alvo, tag)]
            linhas.append(f"  {n:2d}. {fim}{' passando por ' + alvo if alvo else ''}  [{tag}]  ações={c}  imagens novas={len(g)}"
                          + (f"  exige sis {sis}" if sis else ""))
    falt_dep = sorted(p for p in precisa if p.split()[0] not in fins_plano)
    linhas += ["", "Fins que gravam progresso e ainda não estão entre as partidas acima (entram como partidas extras): "
               + (", ".join(falt_dep) if falt_dep else "nenhum")]
    Path(sys.argv[1]).write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
