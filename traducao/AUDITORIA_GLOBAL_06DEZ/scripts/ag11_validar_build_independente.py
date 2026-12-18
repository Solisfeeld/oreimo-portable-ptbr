#!/usr/bin/env python3
"""AG11 — validação de BUILD INDEPENDENTE da F14 (06/12/2026), em memória (não grava RES.DAT nem ISO).

Roda o construtor (cópia em <raiz>/ferramentas) sobre as cenas e o envpsp.tsv de <raiz> e compara, cena por cena, o OBJ
resultante com o OBJ das ISOs de referência (F14 e a ISO de teste 22NOV_ap, cujo texto veio da F14); compara também o envpsp.dat.
Modo --base-jp (o do D2). Também mede o que um build a partir das cenas OFICIAIS de hoje produziria (fallback EN/JP por unidade), sem gravar nada.

    python3 ag11_validar_build_independente.py [--raiz build/ag11_a6_ensaio_06dez/raiz]
"""
import argparse
import gzip
import hashlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade"
ISOS = {
    "F14": ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso",
    "22NOV_ap": ROOT / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=str(ROOT / "build/ag11_a6_ensaio_06dez/raiz"))
    ap.add_argument("--saida", default=str(SAI / "VALIDACAO_BUILD_INDEPENDENTE.json"), help="JSON do resultado (não sobrescreve outro)")
    a = ap.parse_args()
    raiz = Path(a.raiz).resolve()
    sys.path.insert(0, str(raiz / "ferramentas"))
    import construir  # noqa: E402  (a cópia da raiz: ROOT dela = raiz)
    import envpsp  # noqa: E402
    import isofs  # noqa: E402
    import oreimo_script as osc  # noqa: E402
    import tradfile  # noqa: E402
    assert Path(construir.__file__).resolve().is_relative_to(raiz), construir.__file__
    # o Disco 2 é construído com --base-jp (FASE14 RELATORIO_FINAL l.26): unidade sem PT fica em JP; envpsp sem fallback EN
    construir.SEM_INGLES = True

    ext = ROOT / "build/extraido"
    rd_jp = osc.ResDat.load(ext / "disco2_jp/RES.DAT")
    names = construir.load_names(disco="2")
    refs = {k: osc.ResDat(isofs.read_file(str(p), "/PSP_GAME/INSDIR/RES.DAT")) for k, p in ISOS.items()}
    env_ref = {k: isofs.read_file(str(p), "/PSP_GAME/USRDIR/envpsp.dat") for k, p in ISOS.items()}

    rel = {"raiz": str(raiz.relative_to(ROOT)), "cenas": {}, "resumo": {}}
    for rotulo, cdir in (("ensaio_A6", raiz / "traducao/disco2/cenas"), ("oficial_hoje", ROOT / "traducao/disco2/cenas")):
        res = {"cenas": 0, "obj_igual": {k: 0 for k in refs}, "obj_diferente": {k: [] for k in refs},
               "unidades_pt": 0, "fallback_en": 0, "fallback_jp": 0, "fallback_jp_lista": []}
        for p in sorted(cdir.glob("*.txt")):
            n = p.stem
            _s, ents = tradfile.parse(p)
            rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                       nome_sem_traducao=set())
            obj = construir.build_scene(rd_jp.obj(n), ents, names, rep)
            res["cenas"] += 1
            for k in ("unidades_pt", "fallback_en", "fallback_jp"):
                res[k] += rep[k]
            if rep["fallback_jp"]:
                res["fallback_jp_lista"].append((n, rep.get("fallback_jp_idx", [])))
            for k, rd in refs.items():
                if obj == rd.obj(n):
                    res["obj_igual"][k] += 1
                else:
                    res["obj_diferente"][k].append(n)
        rel["resumo"][rotulo] = res
    env_bytes, env_rep = envpsp.construir(ext / "disco2_jp/envpsp.dat", ext / "disco2_en/envpsp.dat",
                                          raiz / "traducao/disco2/sistema/envpsp.tsv", fallback_en=False)
    rel["envpsp_ensaio"] = {k: env_bytes == v for k, v in env_ref.items()}
    rel["envpsp_ensaio_rep"] = {k: (v if not isinstance(v, (list, set)) else list(v)[:5]) for k, v in env_rep.items()}
    env_of, _r = envpsp.construir(ext / "disco2_jp/envpsp.dat", ext / "disco2_en/envpsp.dat",
                                  ROOT / "traducao/disco2/sistema/envpsp.tsv", fallback_en=False)
    rel["envpsp_oficial_hoje"] = {k: env_of == v for k, v in env_ref.items()}
    rel["envpsp_oficial_hoje_rep"] = {k: (v if not isinstance(v, (list, set)) else list(v)[:5]) for k, v in _r.items()}
    SAI.mkdir(parents=True, exist_ok=True)
    Path(a.saida).write_text(json.dumps(rel, ensure_ascii=False, indent=1, default=str),
                                                           encoding="utf-8")
    for rot, r in rel["resumo"].items():
        print(rot, {k: (v if not isinstance(v, (list, dict)) else (len(v) if isinstance(v, list) else
                     {kk: (vv if isinstance(vv, int) else len(vv)) for kk, vv in v.items()})) for k, v in r.items()})
    print("envpsp ensaio == ref:", rel["envpsp_ensaio"], "| oficial hoje == ref:", rel["envpsp_oficial_hoje"])


if __name__ == "__main__":
    main()
