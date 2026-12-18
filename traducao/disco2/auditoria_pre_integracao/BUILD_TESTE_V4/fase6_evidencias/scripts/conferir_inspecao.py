"""Confere que uma ISO de inspeção mostra exatamente o OBJ que está na ISO V4 (somente leitura).
Uso: python3 conferir_inspecao.py <iso_inspecao> <CENA>
A inspeção põe o OBJ de CENA no lugar de _AKYO_0000A; os blocos de texto têm de ser idênticos aos da V4."""
import sys
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs
from oreimo_script import ResDat, parse_obj

V4 = ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"
insp, cena = sys.argv[1], sys.argv[2]
rv = ResDat(isofs.read_file(str(V4), "/PSP_GAME/INSDIR/RES.DAT"))
ri = ResDat(isofs.read_file(insp, "/PSP_GAME/INSDIR/RES.DAT"))
ov, oi = parse_obj(rv.obj(cena)), parse_obj(ri.obj("_AKYO_0000A"))
tv = [b.text for b in ov.blocks if b.type == 100]
ti = [b.text for b in oi.blocks if b.type == 100]
print(f"{cena}: V4 {len(ov.blocks)} blocos / inspeção {len(oi.blocks)} blocos; falas V4 {len(tv)} / inspeção {len(ti)}")
print("TEXTO IDÊNTICO À V4" if tv == ti else "!!! TEXTO DIFERENTE DA V4 — a inspeção não vale como evidência da V4")
