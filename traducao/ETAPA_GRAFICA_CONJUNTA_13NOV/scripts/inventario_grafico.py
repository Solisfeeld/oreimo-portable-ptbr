#!/usr/bin/env python3
"""Etapa gráfica (13/11): inventário de texturas GIM dos dois discos — JP × EN × PT (somente leitura).

  inventario_grafico.py 1|2

PT = RES.DAT da candidata (Disco 1: build/d1retomada/raiz/build/saida = imagens idênticas à entrega, conferido em
13/11; Disco 2: lido da ISO F14). Agrupa por (nome do arquivo, md5 JP): cópias por cena com o mesmo conteúdo viram uma
linha com a contagem. Exporta PNG (JP, EN, PT) só de grupos com texto provável (EN ou PT diferente do JP, ou listados à
mão em LISTA_TEXTO_SEM_EN) para _trabalho/png/dN/{jp,en,pt}/.
"""
import collections
import csv
import hashlib
import sys
from pathlib import Path

P = Path("/home/mike/Documentos/Oreimo")
E = P / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(P / "ferramentas"))
import imagens  # noqa: E402
import isofs  # noqa: E402
from oreimo_core.scene_images import peek_format, FORMAT_NAMES  # noqa: E402

# recursos com texto que o patch inglês NÃO alterou (levantados nas fases anteriores; F14 IMAGENS_TEXTO)
LISTA_TEXTO_SEM_EN = {"2": {"CG201C.gim", "CG226B.gim", "CG300A.gim", "CG301A.gim", "CG302A.gim", "CG303A.gim", "CG304A.gim",
                            "CG305A.gim", "CG306A.gim", "CG307A.gim", "CG308A.gim", "CG309A.gim", "CG310A.gim", "CG311A.gim",
                            "CG312A.gim"}, "1": set()}


def carregar(disco):
    ext = P / "build/extraido" / f"disco{disco}_"
    jp = dict(imagens.percorrer((P / f"build/extraido/disco{disco}_jp/RES.DAT").read_bytes()))
    en = dict(imagens.percorrer((P / f"build/extraido/disco{disco}_en/RES.DAT").read_bytes()))
    if disco == "1":
        pt = dict(imagens.percorrer((P / "build/d1retomada/raiz/build/saida/RES.DAT").read_bytes()))
    else:
        pt = dict(imagens.percorrer(isofs.read_file(str(P / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"),
                                                    "/PSP_GAME/INSDIR/RES.DAT")))
    return jp, en, pt


def main(disco):
    jp, en, pt = carregar(disco)
    md = lambda b: hashlib.md5(b).hexdigest() if b else ""
    grupos = collections.OrderedDict()
    for c in sorted(set(jp) | set(pt)):
        nome = c.split("/")[-1]
        k = (nome, md(jp.get(c)))
        g = grupos.setdefault(k, {"caminhos": [], "en": set(), "pt": set()})
        g["caminhos"].append(c)
        g["en"].add(md(en.get(c)))
        g["pt"].add(md(pt.get(c)))
    out = []
    dst = E / "_trabalho/png" / f"d{disco}"
    for (nome, mjp), g in grupos.items():
        c0 = g["caminhos"][0]
        en_dif = any(x and x != mjp for x in g["en"])
        pt_dif = any(x and x != mjp for x in g["pt"])
        lista = nome in LISTA_TEXTO_SEM_EN[disco]
        if not (en_dif or pt_dif or lista):
            continue                      # sem indício de texto: fica fora do inventário detalhado
        larg = alt = ""
        pngs = {}
        for lado, fonte in (("jp", jp), ("en", en), ("pt", pt)):
            cam = next((x for x in g["caminhos"] if fonte.get(x)), None)
            if not cam:
                continue
            b = fonte[cam]
            try:
                data, (larg, alt) = imagens.png(b)
            except Exception as e:  # noqa: BLE001
                pngs[lado] = f"falhou: {e}"
                continue
            f = dst / lado / (c0.replace("/", "__") + ".png")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            pngs[lado] = str(f.relative_to(E))
        uniq_pt = sorted(x for x in g["pt"] if x)
        out.append({"disco": disco, "recurso": nome, "caminho_exemplo": c0, "copias": len(g["caminhos"]),
                    "formato": FORMAT_NAMES.get(peek_format(jp.get(c0) or pt.get(c0)), "?"), "larg": larg, "alt": alt,
                    "md5_jp": mjp, "en_altera": "sim" if en_dif else "não", "pt_altera": "sim" if pt_dif else "não",
                    "pt_variantes": len(uniq_pt), "png_jp": pngs.get("jp", ""), "png_en": pngs.get("en", ""), "png_pt": pngs.get("pt", "")})
    f = E / "_trabalho" / f"inventario_bruto_d{disco}.tsv"
    with open(f, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(disco, len(out), collections.Counter((o["en_altera"], o["pt_altera"]) for o in out))


if __name__ == "__main__":
    main(sys.argv[1])
