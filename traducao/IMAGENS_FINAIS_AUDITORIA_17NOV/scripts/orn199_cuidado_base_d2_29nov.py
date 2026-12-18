#!/usr/bin/env python3
"""ORN199 D2 (image_main, 'WARNING!' → 'CUIDADO!') — candidata v2 (29/11). O reuso direto do D1 ORN99 foi REJEITADO pelo Mike: o arquivo do D1 foi
requantizado (254 → 134 cores; Δ ≤ 29 em todo o triângulo, alfa da borda incluso) e a linha de vão sob a moldura (linha 38) recebeu verde
(alfa 49–81), fundindo a moldura com a placa do texto → borda aparentando mais grossa.
Base OBRIGATÓRIA = JP do D2 (pixel a pixel). Alterado SÓ o retângulo do texto, linhas 39–47 × colunas 0–47, com o lettering 'CUIDADO!' aprovado do
D1 (mesmas letras, placa verde, contorno e borda clara). Linha 38 (vão) e tudo acima/à direita = JP do D2 intacto."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
JP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
D1 = R / "traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/2026-10-25_1857_saida_3d5c6432.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"
CX = (slice(39, 48), slice(0, 48))
j = np.array(Image.open(JP).convert("RGBA")); p = np.array(Image.open(D1).convert("RGBA"))
assert j.shape == (48, 64, 4) and hashlib.md5(j.tobytes()).hexdigest() == hashlib.md5(np.array(Image.open(R / "build/imagens/jp/image_main__ORN99.gim.png").convert("RGBA")).tobytes()).hexdigest()
n = j.copy(); n[CX] = p[CX]
fora = np.ones(j.shape[:2], bool); fora[CX] = False; assert (n[fora] == j[fora]).all()
assert len({tuple(x) for x in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, "md5", hashlib.md5(b).hexdigest(), "sha256", hashlib.sha256(b).hexdigest(),
                           "| px alterados", int((n != j).any(-1).sum()), "| fora da caixa iguais ao JP:", bool((n[fora] == j[fora]).all()))
