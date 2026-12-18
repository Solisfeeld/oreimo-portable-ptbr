import sys, numpy as np
S=sys.argv[1]
ser={}
for v in ('jp','base_jp','aprovada'):
    d=np.load(f'{S}/v_{v}.npz'); bo=d['bo']; fps=float(d['fps'])
    m=(np.abs(np.diff(bo.astype(int),axis=0)).max(3)>40).sum((1,2))
    ser[v]=(m,fps)
    w=int(fps/2)
    s=''
    for i in range(int(60*fps),len(m),w):
        c=(m[i:i+w]>6).sum()
        s+= ' ' if c==0 else ('.' if c<2 else ('o' if c<5 else '#'))
    print(f'{v:9s}|{s}|')
    print('         |'+''.join(f'{int(60+k/2):<20d}' for k in range(0,len(s),20)))
