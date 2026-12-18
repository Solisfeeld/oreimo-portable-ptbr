#!/usr/bin/env python3
"""E5 (07/12/2026) — aplica às 3 candidatas de lettering CAND3 do os_icon D2 (P03_P02_lettering_os_icon/candidatas_v21_06dez) a mesma
correção de transparentes do E5, para que a escolha N1/N2/N4 do Mike já saia com o P10 resolvido, numa só candidata integrada:
  A = transparentes → branco (cor do JP); B = sangramento (cor dos visíveis vizinhos). Visíveis e alfa idênticos; reencode da A3
idêntico. Grava só na pasta de saída; as CAND3 originais ficam intactas."""
import hashlib
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_transparencias_07dez import sangramento, verificar_a3, metricas  # noqa: E402

AG = Path(__file__).resolve().parents[1]
src = AG / "P03_P02_lettering_os_icon/candidatas_v21_06dez"
out = AG / "E5_TRANSPARENCIAS_07DEZ/lettering_CAND3_com_correcao"
out.mkdir(parents=True, exist_ok=True)
with open(out / "LISTA.tsv", "w", encoding="utf-8") as s:
    s.write("arquivo\torigem\tsha256_origem\tcorrecao\tesc/cla_antes\tesc/cla_depois\tvisiveis_alfa_identicos\treencode_a3_identico\tsha256\n")
    for f in sorted(src.glob("d2_os_icon_CAND3_*.png")):
        P = np.array(Image.open(f).convert("RGBA"))
        _, m0 = metricas(P)
        A = P.copy(); A[P[..., 3] == 0, :3] = 255
        B, _ = sangramento(P)
        for nome, C in (("A_transp_branca", A), ("B_sangramento", B)):
            pb, _, vis_ok, a3_ok = verificar_a3(C, P)
            _, m = metricas(C)
            n = f"{f.stem}__{nome}.png"
            (out / n).write_bytes(pb)
            s.write("\t".join(map(str, [n, f.name, hashlib.sha256(f.read_bytes()).hexdigest(), nome, f"{m0[0]}/{m0[1]}",
                                         f"{m[0]}/{m[1]}", vis_ok, a3_ok, hashlib.sha256(pb).hexdigest()])) + "\n")
            print(n, f"{m0[0]}/{m0[1]} -> {m[0]}/{m[1]}", vis_ok, a3_ok)
