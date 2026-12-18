#!/usr/bin/env python3
"""Conferência final (01/12) do acabamento dos 90 balões do D2 — SÓ LEITURA. Final = acabamento_01dez/<NOME>_acab_01dez.png se existir, senão
contorno_jp_01dez/<NOME>_contorno_01dez.png; antes = candidata mais recente anterior (ultimas_d2_01dez). Mede: contorno intacto ≠ JP, anel
escurecido, resíduo verde, ilhas, fios de 1 px + furos, vãos naturais/entalhes (informativo), degraus novos, fios, faixa, ciclo GIM, cores,
pixels alterados no lettering opaco (texto preto). Saída: IF/auditoria_acabamento_01dez/conferencia_final.tsv (recusa sobrescrever)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import ultimas_d2_01dez as U, acabamento_contorno_01dez as AC, acabamento_ilhas_frestas_01dez as AI, auditar_acabamento_01dez as AA  # noqa: E401,E402
import auditar_anel_escurecido_01dez as Q, auditar_residuo_verde_01dez as V, faixa_branca_baloes_01dez as K, fundo_bordas_baloes_01dez as F  # noqa: E401,E402
import auditar_faixa_branca_01dez as AF, sobrepor_manifesto as S  # noqa: E401,E402


def final(n):
    p = AI.OUT / f"{n}_acab_01dez.png"
    return p if p.exists() else AC.OUT / f"{n}_contorno_01dez.png"


def main():
    dst = AA.OUT / "conferencia_final.tsv"; assert not dst.exists(), dst
    fo = S.folhas((U.R / "build/extraido/disco2_jp/RES.DAT").read_bytes()); u = U.ultimas(); ok = 0
    L = ["balão\tarquivo\tcontorno≠JP\tanel\tverde\tilhas\tfios1px+furos\tvaos_naturais\tdegraus_novos\tfios\tfaixa\tciclo_gim\tcores\ttexto_preto_alterado\tresultado"]
    for n in sorted(u):
        a0 = np.array(Image.open(u[n][0]).convert("RGBA")).astype(int); p = final(n); o = np.array(Image.open(p).convert("RGBA")).astype(int)
        jp = np.array(Image.open(U.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA")); inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int)
        texto, _ = F.area_texto(n); b = AC.banda(n, jp.astype(int), inter); o2, z2 = K.aplicar(n, o, inter)
        g, _ = S.encode_to_gim(p.read_bytes(), S.peek_format(S.bruto(fo[f"image_tukkomi/{n}.gim"]))); d = S.gim_rgba(g)
        preto = (a0[..., 3] >= 240) & (a0[..., :3].max(-1) < 60)
        r = [int((b & (o != jp).any(-1)).sum()), Q.auditar("2", n, p)["escurecidos_px"], int(V.residuos(o.astype(np.uint8), jp)[0].sum()), len(AA.ilhas(o, jp)),
             len(AI.fios_abertos(n, o)) + int(AI.furos(o, jp).sum()), len(AA.frestas(o)), int((AA.degr(o, texto) & ~AA.degr(a0, texto)).sum()), int(F.fios(o, None, (texto, inter))[0].sum()),
             AF.medir(o[..., 3], o2[..., 3], z2)["d16"], int(((d != o).any(-1) & ((o[..., 3] > 0) | (d[..., 3] > 0))).sum()), len(np.unique(o.reshape(-1, 4), axis=0)),
             int((preto & (o != a0).any(-1)).sum())]
        k = r[0] == r[1] == r[2] == r[3] == r[4] == r[7] == r[8] == r[9] == r[11] == 0 and r[10] <= 256; ok += k
        L.append("\t".join(map(str, [n, p.name] + r + ["OK" if k else "FALHA"])))
    dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
    print(f"{ok}/{len(u)} OK"); print("\n".join(l for l in L[1:] if l.endswith("FALHA")))
    cols = list(zip(*[l.split("\t") for l in L[1:]])); print("degraus novos (≤ 3 px, padrão do JP no □/cauda) em", sum(v != "0" for v in cols[8]), "balões")


if __name__ == "__main__":
    main()
