#!/usr/bin/env python3
"""Baixa, verifica e restaura os pacotes do arquivamento Oreimo a partir da release privada do GitHub.

Requisitos: Python 3.8+, zstd (>= 1.4, com --long), gh autenticado com acesso ao repositório privado
(ou a variável GH_TOKEN). Nada além da biblioteca padrão do Python.

Modos:
  verificar   baixa cada parte em fluxo (sem gravar em disco), confere o SHA-256 da parte com o MANIFESTO_PACOTES.tsv,
              descomprime e confere o SHA-256 de CADA arquivo contra o PLANO_ARQUIVAMENTO.tsv. Não grava nada.
  restaurar   igual, mas extrai os arquivos em --destino (normalmente a pasta do clone do ramo de arquivo), recriando
              a árvore original: os caminhos "__fora__/<pasta>/..." são os arquivos que estavam fora da pasta do projeto
              (veja RETOMADA_COMPLETA_OREIMO.md §Restauração para onde copiá-los).
  git         confere o SHA-256 dos arquivos do clone (destino REPOSITORIO do plano) contra o plano.

Uso:
  python3 ARQUIVAMENTO/baixar_verificar_restaurar.py verificar --repo Solisfeeld/oreimo-portable-ptbr --tag OREIMO_ARQUIVAMENTO_COMPLETO
  python3 ARQUIVAMENTO/baixar_verificar_restaurar.py restaurar --destino . [--pacotes P03_testes_visuais,...]
  python3 ARQUIVAMENTO/baixar_verificar_restaurar.py git --destino .
Relatório: <saida>/VERIFICACAO_<modo>_<data>.tsv e resumo na tela.
"""
import argparse, csv, hashlib, os, subprocess, sys, tarfile, threading, time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GH = os.environ.get('GH', 'gh')


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def ler(tsv):
    return list(csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('modo', choices=['verificar', 'restaurar', 'git'])
    ap.add_argument('--repo', default='Solisfeeld/oreimo-portable-ptbr')
    ap.add_argument('--tag', default='OREIMO_ARQUIVAMENTO_COMPLETO')
    ap.add_argument('--destino', default='.')
    ap.add_argument('--pacotes', default='')
    ap.add_argument('--saida', default=str(AQUI))
    a = ap.parse_args()
    plano = ler(AQUI / 'PLANO_ARQUIVAMENTO.tsv')
    esperado = {r['caminho']: r for r in plano}
    rel = []; ok = ruim = falta = 0
    data = time.strftime('%Y%m%d_%H%M')
    dest = Path(a.destino).resolve()

    if a.modo == 'git':
        for r in plano:
            if r['destino'] != 'REPOSITORIO':
                continue
            p = dest / r['caminho']
            if r['alvo_link']:
                st = 'OK' if p.is_symlink() and os.readlink(p) == r['alvo_link'] else 'LINK_DIFERENTE'
            elif not p.exists():
                st = 'AUSENTE'
            else:
                h = hashlib.sha256(p.read_bytes()).hexdigest()
                st = 'OK' if h == r['sha256'] else 'SHA_DIFERENTE'
            ok += st == 'OK'; ruim += st != 'OK'
            if st != 'OK':
                rel.append((r['caminho'], st))
        saida = Path(a.saida) / f'VERIFICACAO_git_{data}.tsv'
        with open(saida, 'w', encoding='utf-8') as f:
            f.write('caminho\testado\n'); [f.write(f'{c}\t{s}\n') for c, s in rel]
        log(f'git: {ok} OK, {ruim} com problema -> {saida}')
        sys.exit(0 if ruim == 0 else 1)

    man = ler(AQUI / 'MANIFESTO_PACOTES.tsv')
    pacotes = {}
    for m in man:
        if m['parte'] != 'FIM':
            pacotes.setdefault(m['pacote'], []).append(m)
    vistos = set()
    for pac in sorted(pacotes):
        if a.pacotes and pac not in a.pacotes.split(','):
            continue
        partes = sorted(pacotes[pac], key=lambda m: int(m['parte']))
        log(f'pacote {pac}: {len(partes)} partes')
        z = subprocess.Popen(['zstd', '-d', '--long=30', '-q', '-c'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        erro_partes = []

        def baixar():
            try:
                for m in partes:
                    h = hashlib.sha256(); n = 0
                    g = subprocess.Popen([GH, 'release', 'download', a.tag, '--repo', a.repo, '-p', m['anexo'], '-O', '-'], stdout=subprocess.PIPE)
                    for b in iter(lambda: g.stdout.read(1 << 22), b''):
                        h.update(b); n += len(b); z.stdin.write(b)
                    g.wait()
                    if g.returncode or h.hexdigest() != m['sha256'] or n != int(m['bytes']):
                        erro_partes.append((m['anexo'], g.returncode, n, h.hexdigest()))
                        log('  PARTE COM PROBLEMA', m['anexo'])
                    else:
                        log('  parte OK', m['anexo'])
            finally:
                z.stdin.close()
        th = threading.Thread(target=baixar); th.start()
        with tarfile.open(fileobj=z.stdout, mode='r|') as t:
            for ti in t:
                c = ti.name; vistos.add(c); r = esperado.get(c)
                if r is None:
                    st = 'NAO_PREVISTO'
                elif ti.issym():
                    st = 'OK' if ti.linkname == r['alvo_link'] else 'LINK_DIFERENTE'
                    if a.modo == 'restaurar':
                        p = dest / c; p.parent.mkdir(parents=True, exist_ok=True)
                        if p.is_symlink() or p.exists():
                            p.unlink()
                        os.symlink(ti.linkname, p)
                elif ti.isfile():
                    f = t.extractfile(ti); h = hashlib.sha256()
                    out = None
                    if a.modo == 'restaurar':
                        p = dest / c; p.parent.mkdir(parents=True, exist_ok=True); out = open(p, 'wb')
                    for b in iter(lambda: f.read(1 << 22), b''):
                        h.update(b)
                        if out:
                            out.write(b)
                    if out:
                        out.close(); os.utime(p, (ti.mtime, ti.mtime)); os.chmod(p, ti.mode & 0o7777)
                    st = 'OK' if h.hexdigest() == r['sha256'] else 'SHA_DIFERENTE'
                else:
                    st = 'OK'
                ok += st == 'OK'; ruim += st != 'OK'
                if st != 'OK':
                    rel.append((pac, c, st))
        th.join(); z.wait()
        for e in erro_partes:
            rel.append((pac, e[0], 'PARTE_COM_PROBLEMA')); ruim += 1
        if z.returncode:
            rel.append((pac, '-', f'ZSTD_ERRO_{z.returncode}')); ruim += 1
    if not a.pacotes:
        for r in plano:
            if r['destino'] == 'RELEASE' and r['caminho'] not in vistos:
                rel.append((r['pacote'], r['caminho'], 'AUSENTE')); falta += 1
    saida = Path(a.saida) / f'VERIFICACAO_{a.modo}_{data}.tsv'
    with open(saida, 'w', encoding='utf-8') as f:
        f.write('pacote\tcaminho\testado\n'); [f.write('\t'.join(x) + '\n') for x in rel]
    log(f'{a.modo}: {ok} arquivos OK, {ruim} com problema, {falta} ausentes -> {saida}')
    sys.exit(0 if ruim == 0 and falta == 0 else 1)


if __name__ == '__main__':
    main()
