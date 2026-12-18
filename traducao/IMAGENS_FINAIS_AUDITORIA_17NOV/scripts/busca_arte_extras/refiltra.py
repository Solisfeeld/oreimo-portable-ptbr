import json, numpy as np, cv2, os
from PIL import Image
P="/home/mike/Documentos/Oreimo/build/imagens/"
d1=np.array(Image.open(P+"jp/image_title__image_title__et_bg.gim.gz.png").convert("RGB"))
d2=np.array(Image.open(P+"disco2/jp/image_title__image_title__et_bg2.gim.gz.png").convert("RGB"))
g=lambda a: cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
T={"meruru_rosto":g(d1[70:140,180:265]),"alpha_rosto":g(d2[55:135,318:400])}
r=json.load(open("resultado_local.json")); ok=[]
for sc,f,k,s,loc,plano in r:
    if "et_bg" in f: continue
    if sc<0.55: break
    a=np.array(Image.open(P+f if not f.startswith("/") else f).convert("RGB")); G=g(a)
    base=k.replace("_esp",""); t=T[base]; th,tw=t.shape
    h,w=int(G.shape[0]*s),int(G.shape[1]*s)
    Gs=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    x,y=loc; c=Gs[y:y+th,x:x+tw]
    if c.std()<15: continue
    ok.append((sc,f,k,s,loc,float(c.std())))
print("locais não-lisos ≥0,55:",len(ok)); [print(o) for o in ok[:15]]
