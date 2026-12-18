import csv, struct, heapq
from analise_offset import load, ISO_JP, ROOT
from oreimo_script import parse_obj
rj = load(ISO_JP)
u32 = lambda b,o: struct.unpack_from("<I", b, o)[0]
def cond(b): return f"var{u32(b.raw,14)}"
def caminho(o, alvo):
    n=len(o.blocks); best=set(); h=[(0,0,"",None)]
    while h:
        c,i,via,pend=heapq.heappop(h)
        key=(i,pend)
        if i>=n or key in best: continue
        best.add(key)
        if i==alvo: return via or "caminho padrão"
        b=o.blocks[i]
        if b.type==100 and pend is not None:
            # fala da janela 1400: depois dela, salta (COM ou SEM)
            com,sem,j=pend
            heapq.heappush(h,(c,sem,via,None)); heapq.heappush(h,(c+1,com,via+f"réplica(□)@{j}; ",None)); continue
        if b.type==702: heapq.heappush(h,(c,u32(b.raw,6),via,pend)); continue
        if b.type==703: continue
        if b.type==1400:
            heapq.heappush(h,(c,i+1,via,(u32(b.raw,14),u32(b.raw,18),i))); continue
        if b.type==1301: heapq.heappush(h,(c+1,u32(b.raw,14),via+f"Record(□) id{u32(b.raw,10)}@{i}; ",pend))
        if b.type==1:
            heapq.heappush(h,(c+1,i+2,via+f"condição {cond(b)}@{i} (pula @{i+1}); ",pend))
            heapq.heappush(h,(c+1,i+1,via+f"condição {cond(b)}@{i} (executa @{i+1}); ",pend)) if o.blocks[i+1].type!=703 else None
            continue
        heapq.heappush(h,(c,i+1,via,pend))
    return "NÃO ALCANÇADO pelo modelo"
if __name__=="__main__":
    rows = list(csv.DictReader(open(ROOT/"traducao/disco2/auditoria_pre_integracao/REAVALIACAO_CRITICA_V4/TRADUCOES_FINAIS_PROPOSTAS_CORRIGIDA.tsv"), delimiter="\t"))
    cache={}
    print("n\tcena\tidx\tacesso_na_cena")
    for r in rows:
        c=r["cena"]
        if c not in cache: cache[c]=parse_obj(rj.obj(c))
        print(f"{r['n']}\t{c}\t{r['idx']}\t{caminho(cache[c],int(r['idx']))}")
