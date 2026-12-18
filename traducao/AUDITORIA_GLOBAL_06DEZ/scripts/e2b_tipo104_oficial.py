#!/usr/bin/env python3
"""E2b — correção OFICIAL do extrator para os blocos de tipo 104 (autorizada pelo Mike em 06/12/2026, "COMPLEMENTO — AUTORIZAÇÃO DA
IMPORTAÇÃO TEXTUAL": "quero que as 18 falas dos blocos 104 sejam contempladas na localização, corrigindo a limitação do extrator e
garantindo que futuras construções não deixem essas falas em japonês. Preserve a revisão editorial necessária antes da integração
definitiva dessas novas falas").

Mesmo patch mínimo validado no E2 (e2_extrator_104_experimental.py, RESULTADO_E2.json), agora nas ferramentas oficiais:
  oreimo_script.GAME_TEXT_TYPES += 104; tradfile.TYPE_NAMES[104] = "fala104"; alinhar e construir tratam o 104 como fala (locutor,
  âncora de id, quebra); o construtor RECUSA quebrar um 104 em mais de uma caixa (não insere blocos, não mexe em saltos).
Passos:
  1 backup (recusa sobrescrever) em traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/: as 4 ferramentas,
    traducao/disco2/cenas, alinhamento.csv e nomes_aprendidos.tsv do D2; OBJs D1/D2 montados em memória com as ferramentas ANTIGAS
    (sha por cena) para a comparação.
  2 patch nas ferramentas oficiais; 3 alinhar.py --disco 2 (o D1 não muda: E2/R1 = 0 unidades novas);
  4 as 18 traduções revisadas entram em _AKYO_0000A com ST: rev1 e NT de revisão editorial pendente;
  5 validação: (a) cenas D2: só unidades 104 novas, nenhuma unidade existente muda em nenhum campo; (b) OBJ em memória (--base-jp):
    D1 = ferramentas antigas em todas as cenas; D2 = ferramentas antigas em todas, exceto _AKYO_0000A, onde mudam exatamente os 18
    blocos 104, relidos com nome PT + 「…」 + texto PT; mesmo nº e tipos de bloco; (c) D2 = F14 nas outras 268 cenas.
Não grava RES.DAT nem ISO.
"""
import csv
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import e2_extrator_104_experimental as E2  # noqa: E402

BK = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ"
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/P07_falas_tipo104/integracao_oficial_06dez"
FERR = ["ferramentas/oreimo_script.py", "ferramentas/tradfile.py", "ferramentas/alinhar.py", "ferramentas/construir.py"]
OUTROS_D2 = ["traducao/disco2/alinhamento.csv", "traducao/disco2/nomes_aprendidos.tsv"]
NT = ("P07/E2b 06/12 — fala tipo 104 (nunca extraída até 06/12); tradução nova revisada pelo Claude (PROPOSTA_P07_..._REVISADA_06dez), "
      "integrada ao arquivo de cena por autorização do Mike; NÃO é aprovação editorial: revisão do Mike pendente")
F14_ISO = ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"
REF = {"1": ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "2": F14_ISO}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def objs(raiz_ferr, d):
    """sha do OBJ de cada cena montada em memória com as ferramentas de raiz_ferr sobre as cenas OFICIAIS do disco d"""
    code = f"""
import sys, json, hashlib
sys.path.insert(0, {str(raiz_ferr)!r})
import construir, tradfile, isofs, oreimo_script as osc
from pathlib import Path
construir.SEM_INGLES = True
rd = osc.ResDat.load({str(ROOT / f'build/extraido/disco{d}_jp/RES.DAT')!r})
ref = osc.ResDat(isofs.read_file({str(REF[d])!r}, '/PSP_GAME/INSDIR/RES.DAT'))
names = construir.load_names(disco={d!r})
out = {{}}
for p in sorted(Path({str(ROOT / f'traducao/disco{d}/cenas')!r}).glob('*.txt')):
    rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[], nome_sem_traducao=set())
    ob = construir.build_scene(rd.obj(p.stem), tradfile.parse(p)[1], names, rep)
    out[p.stem] = [hashlib.sha256(ob).hexdigest(), ob == ref.obj(p.stem), rep['fallback_jp']]
    if p.stem == '_AKYO_0000A':
        Path({str(SAI)!r}, 'AKYO_0000A_' + {raiz_ferr.parent.name!r} + '.obj').write_bytes(ob)
print(json.dumps(out))
"""
    p = subprocess.run([str(ROOT / "build/venv/bin/python"), "-c", code], cwd=ROOT, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr[-3000:])
    return json.loads(p.stdout.strip().splitlines()[-1])


