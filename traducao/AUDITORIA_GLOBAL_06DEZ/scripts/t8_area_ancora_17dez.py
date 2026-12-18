#!/usr/bin/env python3
"""T-8 (17/12/2026): verificação complementar da área 0x21b148–0x21b7b8 do EBOOT do D1: (1) nenhum HI16/LO16 ou R_MIPS_32 aponta para dentro;
(2) nenhum acesso por âncora+deslocamento sem relocação (addiu/lw/lb… a partir do registrador montado por um LO16) cai na faixa.
Os acessos "INDEXADO" do filtro bruto são revisados à mão no relatório (movimentos de registrador em funções seguintes; as strings vizinhas
são passadas uma a uma às rotinas de erro 0xc69d8/0xc685c). Só lê. Uso: python3 t8_area_ancora_17dez.py > T8C/area_eboot_ancora.txt"""
import struct
d=open('build/eboot/EBOOT_en_dec.elf','rb').read()
W=lambda a: struct.unpack_from("<I",d,a+0xC0)[0]
SEG=[0x0,0x281358]; REL_OFF,REL_SZ=0x282ab8,0xd9bd8
CAVE=(0x21b148,0x21b7b8)
pos=set(); refs=[]; hi=None; hipos=None
for i in range(0,REL_SZ,8):
    o,info=struct.unpack_from("<2I",d,REL_OFF+i); t,ob,ab=info&0xFF,(info>>8)&0xFF,(info>>16)&0xFF
    a=SEG[ob]+o
    if ob==0: pos.add(a)
    if ab!=0:
        if t==5: hi=None
        continue
    w=W(a) if ob==0 else None
    if ob!=0: continue
    if t==5: hi=w; hipos=a
    elif t==6 and hi is not None:
        v=((hi&0xFFFF)<<16)+struct.unpack("<h",struct.pack("<H",w&0xFFFF))[0]
        refs.append((a,v,w))
    elif t==2: refs.append((a,w,None))
# data-segment R32 too
for i in range(0,REL_SZ,8):
    o,info=struct.unpack_from("<2I",d,REL_OFF+i); t,ob,ab=info&0xFF,(info>>8)&0xFF,(info>>16)&0xFF
    if t==2 and ab==0 and ob==1:
        a=SEG[1]+o; refs.append((a,struct.unpack_from("<I",d,a+0xC0)[0],None))
pool=[r for r in refs if 0x21a000<=r[1]<0x21d000]
print('refs no pool 0x21a000-0x21d000:',len(pool),' dentro da faixa:',sum(CAVE[0]<=r[1]<CAVE[1] for r in pool))
near=sorted(set(r[1] for r in pool)); 
import bisect
k=bisect.bisect_left(near,CAVE[0]); print('alvos vizinhos abaixo:',[hex(x) for x in near[max(0,k-4):k]],' acima:',[hex(x) for x in near[k:k+4]])
# anchor offsets: after each LO16 site whose target < CAVE end, follow the register for 24 instrs
sus=[]
for a,v,w in refs:
    if w is None or not (0x200000<=v<CAVE[1]): continue
    op=w>>26; rt=(w>>16)&31; rs=(w>>21)&31
    if op not in (9,): continue   # addiu rt, rs, lo
    reg=rt
    for j in range(1,40):
        x=W(a+4*j); o2=x>>26; s2=(x>>21)&31; t2=(x>>16)&31; imm=struct.unpack("<h",struct.pack("<H",x&0xFFFF))[0]
        if s2==reg and o2 in (9,0x20,0x21,0x23,0x24,0x25,0x28,0x29,0x2b,0x31,0x39) and (a+4*j) not in pos:
            tgt=v+imm
            if CAVE[0]<=tgt<CAVE[1]: sus.append((hex(a),hex(v),hex(a+4*j),imm,hex(tgt)))
        if o2==9 and t2==reg and s2!=reg: break
        if (x>>26)==0 and (x&0x3f)==0x21 and ((x>>11)&31)==reg: 
            # addu rd=reg -> could be index add; record if base is reg
            pass
        if (x>>26)==0 and (x&0x3f) in (0x21,0x23) and reg in ((x>>21)&31,(x>>16)&31):
            sus.append(('INDEXADO',hex(a),hex(v),hex(a+4*j)))
print('acessos por âncora+deslocamento/índice que podem cair na faixa:',len(sus)); [print(s) for s in sus[:40]]
print('--- só bases no pool de strings (0x21a000–0x21b7b8):')
for s in sus:
    v=int(s[2] if s[0]=='INDEXADO' else s[1],16)
    if 0x21a000<=v<0x21b7b8: print(s)
# How are the 4 neighbours below used? print the instr after LO16
for a,v,w in refs:
    if v in (0x21b04c,0x21b070,0x21b0d0,0x21b13c) and w is not None:
        print(hex(v),'ref em',hex(a),' seguinte:',[hex(W(a+4*j)) for j in range(1,4)])
