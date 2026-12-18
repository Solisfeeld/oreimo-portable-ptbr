import struct, sys, collections
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
import isofs, oreimo_script as osc
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
JP=ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso"
V4=ROOT/"build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"
for nome,iso in (("JP",JP),("V4",V4)):
    o=osc.parse_obj(osc.ResDat(isofs.read_file(str(iso),"/PSP_GAME/INSDIR/RES.DAT")).obj("_GSEN_0024A"))
    B=o.blocks
    print(f"== {nome}: {len(B)} blocos; tipos:",dict(sorted(collections.Counter(b.type for b in B).items())))
    for i,b in enumerate(B):
        raw=bytes(b.raw)
        if b.type==1301:
            n=u32(raw,6); print(f"  {nome}@{i} 1301 raw={raw.hex()}")
            for k in range(n):
                d=u32(raw,14+12*k); t=B[d]
                print(f"     opção {k+1}: Record {u32(raw,10+12*k)} destino {d} contagem {u32(raw,18+12*k)} -> bloco {d} é tipo {t.type} {('JUMP->%d'%u32(bytes(t.raw),6)) if t.type==702 else (t.text or '')[:45]!s}")
        if b.type in (1,703,1400,702) and nome=="JP": print(f"  {nome}@{i} tipo {b.type} raw={raw[:24].hex()}")
    print(f"  {nome} 0..60 tipos:",[b.type for b in B[:60]])
