#!/usr/bin/env python3
"""E2 — extrator EXPERIMENTAL com o tipo de bloco 104 (06/12/2026). Nada oficial é alterado.

Monta duas raízes isoladas em build/e2_extrator_104/ (cópias de ferramentas/ e de traducao/disco{1,2}/cenas, mais nomes.tsv e
Hanabi_textos.csv; build/extraido por link simbólico, só leitura):
  base  = ferramentas oficiais sem mudança
  t104  = as mesmas + patch mínimo: GAME_TEXT_TYPES inclui 104; o 104 é tratado como fala (locutor, âncora de id, quebra);
          tradfile conhece o nome "fala104"; o construtor RECUSA quebrar um 104 em mais de uma caixa (não insere blocos)
Roda alinhar.py (D1 e D2) nas duas raízes e compara:
  R1 cenas base × t104: só podem diferir por unidades 104 NOVAS (nenhuma unidade existente muda em nenhum campo)
  R2 cenas base × oficial: deriva do alinhador desde a última execução (informativo; não é efeito do patch)
Depois põe as 18 traduções REVISADAS (PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv) só na raiz t104 e monta os OBJs em memória
(modo --base-jp) nas duas raízes:
  R3 todas as cenas dos 2 discos: OBJ t104 == OBJ base, exceto _AKYO_0000A
  R4 _AKYO_0000A: mesmos tipos e nº de blocos; só os 18 blocos 104 mudam; cada um relido = nome PT + 「…」 + texto PT
  R5 OBJ base == OBJ da ISO de referência (D2: 22NOV_ap; D1: entrega) nas cenas em que a fonte oficial é completa
Saída: AG/P07_falas_tipo104/extrator_experimental/RESULTADO_E2.json
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "build/e2_extrator_104"
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/extrator_experimental"
PROP = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv"

PATCHES = {
    "ferramentas/oreimo_script.py": [
        ("GAME_TEXT_TYPES = (100, 700, 302)", "GAME_TEXT_TYPES = (100, 700, 302, 104)  # E2 experimental: + 104"),
    ],
    "ferramentas/tradfile.py": [
        ('TYPE_NAMES = {100: "fala", 700: "titulo", 302: "aviso"}',
         'TYPE_NAMES = {100: "fala", 700: "titulo", 302: "aviso", 104: "fala104"}  # E2 experimental'),
    ],
    "ferramentas/alinhar.py": [
        ('spk, body = osc.split_speaker(b.text) if b.type == 100 else (None, b.text)',
         'spk, body = osc.split_speaker(b.text) if b.type in (100, 104) else (None, b.text)'),
        ('if b["type"] != 100:\n            return ("t", b["type"])', 'if b["type"] not in (100, 104):\n            return ("t", b["type"])'),
        ('if b["type"] == 100 and b["id"] != osc.NO_MSG_ID', 'if b["type"] in (100, 104) and b["id"] != osc.NO_MSG_ID'),
        ('E[e]["type"] != 100', 'E[e]["type"] not in (100, 104)'),
        # (o eid de main() já é coberto pela regra anterior: mesmo trecho)
        ('if b["type"] == 100 and b["id"] in eid:', 'if b["type"] in (100, 104) and b["id"] in eid:'),
    ],
    "ferramentas/construir.py": [
        ("spk_jp, _body = osc.split_speaker(b.text) if b.type == 100 else (None, b.text)",
         "spk_jp, _body = osc.split_speaker(b.text) if b.type in (100, 104) else (None, b.text)"),
        ("        if b.type != 100:\n            b.text = body\n            continue",
         "        if b.type not in (100, 104):\n            b.text = body\n            continue"),
        ("        b.text = texts[0]\n",
         "        if b.type == 104 and len(texts) > 1:\n"
         "            raise ValueError(f'E2: bloco 104 #{i} não cabe em 1 caixa ({len(texts)})')\n"
         "        b.text = texts[0]\n"),
    ],
}


def montar(nome, patch):
    r = BASE / nome
    if r.exists():
        shutil.rmtree(r)
    r.mkdir(parents=True)
    shutil.copytree(ROOT / "ferramentas", r / "ferramentas", ignore=shutil.ignore_patterns("__pycache__", "ppsspp", "publicacao"))
    for d in ("1", "2"):
        shutil.copytree(ROOT / f"traducao/disco{d}/cenas", r / f"traducao/disco{d}/cenas")
        for extra in ("nomes.tsv",):
            if (ROOT / f"traducao/disco{d}/{extra}").exists():
                shutil.copy2(ROOT / f"traducao/disco{d}/{extra}", r / f"traducao/disco{d}/{extra}")
        shutil.copytree(ROOT / f"traducao/disco{d}/sistema", r / f"traducao/disco{d}/sistema")
    shutil.copy2(ROOT / "traducao/nomes.tsv", r / "traducao/nomes.tsv")
    shutil.copy2(ROOT / "Hanabi_textos.csv", r / "Hanabi_textos.csv")
    (r / "build").mkdir()
    (r / "build/extraido").symlink_to(ROOT / "build/extraido")
    if patch:
        for arq, subs in PATCHES.items():
            p = r / arq
            s = p.read_text(encoding="utf-8")
            for a, b in subs:
                n = s.count(a)
                assert n >= 1, (arq, a[:60])
                s = s.replace(a, b)
            p.write_text(s, encoding="utf-8")
    return r


def rodar(r, *args):
    p = subprocess.run([sys.executable, *map(str, args)], cwd=r, capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr)[-1500:]


def carregar(r, d):
    sys.path.insert(0, str(r / "ferramentas"))
    import importlib
    tf = importlib.import_module("tradfile")
    out = {}
    for p in sorted((r / f"traducao/disco{d}/cenas").glob("*.txt")):
        _s, ents = tf.parse(p)
        out[p.stem] = {e.idx: (e.type, e.msg_id, e.speaker_jp, e.jp, tuple(e.en), tuple(e.hb), tuple(e.es), e.pt, e.nt, e.st)
                       for e in ents}
    sys.path.pop(0)
    for m in ("tradfile", "oreimo_script", "construir", "envpsp", "quebra"):
        sys.modules.pop(m, None)
    return out


def comparar(a, b):
    novas, mudadas, sumidas = [], [], []
    for c in sorted(set(a) | set(b)):
        ua, ub = a.get(c, {}), b.get(c, {})
        for i in sorted(set(ua) | set(ub)):
            if i not in ua:
                novas.append((c, i, ub[i][0]))
            elif i not in ub:
                sumidas.append((c, i))
            elif ua[i] != ub[i]:
                campos = ["tipo", "msg_id", "locutor", "jp", "en", "hb", "es", "pt", "nt", "st"]
                mudadas.append((c, i, [campos[k] for k in range(10) if ua[i][k] != ub[i][k]]))
    return novas, mudadas, sumidas


def build_objs(r, d, ref_iso):
    code = f"""
