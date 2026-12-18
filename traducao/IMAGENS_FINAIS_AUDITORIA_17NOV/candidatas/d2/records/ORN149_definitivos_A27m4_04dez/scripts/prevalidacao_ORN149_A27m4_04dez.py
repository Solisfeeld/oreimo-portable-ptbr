#!/usr/bin/env python3
"""ORN149 A27m4 — PRÉ-VALIDAÇÃO técnica (SÓ LEITURA) dos 3 formatos da consolidação A27m4 (04/12), com as MESMAS métricas que
validacao_tecnica_ORN149_22nov_ao.py / validar_candidatas.py gravariam no VALIDACAO_TECNICA.tsv na formalização (tamanho = JP, alfa, cores,
ciclo GIM no formato da textura JP, px ≠ JP, px alterados isolados, px verdes, md5, sha256) — mais a lista dos isolados e a mesma medida
para os arquivos J formalizados no 22NOV_ao e para as consolidações A27m3 e A27m2, para comparação.
NÃO escreve no VALIDACAO_TECNICA.tsv, no manifesto nem na A3. Grava só ORN149_definitivos_A27m4_04dez/preparacao_formalizacao/prevalidacao_tecnica.json.
  build/venv/bin/python prevalidacao_ORN149_A27m4_04dez.py"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace
import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); IF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import imagens_pt  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402

J2 = ROOT / "build/imagens/disco2/jp"; REC = IF / "candidatas/d2/records"
A = REC / "ORN149_definitivos_A27m4_04dez"; M3 = REC / "ORN149_definitivos_A27m3_04dez"; K = REC / "ORN149_definitivos_A27m2_04dez"; J = REC / "ORN149_definitivos_J_03dez"
OUT = A / "preparacao_formalizacao/prevalidacao_tecnica.json"
ITENS = [("image_ornament/ORN149.gim", "ORN149_ornament.png", "image_ornament__ORN149.gim.png"),
         ("image_main/ORN149.gim", "ORN149_main.png", "image_main__ORN149.gim.png"),
         ("CUT_ORN149.gim", "CUT_ORN149.png", "image_cutin__CUT_ORN149.gim.png")]


def mede(arq, jp, f):
    b = arq.read_bytes(); a = np.array(Image.open(arq).convert("RGBA")); j = np.array(Image.open(jp).convert("RGBA")); tam_ok = a.shape == j.shape
    gim, aviso = encode_to_gim(b, f)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA"))
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
    ciclo = int((vis(dd) != vis(a)).any(2).sum())
    mud = (a.astype(int) != j.astype(int)).any(-1)
    viz = cv2.filter2D(mud.astype(np.float32), -1, np.ones((3, 3), np.float32)) - mud
    iso = mud & (viz < 0.5) & (a[..., 3] > 0)
    g = lambda x: int(((x[..., 1] > x[..., 0] + 25) & (x[..., 1] > x[..., 2] + 25) & (x[..., 3] > 60)).sum())
    cores = int(len(np.unique(a.reshape(-1, 4), axis=0)))
    return dict(arquivo=str(arq.relative_to(IF)), md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(), dimensoes=f"{a.shape[1]}×{a.shape[0]}",
                tamanho_igual_jp=bool(tam_ok), alfa=f"{a[..., 3].min()}–{a[..., 3].max()}", cores=cores, formato_gim_jp=str(f),
                ciclo_gim_px=ciclo, aviso_quantizacao=bool(aviso), gim_sha256=hashlib.sha256(gim).hexdigest(),
                px_diferentes_do_jp=int(mud.sum()), isolados=int(iso.sum()),
                isolados_detalhe=[dict(yx=[int(y), int(x)], rgba=a[y, x].tolist(), jp=j[y, x].tolist(),
                                       vizinhos_iguais_rgba=[a[yy, xx].tolist() for yy, xx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)) if 0 <= yy < a.shape[0] and 0 <= xx < a.shape[1]])
                                  for y, x in np.argwhere(iso)],
                verdes=g(a.astype(int)), verdes_base_jp=g(j.astype(int)), tecnico="OK" if tam_ok and cores <= 256 and ciclo == 0 else "VER")


def main():
    assert not OUT.exists(); OUT.parent.mkdir(exist_ok=True)
    res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(); fmt = imagens_pt._formatos(res, {k for k, *_ in ITENS})
    r = dict(aviso="Pré-validação SÓ LEITURA. Nada foi escrito no VALIDACAO_TECNICA.tsv, no manifesto ou na A3. A27m4 (A27m3 + px (39,98) do canal D–R corrigido), pequeno e cut-in = CANDIDATOS (aguardam a aprovação final do Mike).",
             A27m4={}, J_22NOV_ao={}, A27m3={}, A27m2={})
    for chave, nome, jp in ITENS:
        r["A27m4"][chave] = mede(A / nome, J2 / jp, fmt[chave]); r["A27m3"][chave] = mede(M3 / nome, J2 / jp, fmt[chave]); r["J_22NOV_ao"][chave] = mede(J / nome, J2 / jp, fmt[chave]); r["A27m2"][chave] = mede(K / nome, J2 / jp, fmt[chave])
    r["CUT_B_alternativa"] = mede(A / "alternativa_B/CUT_ORN149.png", J2 / ITENS[2][2], fmt[ITENS[2][0]])
    OUT.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8"); OUT.chmod(0o444)
    for lado in ("A27m4", "J_22NOV_ao", "A27m3", "A27m2"):
        for chave, v in r[lado].items():
            print(lado, chave, v["dimensoes"], v["alfa"], v["cores"], v["formato_gim_jp"], v["ciclo_gim_px"], v["px_diferentes_do_jp"], v["isolados"], v["verdes"], v["tecnico"], v["gim_sha256"][:16])
            for d in v["isolados_detalhe"]:
                print("   ", d["yx"], d["rgba"], "jp", d["jp"], "viz", d["vizinhos_iguais_rgba"])


if __name__ == "__main__":
    main()
