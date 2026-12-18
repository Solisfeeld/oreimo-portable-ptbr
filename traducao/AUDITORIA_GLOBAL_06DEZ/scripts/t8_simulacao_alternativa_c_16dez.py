#!/usr/bin/env python3
"""T-8, alternativa C — SIMULAÇÃO VISUAL (16/12/2026). Não é captura do jogo e não altera nada (só leitura).

Folha comparativa dos 5 títulos longos do D1 (No. 06, 08, 18, 46, 64): JP original | EN original | PT-BR vigente | PT-BR alternativa C.

Bases (capturas reais da entrega D1, sw1x, testes/visuais/T8_16dez/):
* PT vigente = captura real sem alteração (sessão 1: orig_no06_p3, orig_no08…64).
* Fundo sem texto = capturas "vazio" da sessão 4 (título e descrição vazios em memória; fundo, ícone, selo e rodapé reais).
  O fundo das páginas é idêntico pixel a pixel entre as capturas (só a seta ▸ muda com o nº de páginas).
* Ícone de outra entrada (No. 06; colunas EN de 08/18): ORN JP 128×128 composto em (296, 40) sobre o fundo recuperado por
  desmistura das 4 capturas "vazio" (validação deixando uma de fora: erro médio ≤ 0,28 nível de 255; impresso).
* Descrição PT corrigida: a REAL do teste em memória (sessão 4, "mod2": descrição com `_` inicial, 24 px abaixo) nos No. 08/18/46/64;
  no No. 06 (pág. 3, sem captura da descrição corrigida) a descrição 2538 da folha aprovada é simulada (escala 0,68 calibrada, +1 px
  medido no jogo) — marcado na folha.
* Título simulado: glifos da fonte da entrega (FONTE_A_agudo_v1_desl2.pgf) um a um, interpolação bilinear, avanço arredondado por
  avanço arredondado por glifo (modo "motor": o que melhor reproduz as capturas reais a 0,82 — o jogo posiciona as letras em pixel
  inteiro), espaço 1,5 px mais estreito (×escala/0,82), sombra preta 85 % em (+1, +1), preenchimento (250, 249, 25). Parâmetros
  ajustados nos 4 títulos reais medidos a 0,82; a folha de validação mostra real × simulado na mesma escala.
* Alternativa C: escala individual = a maior em passos de 0,001 com a tinta do título (sombra incluída) até x 290 (2 px de folga antes
  do limite x 292; o ícone começa em x 296); centro vertical do título mantido (o patch definiria o y).
* JP e EN: não há capturas do D1 JP/EN dessas páginas → simulados sobre o mesmo fundo real (JP: mesma fonte, parâmetros do jogo:
  título 0,82, descrição 0,68 calibrada sem deslocamento; EN: fonte do patch EN (font.pgf), mesmos parâmetros de layout do envpsp EN,
  não calibrada por captura; o EN tem 1 página por entrada).
Uso: t8_simulacao_alternativa_c_16dez.py SAIDA
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(ROOT / "ferramentas"))
import e4_simulacao_dicas as S  # noqa: E402
import envpsp  # noqa: E402
import pgf  # noqa: E402

T8D = ROOT / "testes/visuais/T8_16dez"
C1, C4 = T8D / "s01_entrega_sw1x/capturas", T8D / "s04_entrega_sw1x_mascaras/capturas"
REV = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AG06_dicas_sobre_icone/revisao_E4/REVISAO_DICAS_D1_D2.tsv"
ICX, ICY, LIM, ALVO = 296, 40, 292, 290
CASOS = [  # no, token título, página mostrada, token da descrição dessa página, fim real medido do título vigente
    ("06", 2534, 3, "2538", 341), ("08", 2542, 1, "2544", 322), ("18", 2578, 1, "2580", 363),
    ("46", 2670, 1, "2672", 315), ("64", 2728, 1, "2730", 359)]
VAZIO = ("08", "18", "46", "64")
F13 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
G_EN = pgf.ler((ROOT / "build/extraido/disco1_en/font.pgf").read_bytes(), com_pixels=True)[1]


def rgb(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def icone(no):
    return np.asarray(Image.open(ROOT / f"build/imagens/jp/image_ornament__ORN{no}.gim.png").convert("RGBA"), np.float32)


V = {n: rgb(C4 / f"vazio_no{n}_a.png") for n in VAZIO}


def fundo_icone(nums):
    melhor, bg = np.full((128, 128), 9.0), np.full((128, 128, 3), np.nan, np.float32)
    for n in nums:
        a, v = icone(n)[..., 3:] / 255, V[n][ICY:ICY + 128, ICX:ICX + 128]
        est = (v - a * icone(n)[..., :3]) / np.maximum(1 - a, 1e-6)
        sel = (a[..., 0] < melhor) & (a[..., 0] < 0.9)
        bg[sel], melhor[sel] = est[sel], a[..., 0][sel]
    return bg


def validar_desmistura():
    r = {}
    for n in VAZIO:
        bg = fundo_icone([k for k in VAZIO if k != n]); a = icone(n)[..., 3:] / 255
        rec = a * icone(n)[..., :3] + (1 - a) * bg; ok = ~np.isnan(rec).any(2)
        r[n] = round(float(np.abs(rec - V[n][ICY:ICY + 128, ICX:ICX + 128])[ok].mean()), 3)
    return r


BG = fundo_icone(VAZIO)
_nan = np.isnan(BG).any(2)
BG[_nan] = np.nanmean(BG.reshape(-1, 3), 0)   # 516 px cobertos pelos 4 ícones; sob o ORN06 só 6 px não opacos (alfa ≥ 254)


def trocar_icone(base, no):
    out = base.copy(); a = icone(no)[..., 3:] / 255
    out[ICY:ICY + 128, ICX:ICX + 128] = a * icone(no)[..., :3] + (1 - a) * BG
    return out


def alfa_titulo(txt, esc, yb, G=None, x0=55):
    G = G or S.G
    a = np.zeros((272, 480), np.float32); pen = float(x0)
    for ch in txt:
        g = G[ord(ch)]
        if g.w and g.h:
            px = Image.fromarray((np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w) * 17).astype(np.uint8), "L")
            w, h = max(1, round(g.w * esc)), max(1, round(g.h * esc))
            px = np.asarray(px.resize((w, h), Image.BILINEAR), np.float32) / 255
            x, y = int(round(pen + g.left * esc)), int(round(yb - g.top * esc))
            r = a[y:y + h, x:x + w]; np.maximum(r, px[:r.shape[0], :r.shape[1]], out=r)
        pen += round(g.avanco[0] / 64 * esc) + (-1.5 * esc / 0.82 if ch == " " else 0)   # avanço arredondado por glifo (melhor ajuste)
    return a


def alfa_uniforme(txt, esc, yb, x0=55, ss=4):
    """modo "uniforme": linha inteira desenhada na resolução nativa (4× supersample) e reduzida de uma vez (posição sub-pixel);
    espaço 2,4 px nativos mais estreito (ajuste nas capturas). Reproduz pior as capturas a 0,82 que o modo motor (impresso)."""
    asc = 40; W = int(sum(S.G[ord(c)].avanco[0] for c in txt) / 64) + 20
    a = np.zeros((60 * ss, W * ss), np.float32); pen = 2.0
    for ch in txt:
        g = S.G[ord(ch)]
        if g.w and g.h:
            px = np.kron(np.frombuffer(g.pixels, np.uint8).reshape(g.h, g.w).astype(np.float32) * 17, np.ones((ss, ss), np.float32))
            x, y = int(round((pen + g.left) * ss)), (asc - g.top) * ss
            r = a[y:y + g.h * ss, x:x + g.w * ss]; np.maximum(r, px[:r.shape[0], :r.shape[1]], out=r)
        pen += g.avanco[0] / 64 + (-2.4 if ch == " " else 0)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "L")
    fx, fy = (x0 - 2 * esc) % 1, (yb - asc * esc) % 1
    nw, nh = int(np.ceil(W * esc)) + 2, int(np.ceil(60 * esc)) + 2
    big = Image.new("L", (int(nw / esc * ss) + ss, int(nh / esc * ss) + ss), 0)
    big.paste(im, (int(round(fx / esc * ss)), int(round(fy / esc * ss))))
    sm = np.asarray(big.resize((round(big.width * esc / ss), round(big.height * esc / ss)), Image.BILINEAR), np.float32) / 255
    tot = np.zeros((272, 480), np.float32); X, Y = int(np.floor(x0 - 2 * esc)), int(np.floor(yb - asc * esc))
    r = tot[Y:Y + sm.shape[0], X:X + sm.shape[1]]; r[:] = sm[:r.shape[0], :r.shape[1]]
    return tot


def desenhar_titulo(base, txt, esc, G=None, modo="motor"):
    yb = 50.0 + 6.5 * esc / 0.82            # a 0,82: base 56,5; centro vertical (≈ y 50) mantido nas outras escalas
    A = alfa_titulo(txt, esc, yb, G) if modo == "motor" else alfa_uniforme(txt, esc, yb)
    As = np.roll(np.roll(A, 1, 0), 1, 1)
    out = base * (1 - 0.85 * As[..., None])
    out = out * (1 - A[..., None]) + A[..., None] * np.array([250, 249, 25], np.float32)
    tinta = (A > 0.02) | (As > 0.02)
    return out, tinta


def desenhar_descricao(base, linhas, y0, G=None):
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8))
    if G is not None:
        G0, S.G = S.G, G
    try:
        for k, l in enumerate(linhas):
            if l:
                S.desenhar_texto(im, l, 55, y0 + 24 * k, 0.68, cor=(40, 40, 40))
    finally:
        if G is not None:
            S.G = G0
    return np.asarray(im, np.float32)


def textos():
    out = {}
    for lingua in ("jp", "en"):
        h, t = envpsp.tokenize((ROOT / f"build/extraido/disco1_{lingua}/envpsp.dat").read_bytes())
        i = 2516
        for no in range(1, 65):
            n = t[i + 1][1]; out[(lingua, no)] = (t[i][1], [t[i + 2 + k][1] for k in range(n)]); i += 2 + n
    pt = {r[0]: r[3] for r in csv.reader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8"), delimiter="\t")}
    rev = {r["token"]: r["pt_revisado"] for r in csv.DictReader(open(REV, encoding="utf-8"), delimiter="\t") if r["disco"] == "1"}
    return out, pt, rev


def escala_c(txt, modo="motor"):
    s = round(0.82 * (ALVO - 56) / 300, 3) + 0.2      # começa acima e desce
    while s > 0.4:
        _, t = desenhar_titulo(np.zeros((272, 480, 3), np.float32), txt, s, modo=modo)
        if np.where(t.any(0))[0].max() <= ALVO:
            return s, int(np.where(t.any(0))[0].max()), t
        s = round(s - 0.001, 3)
    raise RuntimeError(txt)


def rotular(im, l1, l2="", cor=(255, 255, 255)):
    c = Image.new("RGB", (im.width, im.height + 36), (28, 28, 28)); d = ImageDraw.Draw(c)
    d.text((5, 2), l1, fill=cor, font=F13); d.text((5, 18), l2, fill=(200, 200, 200), font=F13)
    c.paste(im, (0, 36)); return c


def u8(a):
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def main():
    sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True)
    TX, PT, REVT = textos()
    reg = dict(desmistura_erro_medio=validar_desmistura(), casos=[])
    linhas_folha, faixas = [], []
    for no, tok, pag, dtok, fim_real in CASOS:
        n = int(no)
        jp_tit, jp_pags = TX[("jp", n)]; en_tit, en_pags = TX[("en", n)]; pt_tit = PT[str(tok)]
        # fundos sem texto
        if no == "06":
            real = rgb(C1 / "orig_no06_p3_a.png")
            base_pt = trocar_icone(V["46"], "06")            # página única no fundo (sem ▸), como a pág. 3/3
            base_pt[:, :52] = real[:, :52]                   # selo "página 3" e seta ◂ da captura real
            base_pt[:38] = real[:38]; base_pt[242:] = real[242:]
            desc_c = desenhar_descricao(base_pt, [""] + REVT[dtok].split("_"), 93)   # `_` inicial = 1 linha em branco
            desc_c_origem = "descrição simulada (folha aprovada, 2538 + `_` inicial)"
        else:
            real = rgb(C1 / f"orig_no{no}_a.png")
            base_pt = V[no].copy()
            mod2 = rgb(C4 / f"mod2_no{no}_a.png"); desc_c = mod2.copy(); desc_c[:76] = V[no][:76]
            desc_c_origem = "descrição REAL do teste em memória (24 px abaixo)"
        base_en = trocar_icone(V["46"], no) if no in ("06", "08", "18") else V[no].copy()
        # colunas
        jp_desc = jp_pags[pag - 1].split("_")
        jp_img, _ = desenhar_titulo(desenhar_descricao(base_pt, jp_desc, 93), jp_tit, 0.82)
        en_img, en_t = desenhar_titulo(desenhar_descricao(base_en, en_pags[0].split("_"), 93, G_EN), en_tit, 0.82, G_EN)
        s, fim_c, tinta_c = escala_c(pt_tit)
        c_img, _ = desenhar_titulo(desc_c, pt_tit, s)
        su, fim_u, tinta_u = escala_c(pt_tit, "uniforme")
        u_img, _ = desenhar_titulo(desc_c, pt_tit, su, modo="uniforme")
        area_icone = int(tinta_c[ICY:ICY + 128, ICX - 4:ICX + 128].sum())
        en_fim = int(np.where(en_t.any(0))[0].max())
        reg["casos"].append(dict(no=no, token=tok, pagina=pag, jp=jp_tit, en=en_tit, pt=pt_tit, fim_real_vigente=fim_real,
                                 escala_c=s, tamanho_relativo=round(s / 0.82, 3), fim_c=fim_c, tinta_titulo_c_x292_mais=area_icone,
                                 en_fim_simulado=en_fim, descricao_c=desc_c_origem, escala_c_uniforme=su,
                                 tamanho_relativo_uniforme=round(su / 0.82, 3), fim_c_uniforme=fim_u,
                                 tinta_uniforme_x292_mais=int(tinta_u[ICY:ICY + 128, ICX - 4:ICX + 128].sum())))
        cols = [rotular(u8(jp_img), f"No. {no} — JP original (SIMULAÇÃO)", f"pág. {pag}/{len(jp_pags)}; título 0,82"),
                rotular(u8(en_img), f"No. {no} — EN original (SIMULAÇÃO, fonte EN)", f"pág. única do EN; título até x {en_fim}"),
                rotular(u8(real), f"No. {no} — PT-BR vigente (CAPTURA REAL)", f"título até x {fim_real}: {fim_real - LIM} px além de x 292"),
                rotular(u8(c_img), f"No. {no} — PT-BR alternativa C (SIMULAÇÃO)",
                        f"escala {s:.3f} ({s / 0.82:.0%}); título até x {fim_c}; descr. " + ("simulada" if no == "06" else "real (teste em memória)"), cor=(255, 255, 120))]
        linha = Image.new("RGB", (4 * 480 + 3 * 6, cols[0].height), (14, 14, 14))
        for k, c in enumerate(cols):
            linha.paste(c, (k * 486, 0))
        linhas_folha.append(linha)
        # faixa ampliada do título: vigente × C
        z = lambda a: u8(a).crop((0, 28, 440, 72)).resize((880, 88), Image.NEAREST)
        faixas.append((no, s, su, z(real), z(c_img), z(u_img)))
    # folha principal
    W = linhas_folha[0].width; H = sum(l.height + 6 for l in linhas_folha) + 40
    F = Image.new("RGB", (W, H), (14, 14, 14)); d = ImageDraw.Draw(F)
    d.text((8, 10), "T-8 · alternativa C (redução individual do título) — SIMULAÇÃO; só a 3ª coluna é captura real do jogo. "
                    "Tamanho 1:1 (480×272). Nada foi alterado no EBOOT, fontes, textos, manifesto ou ISOs.", fill=(255, 255, 255), font=FB)
    y = 40
    for l in linhas_folha:
        F.paste(l, (0, y)); y += l.height + 6
    F.save(sai / "FOLHA_T8_alternativa_C_JP_EN_PT_vigente_PT_C_1x.png")
    # folha ampliada dos títulos
    hz = 88 + 22
    Z = Image.new("RGB", (880 * 3 + 24, 40 + len(faixas) * (hz + 8)), (14, 14, 14)); d = ImageDraw.Draw(Z)
    d.text((8, 10), "Títulos ampliados 2× (vizinho mais próximo): PT-BR vigente (captura real) × alternativa C (simulação): motor estimado "
                    "(validado nas capturas a 0,82) e redução uniforme (ideal)", fill=(255, 255, 255), font=FB)
    y = 40
    for no, s, su, a, b, c in faixas:
        d.text((4, y), f"No. {no} — vigente (captura real)", fill=(255, 255, 255), font=F13)
        d.text((892, y), f"No. {no} — C, motor estimado: escala {s:.3f} ({s / 0.82:.0%})", fill=(255, 255, 120), font=F13)
        d.text((1784, y), f"No. {no} — C, redução uniforme: escala {su:.3f} ({su / 0.82:.0%})", fill=(160, 220, 255), font=F13)
        Z.paste(a, (0, y + 20)); Z.paste(b, (892, y + 20)); Z.paste(c, (1784, y + 20)); y += hz + 8
    Z.save(sai / "FOLHA_T8_alternativa_C_titulos_ampliados_2x.png")
    # validação do simulador do título (real × simulado a 0,82)
    vrows, mae = [], {}
    for no, tok, *_ in CASOS[1:]:
        real = rgb(C1 / f"orig_no{no}_a.png"); sim, _ = desenhar_titulo(V[no], PT[str(tok)], 0.82)
        simu, _ = desenhar_titulo(V[no], PT[str(tok)], 0.82, modo="uniforme")
        mae[no] = dict(motor=round(float(np.abs(sim - real)[36:66, 50:380].mean()), 2),
                       uniforme=round(float(np.abs(simu - real)[36:66, 50:380].mean()), 2))
        vrows += [u8(real).crop((50, 34, 380, 66)), u8(sim).crop((50, 34, 380, 66))]
    VI = Image.new("RGB", (330 * 2 + 150, len(vrows) * 32 + 40), (14, 14, 14)); d = ImageDraw.Draw(VI)
    d.text((8, 10), "Validação do simulador: real (cima) × simulado (baixo), escala 0,82", fill=(255, 255, 255), font=F13)
    for k, im in enumerate(vrows):
        VI.paste(im.resize((660, 64), Image.NEAREST) if False else im, (140, 40 + k * 32))
        d.text((6, 48 + k * 32), ("real " if k % 2 == 0 else "simulado ") + CASOS[1 + k // 2][0], fill=(220, 220, 220), font=F13)
    VI = VI.resize((VI.width * 2, VI.height * 2), Image.NEAREST)
    VI.save(sai / "FOLHA_T8_validacao_simulador_titulo_2x.png")
    reg["validacao_titulo_erro_medio_0_82"] = mae
    json.dump(reg, open(sai / "medidas_alternativa_C.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(reg, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
