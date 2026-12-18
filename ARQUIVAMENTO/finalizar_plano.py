#!/usr/bin/env python3
"""Etapa final do arquivamento: recalcula o SHA-256 de todas as linhas REPOSITORIO do PLANO (os documentos de registro mudaram
depois do inventário) e acrescenta os arquivos novos do commit final. Grava PLANO_ARQUIVAMENTO.tsv e a lista do commit final."""
import csv, hashlib, sys
from pathlib import Path
B = Path('/home/mike/Documentos/Oreimo'); A = B / 'ARQUIVAMENTO'
NOVOS = ['RETOMADA_COMPLETA_OREIMO.md', 'CLAUDE.md', 'STATUS.md', 'traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md',
         'traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_ARQUIVAMENTO_GITHUB_LIMPEZA.md',
         'traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/CLAUDE_antes_arquivamento_18dez.md',
         'traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/STATUS_antes_arquivamento_18dez.md',
         'traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/INDICE_PENDENCIAS_antes_arquivamento_18dez.md']
# arquivos do ARQUIVAMENTO/ que vão no commit (o PLANO não lista a si mesmo nem os relatórios gerados depois)
SEM_HASH = {'ARQUIVAMENTO/PLANO_ARQUIVAMENTO.tsv', 'ARQUIVAMENTO/RELATORIO_INTEGRIDADE.md'}
for p in sorted(A.iterdir()):
    if p.is_file() and p.name != 'INVENTARIO.tsv' and not p.name.startswith('VERIFICACAO_'):
        NOVOS.append('ARQUIVAMENTO/' + p.name)
# EXTRA_TESTES: código de regressão também no ramo git (duplicado do pacote P02, por conveniência)
for p in sorted((B / 'testes').iterdir()):
    if p.is_file() and p.stat().st_size < 5_000_000:
        NOVOS.append('testes/' + p.name)
for d in ('auditoria_d2', 'manuais', 'relatorios'):
    for p in sorted((B / 'testes' / d).rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts and p.stat().st_size < 5_000_000:
            NOVOS.append(str(p.relative_to(B)))
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
rows = list(csv.DictReader(open(A / 'PLANO_ARQUIVAMENTO.tsv', encoding='utf-8'), delimiter='\t'))
camp = list(rows[0].keys()); idx = {r['caminho']: r for r in rows}; mud = 0
for r in rows:
    if r['destino'] == 'REPOSITORIO' and not r['alvo_link']:
        h = sha(B / r['caminho'])
        if h != r['sha256']:
            r['sha256'] = h; r['bytes'] = str((B / r['caminho']).stat().st_size); mud += 1
novos = 0
for c in NOVOS:
    if c in SEM_HASH or (c in idx and idx[c]['destino'] == 'REPOSITORIO'):
        continue
    p = B / c
    rows.append({'caminho': c, 'bytes': str(p.stat().st_size), 'sha256': sha(p), 'destino': 'REPOSITORIO', 'pacote': '',
                 'alvo_link': '', 'motivo': 'ramo git (commit final do arquivamento)'}); novos += 1
with open(A / 'PLANO_ARQUIVAMENTO.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, camp, delimiter='\t'); w.writeheader(); w.writerows(rows)
open(sys.argv[1] if len(sys.argv) > 1 else '/dev/null', 'w', encoding='utf-8').write('\0'.join(NOVOS) + '\0')
print('linhas REPOSITORIO com SHA atualizado:', mud, '| arquivos novos no plano:', novos, '| lista do commit:', len(NOVOS))
