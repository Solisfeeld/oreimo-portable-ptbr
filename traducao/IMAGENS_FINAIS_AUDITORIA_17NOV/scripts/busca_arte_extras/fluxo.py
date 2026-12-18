import json, subprocess, os, sys, urllib.parse, tempfile, glob
import numpy as np, cv2
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from casa2 import melhor
W="/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/web/"
os.makedirs(W+"achados",exist_ok=True); os.makedirs(W+"tmp",exist_ok=True)
def get(url): return subprocess.run(["curl","-s","-m","60","-A","Mozilla/5.0",url],capture_output=True).stdout
L={}
for t in ["kurusu_kanako","bridget_evans"]:
    for pid in range(3):
        try: arr=json.loads(get(f"https://safebooru.org/index.php?page=dapi&s=post&q=index&tags={t}&limit=100&pid={pid}&json=1"))
        except Exception: arr=[]
        if not arr: break
        for p in arr: L[f"sb_{p['id']}"]=dict(url=p["sample_url"] if p.get("sample") else p["file_url"],pagina=f"https://safebooru.org/index.php?page=post&s=view&id={p['id']}",w=p["width"],h=p["height"])
for t in ["ore_no_imouto_ga_konna_ni_kawaii_wake_ga_nai","kurusu_kanako","bridget_evans"]:
    for pg in range(1,20):
        try: arr=json.loads(get(f"https://yande.re/post.json?tags={t}&limit=100&page={pg}"))
        except Exception: arr=[]
        for p in arr: L[f"yande_{p['id']}"]=dict(url=p.get("sample_url") or p["file_url"],pagina=f"https://yande.re/post/show/{p['id']}",w=p["width"],h=p["height"])
        if len(arr)<100: break
feitos=set(os.path.basename(f).split(".")[0] for f in glob.glob(W+"img/*"))
todo=[k for k in L if k not in feitos]
print("novas candidatas:",len(todo),flush=True)
res=[]
def baixa(k):
    f=W+f"tmp/{k}.img"; subprocess.run(["curl","-s","-m","120","-A","Mozilla/5.0","-o",f,L[k]["url"]]); return k,f
with ThreadPoolExecutor(6) as ex:
    for i,(k,f) in enumerate(ex.map(baixa,todo)):
        try:
            im=Image.open(f); im.draft("RGB",(1600,1600)); a=np.array(im.convert("RGB"))
            b=melhor(a)
            vals=sorted(set(round(v[0],3) for v in b.values()))
            plano=len(vals)==1 and vals[0]>=0.999          # área lisa: casa igual com todos os moldes (falso positivo)
            top=max(b.items(),key=lambda kv:kv[1][0])
            res.append((top[1][0],k,top[0],top[1][1],top[1][2],plano,L[k]["pagina"],L[k]["w"],L[k]["h"]))
            if top[1][0]>0.6 and not plano: os.replace(f,W+f"achados/{k}.img")
        except Exception as e:
            res.append((0,k,"erro",0,0,False,L[k]["pagina"],0,0))
        if os.path.exists(f): os.remove(f)
        if i%100==0: print(i,flush=True)
res.sort(key=lambda r:-r[0]); json.dump(res,open("resultado_fluxo.json","w"))
print("FIM"); [print(r) for r in res[:15]]
