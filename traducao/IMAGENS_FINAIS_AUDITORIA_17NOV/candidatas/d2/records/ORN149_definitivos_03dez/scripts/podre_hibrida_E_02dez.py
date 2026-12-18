#!/usr/bin/env python3
"""ORN149 PODRE — híbrida com o rabinho do R + E AJUSTADO (02/12, pedido do Mike). Base = podre_hibrida_rabinho_02dez/ORN149_ornament_hibrida_rabinho.png.
Referência geométrica = anexo 6 (referencias_mike/ORN149_ref_E_marcacao_anexo6_02dez.png): o E recortado, ampliado e reposicionado pelo Mike, com o
  contorno do recorte marcado em branco (não reproduzido). Transformação do E (ajuste ECC do E atual sobre o E do anexo, grade 3×; registro do anexo:
  escala 3, origem (6, 4) — erro 1,2): x' = 1,0472x − 0,0088y − 3,360; y' = −0,0018x + 1,0734y − 4,999 (largura +4,7%, altura +7,3%, sem rotação
  perceptível; E com 25 px de altura em vez de 23, ~2 px mais alto; a borda esquerda cai sobre a linha marcada). Desenho/irregularidades do E
  preservados (mesma peça, reamostrada a 4× com acabamento de nitidez como nas demais letras); peso do traço = o do E da híbrida (não encorpado).
Limpeza da posição antiga: o E antigo (até 2 px, inclusive o antisserrilhado diagonal) sai; o fundo da região do E é reconstruído pela própria
  imagem, seguindo as faixas do vórtice (orientação local por tensor de estrutura; cada px recebe o valor dos px conhecidos ao longo da faixa, dos dois
  lados; falhas por difusão), porque o fundo do JP não coincide com o da 18/11 nessa área. No vão R–E e nos vãos entre os braços do E fica o vermelho
  original (não é resíduo do E).
Borda vermelha: auréola com o perfil do ROTTEN calibrado (o mesmo da refinada), calculada por letra e somada como camadas (1 − Π(1 − h)), sobre o
  fundo reconstruído; fora da região do E ela só soma (nunca apaga a auréola das outras letras).
P, O, D, R (inclusive o rabinho do R): branco intacto byte a byte. Personagem, caveira e transparência fora da região: intactos.
P8: px alterados + região do E requantizados; paleta fixa = cores de todos os demais px.
Saída: candidatas/d2/records/podre_hibrida_E_02dez/ORN149_ornament_hibrida_E.png + medidas.json
  build/venv/bin/python podre_hibrida_E_02dez.py"""
import hashlib, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402
import podre_contorno_02dez as CT  # noqa: E402

IF = M.IF; OUT = M.C / "podre_hibrida_E_02dez"; BASE = M.C / "podre_hibrida_rabinho_02dez/ORN149_ornament_hibrida_rabinho.png"
YY, XX = np.mgrid[0:128, 0:128]; S = 4
jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); fundo, info = RC.fundo_limpo(jp, en)
fundo = fundo.astype(np.float32); o = RC.ler(BASE); o8 = o.astype(np.uint8)
prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
c, Q = M.decompoe(o, prot); lab, ids, cel = M.letras(c)
Eold = lab == ids["E"]; dO = ndi.distance_transform_edt(~Eold)
pecaE = (cel == ids["E"]) & (dO <= 2.0) & (c > 0.02)
FWD=np.array([[1.0472,-0.0088,-3.3599],[-0.0018,1.0734,-4.9987],[0,0,1.]])
def novo_E(fwd=FWD):
    cE=np.where(pecaE,c,0).astype(np.float32); up=cv2.resize(cE,(128*S,128*S),interpolation=cv2.INTER_CUBIC).clip(0,1)
    Ss=np.diag([S,S,1.]); Fs=Ss@fwd@np.linalg.inv(Ss)
    nE=cv2.warpAffine(up,Fs[:2].astype(np.float32),(128*S,128*S),flags=cv2.INTER_LINEAR).clip(0,1)
    return nE
