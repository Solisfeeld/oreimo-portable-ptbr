import sys, os, json, glob
import numpy as np, cv2
from PIL import Image
W="/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/web/"
P="/home/mike/Documentos/Oreimo/build/imagens/"
d1=np.array(Image.open(P+"jp/image_title__image_title__et_bg.gim.gz.png").convert("RGB"))
d2=np.array(Image.open(P+"disco2/jp/image_title__image_title__et_bg2.gim.gz.png").convert("RGB"))
g=lambda a: cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
T={"meruru_rosto":g(d1[70:140,180:265]),"alpha_rosto":g(d2[55:135,318:400])}
T.update({k+"_esp":v[:, ::-1].copy() for k,v in list(T.items())})
def melhor(a):
    G=g(a); best={}
    for s in np.geomspace(0.05,1.2,56):
        h,w=int(G.shape[0]*s),int(G.shape[1]*s)
        if h<90 or w<95: continue
        Gs=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA)
        for k,t in T.items():
            r=cv2.matchTemplate(Gs,t,cv2.TM_CCOEFF_NORMED); _,mx,_,loc=cv2.minMaxLoc(r)
            if mx>best.get(k,(0,))[0]: best[k]=(float(mx),float(s),loc)
    return best
if sys.argv[1:]==["teste"]:
    for nome,a,f in (("D1 ampliado 2,5x",d1,2.5),("D2 ampliado 3,2x",d2,3.2)):
        b=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC)
        b=cv2.GaussianBlur(b,(0,0),1.2)          # simula arte original mais suave
        print(nome,{k:(round(v[0],3),round(v[1],3)) for k,v in melhor(b).items()})
    sys.exit()
res=[]
for f in sorted(glob.glob(W+"img/*")):
    try:
        im=Image.open(f); im.draft("RGB",(1400,1400)); a=np.array(im.convert("RGB"))
    except Exception: continue
    b=melhor(a)
    for k,v in b.items(): res.append((v[0],os.path.basename(f),k,v[1],v[2]))
res.sort(reverse=True); json.dump(res,open("resultado2.json","w"))
for r in res[:12]: print("%.3f %s %s escala %.3f pos %s"%r)
