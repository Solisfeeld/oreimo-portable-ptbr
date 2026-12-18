import sys,gzip,re,struct,json
sys.path.insert(0,'ferramentas')
import isofs
from oreimo_core import gpda
import oreimo_script as osc
def pack(rd,c):
    sb,se,fb,fe,oe=rd.scene_parts(c)
    e=[x for x in fe if 'voicepack' in x.name][0]
    b=gzip.decompress(fb[e.data_offset:e.data_offset+e.data_size])
    return {x.name.strip():b[x.data_offset:x.data_offset+x.data_size] for x in gpda.parse_gpda(b)}
A=osc.ResDat(isofs.read_file('entrega/Oreimo_Disco1_PTBR.iso','/PSP_GAME/INSDIR/RES.DAT'))
T=osc.ResDat.load('build/saida_base_jp/RES.DAT')
pa,pt=pack(A,'BKIR_0125A'),pack(T,'BKIR_0125A')
print(len(pa),len(pt),sorted(pt)[:3])
falta=sorted(set(pt)-set(pa))
print('só JP',len(falta), 'difs comuns',sum(pa[k]!=pt[k] for k in pa if k in pt))
n={int(re.search(r'_(\d+)',k).group(1)):k for k in pt}
o=osc.parse_obj(T.obj('BKIR_0125A')); b=o.blocks
L=[]
for i,x in enumerate(b):
    if x.type==100 and x.msg_id in n:
        cam=struct.unpack('<H',x.raw[10:12])[0]
        k=n[x.msg_id]; L.append((i,x.msg_id,hex(cam),k in falta,len(pt[k]),x.text[:30]))
print(len(L))
for l in L:
    if 560<=l[0]<=670: print(l)
print('restauradas por bloco:',[l[0] for l in L if l[3]])
print(sum(1 for l in L if l[3]),'restauradas; com camada de sprite:',sum(1 for l in L if l[3] and l[2]!='0xffff'))
print(pt[falta[0]][:90])
json.dump([l[0] for l in L if l[3]],open(sys.argv[1],'w'))
print(falta)
print(sorted(pt)[:40])
ks=[(i,x.msg_id,x.text.split('「')[0][:10]) for i,x in enumerate(b) if x.type==100 and i>=566 and i<=660 and '「' in x.text and not x.text.startswith('Kyousuke')]
print(ks)
