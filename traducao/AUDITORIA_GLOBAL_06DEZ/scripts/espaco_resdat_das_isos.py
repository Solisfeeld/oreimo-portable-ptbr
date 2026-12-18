#!/usr/bin/env python3
"""Auditoria de espaço (07/12): sha256 do RES.DAT e do first.dat de cada ISO listada em ESPACO_06DEZ/ISOS.tsv. SÓ LEITURA.
Uso (na raiz do projeto): python3 traducao/AUDITORIA_GLOBAL_06DEZ/scripts/espaco_resdat_das_isos.py traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/RESDAT_FIRST_DAS_ISOS.tsv"""
import sys,hashlib,glob,os
sys.path.insert(0,'ferramentas')
import isofs
out=[]
isos=[l.split('\t')[0] for l in open('traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/ISOS.tsv',encoding='utf-8').read().splitlines()[1:]]
for iso in isos:
    for p in ("/PSP_GAME/INSDIR/RES.DAT","/PSP_GAME/USRDIR/first.dat"):
        try: d=isofs.read_file(iso,p); out.append((hashlib.sha256(d).hexdigest(),len(d),iso,p))
        except Exception as e: out.append(('ERRO',0,iso,p+' '+str(e)[:60]))
with open(sys.argv[1],'w') as f:
    for o in out: f.write('\t'.join(map(str,o))+'\n')
print(len(out))
