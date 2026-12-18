#!/usr/bin/env python3
"""MANIFESTO ATUALIZADO (21/11) — inclui as 11 CG301A–CG311A APROVADAS no manifesto de integração. Só prepara; NÃO integra nada.
* entrada: MANIFESTO_IMAGENS_FINAIS_18NOV.tsv (fica intacto; cópia de histórico em candidatas/_HISTORICO_CG30x/)
* saída:   MANIFESTO_IMAGENS_FINAIS_21NOV.tsv  = o de 18/11 com as 9 linhas CG302A–CG305A/CG307A–CG311A (que apontavam para as
           candidatas antigas da Fase 14) trocadas pelas aprovadas e com 2 linhas novas (CG301A e CG306A, sem referência de exibição)
           VALIDACAO_CG30x_MANIFESTO_21NOV.tsv = conferência individual (original no RES.DAT, PT aprovada, hashes, formato GIM,
           dimensões, paleta, transparência, ciclo GIM, entradas do RES.DAT)
As 11 imagens NÃO são alteradas (só lidas).
  build/venv/bin/python manifesto_cg30x_21nov.py
"""
import csv, gzip, hashlib, shutil, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402

ROOT = C.ROOT; OUT = C.OUT; PT = OUT / "candidatas/_pt_CG30x"
M18 = OUT / "MANIFESTO_IMAGENS_FINAIS_18NOV.tsv"; M21 = OUT / "MANIFESTO_IMAGENS_FINAIS_21NOV.tsv"
VAL = OUT / "VALIDACAO_CG30x_MANIFESTO_21NOV.tsv"
VIG = {"CG301A": "CG301A_pt_APROVADA_21nov.png", **{n: AU.APROV[n] for n in [f"CG3{k:02d}A" for k in range(2, 12)]}}
TEXTO = {"CG301A": "⚠ História Alternativa", "CG302A": "Mudança de Perspectiva / História Alternativa", "CG303A": "Mudança de Perspectiva / Visão do Kyousuke",
         "CG304A": "Mudança de Perspectiva / Visão da Kirino", "CG305A": "Mudança de Perspectiva / Visão da Kuroneko", "CG306A": "Mudança de Perspectiva / Visão da Saori",
         "CG307A": "Mudança de Perspectiva / um interlúdio", "CG308A": "Mudança de Perspectiva / Visão da Manami", "CG309A": "Mudança de Perspectiva / Visão da Ayase",
         "CG310A": "Mudança de Perspectiva / Visão da Kanako", "CG311A": "Mudança de Perspectiva / Visão da Sena"}
SEM_EXIBICAO = {"CG301A", "CG306A"}


def entradas_resdat(res, nomes):
    sys.path.insert(0, str(ROOT / "ferramentas"))
    import imagens_pt
    gpda, peek = imagens_pt.gpda, imagens_pt.peek_format
    out = {n: [] for n in nomes}

    def walk(blob, caminho):
        for x in gpda.parse_gpda(blob):
            d = blob[x.data_offset:x.data_offset + x.data_size]; nome = x.name.strip(); c = f"{caminho}/{nome}" if caminho else nome
            if d[:4] == b"GPDA":
                walk(d, c)
            elif nome.split("/")[-1] in nomes:
                raw = gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d
                out[nome.split("/")[-1]].append(dict(caminho=c, bytes=len(d), gzip=d[:2] == b"\x1f\x8b", formato_gim=peek(raw), md5_gim=hashlib.md5(raw).hexdigest()))
    walk(res, ""); return out


