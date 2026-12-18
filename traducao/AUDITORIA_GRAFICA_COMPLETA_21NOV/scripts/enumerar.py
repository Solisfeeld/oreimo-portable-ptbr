#!/usr/bin/env python3
"""AUDITORIA GRÁFICA COMPLETA (21/11) — PASSO 1: enumeração de TODOS os recursos gráficos dos 2 discos (JP e EN), só leitura.

Leitor GPDA TOLERANTE (nomes cp932; contêineres de image_charactor com tabela de nomes ilegível — o leitor estrito e o
levantamento de 17/11 os pulavam inteiros). Recursão em GPDA dentro de gzip. Cada folha é classificada pelo magic:
  GIM (MIG.00.1PSP) → decodificada; identidade visual = md5 dos pixels visíveis (RGBA com alfa 0 zerado) + dimensões;
  demais folhas → contadas por magic/extensão (para provar que não há outro formato de imagem escondido).
Também: first.dat (GPDA), arquivos de imagem da raiz da ISO (ICON0/PIC1 nos 2 lugares) e a lista de vídeos .pmf.

Saída: dados/ocorrencias_d{n}.tsv (1 linha por OCORRÊNCIA: disco, versão, arquivo, caminho, nome, md5 do GIM, px, w, h)
       dados/png/<px>.png (1 por CONTEÚDO visual distinto, JP ou EN, dos 2 discos)   dados/outras_folhas.tsv
  build/venv/bin/python traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/scripts/enumerar.py
"""
import collections, csv, gzip, hashlib, io, struct, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent / "dados"
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402

ISO = {(d, v): ROOT / f"Ore no Imouto ({'Japan' if v == 'jp' else 'English v1'}) Disc {d}" / f"Ore no Imouto ({'Japan' if v == 'jp' else 'English v1'}) Disc {d}.iso"
       for d in "12" for v in ("jp", "en")}


def ents(blob):
    _, _, n = struct.unpack_from("<III", blob, 4); out = []; off = 0x10
    for _ in range(n):
        do, _r, ds, no = struct.unpack_from("<IIII", blob, off); off += 16
        (nl,) = struct.unpack_from("<I", blob, no)
        nm = blob[no + 4:no + 4 + min(nl, 200)].decode("cp932", "replace")
        if not nm.isprintable() or nl > 200:
            nm = "<nome_ilegivel>"
        out.append((do, ds, nm.strip()))
    return out


def walk(blob, cam, folhas, outras, erros):
    try:
        E = ents(blob)
    except struct.error:
        erros.append(cam); return
    for i, (do, ds, nm) in enumerate(E):
        if do + ds > len(blob):
            erros.append(f"{cam}/{nm}"); continue
        d = blob[do:do + ds]; p = f"{cam}/{nm}" if cam else nm
        if nm == "<nome_ilegivel>":
            p = f"{cam}/#{i}"
        try:
            raw = gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d
        except Exception:  # noqa: BLE001
            outras[("gzip_invalido", "")] += 1; continue
        if raw[:4] == b"GPDA":
            walk(raw, p, folhas, outras, erros)
        elif raw[:11] == b"MIG.00.1PSP":
            folhas.append((p, nm, raw))
        else:
            mg = raw[:4]
            tipo = ("PNG" if mg == b"\x89PNG" else "TIM2" if mg == b"TIM2" else "JPEG" if raw[:2] == b"\xff\xd8" else "BMP" if raw[:2] == b"BM"
                    else "HCA" if mg == b"HCA\0" else "GIM-like" if b"MIG" in raw[:16] else "outro")
            outras[(tipo, nm.rsplit(".", 1)[-1].lower() if "." in nm else "")] += 1


def px_hash(a):
    vis = np.where(a[..., 3:] == 0, 0, a)
    return hashlib.md5(vis.tobytes() + str(a.shape).encode()).hexdigest()


def main():
    (OUT / "png").mkdir(parents=True, exist_ok=True)
    cache = {}; outras_tsv = []
    for d in "12":
        linhas = []
        for v in ("jp", "en"):
            ext = ROOT / f"build/extraido/disco{d}_{v}"
            for arq in ("RES.DAT", "first.dat"):
                folhas, outras, erros = [], collections.Counter(), []
                walk((ext / arq).read_bytes(), "", folhas, outras, erros)
                for p, nm, raw in folhas:
                    hb = hashlib.md5(raw).hexdigest()
                    if hb not in cache:
                        with gim2png(raw, SimpleNamespace(verbose=False)) as im:
                            a = np.array(im.convert("RGBA"))
                        h = px_hash(a); cache[hb] = (h, a.shape[1], a.shape[0])
                        if not (OUT / "png" / f"{h}.png").exists():
                            Image.fromarray(a, "RGBA").save(OUT / "png" / f"{h}.png")
                    h, w, hh = cache[hb]
                    linhas.append(dict(disco=d, versao=v, arquivo=arq, caminho=p, nome=nm, md5_gim=hb, px=h, w=w, h=hh))
                for (t, e), n in outras.items():
                    outras_tsv.append(dict(disco=d, versao=v, arquivo=arq, tipo=t, extensao=e, folhas=n))
                print(f"D{d} {v} {arq}: {len(folhas)} GIM, outras folhas {sum(outras.values())}, erros {len(erros)} {erros[:2]}")
            # arquivos de imagem da raiz da ISO original
            for e in isofs.entries(str(ISO[(d, v)])):
                if e.path.upper().endswith((".PNG", ".PMF", ".AT3", ".PGF")):
                    b = isofs.read_file(str(ISO[(d, v)]), e.path)
                    if e.path.upper().endswith(".PNG"):
                        a = np.array(Image.open(io.BytesIO(b)).convert("RGBA")); h = px_hash(a)
                        if not (OUT / "png" / f"{h}.png").exists():
                            Image.fromarray(a, "RGBA").save(OUT / "png" / f"{h}.png")
                        linhas.append(dict(disco=d, versao=v, arquivo="ISO", caminho=e.path, nome=e.path.rsplit("/", 1)[1], md5_gim=hashlib.md5(b).hexdigest(),
                                           px=h, w=a.shape[1], h=a.shape[0]))
                    else:
                        linhas.append(dict(disco=d, versao=v, arquivo="ISO", caminho=e.path, nome=e.path.rsplit("/", 1)[1], md5_gim=hashlib.md5(b).hexdigest(),
                                           px="", w="", h=""))
        with open(OUT / f"ocorrencias_d{d}.tsv", "w", encoding="utf-8", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(linhas)
    with open(OUT / "outras_folhas.tsv", "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=list(outras_tsv[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(outras_tsv)
    print("conteúdos visuais distintos (PNG):", len({c[0] for c in cache.values()}))


if __name__ == "__main__":
    main()
