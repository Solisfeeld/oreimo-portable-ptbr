import struct, sys
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
sys.path.insert(0,str(ROOT/"traducao/disco2/auditoria_pre_integracao/TESTES_INSPECAO_V4/evidencias_records/scripts"))
import isofs, construir, oreimo_script as osc
from mapa_exato import mapa_exato
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]; R="/PSP_GAME/INSDIR/RES.DAT"
ISO={"1":(ROOT/"Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso",ROOT/"entrega/Oreimo_Disco1_PTBR.iso"),
     "2":(ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso",ROOT/"build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso")}
casos=[("1","CKUR_0178A",33),("1","EMAN_0015A",161),("1","EMAN_0041A",94),("1","BKIR_0107A",217),("2","_GSEN_0024A",184)]
cache={}
for d,sc,i in casos:
    if d not in cache: cache[d]=tuple(osc.ResDat(isofs.read_file(str(p),R)) for p in ISO[d])
    rj,re_=cache[d]; jb,eb=rj.obj(sc),re_.obj(sc); B=osc.parse_obj(jb).blocks; V=osc.parse_obj(eb).blocks
    mapa,extras,info=mapa_exato(d,sc,jb,eb,construir.load_names(disco=d)); inv={v:k for k,v in mapa.items()}
    raw=bytes(B[i].raw); n=u32(raw,6)
    print(f"\n##### Disco {d} {sc} JP@{i} -> emit@{mapa[i]}  opções:",[(u32(raw,10+12*k),u32(raw,14+12*k),u32(raw,18+12*k)) for k in range(n)],
          " emit:",[(u32(bytes(V[mapa[i]].raw),10+12*k),u32(bytes(V[mapa[i]].raw),14+12*k),u32(bytes(V[mapa[i]].raw),18+12*k)) for k in range(n)])
    f=0
    for j in range(mapa[i]+1, min(len(V), mapa[i]+30)):
        b=V[j]; o=inv.get(j)
        if b.type in (100,104): f+=1
        tag="CONTINUAÇÃO" if o is None else f"JP@{o}"
        t=(b.text or "")[:70] if b.type in (100,104) else (f"702→{u32(bytes(b.raw),6)}" if b.type==702 else f"tipo {b.type}")
        print(f"   emit@{j:4d} {tag:11s} {'fala '+str(f) if b.type in (100,104) else '':8s} {t}")
        if b.type in (702,703,1301): break
