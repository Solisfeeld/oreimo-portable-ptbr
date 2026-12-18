import csv, sys, collections, hashlib
from pathlib import Path
csv.field_size_limit(10**9)
H = Path('/home/mike/Documentos/Oreimo/traducao/disco2/humana'); A = H.parent / 'auditoria_pre_integracao'
V = [('2610', H/'TRADUCOES_CONSOLIDADAS_DISCO2_2610.tsv'), ('RECUPERADAS', H/'TRADUCOES_CONSOLIDADAS_DISCO2_2610_RECUPERADAS.tsv'),
     ('FINAL', H/'TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv'), ('REVISAO_FINAL', H/'TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_FINAL.tsv'),
     ('TRABALHO_07NOV', H/'TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv'),
     ('REVISAO_NOVA', A/'REVISAO_FINAL_303_07NOV/TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_NOVA.tsv'),
     ('CLAUDE46', A/'VALIDACAO_CLAUDE46_303/TRADUCOES_2610_COPIA_REVISADA_CLAUDE46.tsv'),
     ('V2', A/'VALIDACAO_CLAUDE46_303/v2/TRADUCOES_2610_COPIA_REVISADA_V2.tsv'),
     ('V3', A/'VALIDACAO_CLAUDE46_303/v3/TRADUCOES_2610_COPIA_REVISADA_V3.tsv'),
     ('V4', A/'VALIDACAO_CLAUDE46_303/v4/TRADUCOES_2610_COPIA_REVISADA_V4.tsv'),
     ('CANDIDATA_PROPOSTA', A/'APROVACAO_EDITORIAL_V4/VALIDACAO_CANDIDATA/TRADUCOES_2610_CANDIDATA_PROPOSTA_FINAL.tsv')]