def main():
    rel = {}
    SAI.mkdir(parents=True, exist_ok=True)
    # 1 — backup
    if BK.exists():
        raise SystemExit(f"{BK} já existe: não sobrescrevo (a integração já foi feita?)")
    (BK / "ferramentas_antigas/ferramentas").mkdir(parents=True)
    assert "GAME_TEXT_TYPES = (100, 700, 302)" in (ROOT / FERR[0]).read_text(encoding="utf-8"), "ferramentas já alteradas?"
    # cópia COMPLETA das ferramentas antigas (para montar os OBJs de comparação; o backup dos 4 arquivos fica junto)
    shutil.copytree(ROOT / "ferramentas", BK / "ferramentas_antigas/ferramentas",
                    ignore=shutil.ignore_patterns("__pycache__", "ppsspp", "publicacao", "fontes", "*.pgf", "*.ttf", "*.otf"),
                    dirs_exist_ok=True)
    # o construtor lê os nomes em <raiz>/traducao (ROOT = pasta acima de ferramentas/): cópia dos nomes, só para a comparação
    for n in ("traducao/nomes.tsv", "traducao/disco1/nomes.tsv", "traducao/disco2/nomes.tsv"):
        if (ROOT / n).exists():
            (BK / "ferramentas_antigas" / n).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / n, BK / "ferramentas_antigas" / n)
    shutil.copytree(ROOT / "traducao/disco2/cenas", BK / "disco2_cenas")
    for f in OUTROS_D2:
        if (ROOT / f).exists():
            shutil.copy2(ROOT / f, BK / Path(f).name)
    lst = [f"{sha(ROOT / f)}  {f}" for f in FERR + [x for x in OUTROS_D2 if (ROOT / x).exists()]]
    lst += [f"{sha(p)}  {p.relative_to(ROOT)}" for p in sorted((ROOT / "traducao/disco2/cenas").glob("*.txt"))]
    (BK / "SHA256_ANTES.txt").write_text("\n".join(lst) + "\n", encoding="utf-8")
    antigas = BK / "ferramentas_antigas/ferramentas"
    obj_antes = {d: objs(antigas, d) for d in ("1", "2")}
    rel["backup"] = dict(pasta=str(BK.relative_to(ROOT)), arquivos=len(lst))

    # 2 — patch nas ferramentas oficiais
    for arq, subs in E2.PATCHES.items():
        p = ROOT / arq
        s = p.read_text(encoding="utf-8")
        for a, b in subs:
            assert s.count(a) >= 1, (arq, a[:60])
            b = b.replace("E2 experimental: + 104", "tipo 104 = fala (P07; oficial desde 06/12, autorização do Mike)")
            b = b.replace("  # E2 experimental", "  # 104: P07, oficial desde 06/12")
            b = b.replace("'E2: bloco 104", "'bloco 104 (P07)")
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    rel["patch"] = {arq: len(subs) for arq, subs in E2.PATCHES.items()}

    # 3 — realinhar o D2
    r = subprocess.run([sys.executable, str(ROOT / "ferramentas/alinhar.py"), "--disco", "2"], cwd=ROOT, capture_output=True, text=True)
    rel["alinhar_d2"] = dict(rc=r.returncode, fim=(r.stdout + r.stderr).strip().splitlines()[-4:])
    if r.returncode:
        raise SystemExit("alinhar falhou; restaurar do backup " + str(BK) + "\n" + r.stderr[-2000:])

    # 4 — as 18 traduções revisadas
    sys.path.insert(0, str(ROOT / "ferramentas"))
    import tradfile as tf
    prop = list(csv.DictReader(open(E2.PROP, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\"))
    p = ROOT / "traducao/disco2/cenas/_AKYO_0000A.txt"
    s, ents = tf.parse(p)
    por = {e.idx: e for e in ents}
    postos = []
    for pr in prop:
        e = por[int(pr["bloco_jp"])]
        assert e.type == 104 and not e.pt and e.jp == pr["jp"], (pr["bloco_jp"], e.type, e.jp)
        e.pt, e.st, e.nt = pr["pt_revisado_06dez"], "rev1", NT
        postos.append(e.idx)
    p.write_text(tf.render(s, ents), encoding="utf-8")
    rel["traducoes_postas"] = postos

    # 5 — validação
    def ler_cenas(pasta):
        out = {}
        for q in sorted(Path(pasta).glob("*.txt")):
            out[q.stem] = {e.idx: (e.type, e.msg_id, e.speaker_jp, e.jp, tuple(e.en), tuple(e.hb), tuple(e.es), e.pt, e.nt, e.st)
                           for e in tf.parse(q)[1]}
        return out
    novas, mudadas, sumidas = E2.comparar(ler_cenas(BK / "disco2_cenas"), ler_cenas(ROOT / "traducao/disco2/cenas"))
    rel["cenas_d2"] = dict(novas=novas, mudadas=mudadas, sumidas=sumidas,
                           ok=not mudadas and not sumidas and all(t == 104 for _, _, t in novas))
    novas_akyo = sorted(i for c, i, _ in novas if c == "_AKYO_0000A")
    rel["cenas_d2"]["akyo_novas_iguais_as_18"] = novas_akyo == sorted(postos)
    obj_dep = {d: objs(ROOT / "ferramentas", d) for d in ("1", "2")}
    for d in ("1", "2"):
        dif = [c for c in obj_dep[d] if obj_dep[d][c][0] != obj_antes[d][c][0]]
        rel[f"obj_d{d}"] = dict(cenas=len(obj_dep[d]), diferentes_das_ferramentas_antigas=dif,
                                iguais_a_ref=sum(1 for v in obj_dep[d].values() if v[1]),
                                ref=str(REF[d].relative_to(ROOT)),
                                diferentes_da_ref=[c for c, v in obj_dep[d].items() if not v[1]],
                                fallback_jp=sum(v[2] for v in obj_dep[d].values()))
    import oreimo_script as osc
    a = osc.parse_obj((SAI / "AKYO_0000A_ferramentas_antigas.obj").read_bytes())
    b = osc.parse_obj((SAI / "AKYO_0000A_Oreimo.obj").read_bytes())
    mud = [i for i, (x, y) in enumerate(zip(a.blocks, b.blocks)) if x.raw != y.raw]
    rel["AKYO_0000A"] = dict(blocos=(len(a.blocks), len(b.blocks)), tipos_iguais=[x.type for x in a.blocks] == [y.type for y in b.blocks],
                             blocos_mudados=mud, iguais_aos_18=sorted(mud) == sorted(postos), textos=[b.blocks[i].text for i in mud])
    ok = (rel["cenas_d2"]["ok"] and rel["cenas_d2"]["akyo_novas_iguais_as_18"] and not rel["obj_d1"]["diferentes_das_ferramentas_antigas"]
          and rel["obj_d2"]["diferentes_das_ferramentas_antigas"] == ["_AKYO_0000A"] and rel["AKYO_0000A"]["iguais_aos_18"]
          and rel["AKYO_0000A"]["tipos_iguais"] and rel["obj_d2"]["diferentes_da_ref"] == ["_AKYO_0000A"])
    rel["resultado"] = "OK" if ok else "FALHA — restaurar do backup"
    (SAI / "RESULTADO_E2B_OFICIAL.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(rel, ensure_ascii=False, indent=1, default=str)[:6000])
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
