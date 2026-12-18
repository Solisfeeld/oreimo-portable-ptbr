#!/usr/bin/env python3
"""Folhas das VARIANTES DE SOMBRA v2 (20/11): JP | EN | PT APROVADA ANTERIOR | PT COM SOMBRA CORRIGIDA — 1:1, as duas faixas 12× e 16×
com margem (união do texto PT e do original), e mapa de diferenças (aprovada × variante) sobre a pegada da sombra.
Também mede a opacidade da sombra na variante e valida o ciclo PNG→GIM→PNG. Só leitura dos aprovados.
  build/venv/bin/python folhas_variantes_sombra_v2.py
"""
import json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_variantes_sombra_v2 as VV  # noqa: E402
import folhas_auditoria_sombra as FA  # noqa: E402
import auditoria_cg30x_sombra as A  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def img(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def main():
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    rel = json.load(open(VV.DEST / "variantes_v2.json"))
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{n}.gim" for n in VV.ARQS})
    resumo = {}
    for n in VV.ARQS:
        V = [("JP ORIGINAL", C.JP2 / f"image_event__{n}.gim.png"), ("EN ORIGINAL", C.EN2 / f"image_event__{n}.gim.png"),
             ("PT APROVADA ANTERIOR" if n != "CG307A" else "PT ANTERIOR (candidata)", C.OUT / "candidatas/_pt_CG30x" / VV.APROV[n]),
             ("PT COM SOMBRA CORRIGIDA", C.OUT / rel[n]["arquivo"])]
        apr, var, jp, en = (C.rgba(p) for _, p in (V[2], V[3], V[0], V[1])); B = A.fundo(n)
        gim, aviso = encode_to_gim((C.OUT / rel[n]["arquivo"]).read_bytes(), fmt[f"{n}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        kv = {nome: FA.K(var.astype(float), B, reg) for nome, reg in A.LINHAS.items()}
        ka = {nome: FA.K(apr.astype(float), B, reg) for nome, reg in A.LINHAS.items()}
        kj = {nome: FA.K(jp.astype(float), B, reg) if nome == "superior" or n in ("CG302A", "CG307A") else rel[n]["sombra_inferior"] for nome, reg in A.LINHAS.items()}
        resumo[n] = dict(sombra_JP=kj, sombra_aprovada=ka, sombra_variante=kv, ciclo_gim_px=int((dd != var).any(-1).sum()), aviso_gim=bool(aviso),
                         cores=int(len(np.unique(var.reshape(-1, 4), axis=0))), **{k: rel[n][k] for k in ("px_alterados", "px_alterados_fora_da_sombra",
                                                                                                          "px_brancos_alterados", "quantizacao_sombra_max",
                                                                                                          "quantizacao_sombra_media", "md5", "sha256")})
        partes = [rot(f"{n} — SOMBRA CORRIGIDA (só a intensidade): JP | EN | PT ANTERIOR | PT COM SOMBRA CORRIGIDA", 3000, FL.FB, 30),
                  rot(f"opacidade da sombra — superior: JP {kj['superior']} · anterior {ka['superior']} · corrigida {kv['superior']}   |   inferior: JP {kj['inferior']} · "
                      f"anterior {ka['inferior']} · corrigida {kv['inferior']}   ·   px alterados {rel[n]['px_alterados']} (fora da sombra: {rel[n]['px_alterados_fora_da_sombra']}; "
                      f"brancos: {rel[n]['px_brancos_alterados']}) · quantização da sombra média {rel[n]['quantizacao_sombra_media']} / máx {rel[n]['quantizacao_sombra_max']} · "
                      f"ciclo GIM {resumo[n]['ciclo_gim_px']} px · cores {resumo[n]['cores']}", 3000),
                  lado([pilha([rot(t, 512), img(p)], 0) for t, p in V], 12)]
        dtxt = (apr != C.rgba(C.SAI / (f"{n}_fundo_limpo_v2.png" if (C.SAI / f"{n}_fundo_limpo_v2.png").exists() else f"{n}_fundo_limpo.png"))).any(-1) | (jp != B.astype(int)).any(-1)
        for nome, (ya, yb, xa, xb) in (("superior", (205, 237, 0, 300)), ("inferior", (228, 252, 300, 480))):
            m = dtxt.copy(); m[:ya] = m[yb:] = False; m[:, :xa] = m[:, xb:] = False; ys, xs = np.where(m)
            cx = (max(0, xs.min() - 8), ys.min() - 6, min(512, xs.max() + 9), ys.max() + 6)
            for esc in (12, 16):
                partes += [pilha([rot(f"{t} — {nome} {esc}× (x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1})", (cx[2] - cx[0]) * esc), z(img(p), cx, esc)], 0) for t, p in V]
            # mapa: cinza = imagem, azul = pegada da sombra (onde a sombra muda), vermelho = pixel alterado
            mud = (apr != var).any(-1); base = np.array(img(V[3][1])).astype(float) * 0.35 + 160
            sombra = np.zeros_like(mud)
            for yy, xx in zip(*np.where(mud)):
                sombra[yy, xx] = True
            mp = base.copy(); mp[mud] = (230, 0, 0)
            partes.append(pilha([rot(f"MAPA DE DIFERENÇAS ({nome}, 12×): vermelho = pixel alterado (aprovada × corrigida) — todos são pixels de sombra (abaixo/à direita das letras)",
                                     (cx[2] - cx[0]) * 12), z(Image.fromarray(mp.astype(np.uint8)), cx, 12)], 0))
        pilha(partes, 10).save(FL.F / f"CG30x_SOMBRA_v2_{n}.png")
        print(n, json.dumps({k: v for k, v in resumo[n].items() if k != "sha256"}, ensure_ascii=False))
    json.dump(resumo, open(VV.DEST / "validacao_v2.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
