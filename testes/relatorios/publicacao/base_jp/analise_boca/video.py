import sys, json
from pathlib import Path
import numpy as np, cv2
out={}
for v in ('jp','base_jp','aprovada'):
    cap=cv2.VideoCapture(f'testes/gravacao/v88_boca_{v}/gravacao.avi')
    fps=cap.get(cv2.CAP_PROP_FPS); tx=[]; bo=[]; fr=[]
    prev=None; n=0
    while True:
        ok,f=cap.read()
        if not ok: break
        g=f[205:262,40:440]
        tx.append(int((g.min(2)>215).sum()))
        m=f[96:128,225:275].astype(np.int16)
        bo.append(m)
        n+=1
    cap.release()
    np.savez_compressed(f'{sys.argv[1]}/v_{v}.npz',tx=np.array(tx),bo=np.array(bo,dtype=np.int16),fps=fps)
    print(v,n,fps)
