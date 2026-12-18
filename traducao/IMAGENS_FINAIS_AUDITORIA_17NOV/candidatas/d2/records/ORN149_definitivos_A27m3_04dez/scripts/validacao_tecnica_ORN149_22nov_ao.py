#!/usr/bin/env python3
"""VALIDACAO_TECNICA.tsv — acrescenta (não reescreve) as 3 linhas do ORN149 definitivo (manifesto 22NOV_ao, 03/12), com as MESMAS métricas
de validar_candidatas.py (tamanho = JP, alfa, cores ≤ 256, ciclo GIM no formato da textura JP, px ≠ base, px alterados isolados, px verdes,
md5, sha256). Base = JP (como na linha antiga "ARTE DO MIKE", que não tem base própria). As linhas antigas (43–45) ficam como estão.
Não roda validar_candidatas.py (ele regrava a tabela inteira). Backup: IF/_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ao.tsv (0444).
  build/venv/bin/python validacao_tecnica_ORN149_22nov_ao.py"""
import hashlib, shutil, sys
from pathlib import Path
from types import SimpleNamespace
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import imagens_pt  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402

J2 = ROOT / "build/imagens/disco2/jp"; CONS = OUT / "candidatas/d2/records/ORN149_definitivos_J_03dez"
T = OUT / "VALIDACAO_TECNICA.tsv"; BK = OUT / "_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ao.tsv"
ITENS = [("image_ornament/ORN149.gim", CONS / "ORN149_ornament.png", J2 / "image_ornament__ORN149.gim.png", "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"),
         ("image_main/ORN149.gim", CONS / "ORN149_main.png", J2 / "image_main__ORN149.gim.png", "b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739"),
         ("CUT_ORN149.gim", CONS / "CUT_ORN149.png", J2 / "image_cutin__CUT_ORN149.gim.png", "9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a")]
assert not BK.exists(); BK.parent.mkdir(exist_ok=True); shutil.copy2(T, BK); BK.chmod(0o444)
res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(); fmt = imagens_pt._formatos(res, {k for k, *_ in ITENS})
linhas = []
for chave, arq, jp, sha_esp in ITENS:
    b = arq.read_bytes(); md5 = hashlib.md5(b).hexdigest(); sha = hashlib.sha256(b).hexdigest(); assert sha == sha_esp, arq
    a = np.array(Image.open(arq).convert("RGBA")); j = np.array(Image.open(jp).convert("RGBA")); tam_ok = a.shape == j.shape
    cores = len(np.unique(a.reshape(-1, 4), axis=0)); f = fmt[chave]
    gim, aviso = encode_to_gim(b, f)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA"))
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
    ciclo = str(int((vis(dd) != vis(a)).any(2).sum())) + (" (aviso de quantização)" if aviso else "")
    mud = (a.astype(int) != j.astype(int)).any(-1)
    viz = cv2.filter2D(mud.astype(np.float32), -1, np.ones((3, 3), np.float32)) - mud
    isolados = int((mud & (viz < 0.5) & (a[..., 3] > 0)).sum())
    g = lambda x: int(((x[..., 1] > x[..., 0] + 25) & (x[..., 1] > x[..., 2] + 25) & (x[..., 3] > 60)).sum())
    ok = tam_ok and cores <= 256 and ciclo.split(" ")[0] == "0"
    linhas.append(["2", chave, str(arq.relative_to(OUT)), "ORN149 definitivo (Mike 03/12; manifesto 22NOV_ao)", "matriz J (base de comparação: JP)",
                   f"{a.shape[1]}×{a.shape[0]}", "sim" if tam_ok else "NÃO", f"{a[..., 3].min()}–{a[..., 3].max()}", str(cores), str(f), ciclo,
                   str(int(mud.sum())), str(isolados), f"{g(a.astype(int))} (base {g(j.astype(int))})", md5, sha, "OK" if ok else "VER"])
T.write_text(T.read_text(encoding="utf-8").rstrip("\n") + "\n" + "\n".join("\t".join(l) for l in linhas) + "\n", encoding="utf-8")
for l in linhas: print(" | ".join(l[1:2] + l[5:14] + [l[16]]))
