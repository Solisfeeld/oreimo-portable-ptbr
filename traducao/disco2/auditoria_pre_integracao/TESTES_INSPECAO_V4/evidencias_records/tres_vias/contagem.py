import struct, sys, collections, json
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
import isofs, oreimo_script as osc
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
R="/PSP_GAME/INSDIR/RES.DAT"
ISO={"1":ROOT/"Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso","2":ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso"}
TXT=(100,104)
for d,iso in ISO.items():
    rj=osc.ResDat(isofs.read_file(str(iso),R))
    st=collections.Counter(); ex=[]
    for sc in rj.scene_names():
        B=osc.parse_obj(rj.obj(sc)).blocks
        for i,b in enumerate(B):
            if b.type!=1301: continue
            raw=bytes(b.raw); n=u32(raw,6)
            for k in range(n):
                c=u32(raw,18+12*k)
                if c==0: st["cnt0"]+=1; continue
                # unidade "blocos": o c-ésimo bloco após o 1301 ; unidade "falas": a c-ésima fala após o 1301
                blk_last=B[i+c] if i+c<len(B) else None
                txts=[j for j in range(i+1,len(B)) if B[j].type in TXT]
                tl=txts[c-1] if len(txts)>=c else None
                # fim natural: último texto antes do 1º 702/703/1301 após i
                stop=next((j for j in range(i+1,len(B)) if B[j].type in (702,703,1301,1)),len(B))
                ntxt=sum(1 for j in range(i+1,stop) if B[j].type in TXT)
                nblk=stop-(i+1)
                st["H_blocos=fim_natural"]+= (c==nblk)
                st["H_falas=fim_natural"]+= (c==ntxt)
                st["c<=falas_ate_parada"]+= (c<=ntxt)
                st["ultimo_bloco_e_texto"]+= (blk_last is not None and blk_last.type in TXT)
                st["n"]+=1
                if c!=ntxt: ex.append((sc,i,k+1,c,ntxt,nblk,B[stop].type if stop<len(B) else None))
    print(f"Disco {d}:",dict(st))
    print("  c ≠ nº de falas até a parada (amostra):",ex[:25])
