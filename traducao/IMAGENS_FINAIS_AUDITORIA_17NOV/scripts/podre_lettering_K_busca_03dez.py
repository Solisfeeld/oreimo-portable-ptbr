#!/usr/bin/env python3
"""ORN149 PODRE — rodada K (03/12): BUSCA dos parâmetros de K2/K3 (somente leitura; nada é gravado no projeto além da saída no terminal).
Maximiza a massa de letra no miolo vazio (x 82–114, y 42–77) com todos os vãos no padrão óptico do ROTTEN (menor 1,5–2,25 px, vão médio
3,1–4,1 px). Etapa 1: O e D; etapa 2: R e E para os dois melhores O/D.  build/venv/bin/python podre_lettering_K_busca_03dez.py"""
import sys, json, itertools
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scipy import ndimage as ndi
import podre_lettering_rodada_final_03dez as RF, podre_lettering_composicao_03dez as CP
K=RF.K
RS=RF.Restricoes(); LF1=dict(np.load(CP.D1/"letras_8x.npz"))
LO=dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}), D=np.load(RF.REC/"podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"])
FOLGA,LIM=1.25,77.0
proib=(RS.dp<FOLGA)|(RS.dc<FOLGA); proib[int(LIM*K):]=True
pn=(RS.dp<FOLGA+0.75)|(RS.dc<FOLGA+0.75); pn[int((LIM-0.75)*K):]=True
MIOLO=np.zeros((1024,1024),bool); MIOLO[42*K:77*K,82*K:114*K]=True
def poe(k,sp,L,alvo=3.55,amenor=1.85):
    c=RF.centro8(LO[k])/K
    M=RF.coloca(LO[k],sp.get("s",1),sp.get("asp",1),sp.get("th",0),c[0],c[1]); M=np.roll(M,int(round((sp["base"]-RF.base_y(M))*K)),0)
    prev=L[RF.ANTERIOR[k]]; viz=ndi.binary_dilation(prev,iterations=4); x0=np.nonzero(prev.any(0))[0].min()
    todas=np.logical_or.reduce(list(L.values())); vizo=ndi.binary_dilation(todas,iterations=int(1.3*K))
    def nota(dx):
        Mi=np.roll(M,dx,1)
        if Mi[:,:K].any() or Mi[:,int((128-RF.MARGEM)*K):].any() or (viz&Mi).any() or np.nonzero(Mi.any(0))[0].min()<=x0 or (pn&Mi).any(): return None
        p=RF.par(prev,Mi)
        if p["vao_medio"] is None: return None
        return abs(p["vao_medio"]-alvo)+1.5*abs(p["menor"]-amenor)+(10 if (vizo&Mi).any() and k!="O" else 0)
    gr=[(n,dx) for dx in range(-320,321,8) if (n:=nota(dx)) is not None]
    if not gr: return None
    d0=min(gr)[1]; _,dx=min((n,dx) for dx in range(d0-8,d0+9) if (n:=nota(dx)) is not None)
    cyx=RF.centro8(np.roll(M,dx,1))
    m=RF.coloca(LO[k],sp.get("s",1),sp.get("asp",1),sp.get("th",0),(cyx[0]+.5)/K-.5,(cyx[1]+.5)/K-.5)
    if "peso" in sp: m=CP.peso(m,sp["peso"])
    if (proib&m).any(): return None
    return m
def ok(p): return 1.5<=p["menor"]<=2.25 and 3.1<=p["vao_medio"]<=4.1

def etapa1():
    res=[]
    # etapa 1: O e D
    OD=[]
    for ob,os_,db,dth,ds in itertools.product((41.5,43,44.5),(0.98,1.03),(45.5,47,48.5),(4,8,12),(1.12,1.18)):
        L={"P":LF1["P"]}
        O=poe("O",dict(s=os_,asp=1.15,th=2,base=ob,peso=3.95),L)
        if O is None: continue
        L["O"]=O; po=RF.par(L["P"],O)
        if not ok(po) and not (1.5<=po["menor"]<=2.25 and po["vao_medio"]<=4.8): continue
        D=poe("D",dict(s=ds,asp=1.25,th=dth,base=db,peso=5.0),L)
        if D is None: continue
        od=RF.par(O,D)
        if not ok(od): continue
        OD.append((float((D&MIOLO).sum())/K**2,ob,os_,db,dth,ds,po,od))
    OD.sort(key=lambda t:-t[0]); print("OD validos",len(OD)); [print(t[:6],t[6]["menor"],t[6]["vao_medio"],t[7]["menor"],t[7]["vao_medio"]) for t in OD[:8]]
    json.dump([t[:6] for t in OD],open("/dev/stdout","w"))

def etapa2():
    OD={"odA":dict(O=dict(s=1.03,asp=1.15,th=2,base=41.5,peso=3.95),D=dict(s=1.18,asp=1.25,th=8,base=48.5,peso=5.0)),
        "odB":dict(O=dict(s=1.03,asp=1.15,th=2,base=43,peso=3.95),D=dict(s=1.12,asp=1.25,th=12,base=48.5,peso=5.0))}
    out={}
    for nome,sp in OD.items():
        L={"P":LF1["P"]}; L["O"]=poe("O",sp["O"],L); L["D"]=poe("D",sp["D"],L)
        Rs=[]
        for rs,rb,rth in itertools.product((0.94,1.0,1.06),(59,62.5,66),(5.43,9)):
            R=poe("R",dict(s=rs,asp=1.15,th=rth,base=rb,peso=3.9),L)
            if R is None: continue
            p=RF.par(L["D"],R)
            if not ok(p): continue
            Rs.append((float((R&MIOLO).sum())/K**2,rs,rb,rth,p,R))
        Rs.sort(key=lambda t:-t[0]); print(nome,"R validos",len(Rs),[(round(t[0],1),t[1:4],t[4]["menor"],t[4]["vao_medio"]) for t in Rs[:6]],flush=True)
        best=[]
        for t in Rs[:5]:
            L2=dict(L); L2["R"]=t[5]
            for es,ea,eth,eb in itertools.product((0.96,1.02),(1.26,1.34),(-4,-8),(70,73,75.5)):
                E=poe("E",dict(s=es,asp=ea,th=eth,base=eb,peso=4.25),L2)
                if E is None: continue
                p=RF.par(t[5],E)
                if not ok(p): continue
                occ=t[0]+float((E&MIOLO).sum())/K**2+float((L["D"]&MIOLO).sum())/K**2
                best.append((round(occ,1),t[1:4],(es,ea,eth,eb),t[4]["menor"],t[4]["vao_medio"],p["menor"],p["vao_medio"]))
        best.sort(key=lambda b:-b[0]); out[nome]=best[:10]
        for b in best[:8]: print(nome,b,flush=True)
    json.dump(out,open("/dev/stdout","w"),default=str)

if __name__ == "__main__":
    etapa1(); etapa2()
