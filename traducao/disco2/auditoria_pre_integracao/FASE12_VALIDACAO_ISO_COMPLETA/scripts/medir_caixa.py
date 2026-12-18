#!/usr/bin/env python3
"""Fase 12: conferência MÉTRICA de uma caixa de texto capturada no PPSSPP (480×272), sem OCR e sem ler o texto.

Por que métrica: as 20 falas com caixa nova e as 3 linhas com escala são de conteúdo reservado para revisão humana
(critério do projeto). A conferência técnica de exibição é feita comparando a geometria da tinta do texto na captura com
a geometria prevista pela tabela de avanço de glifos do construtor (oreimo_core.fontmap via construir.width), linha a linha:

  * linhas presentes: há tinta de texto nas faixas das linhas esperadas, e não há numa linha a mais;
  * fim de cada linha: x medido da última coluna com tinta × x previsto (modelo linear calibrado em 700+ linhas da Fase 10:
    narração x = 60,96 + 0,7488·u; fala x = 68,85 + 0,7451·u + 6,04 na última linha, por causa do 」). Uma letra a menos
    desloca o fim em ≥ 3,7 px (o glifo mais estreito, 5 u); tolerância ±2,5 px;
  * espaços entre palavras: cada espaço previsto tem de coincidir (−2,5…+3,5 px) com um trecho de ≥ 2 colunas sem tinta;
    uma letra perdida no meio da linha desloca os espaços seguintes;
  * início da linha (x da 1ª tinta) e limite direito (última tinta ≤ x 425: área segura; estrelas da caixa em x ≈ 426+);
  * placa do locutor: assinatura da região do nome (comparada entre as caixas da mesma fala e com outras falas do mesmo
    locutor na mesma execução).

Máscara do texto: preenchimento claro neutro (≈ 184,180,175) com contorno escuro a ≤ 2 px (exclui o fundo vazado pela caixa).
"""
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, "/home/mike/Documentos/Oreimo/build/fase11/raiz/ferramentas")
import construir as C  # noqa: E402  (construtor da raiz isolada da Fase 11: o mesmo que gerou a ISO de ensaio)
import oreimo_script as osc  # noqa: E402

LINHAS_Y = [(211, 228), (232, 249), (253, 270)]
X0, X1 = 52, 442
NARR = (60.96, 0.7488)
FALA = (68.85, 0.7451, 6.04)
LIMITE_DIREITO = 425
# mediana do desvio do fim da linha conforme o ÚLTIMO glifo (calibração nas capturas da Fase 10, glifos com ≥ 10 amostras):
# a tinta de cada glifo termina num ponto diferente do avanço; o desvio corrigido é desvio − mediana do glifo
CORR_ULTIMO = {"」": -0.4, ".": 0.2, "o": 0.4, "a": 0.4, ",": 0.2, "r": 0.2, "?": 0.4, "!": -0.9, "e": 0.85, "s": -0.4,
               "u": 0.1, "i": -0.4}
TOL = 2.5   # px: calibrado na Fase 10 (falso alarme 6,6% em capturas com problema de captura; 1 letra a menos escapa em 2,2%)
PLACA = (4, 190, 200, 210)   # x0, y0, x1, y1 da placa do nome


def mascara(caminho):
    im = np.array(Image.open(caminho).convert("RGB")).astype(int)
    mx, mn = im.max(axis=2), im.min(axis=2)
    claro = (mn > 140) & ((mx - mn) < 40)
    escuro = (mx < 90) & ((mx - mn) < 40)
    d = escuro.copy()
    for dy in (-2, -1, 0, 1, 2):
        for dx in (-2, -1, 0, 1, 2):
            d |= np.roll(np.roll(escuro, dy, 0), dx, 1)
    return claro & d, im


def placa(im):
    x0, y0, x1, y1 = PLACA
    r = im[y0:y1, x0:x1]
    mx, mn = r.max(axis=2), r.min(axis=2)
    m = (mn > 200)   # nome em branco
    return m


def u_linha(s):
    return C.width(s, False)


