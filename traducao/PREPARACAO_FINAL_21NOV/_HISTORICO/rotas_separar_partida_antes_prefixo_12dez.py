#!/usr/bin/env python3
"""Separa uma partida de uma sessão contínua do PPSSPP isolado (08/12/2026).

No D1 as partidas seguem uma atrás da outra na mesma sessão (fim → título → Novo jogo → piloto do plano seguinte), e o servidor grava
um só piloto_log.tsv e uma só pasta de capturas. Este script cria a pasta da partida, que o rotas_registrar_partidas_08dez.py lê:
  testes/visuais/etapaE_08dez/<PREFIXO>_<nome do plano>/
      <nome do plano>.json      cópia do plano
      piloto_log.tsv            linhas [INI, FIM) do log da sessão (contadas a partir de 0, sem cabeçalho)
      ORIGEM.txt                sessão de origem, linhas e pasta das capturas (as capturas ficam na sessão de origem)
Uso: python3 rotas_separar_partida_08dez.py SESSAO PLANO.json PREFIXO INI [FIM]
"""
import shutil
import sys
from pathlib import Path


def main():
    sessao, plano, pre, ini = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    linhas = (sessao / "piloto_log.tsv").read_text(encoding="utf-8").splitlines()
    fim = int(sys.argv[5]) if len(sys.argv) > 5 else len(linhas)
    destino = sessao.parent / f"{pre}_{plano.stem}"
    destino.mkdir(exist_ok=True)
    shutil.copy2(plano, destino / plano.name)
    (destino / "piloto_log.tsv").write_text("\n".join(linhas[ini:fim]) + "\n", encoding="utf-8")
    (destino / "ORIGEM.txt").write_text(
        f"Partida separada da sessão contínua {sessao.name} (linhas {ini}–{fim - 1} do piloto_log.tsv de lá).\n"
        f"Capturas: {sessao}/capturas/ (todas as partidas da sessão juntas, em ordem de horário).\n", encoding="utf-8")
    print(destino, fim - ini, "linhas")


if __name__ == "__main__":
    main()