def orient(A,known,sig=1.5):
    gx=ndi.sobel(A,1); gy=ndi.sobel(A,0); w=known.astype(float)
    Jxx=ndi.gaussian_filter(gx*gx*w,sig); Jyy=ndi.gaussian_filter(gy*gy*w,sig); Jxy=ndi.gaussian_filter(gx*gy*w,sig); n=ndi.gaussian_filter(w,sig)+1e-6
    Jxx,Jyy,Jxy=Jxx/n,Jyy/n,Jxy/n
    th=0.5*np.arctan2(2*Jxy,Jxx-Jyy)          # direção do gradiente
    # estende para dentro da zona: orientação do conhecido mais próximo (dobro do ângulo para média)
    _,ind=ndi.distance_transform_edt(~(known&(n>0.3)),return_indices=True)
    th=th[ind[0],ind[1]]; return th+np.pi/2      # direção das faixas (perpendicular ao gradiente)
def inpaint_faixas(Q,zona,known,maxd=14):
    A=Q[...,3]; th=orient(A,known); out=Q.copy(); feito=np.zeros(A.shape,bool)
    ys,xs=np.where(zona)
    for y,x in zip(ys,xs):
        v=np.array([np.cos(th[y,x]),np.sin(th[y,x])]); vals=[];ws=[]
        for sg in (1,-1):
            for t in np.arange(0.5,maxd,0.5):
                px,py=x+sg*v[0]*t,y+sg*v[1]*t
                if not(0<=px<127 and 0<=py<127): break
                xi,yi=int(round(px)),int(round(py))
                if known[yi,xi]:
                    vals.append(Q[yi,xi]); ws.append(1/t); break
        if vals: out[y,x]=np.average(np.array(vals),axis=0,weights=np.array(ws)); feito[y,x]=True
    falta=zona&~feito
    for sig in (1.5,2.5,4.0,6.0):
        if not falta.any(): break
        base=(known|feito).astype(float); n=ndi.gaussian_filter(base,sig)
        for k in range(4):
            v=ndi.gaussian_filter(np.where((known|feito),out[...,k],0),sig)/np.maximum(n,1e-6); out[...,k]=np.where(falta&(n>0.05),v,out[...,k])
        feito|=falta&(n>0.05); falta=zona&~feito
    return out

def compoe(fwd=FWD, a_=0.75, s_=0.15, semente=7):
    nE=novo_E(fwd); cNs=PC.reduz(nE); cNs,k=PC.nitidez(cNs); Nm=cNs>=0.5; dN=ndi.distance_transform_edt(~Nm)
    outros=np.isin(cel,[ids[k] for k in 'PODR'])
    zona=(((cel==ids['E'])&(dO<=6.5))|((dN<=6.5)&~outros))&~prot
    known=~zona&~prot&~(c>0.02)&(XX>=88)&(YY>=26)&(YY<=90)&(np.isin(cel,[ids['E']])|(cel==0)|(ndi.distance_transform_edt(~(c>=0.5))>4))
    Qb=inpaint_faixas(Q,zona,known)
    vaoR=(ndi.distance_transform_edt(~(lab==ids['R']))<=5)&(Q[...,3]>=215)   # vão R–E: vermelho original (não é resíduo do E)
    Qb=np.where(vaoR[...,None],Q,Qb)
    yy0,xx0=np.mgrid[-2:3,-2:3]; Nm2=cNs>=0.5
    conc=ndi.binary_closing(np.pad(Nm2,3),structure=(xx0**2+yy0**2)<=5,iterations=2)[3:-3,3:-3]&~Nm2   # vãos entre os braços do E
    conc=ndi.binary_dilation(conc,iterations=1)&~Nm2&zona
    Qb=np.where((conc&(Q[...,3]>=200))[...,None],Q,Qb)
    # auréola nova do E (perfil do ROTTEN calibrado, como a refinada)
    rt=PC.Rotten(en,fundo); D0=rt.D.copy(); rt.D=np.concatenate([[0.0],np.maximum(D0[1:]*a_-s_,1e-3)+np.arange(1,len(D0))*1e-4])
    c2=np.where(pecaE,0,c); c2=np.maximum(c2,cNs)                     # c sem o E antigo + E novo
    lab2,ids2,cel2=M.letras(c2); h=np.zeros((128,128))
    for kk in 'PODRE':                                   # auréolas das letras somadas como camadas (vão R–E vermelho, como no ROTTEN)
        ck=np.where((cel2==ids2[kk])&(ndi.distance_transform_edt(~(lab2==ids2[kk]))<=1.0),c2,0)
        U=np.kron(ck.astype(np.float32),np.ones((S,S),np.float32)); piso,sint,dist=PC.aureola(rt,U,semente)
        hk=PC.reduz(np.where(U>=0.5,1.0,np.maximum(piso,sint))); h=1-(1-h)*(1-hk)
    Qn=Qb.copy(); red=np.array([250.,0,0,255])
    Qn=np.where(zona[...,None], h[...,None]*red+(1-h[...,None])*Qb, Q)
    # fora da zona do E (ex.: auréola do R perto do E): só soma a auréola do E, nunca tira
    perto=(dN<=7)&~zona&~prot; Qadd=h[...,None]*red+(1-h[...,None])*Q
    Qn=np.where((perto&(Qadd[...,3]>Q[...,3]))[...,None],Qadd,Qn)
    out=c2[...,None]*255+(1-c2[...,None])*Qn
    mexe=(zona|perto)&~(outros&(c>0.02))
    bruto=np.where(mexe[...,None],RC.de_pm(out),o8)
    return bruto,dict(zona=zona,perto=perto,cN=cNs,k=k,c2=c2,h=h,Qb=Qb,mexe=mexe)


