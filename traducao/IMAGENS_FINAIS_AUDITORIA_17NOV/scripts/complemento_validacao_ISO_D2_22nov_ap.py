#!/usr/bin/env python3
"""Complemento (SÓ LEITURA) da validação da ISO de teste D2 22NOV_ap (04/12): explica o G4 925 → 930 do verificar_recursos_finais (wrapper
D2) e confirma que nenhum script de cena (.obj) mudou em relação à F14 (o C1 do original não chegou a rodar: ele quebra antes, em
OIP_ED.pmf, que só existe no D1). Grava PF/ferramenta_a3/execucoes/04dez_complemento_validacao_ISO_D2_22NOV_ap.json (não sobrescreve).
  build/venv/bin/python complemento_validacao_ISO_D2_22nov_ap.py"""
import json, sys
from collections import Counter
from pathlib import Path
R = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(R / "ferramentas")); sys.path.insert(0, str(R / "testes"))
import isofs  # noqa: E402
import verificar_recursos_finais as VRF  # noqa: E402
ISO = R / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"; F14 = R / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"
EN2 = R / "Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso"
OUT = R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes/04dez_complemento_validacao_ISO_D2_22NOV_ap.json"
assert not OUT.exists()
RES = "/PSP_GAME/INSDIR/RES.DAT"
pi, pf, pe = (VRF.folhas(isofs.read_file(str(x), RES)) for x in (ISO, F14, EN2))
mud = sorted(c for c in pi if pi[c] != pf[c])
ext = Counter(c.rsplit("/", 1)[-1].split(".", 1)[-1] for c in mud)
objs = [c for c in mud if ".obj" in c]
novos_vs_en = sorted(c for c in pi if pi[c] != pe.get(c) and pf[c] == pe.get(c))
voltaram_en = sorted(c for c in pi if pi[c] == pe.get(c) and pf[c] != pe.get(c))
res = dict(folhas_RES_diferentes_da_F14=len(mud), por_extensao=dict(ext), objs_alterados=objs,
           passaram_a_diferir_do_EN=novos_vs_en, deixaram_de_diferir_do_EN=voltaram_en,
           saldo_G4=len(novos_vs_en) - len(voltaram_en), ok=not objs and len(novos_vs_en) - len(voltaram_en) == 5)
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); OUT.chmod(0o444)
print(json.dumps(res, ensure_ascii=False, indent=1))
