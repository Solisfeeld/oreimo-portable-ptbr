#!/usr/bin/env python3
"""Gera o plano JSON do piloto (ferramentas/ppsspp/piloto.py) para um fim do D2, a partir de ROTAS_D2_ROTEIROS*.tsv (08/12/2026).
Para cada decisão: bloco, tipo, destino esperado e lado (posição do Record na lista da janela: 1ª opção = ←, 2ª = →).
Uso: python3 rotas_plano_piloto_08dez.py ROTEIROS.tsv FIM SAIDA.json [--cena-addr 0x...] [--parar CENA@BLOCO]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as R  # noqa: E402


def ultima_fala(bl, i, n):
    """Índice do bloco da n-ésima fala (tipo 100) depois do bloco i (a janela aceita o Record até ela)."""
    k = i
    while n > 0 and k + 1 < len(bl):
        k += 1
        if bl[k][0] == 100:
            n -= 1
    return k


def main():
    tsv, fim, saida = sys.argv[1:4]
    args = sys.argv[4:]
    ca = args[args.index("--cena-addr") + 1] if "--cena-addr" in args else None
    ext = R.ROOT / "build" / "extraido" / "disco2_jp"
    rd = R.osc.ResDat.load(ext / "RES.DAT")
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas = R.decodificar(rd, nomes)
    linha = next(l.split("\t") for l in Path(tsv).read_text(encoding="utf-8").splitlines() if l.startswith(fim + "\t"))
    acoes = []
    for dec in linha[2].split(" | "):
        cb, acao = dec.split(":", 1)
        c, b = cb.split("@")
        b = int(b)
        t, a = cenas[c][b]
        if acao.startswith("usar Record"):
            rec = int(acao.split()[-1].split("/")[0])
            ofer = [o for o in a if o[2]]
            # o lado é a posição na lista COMPLETA da janela (a opção com contagem 0 também aparece na tela, mas não é aceita):
            # 1ª = ←, 2ª = → (s79b: na janela 920 [Record 4 contagem 0, Record 5] o ← não pegou o Record 5)
            k = next(j for j, o in enumerate(a) if o[0] == rec and o[2])
            dest = next(o[1] for o in a if o[0] == rec and o[2])
            acoes.append({"cena": c, "bloco": b, "tipo": "record", "record": rec, "lado": "left" if k == 0 else "right",
                          "destino": dest, "oferecidos": [o[0] for o in ofer], "janela_ate": ultima_fala(cenas[c], b, max(o[2] for o in ofer))})
        else:
            # o balão abre na 1ª fala depois do 1400 (pode haver um 1500 no meio: _IYAM_0003T 1400@28, 1500@29, fala@30)
            acoes.append({"cena": c, "bloco": b, "tipo": "replica", "destino": a[0], "sem_replica": a[1],
                          "janela_ate": ultima_fala(cenas[c], b, 1)})
    parar = {"cena": fim, "bloco": max(0, len(cenas[fim]) - 4)}
    if "--parar" in args:
        c, b = args[args.index("--parar") + 1].split("@")
        parar = {"cena": c, "bloco": int(b)}
    plano = {"oraculo": "0x08B0B1E8", "cena_addr": ca, "nomes": nomes, "acoes": acoes, "parar": parar, "pular": True,
             "margem": 12, "max_seg": 7200, "shot_cena": True, "fim": fim, "cenas_esperadas": linha[3].split()}
    Path(saida).write_text(json.dumps(plano, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(acoes), "ações;", "parar", parar)


if __name__ == "__main__":
    main()
