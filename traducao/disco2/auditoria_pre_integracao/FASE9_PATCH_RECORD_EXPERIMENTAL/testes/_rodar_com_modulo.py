#!/usr/bin/env python3
"""Roda um teste da suíte existente com o módulo oreimo_script OFICIAL ou com a cópia EXPERIMENTAL injetada em memória
(sys.modules['oreimo_script']); nenhum arquivo do projeto é alterado.  uso: _rodar_com_modulo.py oficial|experimental TESTE.py [args]"""
import importlib.util, runpy, sys
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo")
modo, teste, *args = sys.argv[1:]
sys.path.insert(0, str(ROOT / "ferramentas"))
if modo == "experimental":
    spec = importlib.util.spec_from_file_location("oreimo_script", Path(__file__).resolve().parents[1] / "patch" / "oreimo_script_exp.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["oreimo_script"] = mod
    spec.loader.exec_module(mod)
    assert hasattr(mod, "_remapear_1301")
import oreimo_script
print(f"[módulo oreimo_script: {modo} — {oreimo_script.__file__}]", flush=True)
sys.argv = [teste, *args]
runpy.run_path(teste, run_name="__main__")
