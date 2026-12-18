#!/usr/bin/env python3
"""Inventário para o arquivamento do projeto Oreimo (17/12/2026). Só leitura: classifica cada arquivo em um destino proposto.
Saída: ARQUIVAMENTO/INVENTARIO.tsv (caminho, bytes, categoria, destino, motivo) e RESUMO no stdout."""
import os, sys, csv, collections
from pathlib import Path
RAIZES = [Path('/home/mike/Documentos/Oreimo'), Path('/home/mike/OreimoAnalise'), Path('/home/mike/.var/app/org.ppsspp.PPSSPP')]
OUT = Path('/home/mike/Documentos/Oreimo/ARQUIVAMENTO/INVENTARIO.tsv')
JOGO_EXT = {'.iso', '.cso', '.pmf', '.at3', '.awb', '.acb', '.pgf', '.prx', '.gim', '.gmo', '.cpk', '.afs'}
JOGO_NOMES = {'RES.DAT', 'first.dat', 'EBOOT.BIN', 'BOOT.BIN', 'envpsp.dat', 'UMD_DATA.BIN', 'PARAM.SFO_JOGO'}
SEGREDOS = {'Solisfeeld Development.txt', 'settings.local.json', 'id_ed25519', '.git-credentials'}
TEXTO_EXT = {'.py', '.sh', '.md', '.txt', '.tsv', '.csv', '.json', '.ini', '.log', '.html', '.css', '.js', '.yml', '.yaml', '.toml', '.sha256', '.cfg', '.xml', '.svg', '.ipynb'}
def classifica(p: Path, rel: str, n: int):
    nome, ext = p.name, p.suffix.lower()
    em_save = '/SAVEDATA/' in rel or '/PPSSPP_STATE/' in rel or rel.startswith('build/checkpoints/')
    if nome in SEGREDOS: return 'SEGREDO', 'NAO_ENVIAR', 'credencial/configuração local'
    if '/__pycache__/' in rel or ext == '.pyc': return 'CACHE', 'NAO_ENVIAR', 'cache Python, recriado'
    if rel.startswith('build/venv/'): return 'AMBIENTE', 'NAO_ENVIAR', 'venv, recriável (pip freeze no repositório)'
    if rel.startswith('build/ollama/'): return 'MODELO_OLLAMA', 'NAO_ENVIAR', 'pesos públicos do Ollama, baixáveis de novo (nome/digest documentados)'
    if rel.startswith('Ore no Imouto ('): return 'ISO_ORIGINAL', 'NAO_ENVIAR_COMERCIAL', 'ISO comercial original (hash documentado)'
    if ext in ('.iso', '.cso'): return 'ISO_DERIVADA', 'NAO_ENVIAR_COMERCIAL', 'ISO com conteúdo do jogo (reprodutível; hash documentado)'
    if rel.startswith('build/extraido/'): return 'JOGO_EXTRAIDO', 'NAO_ENVIAR_COMERCIAL', 'arquivos do jogo extraídos da ISO (reextraíveis)'
    if not em_save and (nome in JOGO_NOMES or ext in JOGO_EXT or (ext in ('.dat', '.bin') and rel.startswith('build/'))):
        return 'JOGO_BINARIO', 'NAO_ENVIAR_COMERCIAL', 'binário do jogo/derivado (RES.DAT, EBOOT, vídeo/áudio do jogo)'
    if em_save: return 'SAVE', 'REPOSITORIO', 'save/cartão do projeto'
    if rel.startswith('testes/visuais/') or rel.startswith('testes/gravacao/') or rel.startswith('testes/inspecao') or '/VIDEO/' in rel or rel.startswith('build/ppsspp/config/ppsspp/PSP/SCREENSHOT'):
        return 'EVIDENCIA_VOLUMOSA', 'RELEASE_TAR', 'capturas/vídeos de teste (pacote tar sem perda nos anexos de release)'
    if ext in TEXTO_EXT or n < 5_000_000: return 'NUCLEO', 'REPOSITORIO', 'texto, código, recurso ou evidência pequena'
    return 'BINARIO_GRANDE', 'RELEASE_TAR', 'arquivo grande do projeto (≥ 5 MB)'
rows = []; tot = collections.Counter(); cnt = collections.Counter(); grandes = []
for raiz in RAIZES:
    base = raiz.name if raiz.name != 'Oreimo' else ''
    for dp, dn, fn in os.walk(raiz):
        for f in fn:
            p = Path(dp) / f
            try:
                if p.is_symlink(): n = 0; cat = ('LINK', 'REPOSITORIO_COMO_LINK', 'link simbólico (alvo documentado)')
                else: n = p.stat().st_size; cat = None
            except OSError: continue
            rel = str(p.relative_to(raiz)); rel = f'__fora__/{base}/{rel}' if base else rel
            if cat is None: cat = classifica(p, rel, n)
            rows.append([rel, n, *cat]); tot[(cat[0], cat[1])] += n; cnt[(cat[0], cat[1])] += 1
            if n > 100_000_000 and cat[1] in ('REPOSITORIO', 'RELEASE_TAR'): grandes.append((n, rel))
        dn[:] = [d for d in dn if not os.path.islink(os.path.join(dp, d))]
with open(OUT, 'w', encoding='utf-8', newline='') as fo:
    w = csv.writer(fo, delimiter='\t'); w.writerow(['caminho', 'bytes', 'categoria', 'destino', 'motivo']); w.writerows(rows)
G = 1024**3
for k in sorted(tot, key=lambda k: -tot[k]): print(f'{k[1]:22} {k[0]:20} {cnt[k]:8} arq. {tot[k]/G:8.2f} GiB')
d = collections.Counter()
for k, v in tot.items(): d[k[1]] += v
print({k: round(v/G, 2) for k, v in d.items()}, 'arquivos', len(rows))
print('arquivos >100 MB a enviar:', len(grandes)); [print(' ', round(n/1e6), r) for n, r in sorted(grandes)[-15:]]