def main():
    OUT.mkdir(exist_ok=False)
    bruto, d = compoe()
    outros = np.isin(cel, [ids[k] for k in "PODR"]); letras_fixas = outros & (c > 0.02)
    longe = ~ndi.binary_dilation(info["caveira"], iterations=3) & ~ndi.binary_dilation(info["personagem"], iterations=2)
    mud = (bruto != o8).any(-1); regE = ((cel == ids["E"]) | d["zona"] | d["perto"]) & longe & ~letras_fixas
    alvo = mud | regE; fixas = np.unique(o8[~alvo].reshape(-1, 4), axis=0)
    q, err = PR.refina(fixas, bruto[alvo], 256 - len(fixas)); out = o8.copy(); out[alvo] = q
    tc = np.unique(o8[o8[..., 3] == 0], axis=0); assert len(tc) == 1; out[out[..., 3] == 0] = tc[0]
    p = OUT / "ORN149_ornament_hibrida_E.png"; Image.fromarray(out, "RGBA").save(p); p.chmod(0o444)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); dif = (vis(out) != vis(o8)).any(-1)
    lab2, ids2, cel2 = M.letras(d["c2"]); En = lab2 == ids2["E"]; dN = ndi.distance_transform_edt(~En)
    caixa = lambda m: [int(np.where(m.any(0))[0].min()), int(np.where(m.any(0))[0].max()), int(np.where(m.any(1))[0].min()), int(np.where(m.any(1))[0].max())]
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    trac = lambda m: round(float(2 * np.median(ndi.distance_transform_edt(m)[m & (ndi.distance_transform_edt(m) >= ndi.maximum_filter(ndi.distance_transform_edt(m), 3)) & (ndi.distance_transform_edt(m) >= 1)])), 2)
    res = dict(base=str(BASE.relative_to(IF)), base_sha256=hashlib.sha256(BASE.read_bytes()).hexdigest(), transformacao_E=FWD[:2].round(4).tolist(),
               E_caixa=dict(antes=caixa(Eold), depois=caixa(En)), E_altura=dict(antes=caixa(Eold)[3] - caixa(Eold)[2] + 1, depois=caixa(En)[3] - caixa(En)[2] + 1),
               E_traco=dict(antes=trac(Eold), depois=trac(En)), E_branco_px=dict(antes=int(Eold.sum()), depois=int(En.sum())), nitidez_k=d["k"],
               folga_R_E=dict(antes=round(float(ndi.distance_transform_edt(~(lab == ids["R"]))[Eold].min()), 2), depois=round(float(ndi.distance_transform_edt(~(lab2 == ids2["R"]))[En].min()), 2)),
               P_O_D_R_branco_identico=bool((out[letras_fixas] == o8[letras_fixas]).all()),
               residuos_claros_fora_do_E_novo=int(((cel2 == ids2["E"]) & (dN > 1.5) & (out[..., 1].astype(int) > 30) & (out[..., 3] > 0)).sum()),
               aneis_sobre_escuro=dict(EN=BE.aneis_escuro(en, cw_en, fundo, info), E_ajustado=BE.aneis_escuro(out, d["c2"], fundo, info)),
               contraformas=CT.medidas(out, CT.regiao())["contraformas"], px_alterados=int(dif.sum()),
               personagem_intacta=bool((vis(out)[info["personagem"]] == vis(o8)[info["personagem"]]).all()),
               caveira_intacta=bool((out[info["caveira"]] == o8[info["caveira"]]).all()), transparentes=dict(antes=int((o8[..., 3] == 0).sum()), depois=int((out[..., 3] == 0).sum())),
               cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)), ciclo_gim=BE.ciclo_gim(p))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
