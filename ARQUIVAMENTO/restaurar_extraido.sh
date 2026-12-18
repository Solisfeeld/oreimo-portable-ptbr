#!/usr/bin/env bash
# Recria build/extraido/disco{1,2}_{jp,en}/ a partir das ISOs originais e confere o SHA-256 de cada arquivo com o INVENTARIO_EXCLUIDOS.tsv.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 - <<'PY'
import csv, hashlib, os, subprocess, sys
from pathlib import Path
ISO = {'disco1_jp': 'Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso', 'disco1_en': 'Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso',
       'disco2_jp': 'Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso', 'disco2_en': 'Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso'}
lista = subprocess.run
ok = ruim = 0
for r in csv.DictReader(open('ARQUIVAMENTO/INVENTARIO_EXCLUIDOS.tsv', encoding='utf-8'), delimiter='\t'):
    c = r['caminho']
    if not c.startswith('build/extraido/'): continue
    _, _, d, nome = c.split('/', 3)
    if d not in ISO: continue
    # procura o arquivo na ISO pelo nome (as listagens do isofs mostram o caminho interno)
    lst = subprocess.run([sys.executable, 'ferramentas/isofs.py', 'listar', ISO[d]], capture_output=True, text=True).stdout.split('\n')
    cand = [l.split()[-1] for l in lst if l.strip().endswith('/' + nome)]
    raiz = Path(os.environ.get('DESTINO', '.')); alvo = raiz / c; alvo.parent.mkdir(parents=True, exist_ok=True); st = False
    for interno in cand:
        subprocess.run([sys.executable, 'ferramentas/isofs.py', 'extrair', ISO[d], interno, str(alvo)], check=True, capture_output=True)
        if hashlib.sha256(alvo.read_bytes()).hexdigest() == r['sha256']:
            st = True; break
    ok += st; ruim += not st
    print('OK ' if st else 'SHA DIFERENTE/NÃO ACHADO ', c)
print(f'extraídos: {ok} OK, {ruim} com problema')
PY
