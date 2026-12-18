#!/usr/bin/env python3
"""Etapa gráfica (16/11) — aplica numa ISO de TESTE (cópia) um patch da tabela de layout do quebra-blocos em
USRDIR/envpsp.dat. Só teste; nunca entrega. A ISO de entrada não muda.

  iso_teste_envpsp.py ISO_ENTRADA ISO_SAIDA --vidas X,Y,LARG,ALT [--azul X_ULTIMO,Y,LARG,ALT,PASSO]

A tabela (int32 LE) é achada pelo padrão (452,176,16,20, 422,164,10,12,10) — registro das vidas seguido do contador azul;
exige UMA ocorrência. Só os 16 bytes do registro das vidas mudam; o tamanho do arquivo não muda.
"""
import argparse, struct, sys
from pathlib import Path
P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import isofs  # noqa: E402
from oreimo_core import iso_grow  # noqa: E402

PADRAO = struct.pack("<9i", 452, 176, 16, 20, 422, 164, 10, 12, 10)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("saida"); ap.add_argument("--vidas", required=True)
    ap.add_argument("--azul", default=None, help="registro do contador azul (5 int32), padrão = inalterado")
    a = ap.parse_args()
    saida = Path(a.saida)
    assert not saida.exists() and "entrega" not in str(saida.resolve())
    env = isofs.read_file(a.entrada, "/PSP_GAME/USRDIR/envpsp.dat")
    assert env.count(PADRAO) == 1, env.count(PADRAO)
    off = env.find(PADRAO)
    novo_reg = struct.pack("<4i", *map(int, a.vidas.split(",")))
    novo = env[:off] + novo_reg + env[off + 16:]
    if a.azul:
        reg_azul = struct.pack("<5i", *map(int, a.azul.split(",")))
        novo = novo[:off + 16] + reg_azul + novo[off + 36:]
        print(f"envpsp.dat: contador azul em {off + 16:#x}: {env[off + 16:off + 36].hex(' ')} -> {reg_azul.hex(' ')}")
    assert len(novo) == len(env)
    print(f"envpsp.dat: registro das vidas em {off:#x}: {env[off:off + 16].hex(' ')} -> {novo_reg.hex(' ')}")
    print(f"            contador azul em {off + 16:#x}: {struct.unpack_from('<5i', novo, off + 16)}")
    iso_grow.write_files_into_iso(a.entrada, {"/PSP_GAME/USRDIR/envpsp.dat": novo}, str(saida))
    assert isofs.read_file(str(saida), "/PSP_GAME/USRDIR/envpsp.dat") == novo
    print("ISO:", saida)


if __name__ == "__main__":
    main()
