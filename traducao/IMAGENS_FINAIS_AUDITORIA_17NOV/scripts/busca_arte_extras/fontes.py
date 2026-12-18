import json, os, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W="/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/web/"
P="/home/mike/Documentos/Oreimo/build/imagens/"
OUT="/home/mike/Documentos/Oreimo/traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/"
d1=np.array(Image.open(P+"jp/image_title__image_title__et_bg.gim.gz.png").convert("RGB"))
d2=np.array(Image.open(P+"disco2/jp/image_title__image_title__et_bg2.gim.gz.png").convert("RGB"))
g=lambda a: cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)
TR={"meruru_rosto":d1[70:140,180:265],"alpha_rosto":d2[55:135,318:400]}
L=json.load(open(W+"lista.json"))
cands=[]
for sc,f,k,s,loc in json.load(open("resultado2.json")):
    key=f.split(".")[0]; cands.append((sc,key,k,s,tuple(loc),W+"img/"+f,L.get(key,{}).get("pagina","")))
for sc,key,k,s,loc,plano,pag,w,h in json.load(open("resultado_fluxo.json")):
    if k!="erro": cands.append((sc,key,k,s,tuple(loc),None,pag))
cands.sort(key=lambda c:-c[0])
_rating={}
def seguro(key):
    """só imagens classificadas como seguras (rating s); o safebooru só tem imagens seguras"""
    if key.startswith("sb_"): return True
    if key not in _rating:
        h,i=("yande.re",key[6:]) if key.startswith("yande_") else ("konachan.com",key.split("_")[1])
        try: _rating[key]=json.loads(subprocess.run(["curl","-s","-m","60","-A","Mozilla/5.0",f"https://{h}/post.json?tags=id:{i}"],capture_output=True).stdout)[0]
        except Exception: _rating[key]={}
    return _rating[key].get("rating")=="s"
def baixa(key,pag):
    f=W+f"tmp/{key}.img"
    if os.path.exists(f): return f
    if not key.startswith("yande_"): return None
    p=_rating.get(key) or {}
    url=p.get("sample_url") or p.get("file_url")
    if not url: return None
    subprocess.run(["curl","-s","-m","120","-A","Mozilla/5.0","-o",f,url]); return f
escolhidos={"meruru_rosto":[],"alpha_rosto":[]}; vistos=set()
for sc,key,k,s,loc,f,pag in cands:
    base=k.replace("_esp","")
    if len(escolhidos[base])>=4 or (key,base) in vistos: continue
    if not seguro(key): continue
    if f is None: f=baixa(key,pag)
    if not f or not os.path.exists(f): continue
    im=Image.open(f); im.draft("RGB",(1600,1600)); a=np.array(im.convert("RGB"))
    t=TR[base]; th,tw=t.shape[:2]; x,y=loc
    x0,y0,x1,y1=int(x/s),int(y/s),int((x+tw)/s),int((y+th)/s)
    crop=a[y0:y1,x0:x1]
    if crop.size==0 or g(crop).std()<15: continue          # área lisa = falso positivo
    vistos.add((key,base)); escolhidos[base].append(dict(score=round(sc,3),key=key,esp=k.endswith("_esp"),escala_jogo_sobre_fonte=round(s,3),pagina=pag,
                                                     tamanho=[a.shape[1],a.shape[0]],regiao=[x0,y0,x1,y1],arq=f))
json.dump(escolhidos,open("fontes_proximas.json","w"),indent=1,default=str)
FT=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",14); FB=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
blocos=[]
for base,lst in escolhidos.items():
    t=TR[base]; th,tw=t.shape[:2]
    lin=[Image.fromarray(t).resize((tw*3,th*3),Image.NEAREST)]
    leg=["JP (molde do jogo)"]
    for c in lst:
        a=np.array(Image.open(c["arq"]).convert("RGB")); x0,y0,x1,y1=c["regiao"]
        cr=Image.fromarray(a[y0:y1,x0:x1]); 
        if c["esp"]: cr=cr.transpose(Image.FLIP_LEFT_RIGHT)
        lin.append(cr.resize((tw*3,th*3),Image.LANCZOS)); leg.append(f"{c['score']:.2f} {c['key']}")
    Wb=max(1950,sum(i.size[0]+10 for i in lin)); o=Image.new("RGB",(Wb,th*3+40),"white"); dr=ImageDraw.Draw(o); x=0
    for i,l in zip(lin,leg): o.paste(i,(x,24)); dr.text((x+2,4),l,fill="black",font=FT); x+=i.size[0]+10
    tit=Image.new("RGB",(Wb,26),"white"); ImageDraw.Draw(tit).text((4,4),("Meruru (D1 et_bg / D2 et_bg2)" if base.startswith("meruru") else "Alpha Omega (D2 et_bg2)")+" — 4 correspondências mais próximas (só imagens classificadas como seguras; sem áreas lisas) — recorte casado ampliado",fill="black",font=FB)
    blocos+= [tit,o]
Wm=max([b.size[0] for b in blocos]+[1950]); H=sum(b.size[1]+8 for b in blocos)+60
folha=Image.new("RGB",(Wm,H),"white"); y=0
for b in blocos: folha.paste(b,(0,y)); y+=b.size[1]+8
ImageDraw.Draw(folha).text((4,y+6),"Correlação normalizada dos rostos em 56 escalas, normal e espelhado. Uma correspondência verdadeira dá ≥ 0,9 (validado: JP ampliado 2,5–3,2× e suavizado → 0,97/0,90). Nenhuma fonte chegou perto.",fill="black",font=FT)
folha.save(OUT+"folhas/extras_fontes_pesquisadas.png"); print(folha.size)
for base,lst in escolhidos.items(): print(base,[(c["score"],c["key"],c["pagina"]) for c in lst])
