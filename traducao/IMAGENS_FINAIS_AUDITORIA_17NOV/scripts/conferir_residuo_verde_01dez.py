#!/usr/bin/env python3
"""Conferência (01/12) das correções do resíduo verde — SÓ LEITURA. Para cada saída (GSEN_0005TA v4 + candidatas/d2/residuo_verde_01dez/*):
alterados × resíduo da base (alterados fora do resíduo = 0), pixels de letra alterados (0), alterados = cor exata do JP (contagem), ponto verde
do JP preservado (pixels verdes do JP iguais), resíduo restante (0), ciclo GIM (0), anel escurecido / faixa d16 / fios do miolo (0), cores ≤ 256.
Depois, varredura de TODOS os balões do D2 (manifesto vigente com as candidatas no lugar + reservados não formalizados): resíduo = 0.
Saída: candidatas/d2/residuo_verde_01dez/conferencia.tsv (recusa sobrescrever). Uso: build/venv/bin/python conferir_residuo_verde_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3")
import auditar_residuo_verde_01dez as V  # noqa: E402
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import fundo_bordas_baloes_01dez as F  # noqa: E402
import faixa_branca_baloes_01dez as K  # noqa: E402
import auditar_faixa_branca_01dez as AF  # noqa: E402
import anel_continuo_baloes_01dez as AC  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402

IF = V.IF; C = IF / "candidatas/d2"; OUT = C / "residuo_verde_01dez"; dst = OUT / "conferencia.tsv"; assert not dst.exists(), dst
fo = S.folhas((V.R / "build/extraido/disco2_jp/RES.DAT").read_bytes())
man = S.MANIFESTOS[S.PADRAO][0]; atual = {}
for l in man.read_text(encoding="utf-8").splitlines()[1:]:
    c = l.split("\t")
    if c[0] == "2" and "image_tukkomi/" in c[3]:
        atual[c[1][:-4]] = Path(c[5])
pares = [("GSEN_0005TA", C / "retoque_01dez/GSEN_0005TA_v3.png", C / "retoque_01dez/GSEN_0005TA_v4.png")]
pares += [(p.name[:-len("_verde_01dez.png")], atual[p.name[:-len("_verde_01dez.png")]], p) for p in sorted(OUT.glob("*_verde_01dez.png"))]
L = ["balão\tdepois\tresiduo_base\talterados\tfora_do_residuo\tletra\tigual_JP\tverde_JP_preservado\trestante\tciclo_gim\tanel\tfaixa_d16\tfios\tcores\tresultado"]; ok_n = 0
for n, pa, pd in pares:
    a = np.array(Image.open(pa).convert("RGBA")); o = np.array(Image.open(pd).convert("RGBA")); jp = np.array(Image.open(V.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA"))
    res = V.residuos(a, jp)[0]; mud = (a != o).any(-1); T = AC.camada_texto(n) if n in ("GSEN_0005TA",) or True else None
    letra = int((mud & (T[..., 3] == 255) & (a[..., :3].max(-1) < 60)).sum())
    jv = V.verde(jp); pres = bool((o[jv] == a[jv]).all())
    g, _ = S.encode_to_gim(pd.read_bytes(), S.peek_format(S.bruto(fo[f"image_tukkomi/{n}.gim"]))); d = S.gim_rgba(g)
    oi = o.astype(int); inter = np.array(Image.open(K.inter_de(n)).convert("RGBA")).astype(int); o2, z2 = K.aplicar(n, oi, inter)
    r = [int(res.sum()), int(mud.sum()), int((mud & ~res).sum()), letra, int((mud & (o == jp).all(-1)).sum()), pres, int(V.residuos(o, jp)[0].sum()),
         int(((d != o).any(-1) & ((o[..., 3] > 0) | (d[..., 3] > 0))).sum()), Q.auditar("2", n, pd)["escurecidos_px"], AF.medir(oi[..., 3], o2[..., 3], z2)["d16"],
         int(F.fios(oi, None, F.area_texto(n))[0].sum()), len(np.unique(o.reshape(-1, 4), axis=0))]
    ok = r[2] == 0 and r[3] == 0 and r[5] and r[6] == 0 and r[7] == 0 and r[8] == 0 and r[9] == 0 and r[10] == 0 and r[11] <= 256; ok_n += ok
    L.append("\t".join(map(str, [n, pd.name] + r + ["OK" if ok else "FALHA"])))
# varredura de todo o D2
novos = {n: pd for n, _, pd in pares}
reserv = {"KIFK_0030TA": C / "fundo_bordas_01dez/KIFK_0030TA_v3.png"}
tot = 0; com = []
for n, p in list(atual.items()) + list(reserv.items()) + [("GSEN_0005TA", None)]:
    p = novos.get(n, p); a = np.array(Image.open(p).convert("RGBA")); jp = np.array(Image.open(V.R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png").convert("RGBA"))
    k = int(V.residuos(a, jp)[0].sum()); tot += 1
    if k:
        com.append(f"{n}:{k}")
L.append(f"# varredura D2 ({tot} balões: manifesto {S.PADRAO} com as candidatas + KIFK_0030TA + GSEN_0005TA v4): resíduo verde em {len(com)} {' '.join(com)}")
dst.write_text("\n".join(L) + "\n", encoding="utf-8"); dst.chmod(0o444)
print(f"{ok_n}/{len(pares)} OK"); print("\n".join(l for l in L[1:] if l.endswith("FALHA") or l.startswith("#")))
