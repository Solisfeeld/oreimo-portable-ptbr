#!/usr/bin/env python3
"""CG301A — EXTRAÇÃO dos glifos da IMAGEM DE REFERÊNCIA PT ("⚠ História Alternativa", Mike, 21/11). Só estudo.

O que a medição mostrou (cg301a_referencia_escala.py + este script):
  * a referência NÃO é ampliação dos pixels da textura: 2000×181 WebP com perda (12 190 cores), escala ≈ 4,144 (NÃO inteira),
    halo de nitidez nas bordas, verde (142,207,44) ≠ (139,213,38), e o ÍCONE e as FAIXAS foram redesenhados (cantos arredondados,
    pingo redondo, proporções da linha branca diferentes) → é um REDESENHO em alta resolução, não uma captura da textura;
  * as letras foram desenhadas na MESMA métrica vertical do original (alinhando pela faixa verde: linha de base 139,1 × 139,0;
    altura-x 122,9 × 123; maiúsculas 117,6 × 117/118), mas com hastes ~6,0 px contra 5,5 do original (~9 % mais pesadas).
Logo, cópia exata pixel a pixel é IMPOSSÍVEL; o único caminho fiel ao desenho é INTEGRAR POR ÁREA cada letra da referência na grade
da textura (cada pixel da textura = fração exata de branco dentro do seu quadrado; é o que um rasterizador faz) — sem redimensionar
para caber, sem suavizar, sem afinar/engrossar.
Método:
  1. cobertura de branco na referência: w = (azul − 44) / (252 − 44), recortada em 0–1 (azul = canal de maior contraste);
  2. letras separadas por COMPONENTES CONECTADOS (w > 0,5) na alta resolução; cada letra leva só a sua máscara dilatada 6 px
     (inclui o antisserrilhado dela e EXCLUI o das vizinhas); acento agudo = componente próprio, juntado ao "o";
  3. escala ÚNICA s = 132,6 / 32 = 4,144 (faixa verde: 32 linhas da textura = 132,6 px da referência), y alinhado pela faixa;
  3b. dois modos, os dois guardados: DIRETA = integra a cobertura como está (herda o desfoque da referência: a borda é uma rampa de
     ~5 px da referência ≈ 1,2 px da textura → 2 colunas de antisserrilhado de cada lado); CONTORNO = toma a borda onde a rampa cruza
     0,5 (posição da borda desenhada; rampa simétrica não a desloca — hastes medidas continuam ~6,0) e integra essa forma nítida por
     área (antisserrilhado de 1 coluna, como o do original). Linha de base resultante: 138,98 (original 139,0) → sem ajuste vertical;
  4. fase horizontal (posição do glifo dentro da grade, 0 a 7/8 px): a que deixa MENOS pixels intermediários (hastes mais nítidas)
     — anotada por glifo; a vertical é fixa (a da faixa).
Saídas: candidatas/_testes_CG30x/cg301a_glifos/glifos_referencia.npz (todas as ocorrências: chave "<char>_<n>") + .json (origem)
  build/venv/bin/python cg301a_glifos_referencia.py
"""
import json, sys
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_referencia_escala as RS  # noqa: E402

S = 132.6 / 32; OY = 9.7 - 112 * S
TEXTO = "HistóriaAlternativa"           # ordem das letras na referência (sem espaço); o acento vem como componente à parte


def cobertura():
    r = RS.ref_rgb(); return np.clip((r[..., 2] - 44) / (252 - 44), 0, 1)


def componentes(m):
    lab = np.zeros(m.shape, int); n = 0
    for y0, x0 in zip(*np.where(m)):
        if lab[y0, x0]:
            continue
        n += 1; q = deque([(y0, x0)]); lab[y0, x0] = n
        while q:
            y, x = q.popleft()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n; q.append((yy, xx))
    return lab, n


def dilatar(m, k):
    out = m.copy()
    for _ in range(k):
        o = out.copy(); o[1:] |= out[:-1]; o[:-1] |= out[1:]; o[:, 1:] |= out[:, :-1]; o[:, :-1] |= out[:, 1:]; out = o
    return out


def integrar(w, x_ref0, fase):
    """w recortada (linhas = ref inteira, colunas a partir de x_ref0) → glifo 26 × L na grade da textura (y 115–140)"""
    My = RS.pesos(272, S, OY, w.shape[0])[115:141]
    L = int(np.ceil(w.shape[1] / S)) + 3; ox = x_ref0 - (fase + 1) * S      # coluna 0 da caixa começa (1 + fase) px antes da letra
    Mx = RS.pesos(L, S, ox - x_ref0, w.shape[1])
    return My @ w @ Mx.T


