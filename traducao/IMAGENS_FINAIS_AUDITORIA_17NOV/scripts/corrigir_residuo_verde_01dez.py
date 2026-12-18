#!/usr/bin/env python3
"""Correção (01/12, pedido do Mike) do resíduo VERDE da conversão verde → laranja em balões EXISTENTES do D2 — a mesma etapa 7 da cadeia final
(residuo_verde_baloes_01dez.aplicar): pixel com G − R ≥ 3 e G − B ≥ 12 onde o JP não tem verde (o ponto verde original junto ao □ é preservado)
→ (a) arte intocada pelo tukkomi: cor do JP; (b) isolado no branco: branco vizinho; (c) demais: curva laranja da etapa 3. Nada mais muda.
Referências: saída do tukkomi sem P8 (faixa_branca_baloes_01dez.inter_de) e o JP.
Uso: build/venv/bin/python corrigir_residuo_verde_01dez.py NOME BASE.png SAÍDA.png   (saída 0444; recusa sobrescrever)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faixa_branca_baloes_01dez as K  # noqa: E402
import residuo_verde_baloes_01dez as RV  # noqa: E402
import auditar_residuo_verde_01dez as V  # noqa: E402
import corrigir_anel_baloes_d2 as AN  # noqa: E402

nome, src, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
a = np.array(Image.open(src).convert("RGBA")); jp = np.array(Image.open(K.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"))
inter = np.array(Image.open(K.inter_de(nome)).convert("RGBA"))
antes = V.residuos(a, jp)[0]
import fundo_bordas_baloes_01dez as F  # noqa: E402
limpo = np.array(K.BR.tukkomi.limpar(K.BR.tukkomi.png_jp(nome))[0])
o, n = RV.aplicar(a, inter, jp, AN.curva(), F.area_texto(nome)[0], limpo)
mud = (o != a).any(-1)
assert not (mud & ~antes).any(), "alterou pixel fora do resíduo"
dst.parent.mkdir(parents=True, exist_ok=True); assert not dst.exists(), dst
Image.fromarray(o, "RGBA").save(dst); dst.chmod(0o444)
print(nome, "resíduo", int(antes.sum()), "| alterados", int(mud.sum()), "| restam", int(V.residuos(o, jp)[0].sum()), "| cores", len(np.unique(o.reshape(-1, 4), axis=0)))
