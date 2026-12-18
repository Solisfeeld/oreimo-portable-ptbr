"""Gabarito independente: o patch EN do Disco 1 inseriu blocos de continuação e remapeou os índices à mão/por
ferramenta própria. Aplicamos ao JP o remapeamento ATUAL (oreimo_script.build_obj) e o PROPOSTO (todas as opções do
1301) com o mesmo mapa de inserções do EN e comparamos os blocos 702/1301/1400 com os do EN. Somente leitura."""
import struct, sys
from pathlib import Path
ROOT=Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0,str(ROOT/"ferramentas"))
import oreimo_script as osc
from oreimo_script import ResDat, parse_obj

def alinhar(oj, ov):
    J, V = oj.blocks, ov.blocks; mapa, extras, i, j = {}, [], 0, 0
    fala = lambda t: bool(t) and t.endswith("」") and "「" in t
    while i < len(J) and j < len(V):
        bj, bv = J[i], V[j]
        if bj.type == bv.type and (bj.type not in (100, 104) or bj.msg_id == bv.msg_id) and \
           not (bj.type == 100 and bj.msg_id == 0xFFFF and fala(bj.text) != fala(bv.text)):
            mapa[i] = j; i += 1; j += 1; continue
        if bv.type == 100 and bv.msg_id == 0xFFFF:
            extras.append(j); j += 1; continue
        raise ValueError("desalinhado")
    extras += list(range(j, len(V)))
    if i != len(J): raise ValueError("faltam")
    mapa[len(J)] = len(V); return mapa, extras
u32=lambda b,o: struct.unpack_from("<I",b,o)[0]
def campos(raw, t, proposto):
    idx=list(osc.INDEX_FIELDS.get(t,()))
    rng=[]
    if t in osc.RANGE_FIELDS:
        rng=[osc.RANGE_FIELDS[t]] if not proposto else [(14+12*k,18+12*k) for k in range(u32(raw,6))]
    return idx,rng
def remap(raw,t,mapa,proposto):
    raw=bytearray(raw); idx,rng=campos(raw,t,proposto)
    m=lambda v: mapa.get(v, mapa[min(k for k in mapa if k>v)] if any(k>v for k in mapa) else max(mapa.values()))
    for f in idx: struct.pack_into("<I",raw,f,m(u32(raw,f)))
    for fs,fc in rng:
        s,c=u32(raw,fs),u32(raw,fc); ns=m(s); struct.pack_into("<I",raw,fs,ns)
        if c: struct.pack_into("<I",raw,fc,m(s+c)-ns)
    return bytes(raw)
rj=ResDat.load(ROOT/"build/extraido/disco1_jp/RES.DAT"); re_=ResDat.load(ROOT/"build/extraido/disco1_en/RES.DAT")
res={False:[0,0,[]],True:[0,0,[]]}; cenas=0; pul=[]
for sc in rj.scene_names():
    oj=parse_obj(rj.obj(sc)); oe=parse_obj(re_.obj(sc))
    if len(oj.blocks)==len(oe.blocks): continue
    try: mapa,extras=alinhar(oj,oe)
    except Exception as e: pul.append(sc); continue
    cenas+=1
    for i,b in enumerate(oj.blocks):
        if b.type not in (702,1301,1400): continue
        be=oe.blocks[mapa[i]]
        for prop in (False,True):
            ok = remap(b.raw,b.type,mapa,prop)==be.raw
            res[prop][0]+=1; res[prop][1]+=ok
            if not ok: res[prop][2].append((sc,i,b.type))
print("cenas EN com só continuações inseridas (comparáveis):",cenas,"| não alinháveis (EN reestruturou):",len(pul),pul)
for prop,(n,ok,falhas) in res.items():
    print(("PROPOSTO" if prop else "ATUAL   "),f": {ok}/{n} blocos 702/1301/1400 idênticos ao EN; divergências {falhas}")