def letras_ref(modo="contorno"):
    w = cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False   # só o texto (sem o ícone)
    lab, n = componentes(m); comps = []
    for k in range(1, n + 1):
        ys, xs = np.where(lab == k)
        if len(ys) < 30:
            continue
        comps.append(dict(k=k, x0=int(xs.min()), x1=int(xs.max()), y0=int(ys.min()), y1=int(ys.max()), area=len(ys)))
    comps.sort(key=lambda c: c["x0"])
    # pingos dos i e o acento: componentes pequenos acima da altura-x (y1 < 50) → juntar à letra de baixo
    corpos = [c for c in comps if c["y1"] > 60]; sinais = [c for c in comps if c["y1"] <= 60]
    for c in corpos:
        c["ks"] = [c["k"]]
    for sn in sinais:
        cx = (sn["x0"] + sn["x1"]) / 2; alvo = min(corpos, key=lambda c: abs((c["x0"] + c["x1"]) / 2 - cx)); alvo["ks"].append(sn["k"])
        alvo["sinal"] = dict(x0=sn["x0"], x1=sn["x1"], y0=sn["y0"], y1=sn["y1"])
    assert len(corpos) == len(TEXTO), (len(corpos), [(c["x0"], c["x1"]) for c in corpos])
    out = []
    for ch, c in zip(TEXTO, corpos):
        mask = dilatar(np.isin(lab, c["ks"]), 6); xa, xb = c["x0"] - 8, c["x1"] + 9
        base = (w > 0.5).astype(float) if modo == "contorno" else w
        wl = (base * mask)[:, xa:xb]
        cand = []
        for f8 in range(8):
            g = integrar(wl, xa, f8 / 8); g[g < 0.02] = 0
            inter = int(((g > 0.1) & (g < 0.9)).sum()); cand.append((inter, f8, g))
        inter, f8, g = min(cand, key=lambda t: t[0])
        cols = np.where((g > 0.02).any(0))[0]; c0 = max(0, cols.min() - 1); g = g[:, c0:cols.max() + 2]
        x_col0 = xa - (f8 / 8 + 1) * S + c0 * S                     # x da referência onde começa a coluna 0 do glifo
        out.append(dict(ch=ch, g=g, x_ref=[c["x0"], c["x1"]], y_ref=[c["y0"], c["y1"]], sinal=c.get("sinal"), fase=f8 / 8, intermediarios=inter, x_ref_coluna0=round(float(x_col0), 3), ks=c["ks"],
                        x_tex_aprox=[round((c["x0"] - (RS_OX)) / S, 1), round((c["x1"] - RS_OX) / S, 1)]))
    return out


RS_OX = 338 - 55 * S       # só para anotar a posição aproximada na textura (o ícone da referência começa em x 338 ≈ x 55 do original)


def main():
    for modo in ("contorno", "direta"):
        salvar(modo)


def salvar(modo):
    L = letras_ref(modo); npz = {}; js = []; cont = {}
    for d in L:
        cont[d["ch"]] = cont.get(d["ch"], 0) + 1; chave = f"{d['ch']}_{cont[d['ch']]}"
        npz[f"c{ord(d['ch'])}_{cont[d['ch']]}"] = d["g"]
        nuc = np.where((d["g"] > 0.5).any(0))[0]; ys = np.where((d["g"] > 0.5).any(1))[0]
        js.append(dict(glifo=chave, origem="imagem de referência PT (2.webp)", x_ref=d["x_ref"], y_ref=d["y_ref"], acento_ou_pingo=d["sinal"],
                       escala=round(S, 4), fase_horizontal=d["fase"], x_ref_coluna0=d["x_ref_coluna0"], y_ref_linha115=round(S * 115 + OY, 3), px_intermediarios=d["intermediarios"],
                       largura_nucleo=int(nuc.max() - nuc.min() + 1), largura_caixa=int(d["g"].shape[1]),
                       y_nucleo=[115 + int(ys.min()), 115 + int(ys.max())], modo=modo, reamostragem="integração por área 4,144 → 1 (inevitável: a referência não é ampliação inteira)",
                       pixels_editados=0))
        print(modo, chave, js[-1]["x_ref"], "fase", d["fase"], "núcleo", js[-1]["largura_nucleo"], "y", js[-1]["y_nucleo"], "interm.", d["intermediarios"])
    np.savez(G.DEST / f"glifos_referencia_{modo}.npz", **npz)
    json.dump(js, open(G.DEST / f"glifos_referencia_{modo}.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
