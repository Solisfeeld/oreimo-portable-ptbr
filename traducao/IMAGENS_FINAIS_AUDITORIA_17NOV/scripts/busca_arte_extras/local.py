import glob, os, sys, json, io, gzip, types
import numpy as np, cv2
from PIL import Image
sys.path.insert(0,"/home/mike/Documentos/Oreimo/ferramentas")
P="/home/mike/Documentos/Oreimo/build/imagens/"
d1=np.array(Image.open(P+"jp/image_title__image_title__et_bg.gim.gz.png").convert("RGB"))
d2=np.array(Image.open(P+"disco2/jp/image_title__image_title__et_bg2.gim.gz.png").convert("RGB"))
g=lambda a: cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
T={"meruru_rosto":g(d1[70:140,180:265]),"alpha_rosto":g(d2[55:135,318:400])}
T.update({k+"_esp":v[:, ::-1].copy() for k,v in list(T.items())})
def melhor(G):
    best={}
    for s in np.geomspace(0.25,3.0,40):
        h,w=int(G.shape[0]*s),int(G.shape[1]*s)
        if h<82 or w<87 or h*w>4e6: continue
        Gs=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
        for k,t in T.items():
            r=cv2.matchTemplate(Gs,t,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
            if mx>best.get(k,(0,))[0]: best[k]=(float(mx),float(s),loc)
    return best
fontes=[]
for d in ("jp","en","disco2/jp","disco2/en"): fontes+=glob.glob(P+d+"/*.png")
fontes+=glob.glob("/home/mike/Documentos/Oreimo/build/extraido/disco*_*/*.PNG")
fontes+=glob.glob("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/al/sh_*.png")
res=[]
for i,f in enumerate(sorted(set(fontes))):
    try: a=np.array(Image.open(f).convert("RGB"))
    except Exception: continue
    if a.shape[0]<28 or a.shape[1]<29: continue
    b=melhor(g(a))
    if not b: continue
    vals=set(round(v[0],3) for v in b.values()); plano=len(vals)==1
    k=max(b,key=lambda q:b[q][0]); res.append((b[k][0],f.replace(P,""),k,b[k][1],b[k][2],plano))
res.sort(key=lambda r:-r[0]); json.dump(res,open("resultado_local.json","w"))
print("arquivos:",len(res))
for r in res[:25]: print("%.3f %s %s escala %.2f pos %s plano=%s"%r)
