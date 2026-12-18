import struct, sys, json
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
S=ROOT/"traducao/disco2/auditoria_pre_integracao/TESTES_INSPECAO_V4/evidencias_records/scripts"; sys.path.insert(0,str(S))
import isofs, construir, oreimo_script as osc
from mapa_exato import mapa_exato
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
R="/PSP_GAME/INSDIR/RES.DAT"; TXT=(100,104)
ISO={"1":{"jp":ROOT/"Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso","em":ROOT/"entrega/Oreimo_Disco1_PTBR.iso",
          "en":ROOT/"Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso"},
     "2":{"jp":ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso","em":ROOT/"build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso",
          "en":ROOT/"Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso"}}
def alinhar(oj, ov):   # mesmo critério de gabarito_en2.py
    J,V=oj.blocks,ov.blocks; mapa,i,j={},0,0
    fala=lambda t: bool(t) and t.endswith("」") and "「" in t
    while i<len(J) and j<len(V):
        bj,bv=J[i],V[j]
        if bj.type==bv.type and (bj.type not in TXT or bj.msg_id==bv.msg_id) and not (bj.type==100 and bj.msg_id==0xFFFF and fala(bj.text)!=fala(bv.text)):
            mapa[i]=j; i+=1; j+=1; continue
        if bv.type==100 and bv.msg_id==0xFFFF: j+=1; continue
        raise ValueError
    if i!=len(J): raise ValueError
    mapa[len(J)]=len(V); return mapa
def mf(mapa):
    ks=sorted(mapa)
    return lambda v: mapa[v] if v in mapa else (mapa[next((k for k in ks if k>v),ks[-1])])
def esperado(B,V,m,i,raw):
    """por opção: destino esperado e contagem esperada (H_falas e H_construtor)"""
    out=[]
    for k in range(u32(raw,6)):
        rec,dst,c=u32(raw,10+12*k),u32(raw,14+12*k),u32(raw,18+12*k)
        if c==0: hf=0
        else:
            txts=[j for j in range(i+1,len(B)) if B[j].type in TXT]
            tc=txts[c-1] if len(txts)>=c else len(B)-1
            fim=m(tc+1)
            hf=sum(1 for j in range(m(i)+1,fim) if V[j].type in TXT)
        hc=(m(dst+c)-m(dst)) if c else 0
        out.append(dict(k=k+1,rec=rec,dst=dst,cnt=c,dst_esp=m(dst),cnt_falas=hf,cnt_construtor=hc))
    return out
res={}
for d,P in ISO.items():
    rj=osc.ResDat(isofs.read_file(str(P["jp"]),R)); re_=osc.ResDat(isofs.read_file(str(P["em"]),R)); ren=osc.ResDat(isofs.read_file(str(P["en"]),R))
    names=construir.load_names(disco=d); L=[]; enL=[]
    for sc in rj.scene_names():
        jb=rj.obj(sc); B=osc.parse_obj(jb).blocks
        idx=[i for i,b in enumerate(B) if b.type==1301]
        if not idx: continue
        # EN
        oe=osc.parse_obj(ren.obj(sc))
        if len(oe.blocks)!=len(B):
            try:
                me=alinhar(osc.parse_obj(jb),oe); m=mf(me)
                for i in idx:
                    raw=bytes(B[i].raw); rawe=bytes(oe.blocks[me[i]].raw)
                    for o in esperado(B,oe.blocks,m,i,raw):
                        k=o["k"]-1; o.update(cena=sc,jp=i,en_dst=u32(rawe,14+12*k),en_cnt=u32(rawe,18+12*k),
                                            deslocou=(o["dst_esp"]!=o["dst"] or o["cnt_falas"]!=o["cnt"] or o["cnt_construtor"]!=o["cnt"]))
                        enL.append(o)
            except ValueError: pass
        # emitido
        eb=re_.obj(sc); V=osc.parse_obj(eb).blocks
        mx=mapa_exato(d,sc,jb,eb,names)
        if mx is None: print("SEM MAPA",d,sc); continue
        m=mf(mx[0])
        for i in idx:
            rawv=bytes(V[m(i)].raw)
            for o in esperado(B,V,m,i,bytes(B[i].raw)):
                k=o["k"]-1
                o.update(cena=sc,jp=i,em=m(i),n=u32(bytes(B[i].raw),6),em_dst=u32(rawv,14+12*k),em_cnt=u32(rawv,18+12*k),
                         ins=[x for x in mx[1]])
                L.append(o)
    res[d]=dict(emitido=L,en=enL)
json.dump(res,open("por_record.json","w"),ensure_ascii=False,indent=1)
for d in res:
    L=res[d]["emitido"]
    print(f"== Disco {d}: {len(L)} opções em {len({(o['cena'],o['jp']) for o in L})} blocos 1301")
    E=res[d]["en"]
    if E:
        mov=[o for o in E if o["deslocou"]]
        print(f"  EN (gabarito independente): {len(E)} opções em cenas com inserção; {len(mov)} afetadas por inserção")
        print("   destino EN = esperado:",sum(o['en_dst']==o['dst_esp'] for o in mov),"/",len(mov))
        print("   contagem EN = H_falas:",sum(o['en_cnt']==o['cnt_falas'] for o in mov),"| = H_construtor:",sum(o['en_cnt']==o['cnt_construtor'] for o in mov),"| = JP sem ajuste:",sum(o['en_cnt']==o['cnt'] for o in mov))
        for o in mov: print("    ",o['cena'],o['jp'],"op",o['k'],"rec",o['rec'],"dst",o['dst'],"->esp",o['dst_esp'],"EN",o['en_dst'],"| cnt JP",o['cnt'],"H_falas",o['cnt_falas'],"H_constr",o['cnt_construtor'],"EN",o['en_cnt'])
