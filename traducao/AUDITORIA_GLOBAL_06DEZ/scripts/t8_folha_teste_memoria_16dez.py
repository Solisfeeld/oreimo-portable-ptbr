#!/usr/bin/env python3
"""T-8 — folhas e medidas do teste temporário em memória (16/12/2026). Só leitura das capturas reais do PPSSPP.

Entradas (capturas do servidor_comandos, buffer _a; software 1×, ISO entregue do D1):
  S1 = sessão 1 (save do cartão isolado, fundo "Sala de estar"): orig_noNN (entrega), mod_noNN (memória), lista_*, alt_* (códigos)
  S2/S3 = sessões 2 e 3 (jogo normal até o BKIR_0058A): janela_sel1 (barra original) e w_sel (barra com a sonda)
  S4 = sessão 4 (mesmo save da S1): mod2_noNN (memória) e vazio_noNN (mesma tela sem título nem descrição)
Medidas (máscara de tinta = |mod2 − vazio| > LIMIAR em algum canal; mesmo fundo e mesmo ícone):
  tinta na área pontilhada da simulação (x 296–440, y 40–170), separada em título (y < 76) e descrição; tinta no rodapé (y ≥ 244);
  fim do título (x), 1ª e última linha da descrição (y). Comparadas com a máscara da simulação aprovada (mesmo texto da descrição).
Uso: t8_folha_teste_memoria_16dez.py S1 S2 S3 S4 SAIDA   (S2/S3 = janela de Record: original / sonda; S4 = máscaras mod2 × vazio)
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import t8_dicas_titulos_longos_layout_15dez as T8  # noqa: E402

PAGS = [("08", "2542"), ("18", "2578"), ("22", "2593"), ("46", "2670"), ("64", "2728")]
CAIXA, RODAPE_Y, LIMIAR = T8.CAIXA, T8.RODAPE_Y, 12
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)


def cap(d, nome):
    return Image.open(Path(d) / "capturas" / f"{nome}_a.png").convert("RGB")


def pontilhado(im):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = CAIXA
    for x in range(x0, x1, 6):
        d.line([(x, y0), (x + 3, y0)], fill=(255, 0, 255)); d.line([(x, y1), (x + 3, y1)], fill=(255, 0, 255))
    for y in range(y0, y1, 6):
        d.line([(x0, y), (x0, y + 3)], fill=(255, 0, 255)); d.line([(x1, y), (x1, y + 3)], fill=(255, 0, 255))
    d.line([(0, RODAPE_Y), (479, RODAPE_Y)], fill=(0, 160, 255))
    return im


def sim_paginas():
    """páginas 'depois' da folha aprovada (mesma geração do t8_…_layout_15dez.py) -> {token: (imagem, máscara)}"""
    import csv
    ROOT = T8.ROOT
    env = {r[0]: r for r in csv.reader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8", newline=""), delimiter="\t")}
    rev = list(csv.DictReader(open(T8.CT.REV, encoding="utf-8"), delimiter="\t"))
    desc = {r["token"]: r["pt_revisado"].split("_") for r in rev if r["disco"] == "1"}
    cap_jp, cap_pt = Image.open(T8.S.CAP_JP).convert("RGB"), Image.open(T8.S.CAP_PT).convert("RGB")
    P = dict(escala=0.68, x0=55, y0=92.0, passo=24.0, escala_tit=0.81, y_tit=56.0, cap_pt=cap_pt)
    fundo = T8.S.tile(cap_jp, 0, 0)
    out = {}
    for _, t in PAGS:
        dtok = next(k for k in (str(int(t) + 2), str(int(t) + 3), str(int(t) + 1)) if k in desc)
        im, m = T8.pagina(fundo, (1, t), T8.quebrar(env[t][3], P, t), desc[dtok], P, f"SIMULAÇÃO aprovada {t}")
        out[t] = (im, m)
    return out


def medir(m, m_tit=None):
    x0, y0, x1, y1 = CAIXA
    ys = np.where(m.any(1))[0]
    r = dict(tinta_area_icone=int(m[y0:y1 + 1, x0:x1 + 1].sum()), tinta_rodape=int(m[RODAPE_Y:].sum()),
             ultima_y=int(ys.max()) if len(ys) else None)
    tb = m[:76]; xs = np.where(tb.any(0))[0]
    r["titulo_fim_x"] = int(xs.max()) if len(xs) else None
    r["tinta_area_icone_titulo"] = int(m[y0:76, x0:x1 + 1].sum())
    r["tinta_area_icone_descricao"] = int(m[76:y1 + 1, x0:x1 + 1].sum())
    d = m[76:]; dy = np.where(d.any(1))[0]
    r["descricao_primeira_y"] = int(dy.min()) + 76 if len(dy) else None
    return r


def rotular(im, txt, w=480):
    c = Image.new("RGB", (w, 22), (30, 30, 30)); ImageDraw.Draw(c).text((6, 3), txt, fill=(255, 255, 255), font=F)
    g = Image.new("RGB", (w, im.height + 22)); g.paste(c, (0, 0)); g.paste(im, (0, 22)); return g


def grade(linhas, titulo):
    w = sum(i.width for i in linhas[0]) + 8 * (len(linhas[0]) - 1)
    h = sum(r[0].height for r in linhas) + 8 * len(linhas) + 30
    g = Image.new("RGB", (w, h), (18, 18, 18)); ImageDraw.Draw(g).text((8, 6), titulo, fill=(255, 255, 255), font=FB)
    y = 30
    for r in linhas:
        x = 0
        for i in r:
            g.paste(i, (x, y)); x += i.width + 8
        y += r[0].height + 8
    return g


def main():
    s1, s2, s3, s4, sai = (Path(a) for a in sys.argv[1:6]); sai.mkdir(parents=True, exist_ok=True)
    sim = sim_paginas()
    med, linhas = [], []
    for no, t in PAGS:
        o, mo = cap(s1, f"orig_no{no}"), cap(s1, f"mod_no{no}")
        m2, vz = cap(s4, f"mod2_no{no}"), cap(s4, f"vazio_no{no}")
        mask = (np.abs(np.asarray(m2, int) - np.asarray(vz, int)).max(2) > LIMIAR)
        simi, simm = sim[t]
        r = dict(no=no, token=t, jogo=medir(mask), simulacao=medir(simm))
        # posição das linhas da descrição: jogo × simulação (y da 1ª tinta de cada faixa de 24 px a partir da 1ª linha)
        med.append(r)
        mk = Image.fromarray((mask * 255).astype("uint8")).convert("RGB")
        linhas.append([rotular(o, f"No. {no} ENTREGA (jogo, sw1x)"), rotular(mo, f"No. {no} MEMÓRIA (jogo, sw1x)"),
                       rotular(pontilhado(mo.copy()), "MEMÓRIA + guias de conferência"),
                       rotular(pontilhado(mk), f"tinta do texto no jogo: ícone {r['jogo']['tinta_area_icone']} px, rodapé {r['jogo']['tinta_rodape']} px"),
                       rotular(simi.crop((0, 0, 480, 272)) if simi.size != (480, 272) else simi, "SIMULAÇÃO aprovada (15/12)")])
    grade(linhas, "T-8 — teste em memória no PPSSPP (ISO entregue do D1, só leitura; software 1×) — entrega × memória × simulação").save(
        sai / "FOLHA_T8_paginas_entrega_memoria_simulacao_sw1x.png")
    # folha 2: efeitos colaterais e códigos de quebra no título (recortes ampliados ×2, sem suavização)
    def z(im, caixa, rot):
        c = im.crop(caixa); c = c.resize((c.width * 2, c.height * 2), Image.NEAREST); return rotular(c, rot, c.width)
    L = (0, 180, 480, 225)    # linha "No. 08" na lista (cursor nela; mesma navegação nos dois estados, sessão 4)
    T = (0, 30, 480, 75)      # faixa do título na página
    B = (0, 0, 480, 30)       # barra da seleção antes do USAR?
    lin2 = [[z(cap(s4, "lista_orig2_no08"), L, "Lista O.R.E. — ENTREGA"), z(cap(s4, "lista_mod2_no08"), L, "Lista O.R.E. — MEMÓRIA ('_' na palavra-chave)")],
            [z(cap(s1, "orig_no08"), T, "título — ENTREGA"), z(cap(s1, "mod_no08"), T, "título — '_' (U+005F, o da descrição)")],
            [z(cap(s1, "alt_FF3F_no08"), T, "título — U+FF3F (sublinhado largo, a quebra das falas)"), z(cap(s1, "alt_0A_no08"), T, "título — quebra real (U+000A)")],
            [z(cap(s2, "janela_sel1"), B, "barra antes do USAR? — ENTREGA (O.R.E. 21)"), z(cap(s3, "w_sel"), B, "barra antes do USAR? — SONDA ('_' no 1º espaço)")]]
    grade(lin2, "T-8 — efeitos colaterais da quebra na palavra-chave (capturas reais, software 1×, ampliadas ×2 sem suavização)").save(
        sai / "FOLHA_T8_efeitos_colaterais_lista_titulo_barra_sw1x.png")
    json.dump(med, open(sai / "medidas_teste_memoria.json", "w"), ensure_ascii=False, indent=1)
    for r in med:
        print(r["no"], r["token"], "jogo", r["jogo"], "| sim", r["simulacao"])


if __name__ == "__main__":
    main()
