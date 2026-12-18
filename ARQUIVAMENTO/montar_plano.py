#!/usr/bin/env python3
"""Monta ARQUIVAMENTO/PLANO_ARQUIVAMENTO.tsv a partir do INVENTARIO_SHA256.tsv (arquivamento Oreimo, 17/12/2026).

Destinos:
  REPOSITORIO  vai para o ramo git de arquivo (texto, código, traduções, recursos e evidências pequenas, < 50 MB)
  RELEASE      vai para um pacote .tar.zst (anexos da release privada), agrupado por categoria
  EXCLUIDO_*   não vai ao GitHub; fica só o registro (caminho, bytes, SHA-256, motivo) no INVENTARIO_EXCLUIDOS.tsv
Regras de exclusão (comercial/segredo/recriável):
  - ISOs (.iso/.cso): conteúdo comercial; as de referência ficam como patch xdelta3 (ARQUIVAMENTO/patches_iso/)
  - arquivos byte a byte iguais a um arquivo original do jogo (build/extraido/* ou dentro das ISOs extraídas)
  - RES.DAT / first.dat / envpsp.dat gerados pelo build (saídas reproduzíveis de construir.py a partir das cenas)
  - venv, caches, pesos do Ollama (baixáveis de novo), credenciais
Também faz uma varredura de segredos (padrões de token/chave) nos arquivos de texto enviados.
"""
import csv, re, collections
from pathlib import Path

A = Path('/home/mike/Documentos/Oreimo/ARQUIVAMENTO')
B = A.parent
rows = list(csv.DictReader(open(A / 'INVENTARIO_SHA256.tsv', encoding='utf-8'), delimiter='\t'))
orig = {r['sha256'] for r in rows if r['caminho'].startswith('build/extraido/') and r['sha256'] and not r['sha256'].startswith('ERRO')}
orig |= {r['sha256'] for r in rows if r['categoria'] == 'ISO_ORIGINAL' and r['caminho'].lower().endswith('.iso')}
SAIDAS = re.compile(r'(^|/)(RES\.DAT|RES_[^/]*\.DAT|first[^/]*\.dat|envpsp\.dat)$', re.I)
GRANDE = 50 * 1024 * 1024
SEG = re.compile(rb'(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|gho_[A-Za-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})')
TEXTO = {'.py', '.sh', '.md', '.txt', '.tsv', '.csv', '.json', '.ini', '.log', '.html', '.css', '.js', '.yml', '.yaml', '.toml', '.cfg', '.xml'}


def pacote(c):
    if c.startswith('testes/visuais/'):
        return 'P01_testes_visuais'
    if c.startswith('testes/'):
        return 'P02_testes_gravacao_inspecao'
    if c.startswith(('build/ppsspp', 'build/checkpoints/', '__fora__/org.ppsspp.PPSSPP/')):
        return 'P03_ppsspp_saves_checkpoints'
    if re.match(r'build/(fase\d+|d1final|d1retomada)/', c):
        return 'P04_build_raizes_fases'
    if c.startswith('build/'):
        return 'P05_build_outros'
    if c.startswith('backups/'):
        return 'P06_backups'
    if c.startswith('ARQUIVAMENTO/patches_iso/'):
        return 'P00_patches_iso'
    return 'P07_diversos'


out = []; seg = []
for r in rows:
    c = r['caminho']; n = int(r['bytes']); cat = r['categoria']; sha = r['sha256']
    if c.startswith(('ARQUIVAMENTO/_partes/', 'ARQUIVAMENTO/INVENTARIO', 'ARQUIVAMENTO/PLANO_', '__fora__/oreimo-portable-ptbr/')):
        continue
    if r['destino'] == 'NAO_ENVIAR':
        d, mot = 'EXCLUIDO_' + cat, r['motivo']
    elif c.lower().endswith(('.iso', '.cso')):
        d, mot = 'EXCLUIDO_ISO', 'ISO com conteúdo comercial (as de referência viram patch xdelta3)'
    elif c.startswith('build/extraido/') or (sha and sha in orig):
        d, mot = 'EXCLUIDO_ORIGINAL', 'arquivo original do jogo (byte a byte igual ao extraído das ISOs)'
    elif SAIDAS.search(c) and not c.startswith('__fora__/'):
        d, mot = 'EXCLUIDO_SAIDA_BUILD', 'saída de build reproduzível (RES.DAT/first.dat/envpsp.dat gerados por construir.py)'
    elif cat == 'LINK':
        d, mot = ('RELEASE' if pacote(c) != 'P07_diversos' else 'REPOSITORIO'), 'link simbólico'
    else:
        grande_dir = pacote(c) != 'P07_diversos' or n >= GRANDE or c.startswith('__fora__/')
        d, mot = ('RELEASE', 'pacote da release') if grande_dir else ('REPOSITORIO', 'ramo git')
    pac = pacote(c) if d == 'RELEASE' else ''
    if d in ('RELEASE', 'REPOSITORIO') and Path(c).suffix.lower() in TEXTO and n < 20_000_000 and cat != 'LINK':
        p = B / c if not c.startswith('__fora__/') else None
        if p is not None and p.exists():
            m = SEG.search(p.read_bytes())
            if m:
                seg.append((c, m.group(0)[:4].decode('latin1') + '… (tipo)'))
    out.append([c, n, sha, d, pac, r.get('alvo_link', ''), mot])

# patches xdelta3 das ISOs derivadas (gerados por gerar_patches_isos.py) -> pacote P00
for r in csv.DictReader(open(A / 'PATCHES_ISO.tsv', encoding='utf-8'), delimiter='\t'):
    c = 'ARQUIVAMENTO/patches_iso/' + r['patch']
    out.append([c, int(r['bytes_patch']), r['sha256_patch'], 'RELEASE', 'P00_patches_iso', '', 'patch xdelta3 de ISO derivada'])

with open(A / 'PLANO_ARQUIVAMENTO.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['caminho', 'bytes', 'sha256', 'destino', 'pacote', 'alvo_link', 'motivo'])
    w.writerows(o for o in out if o[3] in ('RELEASE', 'REPOSITORIO'))
with open(A / 'INVENTARIO_EXCLUIDOS.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['caminho', 'bytes', 'sha256', 'destino', 'motivo'])
    w.writerows([o[0], o[1], o[2], o[3], o[6]] for o in out if o[3].startswith('EXCLUIDO'))
t = collections.Counter(); k = collections.Counter()
for o in out:
    key = o[3] + (':' + o[4] if o[4] else ''); t[key] += o[1]; k[key] += 1
for key in sorted(t, key=lambda x: -t[x]):
    print(f'{key:45} {k[key]:7} arq. {t[key]/2**30:7.2f} GiB')
print('possíveis segredos em arquivos enviados:', len(seg))
for s in seg[:20]:
    print('  ', s)
