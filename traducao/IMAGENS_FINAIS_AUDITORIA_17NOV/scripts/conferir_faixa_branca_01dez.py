#!/usr/bin/env python3
"""Conferência (01/12) das saídas da faixa branca — SÓ LEITURA. Para cada PNG de candidatas/d2/faixa_branca_01dez/ (exceto rascunhos):
RGB alterado (deve ser 0), α alterado fora de pixels brancos (deve ser 0), letra/anel/sombra intactos (pixels não brancos iguais), cores ≤ 256,
ciclo PNG → GIM P8 → PNG (0 px), faixa refeita sobre a saída (d16 = 0) e anel escurecido (0).
Saída: candidatas/d2/faixa_branca_01dez/conferencia.tsv (recusa sobrescrever). Uso: build/venv/bin/python conferir_faixa_branca_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import faixa_branca_baloes_01dez as K  # noqa: E402
import auditar_faixa_branca_01dez as AF  # noqa: E402
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402

folhas = S.folhas((K.R / "build/extraido/disco2_jp/RES.DAT").read_bytes())
dst = K.OUT / "conferencia.tsv"; assert not dst.exists(), dst
L = ["balão\tarquivo\tbase\talfa_alterado\trgb_alterado\talterado_fora_do_branco\tcores\tciclo_gim\td16_depois\tanel_escurecido\tresultado"]; ok_n = 0; tot = 0
for p in sorted(K.OUT.glob("*.png")):
    if "RASCUNHO" in p.name:
        continue
    nome = p.name.split("_v2")[0].split("_faixa_01dez")[0]
    pb = K.RES / "final/CKUR_0016TB_v1.png" if nome == "CKUR_0016TB" else K.base_de(nome)
    a = np.array(Image.open(pb).convert("RGBA")).astype(int); o = np.array(Image.open(p).convert("RGBA")).astype(int)
    mud = (a != o).any(-1); branco = a[..., :3].min(-1) >= 245
    fmt = S.peek_format(S.bruto(folhas[f"image_tukkomi/{nome}.gim"])); g, _ = S.encode_to_gim(p.read_bytes(), fmt); d = S.gim_rgba(g)
    vis = (o[..., 3] > 0) | (d[..., 3] > 0)
    orig = K.base_de; K.base_de = lambda _n, _p=p: _p
    try:
        _, a2, out2, zona2 = K.corrigir(nome); d16 = AF.medir(a2[..., 3], out2[..., 3], zona2)["d16"]
    finally:
        K.base_de = orig
    r = [int(mud.sum()), int((a[..., :3] != o[..., :3]).any(-1).sum()), int((mud & ~branco).sum()), len(np.unique(o.reshape(-1, 4), axis=0)),
         int(((d != o).any(-1) & vis).sum()), d16, Q.auditar("2", nome, p)["escurecidos_px"]]
    ok = r[1] == 0 and r[2] == 0 and r[3] <= 256 and r[4] == 0 and r[5] == 0 and r[6] == 0; ok_n += ok; tot += 1
    L.append("\t".join(map(str, [nome, p.name, pb] + r + ["OK" if ok else "FALHA"])))
dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
print(f"{ok_n}/{tot} OK"); print("\n".join(l for l in L[1:] if l.endswith("FALHA")))