import sys, json, hashlib
sys.path.insert(0, {str(r / 'ferramentas')!r})
import construir, tradfile, isofs, oreimo_script as osc
from pathlib import Path
construir.SEM_INGLES = True
rd = osc.ResDat.load({str(ROOT / f'build/extraido/disco{d}_jp/RES.DAT')!r})
ref = osc.ResDat(isofs.read_file({str(ref_iso)!r}, '/PSP_GAME/INSDIR/RES.DAT'))
names = construir.load_names(disco={d!r})
out = {{}}
for p in sorted(Path({str(r / f'traducao/disco{d}/cenas')!r}).glob('*.txt')):
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    ob = construir.build_scene(rd.obj(p.stem), tradfile.parse(p)[1], names, rep)
    out[p.stem] = [hashlib.sha256(ob).hexdigest(), ob == ref.obj(p.stem), rep['fallback_jp']]
    if p.stem == '_AKYO_0000A':
        Path({str(BASE / f'{r.name}_AKYO_0000A.obj')!r}).write_bytes(ob)
print(json.dumps(out))
"""
    p = subprocess.run([str(ROOT / "build/venv/bin/python"), "-c", code], cwd=r, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def main():
    import csv
    rel = {}
    rb, rt = montar("base", False), montar("t104", True)
    for d in ("1", "2"):
        for r in (rb, rt):
            rc, out = rodar(r, r / "ferramentas/alinhar.py", "--disco", d)
            rel[f"alinhar_{r.name}_d{d}"] = dict(rc=rc, fim=out.strip().splitlines()[-3:])
            if rc:
                raise SystemExit(f"alinhar falhou em {r.name} d{d}:\n{out}")
        cb, ct = carregar(rb, d), carregar(rt, d)
        of = {}
        for p in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt")):
            of[p.stem] = None
        co = carregar(ROOT, d)
        n1, m1, s1 = comparar(cb, ct)
        n2, m2, s2 = comparar(co, cb)
        rel[f"R1_d{d}_base_x_t104"] = dict(unidades_novas=len(n1), novas=n1[:40], mudadas=m1[:20], n_mudadas=len(m1), sumidas=s1)
        rel[f"R2_d{d}_oficial_x_base"] = dict(novas=len(n2), n_mudadas=len(m2), mudadas_exemplos=m2[:15], sumidas=s2[:10])
    # 18 traduções revisadas -> só na raiz t104
    sys.path.insert(0, str(rt / "ferramentas"))
    import tradfile as tf
    prop = list(csv.DictReader(open(PROP, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\"))
    p = rt / "traducao/disco2/cenas/_AKYO_0000A.txt"
    s, ents = tf.parse(p)
    por = {e.idx: e for e in ents}
    postos = []
    for r in prop:
        e = por[int(r["bloco_jp"])]
        assert e.type == 104 and not e.pt and e.jp == r["jp"], (r["bloco_jp"], e.type, e.jp)
        e.pt = r["pt_revisado_06dez"]
        e.st = "rev1"
        e.nt = "E2 EXPERIMENTAL 06/12: fala tipo 104 nunca extraída (P07); tradução PROPOSTA, NÃO aprovada"
        postos.append(e.idx)
    p.write_text(tf.render(s, ents), encoding="utf-8")
    sys.path.pop(0)
    for m in ("tradfile",):
        sys.modules.pop(m, None)
    rel["traducoes_postas_t104"] = postos
    refs = {"1": ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "2": ROOT / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"}
    for d in ("1", "2"):
        ob, ot = build_objs(rb, d, refs[d]), build_objs(rt, d, refs[d])
        dif = [c for c in ob if ob[c][0] != ot[c][0]]
        rel[f"R3_d{d}_obj_t104_diferente_da_base"] = dif
        rel[f"R5_d{d}_obj_base_igual_ref"] = dict(iguais=sum(1 for v in ob.values() if v[1]), total=len(ob),
                                                 diferentes=[c for c, v in ob.items() if not v[1]][:30],
                                                 fallback_jp_base=sum(v[2] for v in ob.values()),
                                                 fallback_jp_t104=sum(v[2] for v in ot.values()))
    # R4: _AKYO_0000A bloco a bloco
    sys.path.insert(0, str(ROOT / "ferramentas"))
    import oreimo_script as osc
    a = osc.parse_obj((BASE / "base_AKYO_0000A.obj").read_bytes())
    b = osc.parse_obj((BASE / "t104_AKYO_0000A.obj").read_bytes())
    tipos_iguais = [x.type for x in a.blocks] == [y.type for y in b.blocks]
    mud = [i for i, (x, y) in enumerate(zip(a.blocks, b.blocks)) if x.raw != y.raw]
    rel["R4_AKYO_0000A"] = dict(blocos_base=len(a.blocks), blocos_t104=len(b.blocks), tipos_iguais=tipos_iguais,
                                blocos_mudados=mud, iguais_aos_18=sorted(mud) == sorted(postos),
                                textos=[b.blocks[i].text for i in mud])
    SAI.mkdir(parents=True, exist_ok=True)
    (SAI / "RESULTADO_E2.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for k, v in rel.items():
        print(k, json.dumps(v, ensure_ascii=False, default=str)[:400])


if __name__ == "__main__":
    main()