def prever(linhas, fala):
    """-> lista de (x_fim_previsto, [x_centro_de_cada_espaço], origem)"""
    out = []
    for i, ln in enumerate(linhas):
        if fala:
            c, k, fecha = FALA
            xf = c + k * u_linha(ln) + (fecha if i == len(linhas) - 1 else 0)
        else:
            c, k = NARR
            xf = c + k * u_linha(ln)
        esp = []
        for mt in re.finditer(" ", ln):
            pre = ln[:mt.start()]
            # dentro de um comando de escala aberto? o espaço é escalado também (forma emitida: comandos reagrupados)
            esp.append(c + k * (u_linha(_fechar(pre)) + 3 * _escala_aberta(pre)))
        out.append((xf, esp))
    return out


def _escala_aberta(pre):
    m = re.search(r"｛(\d+)：([^｝]*)$", pre)
    return int(m.group(1)) / 100 if m else 1.0


def _fechar(pre):
    return pre + "｝" if re.search(r"｛\d+：[^｝]*$", pre) else pre


def medir(caminho, texto_obj):
    """texto_obj = texto do bloco 100 emitido (com locutor e 「」). -> dict com o resultado por linha e o veredito."""
    loc, corpo = osc.split_speaker(texto_obj)
    fala = loc is not None
    linhas = corpo.split("＿")
    m, im = mascara(caminho)
    prev = prever(linhas, fala)
    res = {"locutor": loc, "fala": fala, "linhas_previstas": len(linhas), "linhas": []}
    ok = True
    for i, (y0, y1) in enumerate(LINHAS_Y):
        col = m[y0:y1, X0:X1].sum(axis=0)
        xs = np.nonzero(col)[0]
        tem = len(xs) > 0
        if i >= len(linhas):
            if tem and (xs[-1] - xs[0]) > 6:
                res["linhas"].append({"linha": i + 1, "erro": "tinta numa linha a mais", "x": [int(xs[0] + X0), int(xs[-1] + X0)]})
                ok = False
            continue
        xf_prev, espacos = prev[i]
        if not tem:
            res["linhas"].append({"linha": i + 1, "erro": "linha sem tinta"})
            ok = False
            continue
        x_ini, x_fim = int(xs[0] + X0), int(xs[-1] + X0)
        ultimo = "」" if (fala and i == len(linhas) - 1) else (linhas[i][-1:] or " ")
        desvio_bruto = round(x_fim - xf_prev, 1)
        desvio = round(desvio_bruto - CORR_ULTIMO.get(ultimo, 0.0), 1)
        livres, corr = [], None
        for x in range(len(col)):
            if col[x] == 0:
                if corr and corr[1] == x - 1:
                    corr[1] = x
                else:
                    corr = [x, x]
                    livres.append(corr)
        livres = [(a0 + X0, a1 + X0) for a0, a1 in livres if a1 - a0 >= 1]
        acertos = sum(1 for xc in espacos if any(a0 <= xc + 3.5 and a1 >= xc - 2.5 for a0, a1 in livres))
        r = {"linha": i + 1, "x_ini": x_ini, "x_fim": x_fim, "x_fim_previsto": round(xf_prev, 1), "desvio_bruto_px": desvio_bruto,
             "correcao_ultimo_glifo": CORR_ULTIMO.get(ultimo, 0.0), "desvio_px": desvio,
             "espacos_previstos": len(espacos), "espacos_alinhados": acertos, "dentro_area_segura": x_fim <= LIMITE_DIREITO}
        if "｛" in linhas[i]:
            # linha com comando de escala: a largura real fica entre o modelo "por palavra" e o "emitido" (calibração nas
            # capturas das Fases 10 e 12); confere-se essa faixa (−6/+3 px) e só os espaços anteriores ao primeiro comando
            c_, k_ = (FALA[0], FALA[1]) if fala else NARR
            fecha = FALA[2] if (fala and i == len(linhas) - 1) else 0
            pp = c_ + k_ * C.width(C._escala_por_palavra(linhas[i]), False) + fecha
            em = c_ + k_ * C.width(linhas[i], False) + fecha
            n_antes = linhas[i][:linhas[i].index("｛")].count(" ")
            r.update({"escala": True, "faixa_prevista": [round(pp - 6, 1), round(em + 3, 1)],
                      "espacos_previstos": n_antes, "espacos_alinhados": min(acertos, n_antes)})
            r["ok"] = pp - 6 <= x_fim <= em + 3 and r["dentro_area_segura"]
            ok &= r["ok"]
            res["linhas"].append(r)
            continue
        r["ok"] = abs(desvio) <= TOL and (not espacos or acertos >= len(espacos) - max(0, len(espacos) // 8)) and r["dentro_area_segura"]
        ok &= r["ok"]
        res["linhas"].append(r)
    res["ok"] = ok
    res["assinatura_placa"] = int(placa(im).sum())
    return res


def _split(t):
    m = re.match(r"^([^「」]+)「(.*)」$", t, re.S)
    return (m.group(1), m.group(2)) if m else (None, t)


if __name__ == "__main__":
    import json
    print(json.dumps(medir(sys.argv[1], sys.argv[2]), ensure_ascii=False, indent=1))


def medir_escala(caminho, texto_obj):
    """Linhas com ｛N：｝: fim medido × previsto em dois modelos de largura —
    'emitido' (comandos reagrupados como no OBJ: espaços dentro do comando escalados) e 'por palavra' (forma usada pelo
    construtor para decidir a quebra: cada palavra com o seu comando, espaços entre elas sem escala). Cada linha é medida na
    SUA faixa vertical de tinta (os glifos ampliados passam da faixa fixa de 17 px); também: sobreposição (faixas que se
    tocam), tinta além da área segura (x > 425) e topo/base da tinta."""
    loc, corpo = osc.split_speaker(texto_obj)
    fala = loc is not None
    linhas = corpo.split("＿")
    m, im = mascara(caminho)
    c, k = (FALA[0], FALA[1]) if fala else NARR
    rows = m[209:272, X0:X1].sum(axis=1)
    faixas, cur = [], None
    for y, v in enumerate(rows):
        if v:
            if cur and y - cur[1] <= 1:
                cur[1] = y
            else:
                cur = [y, y]
                faixas.append(cur)
    faixas = [(a + 209, b + 209) for a, b in faixas if b - a >= 3]
    out = []
    for i, ln in enumerate(linhas):
        fx = faixas[i] if len(faixas) == len(linhas) else None
        y0, y1 = fx if fx else LINHAS_Y[i]
        col = m[y0:y1 + 1, X0:X1].sum(axis=0)
        xs = np.nonzero(col)[0]
        fecha = FALA[2] if (fala and i == len(linhas) - 1) else 0
        emit = c + k * C.width(ln, False) + fecha
        por_pal = c + k * C.width(C._escala_por_palavra(ln) if "｛" in ln else ln, False) + fecha
        out.append({"linha": i + 1, "tem_escala": "｛" in ln, "faixa_y": [y0, y1], "altura_px": y1 - y0 + 1,
                    "x_ini": int(xs[0] + X0) if len(xs) else None, "x_fim": int(xs[-1] + X0) if len(xs) else None,
                    "previsto_emitido": round(emit, 1), "previsto_por_palavra": round(por_pal, 1),
                    "u_emitido": C.width(ln, fala),
                    "u_por_palavra": C.width(C._escala_por_palavra(ln) if "｛" in ln else ln, fala)})
    tinta_direita = m[205:272, LIMITE_DIREITO + 1:X1]
    return {"fala": fala, "linhas": out, "faixas_verticais_y": faixas,
            "faixas_por_linha_ok": len(faixas) == len(linhas),
            "folga_minima_entre_linhas_px": min((faixas[j + 1][0] - faixas[j][1] - 1 for j in range(len(faixas) - 1)),
                                                default=None),
            "tinta_alem_da_area_segura_px": int(tinta_direita.sum())}
