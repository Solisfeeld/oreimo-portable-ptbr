import sys, numpy as np
S=sys.argv[1]
for v in ('jp','base_jp','aprovada'):
    d=np.load(f'{S}/v_{v}.npz'); tx=d['tx']; bo=d['bo']; fps=float(d['fps'])
    # início de cada caixa: queda brusca do texto, depois subida
    ini=[]; i=1
    while i<len(tx):
        if tx[i]<0.25*max(tx[i-1],1) and tx[i-1]>150:
            ini.append(i); i+=120
        else: i+=1
    # atividade de boca por segmento
    print(v,len(tx)/fps,'segmentos',len(ini))
    for a,b in zip(ini,ini[1:]+[len(tx)]):
        m=bo[a:b]; dif=np.abs(np.diff(m.astype(int),axis=0)).max(3)>40
        mud=dif.sum((1,2))
        # quadros até a digitação terminar: tx chega a 97% do máximo do segmento
        t=tx[a:b]; tm=t.max(); fim=int(np.argmax(t>=0.97*tm))
        print(f'  t={a/fps:6.1f}-{b/fps:6.1f} tx_max={tm:5d} digitação_fim={fim/fps:5.2f}s boca_px_mudam_max={mud.max():4d} quadros_c_mudança={(mud>6).sum():4d}')
