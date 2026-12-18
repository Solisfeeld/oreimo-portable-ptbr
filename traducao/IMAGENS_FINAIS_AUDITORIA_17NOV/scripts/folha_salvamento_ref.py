#!/usr/bin/env python3
"""FOLHA (22/11) — DADOS DE SALVAMENTO / DADOS DE INSTALAÇÃO com a prioridade do Mike (EN → PT aprovado → referência dele).
JP · EN · PT aprovado (DADOS DE INSTALAÇÃO) · referência do Mike (registrada na grade do ícone por média de área) · nova candidata,
em 1× (nativo), 4×, 12× e 24× (vizinho mais próximo). Inventário de origem das letras + prova de incompatibilidade do EN. Só leitura.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import icones_sistema_pt as I  # noqa: E402
import icones_salvamento_ref as S  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_ICONES_SISTEMA"; L = 3000
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
PX = I.PX


def im(p):
    return Image.open(p).convert("RGB")


def z(img, box, e):
    c = img.crop(box); return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def main():
    R = json.load(open(SAI / "salvamento_ref_mike.json"))
    cap = np.array(Image.open(S.REF).convert("RGB")).astype(np.float32)
    jp2 = np.array(Image.open(PX / f"{I.JP['D2_save_ICON0']}.png").convert("RGB")).astype(np.float32)
    p = [R["registro"][k] for k in ("sx", "sy", "tx", "ty")]
    ref_nat = Image.fromarray(np.clip(S.hires(cap, p, 0, 80).reshape(80, S.HR, 144, S.HR, 3).mean((1, 3)), 0, 255).astype(np.uint8))
    casos = [("D1 first.dat save/ICON0 — セーブデータ → DADOS DE SALVAMENTO", PX / f"{I.JP['D1_save_ICON0']}.png", PX / "66545a7b6888722fa56c0057fbaf2cdf.png",
              SAI / "D1_save_ICON0_DADOS_DE_SALVAMENTO_ref_mike_22nov.png"),
             ("D2 first.dat save/ICON0 — セーブデータ → DADOS DE SALVAMENTO", PX / f"{I.JP['D2_save_ICON0']}.png", PX / f"{I.JP['D2_save_ICON0']}.png",
              SAI / "D2_save_ICON0_DADOS_DE_SALVAMENTO_ref_mike_22nov.png"),
             ("D2 /PSP_GAME/INSDIR/ICON0 e first.dat save/ICON1 — インストールデータ (o EN pôs SAVE DATA) → DADOS DE INSTALAÇÃO", PX / f"{I.JP['D2_INSDIR']}.png",
              PX / "317caaae1bd8b9e6649b08b07be69887.png", SAI / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png")]
    apr = im(OUT / "candidatas/d1/ICON0.PNG")
    v = R["validacao_letras_comuns"]
    P = [rot("ÍCONES DE SALVAMENTO / INSTALAÇÃO — prioridade EN → PT aprovado → referência do Mike (22/11; candidatas, nada aprovado)", L, FL.FB, 24),
         rot("INVENTÁRIO DE ORIGEM — DADOS DE INSTALAÇÃO: D A D O S · D E · I N S T A L A Ç Ã O = PT APROVADO (legenda do ICON0 do D1, inteira). "
             "DADOS DE SALVAMENTO: D A D O S · D E · S A L · A · E N T O = PT APROVADO; V e M = REFERÊNCIA DO MIKE (únicas que faltam). EN: nenhuma (incompatível, abaixo).", L, FL.FT, 18),
         rot(f"Referência → mesma cadeia da legenda aprovada: registro pelo logotipo (erro {R['registro']['erro_medio']}); escala UNIFORME {R['altura']['fator_uniforme']} "
             f"(corpo {R['altura']['corpo_ref_px']} px → 9, o da aprovada antes do +1); afinamento 0,10/0,45 px; corpo +1 px. "
             "Validação nas letras comuns (correlação com a aprovada): " + ", ".join(f"{c} {x['correlacao']}" for c, x in v.items()), L, FL.FT, 18)]
    # prova EN incompatível (12×): EN 'SAVE DATA' × aprovada
    en = im(PX / "66545a7b6888722fa56c0057fbaf2cdf.png")
    P.append(rot("EN × PT aprovado, 12× — mesma altura de versal, mas o EN é outra família, LARGA (S 9 · A 10 · V 9 · E 9 colunas × 6–7 da aprovada): misturar daria letras 35–40 % mais largas", L, FL.FB, 16))
    P.append(lado([pilha([rot("EN 'SAVE' (x 28–66)", 300), z(en, (28, 62, 66, 76), 12)], 0), pilha([rot("PT aprovado 'DADOS' (x 10–48)", 300), z(apr, (10, 62, 48, 76), 12)], 0)], 20))
    for t, jp, enp, pt in casos:
        J, E, T = im(jp), im(enp), im(pt)
        quadros = [("JP", J), ("EN", E), ("PT aprovado (D1 INSTALAÇÃO)", apr), ("referência Mike (registrada)", ref_nat), ("NOVA candidata", T)]
        P.append(rot(t, L, FL.FB, 20))
        P.append(lado([pilha([rot(n, 150), x], 0) for n, x in quadros], 12))
        P.append(rot("4× (legenda, x 0–144, y 58–80)", L, FL.FB, 15))
        P.append(pilha([lado([rot(n, 260), z(x, (0, 58, 144, 80), 4)], 6) for n, x in quadros], 4))
        P.append(rot("12× (x 60–144)", L, FL.FB, 15))
        P.append(pilha([lado([rot(n, 260), z(x, (60, 61, 144, 77), 12)], 6) for n, x in quadros[2:]], 4))
    T = im(casos[0][3])
    letras = dict((c, x) for c, x in R["composicao"]["letras"] if c in "VM")
    xv, xm = [x for c, x in R["composicao"]["letras"] if c == "V"][0], [x for c, x in R["composicao"]["letras"] if c == "M"][0]
    P.append(rot("24× — L-V-A (V da referência) e A-M-E (M da referência) na candidata do D1 · à direita, a referência registrada na MESMA COLUNA da textura (a referência tem outra diagramação: as letras dela ficam deslocadas)", L, FL.FB, 18))
    for (a, b) in ((xv - 6, xv + 15), (xm - 7, xm + 16)):
        P.append(lado([pilha([rot("candidata", 300), z(T, (a, 62, b, 76), 24)], 0), pilha([rot("referência (registrada)", 300), z(ref_nat, (a, 62, b, 76), 24)], 0)], 20))
    o = OUT / "folhas/ICONES_SALVAMENTO_ref_mike_22nov.png"; pilha(P, 8).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
