#!/usr/bin/env python3
"""Conferência final (01/12) dos 91 balões do D2 (BALOES_91.tsv — inclui KIFK_0028TD) sobre a versão MAIS RECENTE de cada um
(degraus_01dez > acabamento_01dez > contorno_jp_01dez). Critérios: contorno original ≠ JP, anel escurecido, resíduo verde, ilhas, furos, fios de 1 px,
degraus pontuais, fios no miolo, faixa (defeito = d16 ≥ 40 e degrau ≥ 5, critério da auditoria aprovada), ciclo GIM, cores ≤ 256. SÓ LEITURA. Saída: IF/auditoria_acabamento_01dez/conferencia_91.tsv"""
import csv, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import faixa_branca_baloes_01dez as K, fundo_bordas_baloes_01dez as F, auditar_faixa_branca_01dez as AF, auditar_residuo_verde_01dez as V  # noqa: E401,E402
import auditar_anel_escurecido_01dez as Q, acabamento_contorno_01dez as AC, acabamento_ilhas_frestas_01dez as AI, auditar_acabamento_01dez as AA  # noqa: E401,E402
import degraus_pontuais_01dez as DP, sobrepor_manifesto as S  # noqa: E401,E402
C = K.IF / "candidatas/d2"


def recente(n):
    for p in (C / f"degraus_01dez/{n}_degrau_01dez.png", C / f"degraus_01dez/{n}_final_01dez.png", C / f"acabamento_01dez/{n}_acab_01dez.png", C / f"contorno_jp_01dez/{n}_contorno_01dez.png"):
        if p.exists():
            return p


def main():
    nomes = [r["imagem"] for r in csv.DictReader((F.K.F14 / "BALOES_91.tsv").open(encoding="utf-8"), delimiter="\t")]
    fo = S.folhas((K.R / "build/extraido/disco2_jp/RES.DAT").read_bytes()); ok = 0
    L = ["balão\tarquivo\tcontorno≠JP\tanel\tverde\tilhas\tfuros\tfios1px\tdegraus\tfios_miolo\tfaixa_defeito\tciclo_gim\tcores\tresultado"]
    for n in nomes:
        p = recente(n); o = np.array(Image.open(p).convert("RGBA")).astype(int)
        jp = np.array(Image.open(K.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA")); inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int)
        texto, _ = F.area_texto(n); b = AC.banda(n, jp.astype(int), inter); o2, z2 = K.aplicar(n, o, inter)
        g, _ = S.encode_to_gim(p.read_bytes(), S.peek_format(S.bruto(fo[f"image_tukkomi/{n}.gim"]))); d = S.gim_rgba(g)
        r = [int((b & (o != jp).any(-1)).sum()), Q.auditar("2", n, p)["escurecidos_px"], int(V.residuos(o.astype(np.uint8), jp)[0].sum()), len(AA.ilhas(o, jp)),
             int(AI.furos(o, jp).sum()), len(AI.fios_abertos(n, o)), int(DP.degraus(n, o).sum()), int(F.fios(o, None, (texto, inter))[0].sum()),
             (lambda mm: int(mm["d16"] >= 40 and mm["degrau_colunas"] >= 5))(AF.medir(o[..., 3], o2[..., 3], z2)), int(((d != o).any(-1) & ((o[..., 3] > 0) | (d[..., 3] > 0))).sum()), len(np.unique(o.reshape(-1, 4), axis=0))]
        k = all(v == 0 for v in r[:10]) and r[10] <= 256; ok += k
        L.append("\t".join(map(str, [n, str(p.relative_to(C))] + r + ["OK" if k else "FALHA"])))
    dst = K.IF / "auditoria_acabamento_01dez/conferencia_91.tsv"; assert not dst.exists(); dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
    print(f"{ok}/{len(nomes)} OK"); print("\n".join(l for l in L[1:] if l.endswith("FALHA")))


if __name__ == "__main__":
    main()
