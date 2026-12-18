"""Comparação JP original × JP reconstruída pelo pipeline (sem PT) × emitida (Disco 1 = entrega; Disco 2 = V4).
Somente leitura; tudo em memória. Saída: JSON + texto."""
import struct, sys, json, gzip, copy, hashlib
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
sys.path.insert(0,str(ROOT/"traducao/disco2/auditoria_pre_integracao/TESTES_INSPECAO_V4/evidencias_records/scripts"))
import isofs, construir, tradfile, oreimo_script as osc
from mapa_exato import mapa_exato
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
ISO={"1":{"jp":ROOT/"Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso",
          "em":ROOT/"entrega/Oreimo_Disco1_PTBR.iso","en":ROOT/"Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso"},
     "2":{"jp":ROOT/"Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso",
          "em":ROOT/"build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso","en":ROOT/"Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso"}}
R="/PSP_GAME/INSDIR/RES.DAT"
def opcoes(raw): return [(u32(raw,10+12*k),u32(raw,14+12*k),u32(raw,18+12*k)) for k in range(u32(raw,6))]
def mfun(mapa):
    ks=sorted(mapa)
    def m(v):
        if v in mapa: return mapa[v]
        later=[k for k in ks if k>v]; return mapa[later[0]] if later else max(mapa.values())
    return m
def desc(B,j):
    if j>=len(B): return f"FIM({j})"
    b=B[j]
    if b.type==702: return f"702→{u32(bytes(b.raw),6)}"
    if b.type==703: return f"703(cena {u32(bytes(b.raw),6)})"
    if b.type in (100,104): return f"txt:{(b.text or '')[:28]}"
    return f"t{b.type}"
def retorno(B,d):
    """1º 702/703 a partir de d (fim do ramo)."""
    for j in range(d,len(B)):
        if B[j].type==702: return ("702",j,u32(bytes(B[j].raw),6))
        if B[j].type==703: return ("703",j,None)
        if B[j].type==1301 and j>d: return ("1301",j,None)
    return ("fim",len(B),None)
out={}
for d in ("1","2"):
    print(f"######## DISCO {d}")
    rj=osc.ResDat(isofs.read_file(str(ISO[d]["jp"]),R))
    ext=osc.ResDat.load(ROOT/f"build/extraido/disco{d}_jp/RES.DAT")
    print("entrada do pipeline (build/extraido) == RES.DAT da ISO JP:", ext.data==rj.data)
    re_=osc.ResDat(isofs.read_file(str(ISO[d]["em"]),R))
    ren=osc.ResDat(isofs.read_file(str(ISO[d]["en"]),R))
    names=construir.load_names(disco=d)
    cdir=ROOT/"traducao"/f"disco{d}"/"cenas"
    # ---- (2) reconstrução sem traduções
    construir.SEM_INGLES=True
    ident=difs=0; dif_sc=[]; novos={}
    for sc in rj.scene_names():
        jp=rj.obj(sc)
        a=osc.build_obj(osc.parse_obj(jp))
        arq=cdir/f"{sc}.txt"; ent=[]
        if arq.exists():
            _s,ent=tradfile.parse(arq); ent=[copy.copy(e) for e in ent]
            for e in ent: e.pt=""
        rep=dict(unidades_pt=0,caixas_extras=0,fallback_en=0,fallback_jp=0,linha_max=0,sem_unidade=[],nome_sem_traducao=set())
        b=construir.build_scene(jp,ent,names,rep)
        if a==jp and b==jp: ident+=1
        else: difs+=1; dif_sc.append(sc)
        novos[sc]=gzip.compress(b,compresslevel=9,mtime=0)
    res_novo=rj.rebuild(new_obj_gz=novos); chk=osc.ResDat(res_novo)
    objs_ok=all(chk.obj(sc)==rj.obj(sc) for sc in rj.scene_names())
    outros_ok=[(e.name, chk.data[ce.data_offset:ce.data_offset+ce.data_size]==rj.data[e.data_offset:e.data_offset+e.data_size])
               for e,ce in zip(rj.top,chk.top) if e is not rj.script_entry]
    print(f"reconstrução sem PT: {ident} cenas byte a byte = JP, {difs} diferentes {dif_sc[:5]}; RES.DAT reconstruído: OBJs = JP: {objs_ok}; demais entradas iguais: {all(x for _,x in outros_ok)} ({len(outros_ok)})")
    out[d]={"pipeline_in_eq_iso":ext.data==rj.data,"recon_ident":ident,"recon_dif":dif_sc,"recon_objs_ok":objs_ok,"records":[]}
    # ---- (1) e (3) por 1301
    for sc in rj.scene_names():
        oj=osc.parse_obj(rj.obj(sc)); B=oj.blocks
        idx=[i for i,b in enumerate(B) if b.type==1301]
        if not idx: continue
        jpb=rj.obj(sc); emb=re_.obj(sc); ov=osc.parse_obj(emb)
        mx=mapa_exato(d,sc,jpb,emb,names)
        if mx is None: mapa=None; extras=None; info="MAPA EXATO INDISPONÍVEL"
        else: mapa,extras,info=mx
        m=mfun(mapa) if mapa else None
        oen=osc.parse_obj(ren.obj(sc))
        for i in idx:
            raw=bytes(B[i].raw); ops=opcoes(raw)
            cnts={c for _,_,c in ops}
            jan=list(range(i+1,i+1+ops[0][2]))
            apos=desc(B,i+1+ops[0][2])
            r={"disco":d,"cena":sc,"jp":i,"n":len(ops),"ops":ops,"janela":[desc(B,j) for j in jan],"apos_janela":apos,
               "cont_iguais":len(cnts)==1,"mapa":info}
            r["ramos"]=[]
            for (rec,dst,c) in ops:
                ret=retorno(B,dst)
                r["ramos"].append({"rec":rec,"dst":dst,"dst_desc":desc(B,dst),"antes_dst":desc(B,dst-1),"fim_ramo":ret})
            if m:
                e=i_em=m(i); rawe=bytes(ov.blocks[i_em].raw); ope=opcoes(rawe)
                ins=[x for x in extras]
                r["em_idx"]=i_em; r["em_ops"]=ope
                r["ins_antes_ou_no_ramo"]=sorted({x for x in extras})
                r["ins_na_janela"]=[x for x in extras if m(i+1)<=x<m(i+1+ops[0][2])]
                chk_ops=[]
                for k,((rec,dst,c),(rec2,dst2,c2)) in enumerate(zip(ops,ope)):
                    esp_dst=m(dst); h_jan=m(i+1+c)-m(i+1); h_dst=m(dst+c)-m(dst)
                    chk_ops.append({"k":k+1,"dst_jp":dst,"dst_esp":esp_dst,"dst_em":dst2,"dst_ok":dst2==esp_dst,
                                    "dst_deslocou":esp_dst!=dst,"cnt_jp":c,"cnt_em":c2,"cnt_H_janela":h_jan,"cnt_H_destino":h_dst,
                                    "em_dst_desc":desc(ov.blocks,dst2),"esp_dst_desc":desc(ov.blocks,esp_dst)})
                r["cmp"]=chk_ops
            # EN como gabarito independente (só se o OBJ EN tiver blocos a mais)
            if False:
                try:
                    import gabarito_en2 as G
                except SystemExit: G=None
            out[d]["records"].append(r)
json.dump(out,open("tres_vias.json","w"),ensure_ascii=False,indent=1,default=str)
