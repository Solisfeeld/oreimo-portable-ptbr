#!/usr/bin/env python3
"""Conferência (01/12) das saídas do anel contínuo — SÓ LEITURA. Para cada balão em candidatas/d2/anel_continuo_01dez/ (exceto rascunhos):
escurecidos (critério de auditar_anel_escurecido_01dez) antes/depois; pixels alterados; alterados sobre texto opaco (deve ser 0);
alterados fora da zona "texto fora do balão" (deve ser 0); cores; ciclo PNG→GIM→PNG (deve ser 0 px).
Saída: candidatas/d2/anel_continuo_01dez/conferencia.tsv (recusa sobrescrever). Uso: build/venv/bin/python conferir_anel_continuo_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import anel_continuo_baloes_01dez as K  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402
from scipy import ndimage as ndi  # noqa: E402

folhas = S.folhas(Path("/home/mike/Documentos/Oreimo/build/extraido/disco2_jp/RES.DAT").read_bytes())
dst = K.OUT / "conferencia.tsv"; assert not dst.exists(), dst
L = ["balão\tarquivo\tbase\tescurecidos_antes\tescurecidos_depois\talterados_px\talterados_sobre_texto\talterados_fora_da_zona\tcores\tciclo_gim_px\tresultado"]
for p in sorted(K.OUT.glob("*.png")):
    if "RASCUNHO" in p.name:
        continue
    nome = p.name.split("_v2")[0].split("_anel_01dez")[0]; pb = K.base_de(nome)
    a = np.array(Image.open(pb).convert("RGBA")).astype(int); o = np.array(Image.open(p).convert("RGBA")).astype(int)
    j = np.array(Image.open(Q.jp_de("2", nome)).convert("RGBA")).astype(int)
    jcroma = j[..., :3].max(-1) - j[..., :3].min(-1); jsombra = (jcroma < 24) & (j[..., 3] < 236) & (j[..., 3] > 0)
    fora = ~ndi.binary_fill_holes((j[..., 3] >= 128) & ~jsombra) & ((j[..., 3] < 128) | jsombra)
    T = K.camada_texto(nome); mud = (o != a).any(-1)
    fmt = S.peek_format(S.bruto(folhas[f"image_tukkomi/{nome}.gim"]))
    g, _ = S.encode_to_gim(p.read_bytes(), fmt); d = S.gim_rgba(g); vis = (o[..., 3] > 0) | (d[..., 3] > 0)
    r = [Q.auditar("2", nome, pb)["escurecidos_px"], Q.auditar("2", nome, p)["escurecidos_px"], int(mud.sum()), int((mud & (T[..., 3] == 255)).sum()),
         int((mud & ~fora).sum()), len(np.unique(o.reshape(-1, 4), axis=0)), int(((d != o).any(-1) & vis).sum())]
    ok = r[1] == 0 and r[3] == 0 and r[4] == 0 and r[5] <= 256 and r[6] == 0
    L.append("\t".join(map(str, [nome, p.name, pb] + r + ["OK" if ok else "FALHA"])))
dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
print("\n".join(l.split("\t", 3)[0] + "\t" + l.split("\t", 3)[3] for l in L))
