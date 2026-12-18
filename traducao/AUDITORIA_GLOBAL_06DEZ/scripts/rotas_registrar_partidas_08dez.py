#!/usr/bin/env python3
"""Acrescenta a ROTAS_08DEZ/PARTIDAS_JOGO_NORMAL.tsv uma linha por sessão do piloto (08/12/2026). Só lê a sessão.
Lê o plano (*.json da pasta), o piloto_log.tsv (cenas pela variável de cena, ações "feita", destinos) e o carregar.out.
Ações registradas pelo índice JP (bloco_jp), com o índice PT entre parênteses quando difere. Não registra sessão já registrada.
Uso: rotas_registrar_partidas_08dez.py DISCO ISO INICIO PASTA_SESSAO [...]
14/12: grava também as passagens sem escolha (pular_passagens) antes da ação da mesma janela."""
import json
import sys
from pathlib import Path

import os

REG = Path(os.environ.get("OREIMO_REG_PARTIDAS") or
           Path(__file__).resolve().parents[1] / "ROTAS_08DEZ" / "PARTIDAS_JOGO_NORMAL.tsv")   # 14/12: variável só para teste


def main():
    disco, iso, inicio = sys.argv[1:4]
    ja = {l.split("\t")[0] for l in REG.read_text(encoding="utf-8").splitlines()[1:]}
    for pasta in map(Path, sys.argv[4:]):
        sessao = pasta.name.split("_")[0] + "/" + pasta.name.split("_", 1)[1]
        if sessao in ja:
            print("já registrada:", sessao)
            continue
        # o plano da sessão tem o nome da pasta sem o prefixo (a pasta pode ter outro .json, ex. s86 fim_KIFK_0039E.json, 2º piloto)
        pp = pasta / (pasta.name.split("_", 1)[1] + ".json")
        plano = json.loads((pp if pp.exists() else next(pasta.glob("*.json"))).read_text(encoding="utf-8"))
        log = [l.split("\t") for l in (pasta / "piloto_log.tsv").read_text(encoding="utf-8").splitlines()]
        cenas = [x[2] for x in log if len(x) > 2 and x[1] == "cena" and x[2] not in ("_AASTARTPOINT", "AASTARTPOINT")]
        cenas = list(dict.fromkeys(cenas))
        feitas = {x[2] for x in log if len(x) > 3 and x[1] == "acao" and x[3] == "feita"}
        parou = [x for x in log if len(x) > 2 and x[1] == "parou"]
        fim = cenas[-1] if cenas else "?"
        acoes = []
        for a in plano["acoes"]:
            tag = f"{a['cena']}_{a['bloco']}_{a['tipo']}"
            bj = a.get("bloco_jp", a["bloco"])
            pos = f"{a['cena']}@{bj}" + (f" (bloco {a['bloco']} no OBJ PT)" if bj != a["bloco"] else "")
            o = f"{pos} Record {a['record']}" if a["tipo"] == "record" else f"réplica {pos}"
            # 14/12: passagens pela janela sem escolha (piloto "passagem_sem_escolha", plano pular_passagens) vêm antes da escolha,
            # na ordem do laço; a repetição da cobertura usa essa ordem (rotas_cobertura_blocos_12dez.py, acoes/seq)
            for x in log:
                if len(x) > 4 and x[1] == "passagem_sem_escolha" and x[2] == a["cena"] and x[3].strip() == str(a["bloco"]):
                    acoes.append(f"{pos} {x[4].strip()}ª passagem sem escolha (piloto passagem_sem_escolha, {x[0].strip()} s)")
            acoes.append(o if tag in feitas else o + " não usado (ação não executada)")
        ret = [x for x in log if len(x) > 2 and x[1] == "retomada"]   # 12/12: d1_lote.sh v6 (save do próprio jogo)
        obs = ("parou no título" if parou and "titulo" in parou[-1][2] else f"parada: {parou[-1][2:] if parou else 'sem registro'}")
        linha = [sessao, disco, iso, inicio, fim, " ".join(cenas), "; ".join(acoes), "log do piloto (variável de cena)",
                 f"fim pela última cena antes do título; {obs}; plano {plano.get('fim', '')}"
                 + ("".join(f"; retomada do save do próprio jogo: {' '.join(x[2:])}" for x in ret))]
        with REG.open("a", encoding="utf-8") as f:
            f.write("\t".join(linha) + "\n")
        print("registrada:", sessao, fim, len(cenas), "cenas")


if __name__ == "__main__":
    main()
