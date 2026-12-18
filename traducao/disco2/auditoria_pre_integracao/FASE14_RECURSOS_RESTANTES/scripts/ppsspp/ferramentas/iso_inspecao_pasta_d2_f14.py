#!/usr/bin/env python3
"""(SÓ TESTE — Fase 13: cópia da versão Fase 12 com --de f13 = ISO candidata editorial (build/fase13).
Da Fase 12: cópia da versão Fase 10 (inalterada), com --de f11 = ISO de ensaio da Fase 11 (build/fase11).
Da Fase 10: cópia da versão Fase 8 (inalterada), com --de conjunta = ISO conjunta da sandbox build/fase10.
Da Fase 8: cópia de testes/inspecao_v4_f7/ferramentas/iso_inspecao_pasta_d2.py, que não foi alterado)
--patch-u32 BLOCO:OFFSET:ANTIGO:NOVO altera UM campo u32 do OBJ da cena (só nesta ISO temporária) e exige que o OBJ
resultante difira do da base em exatamente esse campo.

(Fase 7) ISO de inspeção do Disco 2 com a PASTA INTEIRA da cena no lugar de _AKYO_0000A.

Adaptação de ferramentas/iso_gravacao_jp.py (que só serve ao Disco 1); o original não foi alterado.
Diferença para `construir.py --inspecao`: aquele troca só o OBJ, e a cena roda com os recursos do prólogo
(vozes, cut-ins, fundos); aqui a pasta da cena inteira (OBJ, voicepack, cutin, tukkomi, fundos, personagens) vai
para o lugar do prólogo, como no iso_gravacao_jp.py.

  --de v4 : base = a própria ISO V4 (RES.DAT/first.dat lidos dela; EBOOT, fonte, envpsp e imagens = os da V4).
            Só RES.DAT e first.dat mudam; a ISO V4 não é alterada (grava-se uma cópia em <saida>).
  --de jp : base = ISO JP original do Disco 2 (controle; nada de PT).

Uso: python3 iso_inspecao_pasta_d2.py CENA SAIDA.iso --de v4|jp
"""
import argparse
import gzip
import struct
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402
from oreimo_core import gpda, iso_grow, seekmap  # noqa: E402
from iso_gravacao_jp import seekmap_por_caminho  # noqa: E402  (função reaproveitada, sem alteração)

ISOS = {"v4": ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso",
        "jp": ROOT / "Ore no Imouto (Japan) Disc 2" / "Ore no Imouto (Japan) Disc 2.iso",
        "conjunta": ROOT / "build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso",
        "f11": ROOT / "build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso",
        "f13": ROOT / "build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso", "f14": ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"}
ALVO = "_AKYO_0000A"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cena")
    ap.add_argument("saida")
    ap.add_argument("--de", choices=("v4", "jp", "conjunta", "f11", "f13", "f14"), required=True)
    ap.add_argument("--patch-u32", help="BLOCO:OFFSET:ANTIGO:NOVO (offset dentro do bloco)")
    a = ap.parse_args()
    saida = Path(a.saida)
    if saida.exists():
        raise SystemExit(f"{saida} já existe — não sobrescrevo")
    if saida.resolve() in {p.resolve() for p in ISOS.values()} or "entrega" in saida.resolve().parts:
        raise SystemExit("recusado: saída é uma ISO protegida")
    iso_base = ISOS[a.de]
    rd = osc.ResDat(isofs.read_file(str(iso_base), "/PSP_GAME/INSDIR/RES.DAT"))
    first = isofs.read_file(str(iso_base), "/PSP_GAME/USRDIR/first.dat")
    sb, se, fb, fe, oe = rd.scene_parts(a.cena)
    nome_obj = f"000script{ALVO}.obj.gz"
    obj_base = rd.obj(a.cena)
    obj_novo = obj_base
    gz_novo = None
    if a.patch_u32:
        bl, off, antigo, novo = (int(x) for x in a.patch_u32.split(":"))
        o = osc.parse_obj(obj_base)
        pos = len(o.header) + sum(len(b.raw) for b in o.blocks[:bl]) + off
        assert bytes(o.blocks[bl].raw) == obj_base[pos - off:pos - off + len(o.blocks[bl].raw)], "posição do bloco"
        atual = struct.unpack_from("<I", obj_base, pos)[0]
        assert atual == antigo, f"campo em {bl}+{off} = {atual}, esperado {antigo}"
        buf = bytearray(obj_base); struct.pack_into("<I", buf, pos, novo); obj_novo = bytes(buf)
        dif = [i for i in range(len(obj_base)) if obj_base[i] != obj_novo[i]]
        assert len(obj_novo) == len(obj_base) and all(pos <= i < pos + 4 for i in dif) and dif, dif
        print(f"PATCH: {a.cena} bloco {bl} (tipo {o.blocks[bl].type}) +{off}: {antigo} -> {novo}; bytes diferentes: {[hex(pos - 0) for _ in [0]]} {len(dif)} byte(s) no offset absoluto {dif}")
        gz_novo = gzip.compress(obj_novo, compresslevel=9, mtime=0)
    f000 = gpda.build_gpda([(nome_obj if x is oe else x.name,
                             gz_novo if (x is oe and gz_novo is not None) else fb[x.data_offset:x.data_offset + x.data_size]) for x in fe])
    nova = gpda.build_gpda([(x.name, f000 if x.name.strip() == "000" else sb[x.data_offset:x.data_offset + x.data_size])
                            for x in se])
    cenas = [(e.name, nova if e.name.strip() == ALVO else rd.script_blob[e.data_offset:e.data_offset + e.data_size])
             for e in rd.scene_entries]
    script = gpda.build_gpda(cenas)
    res = gpda.build_gpda([(e.name, script if e is rd.script_entry else rd.data[e.data_offset:e.data_offset + e.data_size])
                           for e in rd.top])
    chk = osc.ResDat(res)
    assert chk.obj(ALVO) == obj_novo
    for n in rd.scene_names():
        if n != ALVO:
            assert chk.obj(n) == rd.obj(n), n
    txt = seekmap_por_caminho(res, seekmap.extract_text(first), {f"/{ALVO}/": f"/{a.cena}/", nome_obj: f"000script{a.cena}.obj.gz"})
    first_novo = seekmap.rebuild_first_dat(first, txt)
    arqs = {"/PSP_GAME/INSDIR/RES.DAT": res, "/PSP_GAME/USRDIR/first.dat": first_novo}
    rep = iso_grow.write_files_into_iso(str(iso_base), arqs, str(saida))
    assert isofs.read_file(str(saida), "/PSP_GAME/INSDIR/RES.DAT") == res
    # tudo o mais (EBOOT, fonte, envpsp) é o da ISO de base
    for p in ("/PSP_GAME/SYSDIR/EBOOT.BIN", "/PSP_GAME/USRDIR/envpsp.dat"):
        assert isofs.read_file(str(saida), p) == isofs.read_file(str(iso_base), p), p
    if a.de in ("v4", "conjunta", "f11", "f13", "f14"):   # fonte PT da V4 (iso_fonte: entrada FONTE.PGF) tem de continuar idêntica
        assert isofs.read_file(str(saida), "/PSP_GAME/INSDIR/FONTE.PGF") == \
            isofs.read_file(str(iso_base), "/PSP_GAME/INSDIR/FONTE.PGF"), "fonte PT perdida"
    print(f"ISO de inspeção (pasta inteira): {saida}  ({ALVO} <- {a.cena}; base {a.de}; movidos={rep['moved']})")


if __name__ == "__main__":
    main()
