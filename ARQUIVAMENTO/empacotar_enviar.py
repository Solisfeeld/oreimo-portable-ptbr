#!/usr/bin/env python3
"""Empacota os arquivos destinados aos anexos da release e envia cada parte ao GitHub (arquivamento Oreimo, 17/12/2026).

Entrada: ARQUIVAMENTO/PLANO_ARQUIVAMENTO.tsv (caminho, bytes, sha256, destino, pacote, alvo_link).
Para cada pacote (categoria): tar (Python tarfile, fluxo) -> zstd -T0 -9 --long=30 -> partes de PARTE bytes.
Cada parte é gravada em disco, recebe SHA-256, é enviada à release (gh release upload, com novas tentativas),
conferida pelo tamanho no GitHub e apagada do disco. Só uma parte existe em disco por vez.
Registro: ARQUIVAMENTO/MANIFESTO_PACOTES.tsv (pacote, parte, nome do anexo, bytes, sha256). Retomada: pacotes já
completos no manifesto são pulados.

Uso: empacotar_enviar.py --tag OREIMO_ARQUIVAMENTO_COMPLETO --repo Solisfeeld/oreimo-portable-ptbr [--pacotes P1,P2] [--so-local DIR]
"""
import argparse, csv, hashlib, json, os, subprocess, sys, tarfile, threading, time
from pathlib import Path

B = Path('/home/mike/Documentos/Oreimo'); A = B / 'ARQUIVAMENTO'
FORA = {'OreimoAnalise': Path('/home/mike/OreimoAnalise'), 'org.ppsspp.PPSSPP': Path('/home/mike/.var/app/org.ppsspp.PPSSPP'),
        'oreimo-portable-ptbr': Path('/home/mike/Documentos/oreimo-portable-ptbr'), 'claude_snapshot': Path('/home/mike/oreimo-claude-snapshot')}
PARTE = 1900 * 1024 * 1024  # < 2 GiB por anexo (limite do GitHub)
GH = os.environ.get('GH', str(Path.home() / '.local/share/oreimo-arquivamento/gh'))


def real(rel):
    if rel.startswith('__fora__/'):
        _, base, rest = rel.split('/', 2)
        return FORA[base] / rest
    return B / rel


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def enviar(arquivo, tag, repo, nome):
    for tent in range(1, 7):
        r = subprocess.run([GH, 'release', 'upload', tag, str(arquivo), '--repo', repo, '--clobber'], capture_output=True, text=True)
        if r.returncode == 0:
            a = json.loads(subprocess.run([GH, 'release', 'view', tag, '--repo', repo, '--json', 'assets'], capture_output=True, text=True, check=True).stdout)
            tam = {x['name']: x['size'] for x in a['assets']}
            if tam.get(nome) == arquivo.stat().st_size:
                return True
            log('  tamanho no GitHub difere', tam.get(nome), arquivo.stat().st_size)
        else:
            log('  falha no envio', tent, r.stderr.strip()[-300:])
        time.sleep(min(300, 20 * tent))
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tag', required=True); ap.add_argument('--repo', required=True)
    ap.add_argument('--pacotes', default=''); ap.add_argument('--so-local', default='')
    ap.add_argument('--stage', default=str(A / '_partes'))
    a = ap.parse_args()
    plano = list(csv.DictReader(open(A / 'PLANO_ARQUIVAMENTO.tsv', encoding='utf-8'), delimiter='\t'))
    pacotes = {}
    for r in plano:
        if r['destino'] == 'RELEASE':
            pacotes.setdefault(r['pacote'], []).append(r)
    escolha = [p for p in sorted(pacotes) if not a.pacotes or p in a.pacotes.split(',')]
    man = A / 'MANIFESTO_PACOTES.tsv'
    feitos = set()
    if man.exists():
        linhas = list(csv.DictReader(open(man, encoding='utf-8'), delimiter='\t'))
        feitos = {l['pacote'] for l in linhas if l['parte'] == 'FIM'}
    else:
        with open(man, 'w', encoding='utf-8') as f:
            f.write('pacote\tparte\tanexo\tbytes\tsha256\n')
    stage = Path(a.stage); stage.mkdir(parents=True, exist_ok=True)
    for pac in escolha:
        if pac in feitos:
            log('já enviado:', pac); continue
        hm = time.localtime().tm_hour * 60 + time.localtime().tm_min
        if 38 <= hm < 7 * 60 and not os.environ.get("OREIMO_FORA_HORARIO"):  # limite diário do Mike: nenhum pacote novo entre 00h38 e 07h00
            log('PARADA_HORARIO antes de', pac); break
        itens = pacotes[pac]
        log(f'pacote {pac}: {len(itens)} arquivos, {sum(int(i["bytes"]) for i in itens)/2**30:.2f} GiB brutos')
        # descarta partes de uma tentativa anterior incompleta deste pacote
        if man.exists():
            ls = [l for l in open(man, encoding='utf-8') if not l.startswith(pac + '\t')]
            open(man, 'w', encoding='utf-8').writelines(ls)
        z = subprocess.Popen(['zstd', '-T0', '-9', '--long=30', '-q', '-c'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        erro = []

        def produzir():
            try:
                with tarfile.open(fileobj=z.stdin, mode='w|', format=tarfile.PAX_FORMAT) as t:
                    for i in itens:
                        t.add(str(real(i['caminho'])), arcname=i['caminho'], recursive=False)
            except Exception as e:  # registra e encerra o fluxo
                erro.append(repr(e))
            finally:
                z.stdin.close()
        th = threading.Thread(target=produzir); th.start()
        n = 0; total = 0; hpac = hashlib.sha256()
        while True:
            n += 1
            nome = f'{pac}.tar.zst.{n:03d}'
            arq = stage / nome; h = hashlib.sha256(); tam = 0
            with open(arq, 'wb') as fo:
                while tam < PARTE:
                    b = z.stdout.read(min(1 << 22, PARTE - tam))
                    if not b:
                        break
                    fo.write(b); h.update(b); hpac.update(b); tam += len(b)
            if tam == 0:
                arq.unlink(); n -= 1; break
            total += tam
            log(f'  parte {nome}: {tam/2**20:.0f} MiB sha256 {h.hexdigest()[:12]}')
            if a.so_local:
                os.replace(arq, Path(a.so_local) / nome)
            else:
                if not enviar(arq, a.tag, a.repo, nome):
                    log('ERRO: envio falhou; parando sem apagar a parte', arq); sys.exit(2)
                arq.unlink()
            with open(man, 'a', encoding='utf-8') as f:
                f.write(f'{pac}\t{n}\t{nome}\t{tam}\t{h.hexdigest()}\n')
        th.join(); z.wait()
        if erro or z.returncode:
            log('ERRO no pacote', pac, erro, z.returncode); sys.exit(3)
        with open(man, 'a', encoding='utf-8') as f:
            f.write(f'{pac}\tFIM\t{n} partes\t{total}\t{hpac.hexdigest()}\n')
        log(f'pacote {pac} completo: {n} partes, {total/2**30:.2f} GiB comprimidos')
    log('FIM_EMPACOTAMENTO')


if __name__ == '__main__':
    main()
