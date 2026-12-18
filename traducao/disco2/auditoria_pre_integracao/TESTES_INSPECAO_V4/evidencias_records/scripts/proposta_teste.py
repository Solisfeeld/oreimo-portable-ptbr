"""Simulação EM MEMÓRIA da correção proposta (nada é gravado; oreimo_script.py não é alterado).
1) reconstrói todas as cenas dos 2 discos com build_obj corrigido e compara com o OBJ emitido;
2) confere todas as opções 1301 do resultado com o mapa (R4); 3) teste sintético R2 em todas as cenas com 1301 de 2 opções."""
import struct, sys
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
import oreimo_script as osc, construir, tradfile
from diagnostico_records_exato import DISCOS, load
from mapa_exato import mapa_exato
_u32=osc._u32
def range_fields(btype, raw):
    if btype!=1301: return [osc.RANGE_FIELDS[btype]] if btype in osc.RANGE_FIELDS else []
    n=_u32(raw,6)
    if n<1 or 22+12*(n-1)>len(raw): raise ValueError(n)
    return [(14+12*k,18+12*k) for k in range(n)]
def build_obj_corrigido(o):
    remap={}
    for new_i,b in enumerate(o.blocks):
        if b.orig_index is not None: remap[b.orig_index]=new_i
    n_orig=max(remap)+1 if remap else 0; remap[n_orig]=len(o.blocks)
    identity=all(k==v for k,v in remap.items())
    def m(v):
        if v in remap: return remap[v]
        later=[k for k in remap if k>v]; return remap[min(later)] if later else len(o.blocks)
    out=bytearray(o.header)
    for b in o.blocks:
        raw=b.raw
        if b.type in osc.TEXT_LAYOUT and b.dirty:
            off,_=osc.TEXT_LAYOUT[b.type]; raw=osc.encode_text_block(b.type,raw[4:off],b.text)
        if not identity and (b.type in osc.INDEX_FIELDS or b.type in osc.RANGE_FIELDS):
            raw=bytearray(raw)
            for f in osc.INDEX_FIELDS.get(b.type,()): struct.pack_into("<I",raw,f,m(_u32(raw,f)))
            for fs,fc in range_fields(b.type,raw):
                start,cnt=_u32(raw,fs),_u32(raw,fc); ns=m(start); struct.pack_into("<I",raw,fs,ns)
                if cnt: struct.pack_into("<I",raw,fc,m(start+cnt)-ns)
            raw=bytes(raw)
        out+=raw
    struct.pack_into("<I",out,0,len(o.blocks)); return bytes(out)
def checa(oj,ov,mapa):
    err=[]
    for i,b in enumerate(oj.blocks):
        bv=ov.blocks[mapa[i]]
        for f in osc.INDEX_FIELDS.get(b.type,()):
            if _u32(bv.raw,f)!=mapa.get(_u32(b.raw,f),-1): err.append((i,b.type,f))
        for fs,fc in range_fields(b.type,b.raw):
            s,c=_u32(b.raw,fs),_u32(b.raw,fc)
            if _u32(bv.raw,fs)!=mapa[s] or (c and _u32(bv.raw,fc)!=mapa[s+c]-mapa[s]): err.append((i,b.type,fs))
    return err
orig=osc.build_obj
for disco,(pj,pv) in DISCOS.items():
    rj,rv=load(pj),load(pv); names=construir.load_names(disco=disco); mud=[]; erros=[]; n=0
    for sc in rj.scene_names():
        r=mapa_exato(disco,sc,rj.obj(sc),rv.obj(sc),names)
        mapa,_e,info=r
        arq=ROOT/"traducao"/f"disco{disco}"/"cenas"/f"{sc}.txt"
        if not arq.exists(): continue
        construir.SEM_INGLES = "True" in info
        _s,ents=tradfile.parse(arq)
        osc.build_obj=build_obj_corrigido; construir.osc.build_obj=build_obj_corrigido
        try:
            rep=dict(unidades_pt=0,caixas_extras=0,fallback_en=0,fallback_jp=0,linha_max=0,sem_unidade=[],nome_sem_traducao=set())
            novo=construir.build_scene(rj.obj(sc),ents,names,rep)
        finally:
            osc.build_obj=orig; construir.osc.build_obj=orig
        n+=1
        if novo!=rv.obj(sc): mud.append(sc)
        e=checa(osc.parse_obj(rj.obj(sc)),osc.parse_obj(novo),mapa)
        if e: erros.append((sc,e))
    print(f"Disco {disco}: {n} cenas reconstruídas com a correção; OBJ diferente do emitido em {mud}; índices inconsistentes após correção: {erros}")
# R2 sintético
for disco,(pj,pv) in DISCOS.items():
    rj=load(pj); tot=okc=rev=0
    for sc in rj.scene_names():
        ob=rj.obj(sc); o=osc.parse_obj(ob)
        alvos=set()
        for b in o.blocks:
            if b.type==1301 and _u32(b.raw,6)>1:
                for fs,_ in range_fields(1301,b.raw): alvos.add(_u32(b.raw,fs))
        if not alvos: continue
        novos=[]
        for i,b in enumerate(o.blocks):
            if i in alvos: novos.append(osc.new_dialogue_block("［teste］"))
            novos.append(b)
        o.blocks=novos; built=build_obj_corrigido(o)
        mapa={b.orig_index:k for k,b in enumerate(novos) if b.orig_index is not None}; mapa[len(osc.parse_obj(ob).blocks)]=len(novos)
        tot+=1; okc+= not checa(osc.parse_obj(ob),osc.parse_obj(built),mapa)
        q=osc.parse_obj(built); q.blocks=[b for b in q.blocks if b.text!="［teste］"]; rev+= build_obj_corrigido(q)==ob
        # e o build_obj ATUAL nesse mesmo cenário:
    print(f"R2 Disco {disco}: {tot} cenas com 1301 de 2 opções; índices corretos após inserção antes de cada destino: {okc}/{tot}; reversão byte a byte: {rev}/{tot}")
