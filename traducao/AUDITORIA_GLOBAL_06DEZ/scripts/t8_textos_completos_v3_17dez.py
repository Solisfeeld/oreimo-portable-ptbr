#!/usr/bin/env python3
"""T-8: gera T8R/TEXTOS_COMPLETOS_58_ALTERACOES.md (somente leitura das tabelas; nada é alterado).
Para cada entrada com alteração: título e todas as páginas em JP, EN (entrada), PT v2 e PT v3, com as justificativas."""
import csv, json, os, sys
csv.field_size_limit(sys.maxsize)
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T8_REVISAO_LINGUISTICA_17DEZ')
def unq(s):
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"': s = s[1:-1].replace('""', '"')
    return s
def br(s): return unq(s).replace('_', ' / ')
mat = json.load(open(os.path.join(R, 'MATERIAL_REVISAO.json'), encoding='utf-8'))
rev = list(csv.DictReader(open(os.path.join(R, 'REVISAO_LINGUISTICA_17DEZ.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
assert len(rev) == 58, len(rev)
porTok = {(int(r['disco']), int(r['token'])): r for r in rev}
ents = [e for e in mat if any((e['disco'], t) in porTok for t in [e['token']] + [p['token'] for p in e['paginas']])]
out = ['# T-8 — textos completos das entradas com alteração (v2 → v3)', '',
       'Gerado por `AG/scripts/t8_textos_completos_v3_17dez.py` a partir de `MATERIAL_REVISAO.json` (JP, EN e PT v2 de cada entrada) e',
       '`REVISAO_LINGUISTICA_17DEZ.tsv` (as 58 alterações, com a justificativa). Nada foi alterado para gerar este documento.', '',
       '* **' + str(len(ents)) + ' entradas, 58 alterações** (D1 27, D2 31). Cada entrada aparece inteira: título e todas as páginas.',
       '* "/" = quebra de linha real (no JP, a do original; no PT, a da página no jogo). "‖" = divisão de páginas do EN.',
       '* O EN é da entrada inteira: as páginas do EN não coincidem com as do JP.',
       '* **ALTERADA** = string revisada na v3 (com justificativa). *sem alteração* = PT v3 idêntico ao PT v2.',
       '* Na página D1 No. 20 (token 2587) só a quebra de linha mudou; o texto é o mesmo.',
       '* Cada alteração indica o seu par ANTES × DEPOIS em `conferencia/` (57 imagens: os dois títulos alterados aparecem na página 1 da entrada).', '']
n = 0; disco = None
for e in ents:
    d = e['disco']
    if d != disco: out += ['', f'## Disco {d}', '']; disco = d
    out += [f'### D{d} No. {e["no"]:02d} — {unq(e["pt"])}', '']
    rt = porTok.get((d, e['token']))
    out += [f'**Título** (token {e["token"]})' + (' — **ALTERADO**' if rt else ' — *sem alteração*'), '',
            f'* **JP:** {br(e["jp"])}', f'* **EN:** {br(e["en"])}', f'* **PT anterior (v2):** {br(e["pt"])}']
    if rt:
        n += 1; assert unq(rt['pt_v2']) == unq(e['pt'])
        out += [f'* **PT revisado (v3):** {br(rt["pt_v3"])}', f'* **Justificativa:** {unq(rt["justificativa"])}',
                f'* **Captura (o título aparece na página 1):** `conferencia/PAR_D{d}_No{e["no"]:02d}_p1.png`']
    out += ['', f'* **EN da entrada inteira:** {" ‖ ".join(br(x) for x in e["en_paginas"])}', '']
    for i, p in enumerate(e['paginas'], 1):
        r = porTok.get((d, p['token']))
        out += [f'**Página {i}** (token {p["token"]})' + (' — **ALTERADA**' if r else ' — *sem alteração*'), '',
                f'* **JP:** {br(p["jp"])}', f'* **PT anterior (v2):** {br(r["pt_v2"]) if r else br(p["pt"])}']
        if r:
            n += 1
            out += [f'* **PT revisado (v3):** {br(r["pt_v3"])}', f'* **Justificativa:** {unq(r["justificativa"])}',
                    f'* **Captura:** `conferencia/PAR_D{d}_No{e["no"]:02d}_p{i}.png`']
        out.append('')
assert n == 58, n
open(os.path.join(R, 'TEXTOS_COMPLETOS_58_ALTERACOES.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('entradas', len(ents), 'alteracoes', n)
