import sys, numpy as np, cv2
from PIL import Image, ImageDraw
S=sys.argv[1]
ser={}
for v in ('jp','base_jp','aprovada'):
    d=np.load(f'{S}/v_{v}.npz'); bo=d['bo']; fps=float(d['fps'])
    m=(np.abs(np.diff(bo.astype(int),axis=0)).max(3)>40).sum((1,2))
    a=(m>6).astype(float)
    a[:int(60*fps)]=0
    # agrupa surtos separados por < 1,2 s
    idx=np.where(a>0)[0]; gr=[]
    for i in idx:
        if gr and i-gr[-1][1]<1.2*fps: gr[-1][1]=i
        else: gr.append([i,i])
    gr=[g for g in gr if g[1]-g[0]>0.3*fps]
    ser[v]=(a,fps,gr,bo)
    print(v,[(round(g[0]/fps,1),round((g[1]-g[0])/fps,1)) for g in gr])
def comp(x,y,fps):
    best=-2
    for lag in range(-40,41):
        n=min(len(x),len(y)-lag) if lag>=0 else min(len(x)+lag,len(y))
        xx=x[max(0,-lag):][:n]; yy=y[max(0,lag):][:n]
        k=np.ones(6)/6
        c=np.corrcoef(np.convolve(xx,k,'same'),np.convolve(yy,k,'same'))[0,1] if n>10 else -2
        if c==c and c>best: best=c;bl=lag
    return round(float(best),3),bl
nomes=['570','577','583','591','597']
for i,n in enumerate(nomes):
    r=[]
    wj=ser['jp'][2][i]; 
    seg={v:ser[v][0][ser[v][2][i][0]-30:ser[v][2][i][0]+int(8*ser[v][1])] for v in ser}
    print(n,'dur jp/base/apr',[round((ser[v][2][i][1]-ser[v][2][i][0])/ser[v][1],2) for v in ('jp','base_jp','aprovada')],
          'corr jp×base',comp(seg['jp'],seg['base_jp'],60),'corr jp×apr',comp(seg['jp'],seg['aprovada'],60))
