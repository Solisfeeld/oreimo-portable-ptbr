#!/usr/bin/env python3
"""Falas (blocos 100/104) ALCANÇÁVEIS pelo jogo — mapa estático do JP (12/12/2026). Só leitura.

Repete os cenários de rotas_estatico_08dez.py (sistema novo; ambiente completo; progresso acumulado até estabilizar; D1 por
intervalos = superestima o alcance, nunca subestima) e registra cada bloco de texto executado, mais as falas exibidas com uma
janela de Record ou um balão de réplica aberto (mesma regra de rotas_cobertura_blocos_12dez.py). Não altera o simulador original.

Uso: rotas_alcance_falas_12dez.py SAIDA.tsv [disco ...]   -> linhas "disco<TAB>cena<TAB>bloco"
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as E  # noqa: E402
from rotas_cobertura_blocos_12dez import Repeticao, decod_jp  # noqa: E402

ALC = set()
_orig = E.Simulador._um_passo


def _um_passo(self, sc, i, L, R, G, rota):
    bl = self.c[sc]
    t = bl[i][0]
    if t == 100:
        ALC.add((self.d, sc, i))
    elif t in (1301, 1400):
        for (_s, k) in Repeticao.fala_aberta(Repeticao, sc, bl, i):
            if bl[k][0] == 100:
                ALC.add((self.d, sc, k))
    return _orig(self, sc, i, L, R, G, rota)


E.Simulador._um_passo = _um_passo


def main():
    saida = Path(sys.argv[1])
    discos = [int(x) for x in sys.argv[2:] if x.isdigit()] or [1, 2]
    for d in discos:
        cenas, _rd = decod_jp(d)
        amb_vars = E.lidas_sem_atribuir(cenas)
        sis_amb = [v for e, v in amb_vars if e == 1]
        cenarios = {"novo": {("prev", 0): (0,), ("prev", 1): (0,)}}
        amb_cheio = {v: 1 for v in sis_amb}
        amb_cheio.update({("prev", 0): (0, 1, 2), ("prev", 1): (0, 1, 2)})
        cenarios["ambiente_completo"] = amb_cheio
        for _nome, amb in cenarios.items():
            g, rr = (), frozenset()
            for _ in range(10):
                cls = E.SimIntervalo if d == 1 else E.Simulador
                s = cls(d, cenas, dict(g), amb, rr)
                s.explorar()
                m = dict(g)
                for fg in s.fim_globais:
                    for k, v in fg:
                        if k != 20:
                            m[k] = max(m.get(k, 0), v)
                t = tuple(sorted(m.items()))
                r2 = rr | frozenset(s.recs_obtidos)
                if t == g and r2 == rr:
                    break
                g, rr = t, r2
        print(f"D{d}: falas alcançáveis {sum(1 for x in ALC if x[0] == d)}", flush=True)
    saida.write_text("".join(f"{d}\t{sc}\t{i}\n" for d, sc, i in sorted(ALC)), encoding="utf-8")


if __name__ == "__main__":
    main()
