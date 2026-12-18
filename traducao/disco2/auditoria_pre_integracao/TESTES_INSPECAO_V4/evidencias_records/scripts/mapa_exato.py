"""Mapa EXATO bloco JP -> bloco emitido, obtido do próprio construtor (somente leitura, tudo em memória).

Roda construir.build_scene sobre o OBJ JP e o arquivo de cena atual, captura a lista de blocos (orig_index) que
vai para osc.build_obj e confere que o OBJ resultante é byte a byte o OBJ emitido (ISO). Se não for idêntico,
o mapa NÃO é usado (retorna None) — o arquivo de cena mudou desde a ISO ou a configuração do build difere.
"""
import sys
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
import construir
import oreimo_script as osc
import tradfile

_capt = {}
_orig_build = osc.build_obj


def _captura(o):
    _capt["blocos"] = list(o.blocks)
    return _orig_build(o)


def mapa_exato(disco, cena, obj_jp, obj_emitido, names=None):
    names = names or construir.load_names(disco=disco)
    arq = ROOT / "traducao" / f"disco{disco}" / "cenas" / f"{cena}.txt"
    if not arq.exists():
        return None if obj_jp != obj_emitido else ({i: i for i in range(len(osc.parse_obj(obj_jp).blocks) + 1)}, [], "sem arquivo de cena; OBJ = JP")
    _s, entries = tradfile.parse(arq)
    for sem_ingles in (True, False):
        construir.SEM_INGLES = sem_ingles
        rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                   nome_sem_traducao=set())
        osc.build_obj = _captura
        construir.osc.build_obj = _captura
        try:
            out = construir.build_scene(obj_jp, entries, names, rep)
        finally:
            osc.build_obj = _orig_build
            construir.osc.build_obj = _orig_build
        if out == obj_emitido:
            blocos = _capt["blocos"]
            mapa = {b.orig_index: k for k, b in enumerate(blocos) if b.orig_index is not None}
            mapa[len(osc.parse_obj(obj_jp).blocks)] = len(blocos)
            extras = [k for k, b in enumerate(blocos) if b.orig_index is None]
            return mapa, extras, f"idêntico (SEM_INGLES={sem_ingles})"
    return None
