#!/usr/bin/env python3
"""A3 / item 8 (22/11): a troca de transparência causada pelo contorno das letras PT afeta o FUNDO, a SILHUETA ou regiões fora do texto?
Mesmo método da etapa gráfica de 13/11 (ETAPA_GRAFICA_CONJUNTA_13NOV/scripts/auditar_silhuetas.py), agora sobre as candidatas
ATUAIS do manifesto de 22/11 (todas as linhas de textura do RES.DAT/first.dat, aprovadas e pendentes), contra a textura JP do disco:
  * zona do texto = |Δ| pré-multiplicado > 120, dilatada 4 px (onde a troca de texto mexe por natureza);
  * silhueta = |Δalfa| > 32 FORA da zona do texto (forma/borda/fundo transparente mudados);
  * fundo_transparente_ganhou = JP α = 0 e PT α > 32 fora da zona do texto (mancha/halo no fundo);
  * preenchimento = opacos nos dois, 12 < |ΔRGB| ≤ 120 fora da zona do texto (cor/degradê alterados, ex.: requantização P8).
Só leitura. Saída: dados/alfa_fora_do_texto.tsv e folhas/transparencia/<d>_<recurso>.png (mapa: cinza = zona do texto,
vermelho = silhueta, magenta = fundo transparente ganhou opacidade, amarelo = preenchimento).
"""
import csv, re
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); A = Path(__file__).resolve().parent.parent; D = A / "dados"
MAN = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV.tsv"
O = A / "folhas/transparencia"; O.mkdir(parents=True, exist_ok=True)


def jp_png(d, rec_rows, chave):
    for r in rec_rows:
        partes = r["chave"].split("/")
        if chave in (partes[-1], f"{partes[0]}/{partes[-1]}") or (r["arquivo"] == "first.dat" and r["chave"] == chave):
            return D / "png" / f"{r['px_jp'].split(';')[0]}.png", r["chave"]
    return None, None


def main():
    recs = {d: list(csv.DictReader(open(D / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t")) for d in "12"}
    out = []
    for i, m in enumerate(csv.DictReader(open(MAN, encoding="utf-8"), delimiter="\t"), 2):
        rec = m["recurso"]
        if rec.startswith(("ISO:", "FONTE")):
            continue
        chaves = [rec[len("first.dat:"):]] if rec.startswith("first.dat:") else [c.strip() for c in re.split(r"\s+[/+]\s+", rec)]
        for d in (["1", "2"] if m["disco"] == "1 e 2" else [m["disco"]]):
            jpp, ch = jp_png(d, recs[d], chaves[0])
            if jpp is None:
                out.append(dict(linha=i, disco=d, recurso=rec, resultado="SEM ORIGINAL JP NA ENUMERAÇÃO")); continue
            j = np.array(Image.open(jpp).convert("RGBA")).astype(int); p = np.array(Image.open(m["caminho_completo"]).convert("RGBA")).astype(int)
            if j.shape != p.shape:
                out.append(dict(linha=i, disco=d, recurso=rec, resultado=f"DIMENSÃO {p.shape[1]}x{p.shape[0]} ≠ JP {j.shape[1]}x{j.shape[0]} (bd_zano = exceção documentada)")); continue
            pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] // 255, a[..., 3:]], -1)
            dd = np.abs(pre(j) - pre(p)).sum(2)
            texto = cv2.dilate((dd > 120).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            sil = (np.abs(j[..., 3] - p[..., 3]) > 32) & ~texto
            fundo = (j[..., 3] == 0) & (p[..., 3] > 32) & ~texto
            opaco = (j[..., 3] > 200) & (p[..., 3] > 200)
            ench = opaco & (dd > 12) & (dd <= 120) & ~texto
            area = max(int((j[..., 3] > 0).sum()), 1)
            mp = np.full(j.shape[:2] + (3,), 30, np.uint8); mp[j[..., 3] > 0] = (70, 70, 70); mp[texto] = (150, 150, 150)
            mp[ench] = (255, 200, 0); mp[sil] = (255, 0, 0); mp[fundo] = (255, 0, 255)
            nome = f"d{d}_{rec.replace('/', '@').replace(' ', '')[:60]}.png"; Image.fromarray(mp).save(O / nome)
            ys, xs = np.where(sil)
            out.append(dict(linha=i, disco=d, recurso=rec, estado=m["aprovacao_visual"][:60], dim=f"{j.shape[1]}x{j.shape[0]}",
                            zona_texto_px=int(texto.sum()), silhueta_fora_px=int(sil.sum()), fundo_ganhou_px=int(fundo.sum()),
                            silhueta_bbox=f"{xs.min()},{ys.min()},{xs.max()},{ys.max()}" if len(xs) else "",
                            preenchimento_fora_px=int(ench.sum()), preenchimento_pct=round(100 * ench.sum() / area, 2),
                            max_dRGB_fora=int(dd[opaco & ~texto].max()) if (opaco & ~texto).any() else 0, mapa=f"folhas/transparencia/{nome}",
                            resultado="OK" if sil.sum() == 0 and fundo.sum() == 0 and ench.sum() == 0 else "CONFERIR"))
    with open(D / "alfa_fora_do_texto.tsv", "w", encoding="utf-8", newline="") as fo:
        campos = []
        for o in out:
            campos += [k for k in o if k not in campos]
        w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
    import collections
    print(collections.Counter(o["resultado"].split(" ")[0] for o in out))


if __name__ == "__main__":
    main()
