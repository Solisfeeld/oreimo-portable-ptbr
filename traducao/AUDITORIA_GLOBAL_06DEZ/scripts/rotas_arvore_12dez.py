#!/usr/bin/env python3
"""Apoio ao d1_lote.sh v6 (12/12/2026, pedido do Mike "otimização da validação das rotas"): árvore de ramificações e recuperação
de travamentos com o SAVE DO PRÓPRIO JOGO (START → Save). Só lê/grava arquivos de controle; não toca no jogo nem no cartão.

Subcomandos:
  campo PLANO CHAVE [PADRAO]              imprime um campo do plano (ex.: inicio, slot_carregar, salvar_no_fim)
  enriquecer PLANO ISO                    se o plano tem salvar_a_cada_seg > 0: grava "falas" = {cena: blocos de fala (tipo 100/104)}
                                          das cenas esperadas, pelo OBJ da ISO (índices PT), para o piloto só salvar em caixa de texto
  log_atual PREFIXO LOG M SAIDA           SAIDA = linhas do PREFIXO (se existir) + linhas [M:] do LOG (piloto_log da sessão)
  ultimo_save LOG M                       imprime "N CENA BLOCO SLOT" do último save_jogo nas linhas [M:] (N = índice da linha) ou nada
  cortar_ate PREFIXO LOG M N SAIDA        SAIDA = PREFIXO + linhas [M:N+1] do LOG (rastro da partida até o save da linha N)
  pos_de_saida CMD_OUT PLANO              lê a saída do cmd.py de "salvar"/"carregar" e imprime "CENA BLOCO X" (posição depois do
                                          comando; X = OK/FALHOU(...) no salvar, "-" no carregar)
  marca ARQ TEXTO...                      acrescenta ao ARQ uma linha de log "retomada" (tempo 0)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def linhas(p):
    p = Path(p)
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else []


def gravar(p, ls):
    Path(p).write_text("".join(x + "\n" for x in ls), encoding="utf-8")


def main():
    c, a = sys.argv[1], sys.argv[2:]
    if c == "campo":
        pl = json.loads(Path(a[0]).read_text(encoding="utf-8"))
        v = pl.get(a[1], a[2] if len(a) > 2 else "")
        print(v if not isinstance(v, (dict, list)) else json.dumps(v))
    elif c == "enriquecer":
        p = Path(a[0])
        pl = json.loads(p.read_text(encoding="utf-8"))
        if float(pl.get("salvar_a_cada_seg", 0)) <= 0:
            return
        sys.path.insert(0, str(ROOT / "ferramentas"))
        import isofs
        import oreimo_script as osc
        rd = osc.ResDat(isofs.read_file(a[1], "/PSP_GAME/INSDIR/RES.DAT"))
        pl["falas"] = {sc: [i for i, b in enumerate(osc.parse_obj(rd.obj(sc)).blocks) if b.type in (100, 104)]
                       for sc in dict.fromkeys(pl.get("cenas_esperadas", [])) if not sc.endswith("T")}
        p.write_text(json.dumps(pl, ensure_ascii=False), encoding="utf-8")
        print("falas", sum(len(v) for v in pl["falas"].values()), "em", len(pl["falas"]), "cenas")
    elif c == "log_atual":
        gravar(a[3], linhas(a[0]) + linhas(a[1])[int(a[2]):])
    elif c == "ultimo_save":
        ls = linhas(a[0])
        for i in range(len(ls) - 1, int(a[1]) - 1, -1):
            x = ls[i].split("\t")
            if len(x) > 5 and x[1] == "save_jogo":
                print(i, x[2], x[3], x[5])
                return
    elif c == "cortar_ate":
        gravar(a[4], linhas(a[0]) + linhas(a[1])[int(a[2]):int(a[3]) + 1])
    elif c == "pos_de_saida":
        pl = json.loads(Path(a[1]).read_text(encoding="utf-8"))
        nomes = pl.get("nomes", [])
        txt = Path(a[0]).read_text(encoding="utf-8")
        m = re.search(r"^(OK|ERRO) (salvar|carregar) \d+ -> (.*)$", txt, re.M)
        if not m or m.group(1) != "OK":
            print("? ? erro")
            return
        r = json.loads(m.group(3))
        d = r["depois"]
        nome = nomes[d["cena"]] if 0 <= d["cena"] < len(nomes) else str(d["cena"])
        if m.group(2) == "salvar":   # save válido = o cartão mudou E a posição (cena, bloco) é a mesma antes e depois do menu
            v = "OK" if r.get("mudou") and r["antes"] == d else f"FALHOU(mudou={r.get('mudou')},antes={r['antes']})"
        else:
            v = "-"
        print(nome, d["bloco"], v)
    elif c == "marca":
        with open(a[0], "a", encoding="utf-8") as f:
            f.write("     0.0\tretomada\t" + "\t".join(a[1:]) + "\n")
    else:
        raise SystemExit("subcomando desconhecido: " + c)


if __name__ == "__main__":
    main()
