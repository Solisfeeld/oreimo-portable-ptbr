import struct, sys
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
sys.path.insert(0,str(ROOT/"traducao/disco2/auditoria_pre_integracao/TESTES_INSPECAO_V4/evidencias_records/scripts"))
import isofs, oreimo_script as osc
from mapa_exato import mapa_exato
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
JP=ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso"
V4=ROOT/"build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"
rj=osc.ResDat(isofs.read_file(str(JP),"/PSP_GAME/INSDIR/RES.DAT"))
rv=osc.ResDat(isofs.read_file(str(V4),"/PSP_GAME/INSDIR/RES.DAT"))
C="_GSEN_0024A"
bj,bv=rj.obj(C),rv.obj(C)
oj,ov=osc.parse_obj(bj),osc.parse_obj(bv)
m=mapa_exato(2,C,bj,bv); mapa,extras,info=m; print("mapa:",info,"extras(V4):",extras)
inv={v:k for k,v in mapa.items()}
def desc(b):
    raw=bytes(b.raw) if hasattr(b,'raw') else None
    t=b.type
    if t in (100,104): return f"txt id={b.msg_id:04X} {(b.text or '')[:50]!r}"
    if raw is None: return ""
    if t==1301:
        n=u32(raw,6); return "REC n=%d "%n+" | ".join(f"rec{u32(raw,10+12*k)}->{u32(raw,14+12*k)} cnt{u32(raw,18+12*k)}" for k in range(n))
    if t==702: return f"JUMP->{u32(raw,6)}"
    if t==1: return "COND "+raw[:24].hex()
    if t==1000: return f"GETREC {u32(raw,6)} "+raw[:16].hex()
    if t==1400: return f"1400 com->{u32(raw,14)} sem->{u32(raw,18)}"
    return raw[:20].hex()
a,b_=int(sys.argv[1]),int(sys.argv[2])
print("--- JP")
for i in range(a,b_):
    print(f"JP{i:4d} V4{mapa.get(i,'?')!s:>4} t{oj.blocks[i].type:5d} {desc(oj.blocks[i])}")
