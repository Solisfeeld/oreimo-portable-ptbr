#!/usr/bin/env python3
"""Gera patches xdelta3 (ISO original -> ISO derivada) de todas as ISOs derivadas do inventário e confere cada um
(decodifica e compara o SHA-256 com a ISO real). Saída: ARQUIVAMENTO/patches_iso/*.xdelta + PATCHES_ISO.tsv."""
import csv, hashlib, subprocess, os
from pathlib import Path
B = Path('/home/mike/Documentos/Oreimo'); A = B / 'ARQUIVAMENTO'; P = A / 'patches_iso'; P.mkdir(exist_ok=True)
ORIG = {'JP1': 'Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso', 'EN1': 'Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso',
        'JP2': 'Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso', 'EN2': 'Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso'}
inv = list(csv.DictReader(open(A / 'INVENTARIO_SHA256.tsv', encoding='utf-8'), delimiter='\t'))
isos = [r for r in inv if r['categoria'] == 'ISO_DERIVADA']
def disc(p):
    with open(p, 'rb') as f:
        d = f.read(64 * 1024 * 1024)
    return '2' if b'NPJH-50569' in d else '1'
def sha(p):
    h = hashlib.sha256(); f = open(p, 'rb')
    for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()
reg = []
for r in isos:
    c = r['caminho']; n = disc(B / c); nome = c.replace('/', '__') + '.xdelta'
    melhor = None
    for o in (['JP' + n, 'EN' + n]):
        out = P / (nome + '.' + o)
        subprocess.run(['xdelta3', '-e', '-f', '-9', '-S', 'djw', '-B', '1600000000', '-s', str(B / ORIG[o]), str(B / c), str(out)], check=True)
        if melhor is None or out.stat().st_size < melhor[1].stat().st_size:
            if melhor: melhor[1].unlink()
            melhor = (o, out)
        else:
            out.unlink()
        if melhor[1].stat().st_size < 200_000_000: break
    o, out = melhor; final = P / f'{nome[:-7]}__de_{o}.xdelta'; os.replace(out, final)
    d = subprocess.Popen(['xdelta3', '-d', '-c', '-s', str(B / ORIG[o]), str(final)], stdout=subprocess.PIPE)
    h = hashlib.sha256()
    for b in iter(lambda: d.stdout.read(1 << 22), b''): h.update(b)
    d.wait(); ok = 'OK' if h.hexdigest() == r['sha256'] and d.returncode == 0 else 'FALHOU'
    md5 = subprocess.run(['md5sum', str(B / c)], capture_output=True, text=True).stdout.split()[0]
    reg.append([c, r['bytes'], md5, r['sha256'], o, final.name, final.stat().st_size, sha(final), ok])
    print(ok, o, final.stat().st_size // 2**20, 'MiB', c, flush=True)
with open(A / 'PATCHES_ISO.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['iso_derivada', 'bytes', 'md5', 'sha256', 'origem', 'patch', 'bytes_patch', 'sha256_patch', 'conferencia'])
    w.writerows(reg)
print('FIM', sum(1 for x in reg if x[-1] == 'OK'), '/', len(reg))
