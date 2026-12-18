#!/usr/bin/env python3
"""Conferência (30/11, só leitura) dos 8 derivados de ORN102/103/120/149 (manifesto 22NOV_l) contra as bases aprovadas:
pequeno = regeração pelo algoritmo registrado (records_pequenos.py) + paleta do pequeno-base; cut-in: topo (linhas 0–65) × ícone aprovado,
comparado com a mesma medida no JP e no EN; cut-in final × cut-in de 18/11 (só a zona do Pegou! pode mudar). Uso: build/venv/bin/python <este>"""
import sys, json, csv, io
from pathlib import Path
import numpy as np
from PIL import Image
R=Path("/home/mike/Documentos/Oreimo"); IF=R/"traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; REC=IF/"candidatas/d2/records"
sys.path.insert(0,str(IF/"scripts")); import records_pequenos as RP
man={r["recurso"]:r for r in csv.DictReader(io.StringIO((IF/"MANIFESTO_IMAGENS_FINAIS_22NOV_l.tsv").read_text()),delimiter="\t") if r["disco"]=="2"}
A=lambda p: np.array(Image.open(p).convert("RGBA")).astype(int)
vis=lambda x: np.where(x[...,3:]==0,0,x)
B=R/"build/imagens/disco2"
for k in (102,103,120,149):
    orn=A(R/man[f"image_ornament/ORN{k}.gim"]["candidata_escolhida"]); mainp=R/man[f"image_main/ORN{k}.gim"]["candidata_escolhida"]; main=A(mainp)
    cut=A(R/man[f"CUT_ORN{k}.gim"]["candidata_escolhida"]); c18=A(REC/f"cutins/D2/CUT_ORN{k}.png")
    jpc=A(B/f"jp/image_cutin__CUT_ORN{k}.gim.png"); jpo=A(B/f"jp/image_ornament__ORN{k}.gim.png")
    r={}
    # pequeno: regenera com o algoritmo registrado
    if k!=149:
        lg=RP.BASE[k]; bpq=Image.open(B/f"{lg}/image_main__ORN{k}.gim.png").convert("RGBA")
        g=np.array(RP.na_paleta(RP.pequeno(Image.open(B/f"{lg}/image_ornament__ORN{k}.gim.png").convert("RGBA"),bpq,Image.fromarray(orn.astype(np.uint8),"RGBA")),bpq)).astype(int)
        r["main_regerado_px_dif"]=int((vis(g)!=vis(main)).any(-1).sum()); r["main_base"]=lg
        pb=np.unique(np.array(bpq).reshape(-1,4),axis=0); pm=np.unique(main.reshape(-1,4),axis=0)
        r["main_cores_fora_paleta_base"]=int(sum(1 for c in pm if not (pb==c).all(1).any()))
    else:
        r["main_base"]="arte do Mike (script próprio)"
    r["main_cores"]=len(np.unique(main.reshape(-1,4),axis=0))
    # cut-in: parte superior = ornamento 1:1?
    top=slice(0,66)
    r["cut_topo_vs_ornamento_px_dif"]=int((vis(cut[top])!=vis(orn[top])).any(-1).sum())
    d=np.abs(vis(cut[top])-vis(orn[top])).max(-1); r["cut_topo_dif_max"]=int(d.max())
    # cut-in final vs cut-in de 18/11 (antes do Pegou final): onde muda
    m=(vis(cut)!=vis(c18)).any(-1); ys,xs=np.where(m)
    r["cut_vs_18nov_px_mudados"]=int(m.sum()); r["cut_vs_18nov_linhas"]=[int(ys.min()),int(ys.max())] if m.any() else None
    # JP: o cut-in JP também = ornamento JP no topo?
    r["JP_cut_topo_vs_orn_px_dif"]=int((vis(jpc[top])!=vis(jpo[top])).any(-1).sum())
    r["cut_cores"]=len(np.unique(cut.reshape(-1,4),axis=0))
    r["dims"]=[list(orn.shape[:2]),list(main.shape[:2]),list(cut.shape[:2])]
    print(k,json.dumps(r,ensure_ascii=False))
print("---- topo (linhas 0-65): diferença pré-mult. cut-in × ícone (PT final vs JP original)")
pre=lambda x: np.concatenate([x[...,:3]*x[...,3:]/255,x[...,3:]],-1)
for k in (102,103,120,149):
    orn=A(R/man[f"image_ornament/ORN{k}.gim"]["candidata_escolhida"]); cut=A(R/man[f"CUT_ORN{k}.gim"]["candidata_escolhida"])
    jpc=A(B/f"jp/image_cutin__CUT_ORN{k}.gim.png"); jpo=A(B/f"jp/image_ornament__ORN{k}.gim.png")
    enc=A(B/f"en/image_cutin__CUT_ORN{k}.gim.png"); eno=A(B/f"en/image_ornament__ORN{k}.gim.png")
    out=[]
    for nm,c,o in (("PT",cut,orn),("JP",jpc,jpo),("EN",enc,eno)):
        d=np.abs(pre(c[:66])-pre(o[:66])).max(-1); out.append(f"{nm}: média {d.mean():.2f} p99 {np.percentile(d,99):.1f} máx {d.max():.0f} >8: {(d>8).sum()}")
    print(k," | ".join(out))
print("---- pequeno 48×48 × redução LANCZOS do ícone (pré-mult.)")
for k in (102,103,120,149):
    res=[]
    for nm,op,mp in (("PT",R/man[f"image_ornament/ORN{k}.gim"]["candidata_escolhida"],R/man[f"image_main/ORN{k}.gim"]["candidata_escolhida"]),
                     ("JP",B/f"jp/image_ornament__ORN{k}.gim.png",B/f"jp/image_main__ORN{k}.gim.png"),("EN",B/f"en/image_ornament__ORN{k}.gim.png",B/f"en/image_main__ORN{k}.gim.png")):
        r=np.array(Image.open(op).convert("RGBa").resize((48,48),Image.LANCZOS)).astype(float); m=np.array(Image.open(mp).convert("RGBa")).astype(float)[:48,:48]
        d=np.abs(r-m).max(-1); res.append(f"{nm}: média {d.mean():.2f} p99 {np.percentile(d,99):.1f}")
    print(k," | ".join(res))
