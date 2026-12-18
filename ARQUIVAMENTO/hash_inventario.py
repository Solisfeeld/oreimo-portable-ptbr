#!/usr/bin/env python3
"""Acrescenta o SHA-256 de cada arquivo regular do INVENTARIO.tsv (links ficam com o alvo). Saída: INVENTARIO_SHA256.tsv."""
import csv, hashlib, os, sys
from pathlib import Path
B = Path('/home/mike/Documentos/Oreimo'); A = B / 'ARQUIVAMENTO'
FORA = {'OreimoAnalise': Path('/home/mike/OreimoAnalise'), 'org.ppsspp.PPSSPP': Path('/home/mike/.var/app/org.ppsspp.PPSSPP')}
def real(rel):
    if rel.startswith('__fora__/'):
        _, base, rest = rel.split('/', 2); return FORA[base] / rest
    return B / rel
rows = list(csv.reader(open(A / 'INVENTARIO.tsv', encoding='utf-8'), delimiter='\t'))
with open(A / 'INVENTARIO_SHA256.tsv', 'w', encoding='utf-8', newline='') as fo:
    w = csv.writer(fo, delimiter='\t'); w.writerow(rows[0] + ['sha256', 'alvo_link'])
    for r in rows[1:]:
        p = real(r[0]); sha = ''; alvo = ''
        if p.is_symlink(): alvo = os.readlink(p)
        elif r[3] != 'NAO_ENVIAR' or r[2] in ('MODELO_OLLAMA',):
            h = hashlib.sha256()
            try:
                with open(p, 'rb') as f:
                    for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
                sha = h.hexdigest()
            except OSError as e: sha = f'ERRO:{e.errno}'
        w.writerow(r + [sha, alvo])
print('OK', len(rows) - 1)
