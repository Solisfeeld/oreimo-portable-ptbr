import struct
from collections import Counter
from analise_offset import load, analisar, ISO_JP, ISO_V4
from oreimo_script import parse_obj
rj, rv = load(ISO_JP), load(ISO_V4)
u32 = lambda b,o: struct.unpack_from("<I", b, o)[0]
def opcoes(b):
    n=u32(b.raw,6); return n,[(u32(b.raw,10+12*k),u32(b.raw,14+12*k),u32(b.raw,18+12*k)) for k in range(n)]
tam=Counter(); multi=0; cen_cont=0; falhas=[]; erros=[]
for sc in rj.scene_names():
    oj=parse_obj(rj.obj(sc))
    for b in oj.blocks:
        if b.type==1301:
            n,_=opcoes(b); tam[(n,len(b.raw))]+=1
    try:
        oj,ov,mapa,extras,prob,saltos=analisar(rj,rv,sc)
    except SystemExit as e:
        erros.append(str(e)); continue
    if not extras: continue
    cen_cont+=1
    for a,b in enumerate(oj.blocks):
        if b.type!=1301: continue
        n,ops=opcoes(b); bv=ov.blocks[mapa[a]]; _,opv=opcoes(bv)
        for k,((idj,dj,qj),(idv,dv,qv)) in enumerate(zip(ops,opv)):
            esp=mapa.get(dj)
            espq = (mapa.get(dj+qj, None) - esp) if (qj and esp is not None and dj+qj in mapa) else qj
            if dv!=esp or qv!=espq:
                falhas.append((sc,a,k,idj,dj,qj,"V4:",dv,qv,"esperado:",esp,espq,"continuações V4@",extras))
print("1301 (nº opções, tamanho):",dict(tam))
print("cenas com continuação analisadas:",cen_cont,"| erros de alinhamento:",len(erros))
for e in erros: print("  ERRO",e)
print("opções 1301 com destino inconsistente:",len(falhas))
for f in falhas: print("  ",f)
