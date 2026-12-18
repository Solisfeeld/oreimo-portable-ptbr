#!/usr/bin/env bash
# Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v11: padronizar borda → "vidas" → número (pedido do Mike: 3 px e 4 px).
# Coordenadas REAIS (captura H21, simulação = jogo): vermelho do círculo começa em x 435 (linhas de "vidas");
# célula do número x 452–467 (fixa no programa); número 7 px → começa no máximo em x 461. Entre 435 e 460: 26 colunas
# = margem + "vidas" + folga. "vidas" (M+ Rounded Medium 10, base 191 — fonte/corpo/altura da v6) com 1 px entre
# TODAS as letras mede no mínimo 21 px (espaçamento −0,65; com 19–20 px as letras se tocam) → margem + folga = 5 px.
# 3 + 4 = 7 px é geometricamente impossível sem encostar letras, reduzir a fonte ou estreitar o número.
# Variantes (todas com "vidas" de 21 px, 1 px entre letras): A = margem 3 / folga 2; B = margem 2 / folga 3;
# C = margem 1 / folga 4. Número: bd_zano v10 (= v9 com 1/2/3 deslocados por inteiro para começar em x 461).
set -euo pipefail
E=/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV; N=$E/RETOMADA_CORRECOES_15NOV; PY=/home/mike/Documentos/Oreimo/build/venv/bin/python
TMP=$N/_intermediarias/hud_d1_v11_tmp; mkdir -p $TMP
for v in "_A 458.875" "_B 457.875" "_C 456.875"; do set -- $v
  $PY $E/scripts/refazer_hud_minijogo.py $TMP --versao v3 --disco 1 --vidas-fim $2 --vidas-base 191 --vidas-corpo 10 --vidas-fonte arred_medio --vidas-espaco -0.65 --vidas-escala 1 2>/dev/null | sed 's/^.*vidas (/   vidas (/'
  mv $TMP/d1_bd_gbg_v3.png $N/recursos/d1_bd_gbg_v11$1.png
done
$PY - <<'PYEOF'
import numpy as np
from PIL import Image
N = "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/"
z = np.array(Image.open(N + "d1_bd_zano_v9.png"))
out = z.copy(); rel = []
for d in range(6):
    c = z[20 * d:20 * d + 20]
    vis = np.where((c[..., 3] >= 102).any(0))[0]            # visível sobre o vermelho (≥ 40 % de branco; ver medidas_hud_d1.py)
    dx = 9 - vis.min()                                      # 1ª coluna visível na coluna 9 da célula = x 461
    tudo = np.where((c[..., 3] > 0).any(0))[0]
    assert tudo.min() + dx >= 0 and tudo.max() + dx <= 15
    novo = np.zeros_like(c); novo[..., :3] = 255
    novo[:, max(0, dx):16 + min(0, dx)] = c[:, max(0, -dx):16 - max(0, dx)]
    out[20 * d:20 * d + 20] = novo
    rel.append(f"{d}:{dx:+d}")
Image.fromarray(out, "RGBA").save(N + "d1_bd_zano_v10.png")
print("   d1_bd_zano_v10.png (desenho da v9; deslocamento inteiro por algarismo):", " ".join(rel))
PYEOF
