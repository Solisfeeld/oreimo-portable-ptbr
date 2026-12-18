import glob, json, numpy as np, cv2
from PIL import Image
P="/home/mike/Documentos/Oreimo/build/imagens/"
d1=np.array(Image.open(P+"jp/image_title__image_title__et_bg.gim.gz.png").convert("RGB"))
d2=np.array(Image.open(P+"disco2/jp/image_title__image_title__et_bg2.gim.gz.png").convert("RGB"))
g=lambda a: cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
T={"meruru_rosto":g(d1[70:140,180:265]),"alpha_rosto":g(d2[55:135,318:400])}
T.update({k+"_esp":v[:, ::-1].copy() for k,v in list(T.items())})
res=[]
for f in sorted(glob.glob("*/q_*.png")):
    G=g(np.array(Image.open(f).convert("RGB")))
    for s in np.geomspace(0.4,2.5,24):
        h,w=int(G.shape[0]*s),int(G.shape[1]*s)
        if h<82 or w<87: continue
        Gs=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
        for k,t in T.items():
            r=cv2.matchTemplate(Gs,t,cv2.TM_CCOEFF_NORMED); _,mx,_,(x,y)=cv2.minMaxLoc(r)
            if mx>0.55:
                c=Gs[y:y+t.shape[0],x:x+t.shape[1]]
                if c.std()>=15: res.append((float(mx),f,k,float(s),(x,y)))
res.sort(reverse=True); json.dump(res,open("resultado_pmf.json","w"))
print("quadros:",len(glob.glob("*/q_*.png")),"| correspondências ≥0,55 (não lisas):",len(res)); [print(r) for r in res[:10]]
