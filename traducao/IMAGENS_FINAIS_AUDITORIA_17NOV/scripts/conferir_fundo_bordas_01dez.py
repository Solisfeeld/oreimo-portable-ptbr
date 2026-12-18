#!/usr/bin/env python3
"""Conferência (01/12) das saídas do fio branco no miolo — SÓ LEITURA. Para cada PNG de candidatas/d2/fundo_bordas_01dez/:
RGB alterado (0), alterados fora de pixels brancos (0), alterados na área do lettering (0), fios restantes (0), degraus novos entre linhas
vizinhas fora do lettering (0), cores ≤ 256, ciclo GIM P8 (0), faixa branca (d16 = 0) e anel escurecido (0) preservados.
Saída: candidatas/d2/fundo_bordas_01dez/conferencia.tsv (recusa sobrescrever). Uso: build/venv/bin/python conferir_fundo_bordas_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import fundo_bordas_baloes_01dez as F  # noqa: E402
import faixa_branca_baloes_01dez as K  # noqa: E402
import auditar_faixa_branca_01dez as AF  # noqa: E402
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402

fo = S.folhas((F.R / "build/extraido/disco2_jp/RES.DAT").read_bytes())
dst = F.OUT / "conferencia.tsv"; assert not dst.exists(), dst
L = ["balão\tarquivo\tbase\talterados\trgb\tfora_do_branco\tno_lettering\tfios_restantes\tdegraus_novos\tcores\tciclo_gim\tfaixa_d16\tanel_escurecido\tresultado"]; ok_n = tot = 0
for p in sorted(F.OUT.glob("*.png")):
    nome = p.name.split("_v3")[0].split("_fundo_01dez")[0]; pb = F.base_de(nome)
    a = np.array(Image.open(pb).convert("RGBA")).astype(int); o = np.array(Image.open(p).convert("RGBA")).astype(int)
    j = np.array(Image.open(F.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")).astype(int)
    texto, orig = F.area_texto(nome); mud = (a != o).any(-1); branco = a[..., :3].min(-1) >= 245
    def degraus(x):
        al = x[..., 3]; m = np.zeros(al.shape, bool)
        m[1:-1] = ((al[1:-1] - np.maximum(al[:-2], al[2:]) >= 8) | (np.minimum(al[:-2], al[2:]) - al[1:-1] >= 8)) & (x[1:-1, :, :3].min(-1) >= 245) & (x[1:-1, ..., 3] >= 100)
        return m & ~texto
    novos = int((degraus(o) & ~degraus(a)).sum())
    g, _ = S.encode_to_gim(p.read_bytes(), S.peek_format(S.bruto(fo[f"image_tukkomi/{nome}.gim"]))); d = S.gim_rgba(g)
    inter = np.array(Image.open(K.inter_de(nome)).convert("RGBA")).astype(int); o2, z2 = K.aplicar(nome, o, inter)
    r = [int(mud.sum()), int((a[..., :3] != o[..., :3]).any(-1).sum()), int((mud & ~branco).sum()), int((mud & texto).sum()),
         int(F.fios(o, j, (texto, orig))[0].sum()), novos, len(np.unique(o.reshape(-1, 4), axis=0)),
         int(((d != o).any(-1) & ((o[..., 3] > 0) | (d[..., 3] > 0))).sum()), AF.medir(o[..., 3], o2[..., 3], z2)["d16"], Q.auditar("2", nome, p)["escurecidos_px"]]
    ok = r[1] == r[2] == r[3] == r[4] == r[5] == r[7] == r[8] == r[9] == 0 and r[6] <= 256; ok_n += ok; tot += 1
    L.append("\t".join(map(str, [nome, p.name, pb] + r + ["OK" if ok else "FALHA"])))
dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
print(f"{ok_n}/{tot} OK"); print("\n".join(l for l in L[1:] if l.endswith("FALHA")))
