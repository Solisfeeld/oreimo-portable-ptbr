#!/usr/bin/env python3
"""CUT_ORN123 (D2) — retoque pontual do olho do 'e' (30/11, pedido do Mike): o miolo 2×3 (colunas 39–40, linhas 98–100) era simétrico em cima e no meio, mas na
linha de baixo o pixel esquerdo (39,100) estava no tom de borda (210,209,209, α243) e o direito (40,100) no tom de sombra (162,135,158, α251). Só (39,100) passa a ter
EXATAMENTE o RGBA de (40,100) (cor já presente na paleta). Nada mais muda. Base = arquivo do manifesto 22NOV_o. Uso: retoque_cut_orn123_olho_30nov.py SAIDA_DIR"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

R = Path("/home/mike/Documentos/Oreimo")
BASE = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/u_miolo/e_olho/simetrico/final/D2/CUT_ORN123.png"


def main():
    sai = Path(sys.argv[1]); a = np.array(Image.open(BASE).convert("RGBA"))
    assert hashlib.md5(BASE.read_bytes()).hexdigest() == "97e3a7214dc42cbfff2ee1f9b0b6a1e5"
    antes = a[100, 39].tolist(); a[100, 39] = a[100, 40]
    b = np.array(Image.open(BASE).convert("RGBA")); mud = (a != b).any(-1); assert mud.sum() == 1 and len(np.unique(a.reshape(-1, 4), axis=0)) <= 256
    q = sai / "CUT_ORN123.png"; assert not q.exists(); Image.fromarray(a, "RGBA").save(q); q.chmod(0o444)
    med = dict(pixel=[39, 100], antes=antes, depois=a[100, 39].tolist(), referencia_direita=[40, 100], px_mudados=int(mud.sum()),
               md5=hashlib.md5(q.read_bytes()).hexdigest(), base=str(BASE.relative_to(R)))
    j = sai / "medidas.json"; j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444); print(med)


if __name__ == "__main__":
    main()