def load(p):
    raw = p.read_bytes()
    with open(p, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    return rows, raw
D = {}
for n, p in V:
    rows, raw = load(p)
    D[n] = rows
    keys = [(r['cena'], r['idx']) for r in rows]
    print(n, len(rows), len(set(keys)), list(rows[0].keys()) == list(D['2610'][0].keys()) if '2610' in D else '', hashlib.sha256(raw).hexdigest()[:12],
          'linhas_brutas', raw.count(b'\n'))
ref = D['TRABALHO_07NOV']; rk = [(r['cena'], r['idx']) for r in ref]
for n in D:
    k = [(r['cena'], r['idx']) for r in D[n]]
    print(n, 'ordem=TRABALHO', k == rk, end=' | ')
    diffcol = collections.Counter()
    for a, b in zip(D[n], ref):
        for c in ref[0]:
            if c != 'pt-br' and a.get(c) != b.get(c): diffcol[c] += 1
    print('colunas não-PT diferentes de TRABALHO:', dict(diffcol))

# ---------------- diferenças entre versões
import re, json
def keys_of(p, kc=('cena', 'idx'), filt=None):
    with open(p, encoding='utf-8') as f:
        return {(r[kc[0]], str(r[kc[1]])) for r in csv.DictReader(f, delimiter='\t') if (filt is None or filt(r))}
DOC = {
 ('2610', 'RECUPERADAS'): keys_of(H/'RECUPERADAS_224_CODEX_ORIGINAIS.tsv'),
 ('RECUPERADAS', 'FINAL'): keys_of(A/'CONFERENCIA_232.tsv'),
 ('FINAL', 'REVISAO_FINAL'): keys_of(A/'CORRECOES_REVISAO_1122.tsv') | keys_of(A/'REVISAO_FINAL_1122.tsv', filt=lambda r: r['resultado'] == 'ERRO CORRIGIDO'),
 ('REVISAO_FINAL', 'TRABALHO_07NOV'): keys_of(A/'CORRECOES_TRABALHO_07NOV.tsv'),
 ('TRABALHO_07NOV', 'REVISAO_NOVA'): keys_of(A/'REVISAO_FINAL_303_07NOV/CORRECOES_REGISTRO_FORMATO_TRABALHO.tsv'),
 ('TRABALHO_07NOV', 'CLAUDE46'): keys_of(A/'VALIDACAO_CLAUDE46_303/CORRECOES_FINAIS_PROPOSTAS.tsv'),
 ('TRABALHO_07NOV', 'V2'): keys_of(A/'VALIDACAO_CLAUDE46_303/v2/VERIFICACAO_43_CORRECOES.tsv') | keys_of(A/'VALIDACAO_CLAUDE46_303/v2/DUVIDAS_52_RECLASSIFICADAS.tsv'),
 ('V2', 'V3'): keys_of(A/'VALIDACAO_CLAUDE46_303/v3/DIFERENCAS_V2_VS_V3.tsv'),
 ('V3', 'V4'): keys_of(A/'VALIDACAO_CLAUDE46_303/v4/DIFERENCAS_V4_VS_V3.tsv'),
 ('TRABALHO_07NOV', 'V4'): keys_of(A/'VALIDACAO_CLAUDE46_303/v4/DIFERENCAS_V4_VS_TRABALHO.tsv'),
 ('V4', 'CANDIDATA_PROPOSTA'): keys_of(A/'APROVACAO_EDITORIAL_V4/PROPOSTA_FINAL_43/ALTERACOES_V4_PARA_PROPOSTA_FINAL.tsv'),
}
EDGES = [('2610', 'RECUPERADAS'), ('RECUPERADAS', 'FINAL'), ('FINAL', 'REVISAO_FINAL'), ('REVISAO_FINAL', 'TRABALHO_07NOV'),
         ('TRABALHO_07NOV', 'REVISAO_NOVA'), ('TRABALHO_07NOV', 'CLAUDE46'), ('TRABALHO_07NOV', 'V2'), ('V2', 'V3'), ('V3', 'V4'),
         ('TRABALHO_07NOV', 'V4'), ('V4', 'CANDIDATA_PROPOSTA')]
MK = re.compile(r'｛\d+：|｝|＿|¶|[①-⑳]|♪|♥|『|』|《|》|「|」')
def sinais(jp, old, new):
    s = []
    j = re.sub(r'^｛\d+：', '', jp)
    o = re.sub(r'^｛\d+：', '', old); n = re.sub(r'^｛\d+：', '', new)
    if n.startswith('...') and not o.startswith('...') and not j.startswith(('…', '‥', '・')):
        s.append('COMECO_COM_RETICENCIAS_NOVO')
    core = n.strip('. ')
    if len(core) > 8 and core in o and len(n) < len(o) * 0.85:
        s.append('NOVO_E_TRECHO_DO_ANTERIOR')
    if old and len(new) < 0.6 * len(old):
        s.append(f'ENCURTOU_{len(new)}/{len(old)}')
    a = collections.Counter(MK.findall(old)); b = collections.Counter(MK.findall(new))
    if old and a != b:
        s.append('MARCADORES ' + str(dict(a - b)) + '→' + str(dict(b - a)))
    return s
occ = []
for a, b in EDGES:
    n_d = n_doc = 0
    for ra, rb in zip(D[a], D[b]):
        if ra['pt-br'] != rb['pt-br']:
            k = (ra['cena'], ra['idx']); n_d += 1
            doc = k in DOC.get((a, b), set()); n_doc += doc
            occ.append(dict(de=a, para=b, cena=k[0], idx=k[1], documentada=doc, sinais=sinais(ra['jp'], ra['pt-br'], rb['pt-br']),
                            jp=ra['jp'], antes=ra['pt-br'], depois=rb['pt-br']))
    print(f'{a}→{b}: {n_d} diferenças, {n_doc} documentadas')
json.dump(occ, open(Path(sys.argv[0]).parent / 'ocorrencias_versoes.json', 'w'), ensure_ascii=False)
for o in occ:
    if (o['sinais'] or not o['documentada']) and o['antes']:
        print(o['de'], '→', o['para'], o['cena'], o['idx'], 'doc' if o['documentada'] else 'NÃO-DOC', o['sinais'], '|', o['antes'][:60], '=>', o['depois'][:60])

# ---------------- verificações absolutas por versão (PT × JP)
CIRC = re.compile(r'[①-⑳]'); ESC = re.compile(r'｛\d+：'); JPCH = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff]')
absol = collections.defaultdict(list)
for n in D:
    for r in D[n]:
        jp, pt = r['jp'], r['pt-br']; k = (r['cena'], r['idx'])
        if not pt.strip(): absol[(n, 'PT_VAZIO')].append(k)
        if re.sub(r'^｛\d+：', '', pt).startswith('...') and not re.sub(r'^｛\d+：', '', jp).startswith(('…', '‥', '・')): absol[(n, 'COMECA_COM_..._SEM_BASE_NO_JP')].append(k)
        if len(CIRC.findall(jp)) != len(CIRC.findall(pt)): absol[(n, 'MARCADOR_CIRCULADO_DIFERE_DO_JP')].append(k)
        if bool(ESC.findall(jp)) != bool(ESC.findall(pt)): absol[(n, 'CODIGO_ESCALA_PRESENCA_DIFERE_DO_JP')].append(k)
        if pt.count('｛') != pt.count('｝'): absol[(n, 'CODIGO_ESCALA_DESBALANCEADO')].append(k)
        if JPCH.search(re.sub(r'（[^）]*）|[「」『』《》]', '', pt)): absol[(n, 'PT_COM_CARACTERE_JAPONES')].append(k)
json.dump({f'{a}|{b}': v for (a, b), v in absol.items()}, open('absolutas.json', 'w'), ensure_ascii=False)
for (n, t), v in sorted(absol.items(), key=lambda x: (x[0][1], x[0][0])):
    print(t, n, len(v), v[:6])
