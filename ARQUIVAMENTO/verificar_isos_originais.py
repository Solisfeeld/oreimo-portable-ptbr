#!/usr/bin/env python3
"""Confere ISOs originais obtidas no futuro contra o registro do arquivamento (ISOS_ORIGINAIS.tsv).
Uso: python3 ARQUIVAMENTO/verificar_isos_originais.py <pasta ou arquivos .iso>
Mostra, para cada ISO: tamanho, MD5, SHA-256, DISC_ID (UMD_DATA.BIN) e qual ISO original ela é (ou que não bate)."""
import csv, hashlib, sys
from pathlib import Path
A = Path(__file__).resolve().parent
reg = list(csv.DictReader(open(A / 'ISOS_ORIGINAIS.tsv', encoding='utf-8'), delimiter='\t'))
alvos = []
for x in sys.argv[1:] or ['.']:
    p = Path(x); alvos += sorted(p.rglob('*.iso')) if p.is_dir() else [p]
for p in alvos:
    md5 = hashlib.md5(); sha = hashlib.sha256(); n = 0; cab = b''
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            md5.update(b); sha.update(b); n += len(b)
            if len(cab) < 64 << 20: cab += b
    did = 'NPJH-50569' if b'NPJH-50569' in cab else ('NPJH-50568' if b'NPJH-50568' in cab else '?')
    hit = [r for r in reg if r['sha256'] == sha.hexdigest()]
    print(f'{p}\n  bytes {n}  md5 {md5.hexdigest()}  sha256 {sha.hexdigest()}  DISC_ID {did}')
    if hit:
        r = hit[0]; print(f'  IGUAL a: {r["nome"]} -> colocar em "{r["caminho_projeto"]}"  ({r["papel"]})')
    else:
        print('  NÃO bate com nenhuma ISO original registrada. Ver RETOMADA_COMPLETA_OREIMO.md §3.2 (passo 3).')
