from pathlib import Path
import numpy as np, json
from PIL import Image
R=Path('testes/visuais'); Q=14
res={}
for nome,dd,off in (('jp','v89_boca_jp',2),('base_jp','v87_boca_base_jp',0),('aprovada','v87_boca_aprovada',0)):
    D=R/dd; bl=json.load(open(D/'relatorio.json'))['blocos']; L={}
    for b in bl:
        fs=[np.array(Image.open(D/f'quadros/b{b:04d}_{k}.png').convert('RGB')).astype(int) for k in range(Q)]
        c=np.zeros(fs[0].shape[:2],bool)
        for i in range(Q-1): c|=np.abs(fs[i+1]-fs[i]).max(2)>24
        # caixa: quadros em que o texto ainda muda (digitação)
        tx=[int((np.abs(fs[i+1]-fs[i]).max(2)[205:262,40:440]>40).sum()) for i in range(Q-1)]
        dig=sum(1 for t in tx if t>0)
        L[b+off]=(int(c[:200].sum()),dig)
    res[nome]=L
kirino=[591,597,616,624,626,628,630,632,638,640,647,649,650]
print('bloco(PT) mudança acima da caixa jp/base/apr | intervalos com digitação jp/base/apr')
for b in sorted(res['jp']):
    if b<566 or b>660: continue
    r=[res[n].get(b,('-','-')) for n in ('jp','base_jp','aprovada')]
    print(b,'K' if b in kirino else ' ',[x[0] for x in r],[x[1] for x in r])
