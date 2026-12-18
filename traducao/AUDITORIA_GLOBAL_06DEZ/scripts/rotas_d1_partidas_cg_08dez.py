#!/usr/bin/env python3
"""D1 (08/12/2026): limite inferior do número de partidas para ver todas as CGs do Álbum ("CG completo", condição do ramo C).
Só leitura. Grafo de cenas = saltos 703 de cada cena (do JP extraído). Cada partida é um caminho do prólogo até um fim 705.
Cenas obrigatórias = cenas que são a ÚNICA a exibir alguma imagem do Álbum (ROTAS_CG_D1.tsv). Mínimo de caminhos que cobrem todas
= Dilworth (n - emparelhamento máximo no fecho transitivo), depois de condensar ciclos. Ignora afeição/condições: é LIMITE INFERIOR.
Também lista uma cobertura (cadeias) e, para cada cadeia, o fim alcançável.
Uso: rotas_d1_partidas_cg_08dez.py SAIDA.txt"""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as R  # noqa: E402


def main():
    saida = Path(sys.argv[1])
    ext = R.ROOT / "build" / "extraido" / "disco1_jp"
    rd = R.osc.ResDat.load(ext / "RES.DAT")
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas = R.decodificar(rd, nomes)
    ad = defaultdict(set)
    fins = set()
    for c, bl in cenas.items():
        for t, a in bl:
            if t == 703 and a in cenas:
                ad[c].add(a)
            if t == 705:
                fins.add(c)
    # fecho transitivo (299 cenas: BFS por nó)
    alc = {}
    for c in cenas:
        vis, pilha = set(), [c]
        while pilha:
            x = pilha.pop()
            for y in ad[x]:
                if y not in vis:
                    vis.add(y)
                    pilha.append(y)
        alc[c] = vis
    cg = Path(__file__).resolve().parents[1] / "ROTAS_08DEZ" / "ROTAS_CG_D1.tsv"
    obrig, multi, sem_cena = defaultdict(list), [], []
    for ln in cg.read_text(encoding="utf-8").splitlines()[1:]:
        img, ent, cs = ln.split("\t")[:3]
        cs = cs.split()
        if not cs:
            sem_cena.append(img)
        elif len(cs) == 1:
            obrig[cs[0]].append(img)
        else:
            multi.append((img, cs))
    # cenas de ciclo: tratar SCC como um nó só (se a e b se alcançam mutuamente, ficam na mesma cadeia)
    nos = sorted(obrig)
    # emparelhamento bipartido (Kuhn): aresta u->v se v alcançável de u e não u alcançável de v (ou desempate por nome)
    def antes(u, v):
        return v in alc[u] and (u not in alc[v] or u < v)
    viz = {u: [v for v in nos if v != u and antes(u, v)] for u in nos}
    par_dir = {}

    def tenta(u, vis):
        for v in viz[u]:
            if v in vis:
                continue
            vis.add(v)
            if v not in par_dir or tenta(par_dir[v], vis):
                par_dir[v] = u
                return True
        return False
    m = sum(tenta(u, set()) for u in nos)
    k = len(nos) - m
    prox = {u: v for v, u in par_dir.items()}
    inicios = [u for u in nos if u not in par_dir]
    linhas = [f"Cenas obrigatórias (única cena de alguma imagem): {len(nos)}; imagens em várias cenas: {len(multi)}; "
              f"imagens sem cena (prêmio): {sem_cena}",
              f"LIMITE INFERIOR de partidas para o CG completo (sem afeição/condições): {k}", ""]
    for i, u in enumerate(inicios, 1):
        cad = [u]
        while cad[-1] in prox:
            cad.append(prox[cad[-1]])
        f = sorted(x for x in fins if x in alc[cad[-1]] or x == cad[-1])
        linhas.append(f"cadeia {i:2d}: " + " > ".join(cad) + f"   | fins alcançáveis: {' '.join(f[:6])}{' …' if len(f) > 6 else ''}")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas[:3]))


if __name__ == "__main__":
    main()
