#!/usr/bin/env python3
"""(SÓ TESTE, 07/12/2026) ISO de inspeção com a PASTA INTEIRA da cena no lugar do prólogo, sobre QUALQUER ISO base.

Generaliza `ferramentas/iso_gravacao_jp.py` (que não é alterado): em vez de trocar só o OBJ (como `construir.py --inspecao`), copia a
pasta completa da cena (OBJ, voicepack, cut-ins, balões de réplica, fundos, sprites) para o lugar do prólogo no RES.DAT da PRÓPRIA
ISO base, regenera o seekmap do first.dat (checksum pelo caminho de origem, como no iso_gravacao_jp) e grava uma cópia. EBOOT,
envpsp, fonte, vídeos e todo o resto ficam os da ISO base. Assim JP, PT entregue e PT experimental são comparados nas mesmas condições.

Uso: iso_inspecao_pasta_07dez.py ISO_BASE CENA SAIDA.iso [--disco 1|2]
  --disco 1: prólogo AKYO_0000A; --disco 2: _AKYO_0000A (padrão: deduzido do nome da cena)
A saída tem de ficar em build/iso_teste/ e não pode existir. Nunca altera a ISO base."""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import iso_gravacao_jp as igj  # noqa: E402
import oreimo_script as osc  # noqa: E402
from oreimo_core import gpda, iso_grow, seekmap  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("iso_base")
    ap.add_argument("cena")
    ap.add_argument("saida")
    ap.add_argument("--disco", type=int, choices=(1, 2))
    a = ap.parse_args()
    saida = Path(a.saida).resolve()
    if saida.parent != (ROOT / "build" / "iso_teste").resolve() or saida.exists():
        raise SystemExit("a saída tem de ser um arquivo novo em build/iso_teste/")
    disco = a.disco or (2 if a.cena.startswith("_") else 1)
    alvo = "_AKYO_0000A" if disco == 2 else "AKYO_0000A"
    rd = osc.ResDat(isofs.read_file(a.iso_base, "/PSP_GAME/INSDIR/RES.DAT"))
    first = isofs.read_file(a.iso_base, "/PSP_GAME/USRDIR/first.dat")
    sb, se, fb, fe, oe = rd.scene_parts(a.cena)
    nome_obj = f"000script{alvo}.obj.gz"
    f000 = gpda.build_gpda([(nome_obj if x is oe else x.name, fb[x.data_offset:x.data_offset + x.data_size]) for x in fe])
    nova = gpda.build_gpda([(x.name, f000 if x.name.strip() == "000" else sb[x.data_offset:x.data_offset + x.data_size])
                            for x in se])
    cenas = [(e.name, nova if e.name.strip() == alvo else rd.script_blob[e.data_offset:e.data_offset + e.data_size])
             for e in rd.scene_entries]
    script = gpda.build_gpda(cenas)
    res = gpda.build_gpda([(e.name, script if e is rd.script_entry else rd.data[e.data_offset:e.data_offset + e.data_size])
                           for e in rd.top])
    chk = osc.ResDat(res)
    assert chk.obj(alvo) == rd.obj(a.cena), "o OBJ no lugar do prólogo não é o da cena"
    assert len(gpda.parse_gpda(chk.scene_parts(alvo)[0])) == len(se), "a pasta copiada não tem as mesmas entradas"
    txt = igj.seekmap_por_caminho(res, seekmap.extract_text(first), {f"/{alvo}/": f"/{a.cena}/", nome_obj: f"000script{a.cena}.obj.gz"})
    first_novo = seekmap.rebuild_first_dat(first, txt)
    rep = iso_grow.write_files_into_iso(str(a.iso_base), {"/PSP_GAME/INSDIR/RES.DAT": res, "/PSP_GAME/USRDIR/first.dat": first_novo},
                                        str(saida))
    assert isofs.read_file(str(saida), "/PSP_GAME/INSDIR/RES.DAT") == res
    print(f"ISO de inspeção (pasta inteira): {saida}  ({alvo} <- {a.cena}; {len(se)} entradas na pasta; base {a.iso_base}; "
          f"movidos={rep['moved']})")


if __name__ == "__main__":
    main()
