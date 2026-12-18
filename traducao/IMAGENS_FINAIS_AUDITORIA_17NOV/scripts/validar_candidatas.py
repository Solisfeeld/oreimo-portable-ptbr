#!/usr/bin/env python3
"""Validação técnica das candidatas desta rodada (nada é integrado; nenhuma ISO; nada fora desta pasta é gravado).
Para cada candidata: dimensões = textura JP; modo/alfa; nº de cores (≤ 256: P8 do JP); ciclo GIM no formato da textura JP
(imagens_pt._formatos + encode_to_gim + gim2png, como o construtor; first.dat/tt_cesa = GIM formato 5); pixels verdes
(D2: borda laranja); pixels alterados isolados (sem vizinho alterado = suspeita de pixel espúrio) em relação à base;
md5 e sha256. Saída: VALIDACAO_TECNICA.tsv e SHA256SUMS (das candidatas).
  build/venv/bin/python validar_candidatas.py
"""
import hashlib, io, sys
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

C = OUT / "candidatas"
J1, J2, E1, E2 = ROOT / "build/imagens/jp", ROOT / "build/imagens/disco2/jp", ROOT / "build/imagens/en", ROOT / "build/imagens/disco2/en"
R = C / "d2/records"
# (disco, chaves no RES.DAT | especial, arquivo, png JP de referência, base da edição, item do pedido)
ITENS = []
for cg in ("CG302A", "CG303A", "CG304A", "CG305A", "CG307A", "CG308A", "CG309A", "CG310A", "CG311A"):
    ITENS.append(("2", [f"{cg}.gim"], C / f"d2/{cg}.gim.png", J2 / f"image_event__{cg}.gim.png", "F14", "2 Mudança de perspectiva / Visão de…"))
ITENS += [("2", ["CG201C.gim"], C / "d2/CG201C.gim.png", J2 / "image_event__CG201C.gim.png", "JP", "1 GYAA"),
          ("2", ["KIFK_0028TD.gim"], C / "d2/KIFK_0028TD.gim.png", J2 / "image_tukkomi__KIFK_0028TD.gim.png", "F14", "1b balão (borda verde→laranja)"),
          ("2", ["et_bg2.gim.gz"], C / "d2/et_bg2.gim.gz.png", J2 / "image_title__image_title__et_bg2.gim.gz.png", "JP", "3 Extras = EN"),
          ("2", ["et_bg.gim.gz"], C / "d2/et_bg.gim.gz.png", J2 / "image_title__image_title__et_bg.gim.gz.png", "JP", "3 Extras = EN (opcional)"),
          ("2", ["fl_info2.gim", "fl_info2.gim.gz"], C / "d2/fl_info2.gim.gz.png", J2 / "image_main__fl_info2.gim.png", "F14", "faltava no manifesto"),
          ("1", ["et_bg.gim.gz"], C / "d1/et_bg.gim.gz.png", J1 / "image_title__image_title__et_bg.gim.gz.png", "JP", "3 Extras = EN"),
          ("1", ["first.dat:logo/tt_cesa.gim"], C / "d1/first_dat__logo__tt_cesa.gim.png", OUT / "dados/d1_jp_tt_cesa.png", "JP", "5 créditos"),
          ("2", ["first.dat:logo/tt_cesa.gim"], C / "d2/first_dat__logo__tt_cesa.gim.png", OUT / "dados/d2_jp_tt_cesa.png", "JP", "5 créditos"),
          ("1", ["ISO:PSP_GAME/PIC1.PNG"], C / "d1/PIC1.PNG", ROOT / "build/extraido/disco1_jp/PIC1.PNG", "JP", "5 créditos"),
          ("2", ["ISO:PSP_GAME/PIC1.PNG"], C / "d2/PIC1.PNG", ROOT / "build/extraido/disco2_jp/PIC1.PNG", "JP", "5 créditos"),
          ("1", ["ISO:PSP_GAME/ICON0.PNG"], C / "d1/ICON0.PNG", ROOT / "build/extraido/disco1_jp/ICON0.PNG", "JP", "4 INSTALL DATA")]
BASE_REC = {102: "EN", 103: "EN", 120: "EN", 123: "EN (cópia)", 124: "EN (cópia)", 126: "JP", 146: "EN (cópia)", 149: "ARTE DO MIKE", 155: "JP"}
for k, b in BASE_REC.items():
    ITENS += [("2", [f"image_ornament/ORN{k}.gim"], R / f"ORN{k}_ornament.png", J2 / f"image_ornament__ORN{k}.gim.png", b, "6 Records"),
              ("2", [f"image_main/ORN{k}.gim"], R / f"ORN{k}_main.png", J2 / f"image_main__ORN{k}.gim.png", b, "6 Records"),
              ("2", [f"CUT_ORN{k}.gim"], R / f"cutins/D2/CUT_ORN{k}.png", J2 / f"image_cutin__CUT_ORN{k}.gim.png", "ícone novo + Pegou! final", "6 Records")]


