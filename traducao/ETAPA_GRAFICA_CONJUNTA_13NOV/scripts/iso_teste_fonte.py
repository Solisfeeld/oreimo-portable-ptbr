#!/usr/bin/env python3
"""Etapa gráfica (13/11) — ISO de TESTE DE FONTE (só teste; nunca entrega).

  iso_teste_fonte.py <ISO base> <cena do prólogo> <saida.iso> <arquivo de frases> [--eboot ARQ] [--fonte ARQ]

Troca o texto dos primeiros N blocos de fala/narração (bloco 100; nas falas o nome do locutor é mantido) da cena do prólogo pelas N linhas do arquivo de frases
(uma por linha; '＿' = quebra de linha; comandos ｛N：…｝ passam intactos). O nº de blocos não muda, então nenhum índice
muda. Opcional: substituir o EBOOT ou a fonte (arquivos internos) para testar uma correção de fonte. A ISO base não é
alterada; a saída é uma cópia.
"""
import argparse
import sys
from pathlib import Path

P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
from oreimo_core import iso_grow, seekmap  # noqa: E402

PROTEGIDAS = ("entrega", "Ore no Imouto")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base"); ap.add_argument("cena"); ap.add_argument("saida"); ap.add_argument("frases")
    ap.add_argument("--pular", type=int, default=0, help="narrações iniciais a manter antes das de teste")
    ap.add_argument("--arquivo", nargs=2, action="append", default=[], metavar=("CAMINHO_ISO", "ARQ_LOCAL"),
                    help="substitui um arquivo interno (ex.: fonte ou EBOOT de teste)")
    a = ap.parse_args()
    saida = Path(a.saida)
    assert not saida.exists(), "saída já existe"
    assert not any(x in str(saida.resolve()) for x in PROTEGIDAS), "saída em local protegido"
    frases = [l for l in Path(a.frases).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rd = osc.ResDat(isofs.read_file(a.base, "/PSP_GAME/INSDIR/RES.DAT"))
    first = isofs.read_file(a.base, "/PSP_GAME/USRDIR/first.dat")
    o = osc.parse_obj(rd.obj(a.cena))
    narr = [b for b in o.blocks if b.type == 100][a.pular:]
    assert len(narr) >= len(frases), "narrações insuficientes"
    mapa = []
    for b, f in zip(narr, frases):
        spk = osc.split_speaker(b.text)[0]
        novo_txt = osc.join_speaker(spk, f) if spk else f
        mapa.append((o.blocks.index(b), b.text, novo_txt))
        b.text = novo_txt
    novo = osc.build_obj(o)
    chk = osc.parse_obj(novo)
    assert len(chk.blocks) == len(o.blocks)
    res = rd.rebuild({a.cena: novo})
    arqs = {"/PSP_GAME/INSDIR/RES.DAT": res, "/PSP_GAME/USRDIR/first.dat": seekmap.update_for(res, first)}
    for cam, loc in a.arquivo:
        arqs[cam] = Path(loc).read_bytes()
    iso_grow.write_files_into_iso(a.base, arqs, str(saida))
    assert isofs.read_file(str(saida), "/PSP_GAME/INSDIR/RES.DAT") == res
    for i, antes, depois in mapa:
        print(f"bloco {i}: {antes[:40]!r} -> {depois!r}")


if __name__ == "__main__":
    main()
