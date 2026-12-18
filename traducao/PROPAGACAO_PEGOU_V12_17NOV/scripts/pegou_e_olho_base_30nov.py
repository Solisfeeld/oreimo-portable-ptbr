#!/usr/bin/env python3
"""ETAPA DEFINITIVA da cadeia do 'Pegou!' (30/11, aprovada pelo Mike a partir do CUT_ORN123): base simétrica do olho do 'e'.
Cadeia completa: polida → 'e' +1 px (pegou_e_largo_30nov) → montagem → miolo do 'u' (pegou_u_miolo_30nov) → olho do 'e' (pegou_e_olho_30nov) → topo simétrico
(pegou_e_olho_simetrico_30nov) → **base simétrica (este script)**.
Regra: no miolo do olho (pixels listados pela etapa pegou_e_olho_30nov para a textura), na linha de BAIXO o pixel esquerdo recebe o RGBA do pixel direito DA MESMA
TEXTURA (cor, transparência e fundo de cada cut-in; nada é copiado entre texturas). Só esse pixel muda, e só se for diferente. Os demais arquivos são copiados byte a byte.
Uso: pegou_e_olho_base_30nov.py SAIDA DISCO MEDIDAS_E_OLHO.json K=PNG [K=PNG …]  → SAIDA/D{n}/CUT_ORNk.png (0444) + SAIDA/medidas_base_d{n}.json (acrescenta)"""
import hashlib, json, shutil, sys
from pathlib import Path

import numpy as np
from PIL import Image


def main():
    sai, d, medp = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); med = json.loads(medp.read_text())
    out = sai / f"D{d}"; out.mkdir(parents=True, exist_ok=True)
    jm = sai / f"medidas_base_d{d}.json"; reg = json.loads(jm.read_text()) if jm.exists() else {}
    for arg in sys.argv[4:]:
        k, png = arg.split("=", 1); png = Path(png); k = str(int(k))
        px = med[k]["pixels"]; yb = max(y for y, x in px); xl, xr = sorted(x for y, x in px if y == yb); assert xr == xl + 1
        a = np.array(Image.open(png).convert("RGBA")); arq = out / f"CUT_ORN{int(k):02d}.png"; assert not arq.exists(), arq
        antes = a[yb, xl].tolist()
        if (a[yb, xl] != a[yb, xr]).any():
            b = a.copy(); b[yb, xl] = a[yb, xr]; mud = (b != a).any(-1); assert mud.sum() == 1 and len(np.unique(b.reshape(-1, 4), axis=0)) <= 256
            Image.fromarray(b, "RGBA").save(arq); estado = "corrigido"
        else:
            shutil.copyfile(png, arq); estado = "já simétrico (cópia byte a byte)"
        arq.chmod(0o444)
        reg[k] = dict(origem=str(png), pixel=[xl, yb], referencia=[xr, yb], antes=antes, depois=np.array(Image.open(arq).convert("RGBA"))[yb, xl].tolist(),
                      estado=estado, md5=hashlib.md5(arq.read_bytes()).hexdigest())
        print(d, k, estado)
    jm.write_text(json.dumps(reg, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