def base_de(item):
    d, ch, arq, jp, base, _ = item
    if base.startswith("EN"):
        nome = jp.name
        return (E2 if d == "2" else E1) / nome
    if base == "F14":
        f14 = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS"
        for p in (f14 / "imagens" / arq.name, f14 / "baloes" / arq.name):
            if p.exists():
                return p
    return jp


def main():
    res = {d: (ROOT / f"build/extraido/disco{d}_jp/RES.DAT").read_bytes() for d in ("1", "2")}
    fmt = {d: imagens_pt._formatos(res[d], {k for it in ITENS if it[0] == d for k in it[1] if ":" not in k}) for d in ("1", "2")}
    linhas = []; somas = []
    for it in ITENS:
        d, chaves, arq, jp, base, pedido = it
        b = arq.read_bytes(); md5 = hashlib.md5(b).hexdigest(); sha = hashlib.sha256(b).hexdigest()
        somas.append(f"{sha}  {arq.relative_to(OUT)}")
        im = Image.open(arq); a = np.array(im.convert("RGBA")); j = np.array(Image.open(jp).convert("RGBA"))
        tam_ok = a.shape == j.shape
        cores = len(np.unique(a.reshape(-1, 4), axis=0))
        alfa = f"{a[..., 3].min()}–{a[..., 3].max()}"
        # ciclo GIM
        if chaves[0].startswith("ISO:"):
            ciclo, formato = "PNG na raiz da ISO (sem GIM)", f"PNG {im.mode}; JP {Image.open(jp).mode}"
        else:
            f = 5 if chaves[0].startswith("first.dat:") else fmt[d].get(chaves[0])
            if f is None:
                ciclo, formato = "ENTRADA NÃO ACHADA", "—"
            else:
                gim, aviso = encode_to_gim(b, f)
                with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
                    dd = np.array(dec.convert("RGBA"))
                vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
                ciclo = str(int((vis(dd) != vis(a)).any(2).sum())) + (" (aviso de quantização)" if aviso else "")
                formato = str(f)
                for k2 in chaves[1:]:
                    if k2 not in fmt[d]:
                        ciclo += f"; {k2} NÃO ACHADA"
        bp = base_de(it); bb = np.array(Image.open(bp).convert("RGBA")) if bp.exists() else j
        mud = (a.astype(int) != bb.astype(int)).any(-1) if bb.shape == a.shape else np.zeros(a.shape[:2], bool)
        viz = cv2.filter2D(mud.astype(np.float32), -1, np.ones((3, 3), np.float32)) - mud
        isolados = int((mud & (viz < 0.5) & (a[..., 3] > 0)).sum())
        ai_, bi_ = a.astype(int), bb.astype(int)
        verdes = int(((ai_[..., 1] > ai_[..., 0] + 25) & (ai_[..., 1] > ai_[..., 2] + 25) & (ai_[..., 3] > 60)).sum())
        verdes_base = int(((bi_[..., 1] > bi_[..., 0] + 25) & (bi_[..., 1] > bi_[..., 2] + 25) & (bi_[..., 3] > 60)).sum()) if bb.shape == a.shape else -1
        iso = chaves[0].startswith("ISO:")
        cores_ok = (cores <= 256) if not iso else True          # PNG da raiz da ISO: sem paleta (o JP também tem milhares de cores)
        ok = tam_ok and cores_ok and (ciclo.split(" ")[0] in ("0",) or ciclo.startswith("PNG")) and "NÃO" not in ciclo
        linhas.append([d, " + ".join(chaves), str(arq.relative_to(OUT)), pedido, base, f"{a.shape[1]}×{a.shape[0]}", "sim" if tam_ok else f"NÃO (JP {j.shape[1]}×{j.shape[0]})",
                       alfa, str(cores), formato, ciclo, str(int(mud.sum())), str(isolados), f"{verdes} (base {verdes_base})", md5, sha, "OK" if ok else "VER"])
    cab = ["disco", "chave(s) de destino", "candidata", "item do pedido", "base da edição", "tamanho", "tamanho = JP", "alfa min–máx", "cores",
           "formato GIM (JP)", "ciclo GIM: px ≠", "px ≠ base", "px alterados isolados", "px verdes (base)", "md5", "sha256", "técnico"]
    with open(OUT / "VALIDACAO_TECNICA.tsv", "w", encoding="utf-8") as fh:
        fh.write("\t".join(cab) + "\n")
        for L in linhas:
            fh.write("\t".join(L) + "\n")
    (OUT / "SHA256SUMS").write_text("\n".join(somas) + "\n", encoding="utf-8")
    from collections import Counter
    print(len(linhas), "candidatas;", Counter(L[-1] for L in linhas))
    for L in linhas:
        if L[-1] != "OK" or L[12] != "0":
            print(" ", L[0], L[1], "| tam", L[6], "| cores", L[8], "| ciclo", L[10], "| isolados", L[12], "| verdes", L[13])


if __name__ == "__main__":
    main()