def main():
    sys.path.insert(0, str(ROOT / "ferramentas"))
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes()
    ent = entradas_resdat(res, {f"{n}.gim" for n in VIG}); fmt = imagens_pt._formatos(res, {f"{n}.gim" for n in VIG})
    hist = OUT / "candidatas/_HISTORICO_CG30x/MANIFESTO_IMAGENS_FINAIS_18NOV_ANTES_das_CG30x.tsv"
    if not hist.exists():
        shutil.copy2(M18, hist); hist.chmod(0o444)
    linhas = list(csv.DictReader(open(M18, encoding="utf-8"), delimiter="\t")); campos = list(linhas[0])
    val = []; novas = {}
    for n, f in VIG.items():
        p = PT / f; b = p.read_bytes(); md5, sha = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
        im = Image.open(p); a = np.array(im.convert("RGBA")); jp_png = C.JP2 / f"image_event__{n}.gim.png"; jp = np.array(Image.open(jp_png).convert("RGBA"))
        gim, aviso = encode_to_gim(b, fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA"))
        e = ent[f"{n}.gim"]
        v = dict(recurso=f"{n}.gim", texto_pt=TEXTO[n], original_jp_png=str(jp_png.relative_to(ROOT)), entradas_resdat=" ; ".join(x["caminho"] for x in e),
                 n_entradas=len(e), formato_gim_jp=",".join(sorted({str(x["formato_gim"]) for x in e})), gzip_no_resdat=",".join(sorted({str(x["gzip"]) for x in e})),
                 pt_aprovada=str(p.relative_to(ROOT)), md5=md5, sha256=sha, somente_leitura=not (p.stat().st_mode & 0o222), dimensoes=f"{a.shape[1]}x{a.shape[0]}",
                 dimensoes_jp=f"{jp.shape[1]}x{jp.shape[0]}", cores=len(np.unique(a.reshape(-1, 4), axis=0)), alfa_igual_jp=bool((a[..., 3] == jp[..., 3]).all()),
                 gim_codificado_formato=fmt[f"{n}.gim"], ciclo_png_gim_png_px=int((dd != a).any(-1).sum()), aviso_quantizacao=bool(aviso),
                 exibicao="SEM REFERÊNCIA DE EXIBIÇÃO DETECTADA (nenhum bloco usa; fora do Álbum) — incluída por decisão do Mike" if n in SEM_EXIBICAO else "exibida (bloco 213 da cena)")
        ok = (v["n_entradas"] >= 1 and v["dimensoes"] == v["dimensoes_jp"] and v["cores"] <= 256 and v["alfa_igual_jp"] and v["ciclo_png_gim_png_px"] == 0
              and not v["aviso_quantizacao"] and v["somente_leitura"] and v["formato_gim_jp"] == str(fmt[f"{n}.gim"]))
        v["resultado"] = "OK" if ok else "FALHA"; val.append(v)
        novas[f"{n}.gim"] = {**{k: "" for k in campos}, "disco": "2", "recurso": f"{n}.gim", "grupo": "S. CGs de perspectiva (CG301A–CG311A)",
                             "original_jp": e[0]["caminho"] if e else "", "candidata_escolhida": str(p.relative_to(ROOT)), "caminho_completo": str(p),
                             "md5": md5, "sha256": sha,
                             "aprovacao_visual": f"APROVADA DEFINITIVA (Mike, 21/11): '{TEXTO[n]}' — família CG301A–CG311A encerrada (registro: candidatas/_pt_CG30x/REGISTRO_APROVACOES_CG30x.tsv)",
                             "ppsspp": "não testado no jogo (só textura); ciclo GIM 0 px" + (" · sem referência de exibição" if n in SEM_EXIBICAO else ""),
                             "destino_integracao": " ; ".join(x["caminho"] for x in e),
                             "observacao": f"21/11: substitui a candidata da Fase 14; {v['dimensoes']}, {v['cores']} cores, GIM formato {fmt[f'{n}.gim']} (P8), alfa = JP, ciclo 0 px"}
    saida = []; trocadas = []
    for r in linhas:
        if r["recurso"] in novas and r["disco"] == "2":
            saida.append(novas.pop(r["recurso"])); trocadas.append(r["recurso"])
        else:
            saida.append(r)
    acrescentadas = sorted(novas); saida += [novas[k] for k in acrescentadas]
    with open(M21, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(saida)
    with open(VAL, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=list(val[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(val)
    print("trocadas:", trocadas); print("acrescentadas:", acrescentadas); print("linhas:", len(linhas), "→", len(saida))
    for v in val:
        print(v["recurso"], v["resultado"], v["n_entradas"], "entradas", v["formato_gim_jp"], v["dimensoes"], v["cores"], "cores", "ciclo", v["ciclo_png_gim_png_px"], "|", v["entradas_resdat"][:90])


if __name__ == "__main__":
    main()
