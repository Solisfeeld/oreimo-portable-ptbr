#!/usr/bin/env python3
"""ORN149 PODRE — auditoria final da proposta C (escolha artística do Mike, 03/12), comparada com JP, EN, B e E. Só leitura.
Saída: candidatas/d2/records/podre_lettering_rodada_final_03dez/auditoria_C/ (folha + auditoria.json). Não altera nenhuma candidata.
  build/venv/bin/python auditoria_podre_C_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C as REC, B, cel, folha  # noqa: E402
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

D = REC / "podre_lettering_rodada_final_03dez"; OUT = D / "auditoria_C"
SRC = {"JP": B / "jp/image_ornament__ORN149.gim.png", "EN": B / "en/image_ornament__ORN149.gim.png",
       "B": D / "B/ORN149_ornament_B.png", "C": D / "C/ORN149_ornament_C.png", "E": D / "E/ORN149_ornament_E.png"}
ZONAS = {"O–D": (74, 26, 94, 46), "D–R": (86, 36, 106, 56), "R–E": (96, 44, 116, 64), "E–borda": (108, 46, 128, 70)}
V8 = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]])


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def defeitos(o, reg):
    f = o.astype(float); lum = (f[..., :3] * f[..., 3:] / 255).mean(-1)
    branco = (o[..., :3].min(-1) > 200) & (o[..., 3] > 200); caixa = np.zeros((128, 128), bool); caixa[0:75, 44:128] = True
    viz = ndi.convolve(branco.astype(int), np.ones((3, 3)), mode="constant") - branco
    pico = ((lum > ndi.maximum_filter(lum, footprint=V8) + 40) | (lum < ndi.minimum_filter(lum, footprint=V8) - 40)) & reg
    op = o[..., 3] == 255; vo = ndi.convolve(op.astype(int), np.ones((3, 3)), mode="constant") - op
    furo = (~op) & (vo == 8) & reg
    lab, k = ndi.label(branco & caixa, np.ones((3, 3))); sz = ndi.sum(branco & caixa, lab, range(1, k + 1))
    return dict(brancos_soltos=int((branco & (viz == 0) & caixa).sum()), buracos_1px=int((~branco & (viz == 8) & caixa).sum()),
                picos_luminancia=[[int(y), int(x)] for y, x in np.argwhere(pico)],
                alfa_parcial_cercado_de_opacos=dict(total=int(furo.sum()), brancos_alfa_ge_242=int((furo & (o[..., 3] >= 242)).sum()),
                                                    outros=[[int(y), int(x)] + o[y, x].tolist() for y, x in np.argwhere(furo & (o[..., 3] < 242))]),
                componentes_brancos_menores_que_6px=[int(s) for s in sz if s < 6], massa_branca_px=int((branco & caixa).sum()))


def main():
    OUT.mkdir(exist_ok=False)
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    res = dict(fundo_limpo_alfa_nos_pontos_de_alfa_parcial={}, propostas={})
    for n in "BCE":
        o = ld(SRC[n]); reg = np.array(Image.open(D / n / "mascara_regiao.png").convert("L")) > 0
        m = json.loads((D / n / "medidas.json").read_text(encoding="utf-8")); df = defeitos(o, reg)
        res["propostas"][n] = dict(defeitos=df, letras={k: {c: v[c] for c in ("alt", "larg", "area", "inclinacao_graus", "traco_p50", "mancha", "base")}
                                                       | dict(contraforma=[c["area"] for c in v["contraformas"]]) for k, v in m["letras"].items()},
                                   vaos=m["vaos"], borda_dir_E=m["letras"]["E"]["folgas"]["borda_dir"], regioes=m["regioes_protegidas_intactas"],
                                   ciclo_gim=m["ciclo_gim"], cores=m["paleta"]["cores"], cor_transparente=m["cor_transparente"],
                                   brilho_r36=m["brilho_vermelho_forte_r36"], sha256=m["hashes"]["sha256"])
        for y, x, *_ in df["alfa_parcial_cercado_de_opacos"]["outros"] + [p + [0] for p in df["picos_luminancia"]]:
            res["fundo_limpo_alfa_nos_pontos_de_alfa_parcial"][f"{n} ({y},{x})"] = round(float(bg[y, x, 3]), 1)
    res["EN_defeitos"] = defeitos(ld(SRC["EN"]), np.ones((128, 128), bool))
    (OUT / "auditoria.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "auditoria.json").chmod(0o444)
    col = list(SRC)
    lin = [(f"8× {f}", [cel(p, 8, (44, 0, 128, 72), fundo=v) for p in SRC.values()]) for f, v in (("preto", (0, 0, 0)), ("xadrez", "xadrez"))]
    lin += [("1× preto / cinza", [Image.fromarray(np.hstack([np.array(cel(p, 1, fundo=(0, 0, 0))), np.full((128, 6, 3), 70, np.uint8),
                                                             np.array(cel(p, 1, fundo=(128, 128, 128)))])) for p in SRC.values()])]
    folha(col, lin, "ORN149 PODRE — auditoria final da C: JP × EN × B × C × E", OUT / "ORN149_PODRE_auditoria_C_1_comparacao_03dez.png", [])
    lin2 = []
    for z, cx in ZONAS.items():
        for f, v in (("preto", (0, 0, 0)), ("xadrez", "xadrez")):
            lin2.append((f"{z} 16× {f}", [cel(SRC[n], 16, cx, fundo=v) for n in "BCE"]))
    folha(["B", "C", "E"], lin2, "ORN149 PODRE — auditoria final da C: pares e borda a 16×", OUT / "ORN149_PODRE_auditoria_C_2_pares_16x_03dez.png",
          ["xadrez: os bolsões translúcidos entre as letras são os vãos do vórtice no fundo limpo (alfa do fundo 14–127), não falha de composição."])
    sims = [B / "jp/image_main__ORN149.gim.png", B / "en/image_main__ORN149.gim.png"] + [D / n / "SIMULACAO_pequeno_64x48_nao_e_derivado.png" for n in "BCE"]
    folha(["JP", "EN", "SIMULAÇÃO B", "SIMULAÇÃO C", "SIMULAÇÃO E"], [("1× preto", [cel(p, 1, fundo=(0, 0, 0)) for p in sims]),
                                                                    ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in sims]),
                                                                    ("6× xadrez", [cel(p, 6) for p in sims])],
          "ORN149 PODRE — auditoria final da C: pequeno 64×48 (simulação, nada consolidado)", OUT / "ORN149_PODRE_auditoria_C_3_pequeno_03dez.png", [])
    for p in OUT.glob("*.png"):
        if not (IF / "folhas" / p.name).exists():
            shutil.copy2(p, IF / "folhas" / p.name)
    print(json.dumps({n: v["defeitos"] for n, v in res["propostas"].items()}, ensure_ascii=False))
    print(res["fundo_limpo_alfa_nos_pontos_de_alfa_parcial"])


if __name__ == "__main__":
    main()
