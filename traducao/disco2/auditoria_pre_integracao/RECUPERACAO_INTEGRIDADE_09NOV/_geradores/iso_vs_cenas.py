"""Compara, unidade a unidade, o texto emitido no RES.DAT da ISO V4 com as cenas (PT) ou o JP. Só leitura."""
import sys, re, json, collections, io, contextlib
sys.path.insert(0, sys.path[0])
from mapa_exato import mapa_exato, osc, construir, tradfile
from pathlib import Path
ROOT = Path('/home/mike/Documentos/Oreimo')
S = Path(sys.argv[1])
jp = osc.ResDat.load(ROOT / 'build/extraido/disco2_jp/RES.DAT')
v4 = osc.ResDat.load(S / 'iso_v4/RES.DAT')
names = construir.load_names(disco=2)
def norm(t):
    t = t.replace('＿', ' ').replace('¶', ' ').replace('\n', ' ')
    return re.sub(r'\s+', ' ', t).strip()
res = {}; stat = collections.Counter(); falhas = []
for c in v4.scene_names():
    oj, ov = jp.obj(c), v4.obj(c)
    with contextlib.redirect_stdout(io.StringIO()):
        r = mapa_exato(2, c, oj, ov, names)
    if r is None:
        stat['cena_sem_mapa'] += 1; falhas.append(c); continue
    mapa, extras, how = r
    ext = set(extras)
    o = osc.parse_obj(ov)
    arq = ROOT / 'traducao/disco2/cenas' / f'{c}.txt'
    ents = {e.idx: e for e in tradfile.parse(arq)[1]} if arq.exists() else {}
    for idx, e in ents.items():
        k = mapa.get(idx)
        if k is None:
            stat['sem_bloco'] += 1; continue
        parts = [o.blocks[k].text or '']
        kk = k + 1; nc = 0
        while kk in ext:
            parts.append(o.blocks[kk].text or ''); kk += 1; nc += 1
        bodies = [osc.split_speaker(p)[1] for p in parts]
        emit = norm(' '.join(bodies))
        if e.pt:
            exp = norm(e.pt); kind = 'PT'
        else:
            exp = norm(osc.split_speaker(osc.parse_obj(oj).blocks[idx].text or '')[1]); kind = 'JP'
            emit = emit.replace(' ', ''); exp = exp.replace(' ', '')
        ok = emit == exp
        stat[(kind, ok)] += 1
        res[f'{c}@{idx}'] = dict(kind=kind, ok=ok, emit=emit, exp=exp, caixas_extra=nc)
json.dump(dict(res=res, falhas=falhas), open(S / 'rec/iso_vs_cenas.json', 'w'), ensure_ascii=False)
print(stat, falhas[:10])
