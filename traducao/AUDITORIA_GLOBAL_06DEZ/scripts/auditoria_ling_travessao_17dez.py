#!/usr/bin/env python3
"""Inventário de TODOS os travessões nos diálogos (tipos 100/104) do D1 e do D2, com a classe de padrão e a regra da norma
proposta (NORMA_PONTUACAO_TRAVESSAO.md). Classificação por padrão tipográfico: a função (interrupção × pausa × inserção) é
confirmada fala a fala só na aplicação, depois de aprovada a norma. Só leitura."""
import csv, re, sys, collections
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R/'ferramentas')); import tradfile
OUT = R/'traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/etapa2/TRAVESSAO_OCORRENCIAS.tsv'
rows = []; cnt = collections.Counter()
for d in '12':
    for f in sorted(Path(R/f'traducao/disco{d}/cenas').glob('*.txt')):
        for e in tradfile.parse(f)[1]:
            if e.type not in (100, 104) or not e.pt: continue
            pt = e.pt.replace('＿', ' ')
            if re.fullmatch(r'[—─\s.…]+', pt.strip()) and re.search('[—─]', pt):
                reg, conf = ('T7 linha de silêncio', 'CONFORME' if '─' not in pt else 'DIVERGENTE: ─ (U+2500) em vez de —')
                rows.append([d, f.stem, e.idx, e.speaker_jp or '(narração)', pt.strip(), 'linha só de traços', reg, conf, e.jp, e.pt]); cnt[(d, reg, conf[:10])] += 1
                continue
            for m in re.finditer(r'[—─]+', pt):
                s, t = m.start(), m.end(); a = pt[s-1] if s else ''; b = pt[t] if t < len(pt) else ''
                dup = len(m.group()) > 1; box = '─' in m.group()
                fim = not pt[t:].strip(' !?～~"①♪.') ; ini = not pt[:s].strip(' ."“…')
                trecho = pt[max(0, s-25):t+25]
                if box: reg, conf = ('T6 prolongamento' if dup else 'T1/T2', 'DIVERGENTE: ─ (U+2500) em vez de —')
                elif dup and not ini: reg, conf = 'T6 prolongamento (——)', 'CONFORME' if a != ' ' and b != ' ' or fim else 'DIVERGENTE: espaço junto ao ——'
                elif ini: reg, conf = 'T2 retomada (início)', 'CONFORME' if b != ' ' else 'DIVERGENTE: espaço depois do — inicial'
                elif fim: reg, conf = 'T1 interrupção (fim)', 'CONFORME' if a != ' ' else 'DIVERGENTE: espaço antes do — final'
                elif a != ' ' and b == ' ':
                    nx = pt[t+1:t+2]
                    reg, conf = ('T3 autointerrupção (— + nova frase)', 'CONFORME') if nx.isupper() or not nx.isalpha() else ('T3/T4 (minúscula depois de "— ")', 'REVISAR: autocorreção do termo (T3, aceita minúscula) ou pausa (T4, sem espaço)')
                elif a != ' ' and b != ' ':
                    reg, conf = ('T4 pausa (colado)', 'CONFORME') if not b.isupper() else ('T3/T4 (maiúscula depois de — colado)', 'REVISAR: nome próprio = pausa T4 (conforme); palavra comum = T3 sem espaço')
                elif a == ' ' and b == ' ': reg, conf = 'T5 inserção explicativa ( — )', 'CONFORME'
                elif a == ' ' and b in ',;:.!?': reg, conf = 'T5 inserção (fechamento " —,")', 'CONFORME'
                else:  # ' —X'
                    reg, conf = ('T2 retomada depois de frase', 'CONFORME') if re.search(r'[.!?…]\s$', pt[:s+0] + ' ')  or re.search(r'[.!?…]$', pt[:s].rstrip()) else ('T5 inserção assimétrica', 'DIVERGENTE: " —X" no meio da frase (inserção pede " — ")')
                rows.append([d, f.stem, e.idx, e.speaker_jp or '(narração)', trecho, m.group(), reg, conf, e.jp, e.pt]); cnt[(d, reg, conf[:10])] += 1
with open(OUT, 'w', encoding='utf-8', newline='') as fo:
    w = csv.writer(fo, delimiter='\t'); w.writerow(['disco','cena','idx','locutor','trecho_PT','marca','regra_norma','situacao','JP','PT_completo']); w.writerows(rows)
for k, v in sorted(cnt.items()): print(k, v)
print('total', len(rows), 'por disco', collections.Counter(r[0] for r in rows))
