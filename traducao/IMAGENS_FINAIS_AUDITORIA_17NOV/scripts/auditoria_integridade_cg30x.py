#!/usr/bin/env python3
"""AUDITORIA FINAL DE INTEGRIDADE (só leitura) — CG301A–CG311A aprovadas vigentes (21/11). Nada é alterado.
Por arquivo: md5/sha256 × REGISTRO_APROVACOES_CG30x.tsv, somente leitura, dimensões e alfa × textura JP original, cores (≤ 256, P8),
ciclo PNG→GIM→PNG com o formato do próprio recurso no RES.DAT do D2 JP, região alterada × JP (tem de ficar dentro das faixas de texto)
e presença/estado no manifesto de integração. Saída: AUDITORIA_INTEGRIDADE_CG301A-CG311A_21nov.tsv
"""
import csv, hashlib, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402

PT = C.OUT / "candidatas/_pt_CG30x"; REG = PT / "REGISTRO_APROVACOES_CG30x.tsv"; MAN = C.OUT / "MANIFESTO_IMAGENS_FINAIS_18NOV.tsv"
VIG = {"CG301A": "CG301A_pt_APROVADA_21nov.png", **{n: AU.APROV[n] for n in [f"CG3{k:02d}A" for k in range(2, 12)]}}
REGIAO = {"CG301A": (112, 144, 86, 480)}                  # y0, y1, x0, x1 permitidos para mudanças em relação ao JP
REGIAO.update({n: (205, 257, 0, 512) for n in VIG if n != "CG301A"})


def main():
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    res = (C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(); fmt = imagens_pt._formatos(res, {f"{n}.gim" for n in VIG})
    reg = [l.rstrip("\n").split("\t") for l in open(REG, encoding="utf-8")]
    man = {r["recurso"]: r for r in csv.DictReader(open(MAN, encoding="utf-8"), delimiter="\t")}
    linhas = []
    for n, f in VIG.items():
        p = PT / f; b = p.read_bytes(); md5, sha = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
        em_reg = [r for r in reg if len(r) > 4 and r[3] == md5 and r[4] == sha and f in r[2]]
        im = Image.open(p); a = np.array(im.convert("RGBA")); jp = np.array(Image.open(C.JP2 / f"image_event__{n}.gim.png").convert("RGBA"))
        dif = (a != jp).any(-1); ys, xs = np.where(dif); y0, y1, x0, x1 = REGIAO[n]
        fora = dif.copy(); fora[y0:y1, x0:x1] = False
        gim, aviso = encode_to_gim(b, fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA"))
        m = man.get(f"{n}.gim")
        linhas.append(dict(arquivo=n, vigente=f, md5=md5, sha256=sha, registrado_com_hash=bool(em_reg), somente_leitura=not (p.stat().st_mode & 0o222),
                           dimensoes=f"{a.shape[1]}x{a.shape[0]}", dimensoes_jp=f"{jp.shape[1]}x{jp.shape[0]}", modo_png=im.mode, alfa_igual_jp=bool((a[..., 3] == jp[..., 3]).all()),
                           cores=len(np.unique(a.reshape(-1, 4), axis=0)), cores_jp=len(np.unique(jp.reshape(-1, 4), axis=0)), no_res_dat=f"{n}.gim" in fmt,
                           ciclo_png_gim_png_px=int((dd != a).any(-1).sum()), aviso_gim=bool(aviso), px_diferentes_do_jp=int(dif.sum()),
                           regiao_alterada=f"x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}", px_fora_da_regiao_de_texto=int(fora.sum()),
                           manifesto_integracao=(f"DESATUALIZADO: {m['candidata_escolhida']} (md5 {m['md5'][:8]}…)" if m else "AUSENTE")))
        print(linhas[-1])
    with open(C.OUT / "AUDITORIA_INTEGRIDADE_CG301A-CG311A_21nov.tsv", "w", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t"); w.writeheader(); w.writerows(linhas)


if __name__ == "__main__":
    main()
