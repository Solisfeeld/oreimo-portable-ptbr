import sys, numpy as np
from PIL import Image, ImageDraw
S=sys.argv[1]
ini={'jp':{'570':67.5,'577':84.1,'591':137.7,'597':145.8},'base_jp':{'570':74.7,'577':91.1,'591':144.6,'597':152.8},'aprovada':{'570':75.2,'577':91.7,'591':144.8,'597':153.0}}
K=2; cw,ch=50,32; N=16
o=Image.new('RGB',(N*(cw*K+2)+80,12*(ch*K+4)),(30,30,30)); d=ImageDraw.Draw(o); y=0
D={v:np.load(f'{S}/v_{v}.npz') for v in ini}
B={v:D[v]['bo'] for v in ini}
for l in ('570','577','591','597'):
    for v in ini:
        fps=float(D[v]['fps']); d.text((2,y+4),f'{l} {v[:4]}',fill=(255,255,0))
        for k in range(N):
            i=int((ini[v][l]+k*0.33)*fps)
            if i>=len(B[v]): break
            a=B[v][i].astype(np.uint8)[...,::-1]
            o.paste(Image.fromarray(a).resize((cw*K,ch*K),Image.NEAREST),(80+k*(cw*K+2),y))
        y+=ch*K+4
o.save(sys.argv[2])
