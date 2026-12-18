"""Disco 1: em cenas onde o patch EN inseriu blocos, quais bytes de blocos não-texto o EN alterou (por tipo/offset)."""
import struct, sys
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
from oreimo_script import ResDat, parse_obj, TEXT_LAYOUT
rj=ResDat.load(ROOT/"build/extraido/disco1_jp/RES.DAT"); re_=ResDat.load(ROOT/"build/extraido/disco1_en/RES.DAT")
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
mud=Counter(); ex=defaultdict(list); cen=0; n1301=Counter(); casos1301=[]
for sc in rj.scene_names():
    if sc=="BKIR_0125A" or sc.startswith("AASTART"): continue   # cena reestruturada pelo EN / depuração
    oj=parse_obj(rj.obj(sc)); oe=parse_obj(re_.obj(sc))
    if len(oj.blocks)==len(oe.blocks): continue
    nj=[b for b in oj.blocks if b.type not in TEXT_LAYOUT]; ne=[b for b in oe.blocks if b.type not in TEXT_LAYOUT]
    if [b.type for b in nj]!=[b.type for b in ne]: print("sequência não-texto difere:",sc); continue
    cen+=1
    # mapa JP->EN por ordem dos blocos não-texto
    ij=[i for i,b in enumerate(oj.blocks) if b.type not in TEXT_LAYOUT]; ie=[i for i,b in enumerate(oe.blocks) if b.type not in TEXT_LAYOUT]
    for a,b,pa,pb in zip(nj,ne,ij,ie):
        if a.raw==b.raw: continue
        for off in range(4,len(a.raw)-3,2):
            va,vb=u32(a.raw,off),u32(b.raw,off)
            if va!=vb and off%2==0:
                mud[(a.type,off)]+=1
                if len(ex[(a.type,off)])<3: ex[(a.type,off)].append((sc,pa,va,vb))
        if a.type==1301:
            casos1301.append((sc,pa,pb,a.raw[4:].hex(" "),b.raw[4:].hex(" ")))
print("cenas com blocos inseridos pelo EN (comparáveis):",cen)
for k,v in sorted(mud.items()): print(" tipo %d +%d: %d alterações; ex %s"%(k[0],k[1],v,ex[k]))
print("1301 alterados pelo EN:",len(casos1301))
for c in casos1301: print("  ",c[0],"JP@",c[1],"EN@",c[2]); print("     JP",c[3]); print("     EN",c[4])
