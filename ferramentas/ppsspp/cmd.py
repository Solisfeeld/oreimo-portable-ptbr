#!/usr/bin/env python3
"""Cliente do servidor_comandos.py: grava um arquivo de comandos e espera o resultado.

Uso: python3 ferramentas/ppsspp/cmd.py <dir_saida_do_servidor> "press circle" "wait 1" "shot x" [--prazo SEG]
Imprime o JSON de resultado. Sai com código 2 se o prazo esgotar (o servidor continua executando).
"""
import json
import sys
import time
from pathlib import Path


def main():
    args = sys.argv[1:]
    prazo = 600.0
    if "--prazo" in args:
        i = args.index("--prazo")
        prazo = float(args[i + 1])
        args = args[:i] + args[i + 2:]
    out, cmds = Path(args[0]), args[1:]
    d = out / "cmd"
    if not (out / "PRONTO").exists():
        print("servidor não está pronto (sem PRONTO)")
        sys.exit(3)
    d.mkdir(exist_ok=True)
    n = max([int(f.stem) for f in d.glob("*.txt")] + [0]) + 1
    f = d / f"{n:06d}.txt"
    f.write_text("\n".join(cmds) + "\n", encoding="utf-8")
    r = f.with_suffix(".json")
    t0 = time.time()
    while not r.exists():
        if time.time() - t0 > prazo:
            print(f"prazo esgotado esperando {r}")
            sys.exit(2)
        time.sleep(0.2)
    time.sleep(0.05)
    res = json.loads(r.read_text(encoding="utf-8"))
    for x in res:
        v = x.get("res", x.get("erro"))
        print(("OK " if x["ok"] else "ERRO ") + x["cmd"] + " -> " + json.dumps(v, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
