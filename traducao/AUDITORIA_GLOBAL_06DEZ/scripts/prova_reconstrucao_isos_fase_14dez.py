#!/usr/bin/env python3
"""Prova de reconstrução byte a byte das ISOs de fase superadas (14/12/2026; limpeza autorizada em 11/12, §8: "reprodução comprovada
quando for o argumento"). Só lê as ISOs existentes; não apaga nenhuma delas.

Para cada raiz isolada: roda o construtor DA PRÓPRIA RAIZ (ferramentas da época) com o comando registrado na fase, gravando uma ISO de
prova em build/iso_teste/_prova_<nome>.iso dentro da raiz; compara o sha256 com a ISO existente; apaga SEMPRE a ISO de prova; grava uma
linha em ESPACO_06DEZ/EXECUCAO_11DEZ/PROVA_RECONSTRUCAO_14DEZ.tsv. Uma ISO só pode ser apagada depois (passo separado) se der IGUAL.

Recusa rodar com lote ativo (processo PPSSPP do projeto) ou depois das 00h45 / antes das 07h00 (regra do horário, 13/12).
Uso: prova_reconstrucao_isos_fase_14dez.py [nome ...]   (sem nomes: as 4)
"""
import datetime as dt
import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAIDA = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_11DEZ/PROVA_RECONSTRUCAO_14DEZ.tsv"
ISOS = {   # nome: (raiz, iso existente relativa à raiz, argumentos do construtor registrados na fase)
    "F10_conjunta_RT": ("build/fase10/raiz", "build/iso_teste/F10_conjunta_RT.iso", ["--disco", "2", "--base-jp"]),
    "F11_ensaio_importacao": ("build/fase11/raiz", "build/iso_teste/F11_ensaio_importacao.iso", ["--disco", "2", "--base-jp"]),
    "F13_candidata_editorial": ("build/fase13/raiz", "build/iso_teste/F13_candidata_editorial.iso", ["--disco", "2", "--base-jp"]),
    "D1_candidata_final": ("build/d1final/raiz_candidata", "build/iso_teste/D1_candidata_final.iso", ["--base-jp"]),
}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def lote_ativo():
    r = subprocess.run(["pgrep", "-x", "PPSSPPHeadless"], capture_output=True)
    r2 = subprocess.run(["pgrep", "-x", "PPSSPPSDL"], capture_output=True)
    # entre duas partidas o emulador pode estar fechado por alguns segundos: o inibidor da sessão do lote continua ativo
    r3 = subprocess.run(["systemd-inhibit", "--list", "--no-pager"], capture_output=True, text=True)
    return r.returncode == 0 or r2.returncode == 0 or "Oreimo (lote" in r3.stdout


def main():
    nomes = sys.argv[1:] or list(ISOS)
    if not SAIDA.exists():
        SAIDA.write_text("data\tnome\tiso\tbytes\tsha256_existente\tsha256_prova\tresultado\tsegundos\tcomando\n", encoding="utf-8")
    for n in nomes:
        agora = dt.datetime.now().time()
        if agora >= dt.time(0, 45) and agora < dt.time(7, 0) or agora >= dt.time(23, 59):
            print("fora do horário: parado antes de", n)
            return 2
        if lote_ativo():
            print("emulador do projeto ativo: parado antes de", n)
            return 3
        raiz, rel, args = ISOS[n]
        r = ROOT / raiz
        iso = r / rel
        prova = r / "build/iso_teste" / f"_prova_{n}.iso"
        cmd = ["nice", "-n", "19", "python3", "ferramentas/construir.py", *args, "--saida", str(prova.relative_to(r))]
        t0 = time.time()
        log = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_11DEZ" / f"prova_{n}.log"
        with open(log, "w", encoding="utf-8") as lf:
            rc = subprocess.run(cmd, cwd=r, stdout=lf, stderr=subprocess.STDOUT).returncode
        seg = round(time.time() - t0)
        s0 = sha(iso)
        s1 = sha(prova) if prova.exists() and rc == 0 else ""
        res = "IGUAL" if s1 == s0 else (f"ERRO rc={rc}" if rc else "DIFERENTE")
        if prova.exists():
            prova.unlink()
        with SAIDA.open("a", encoding="utf-8") as f:
            f.write(f"{dt.datetime.now():%Y-%m-%d_%H:%M:%S}\t{n}\t{raiz}/{rel}\t{iso.stat().st_size}\t{s0}\t{s1}\t{res}\t{seg}\t"
                    f"(cd {raiz}; {' '.join(cmd[3:])})\n")
        print(n, res, f"{seg} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
