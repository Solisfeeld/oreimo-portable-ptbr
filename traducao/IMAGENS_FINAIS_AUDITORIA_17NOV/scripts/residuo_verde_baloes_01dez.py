#!/usr/bin/env python3
"""Resíduo VERDE da conversão verde → laranja (01/12) — etapa 7 da cadeia final dos balões do D2 (baloes_reservados_d2_final_29nov.py).
Origens (ver auditar_residuo_verde_01dez.py): (1) a quantização P8 (etapa 2) roda ANTES da conversão de cor (etapa 3) e a paleta ainda tem os
verdes do anel do tukkomi: tons claros/escuros da arte (ex.: fff4dc) viram verde-claro/escuro (f0f5d7, 0b1305) e ficam abaixo do limiar da
etapa 3 (G > R + 8); (2) limpar() (moldes verdes do D1) deixa verde na área limpa do texto JP, que o brilho branco do texto PT clareia.
Correção (pixel com G − R ≥ 3 e G − B ≥ 12, onde o JP não tem verde): (a) arte do balão (sem P8 = JP, ou fora do lettering com limpo ≈ JP: ≤ 48 por canal e ≤ 32 em α — a borda refeita com o
molde do D1; nunca texto JP apagado) → cor e opacidade do JP;
(b) isolado no branco (≥ 7 vizinhos brancos) → branco vizinho mais frequente; (c) lettering / área limpa do texto JP → curva laranja da etapa 3 sem o limiar de 8.
Paleta P8: se > 256 cores, só as cores novas menos usadas são aproximadas (rascunho anterior "curva_paleta" no histórico). Não toca o tukkomi.py nem o limpar() do D1."""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_residuo_verde_01dez as V  # noqa: E402


def aplicar(q, inter, jp, curva, texto=None, limpo=None):
    """q = balão após as etapas 2–6 (uint8 RGBA); inter = saída do tukkomi sem P8; jp = original JP; curva = corrigir_anel_baloes_d2.curva();
    texto = área do lettering PT (fundo_bordas_baloes_01dez.area_texto(nome)[0]); limpo = balão limpo por limpar(); a regra (a) só copia o JP
    onde a arte ficou INTOCADA (saída sem P8 = JP, ou fora do lettering com limpo = JP) — nunca onde havia texto JP apagado."""
    o = q.astype(int).copy(); m, nb = V.residuos(q, jp); n = 0
    branco = (q[..., :3].min(-1) >= 245) & (q[..., 3] >= 100)
    for y, x in zip(*np.where(m)):
        corresp = limpo is not None and int(np.abs(limpo[y, x, :3].astype(int) - jp[y, x, :3]).max()) <= 48 and abs(int(limpo[y, x, 3]) - int(jp[y, x, 3])) <= 32
        fora_texto = (inter[y, x] == jp[y, x]).all() or (texto is not None and not texto[y, x] and corresp)   # arte do balão correspondente ao JP
        if fora_texto and not V.verde(jp[y:y + 1, x:x + 1])[0, 0]:
            o[y, x] = jp[y, x]                                                    # (a) arte intocada do balão: cor e opacidade do JP
        elif nb[y, x]:
            viz = [tuple(q[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if branco[yy, xx]]
            o[y, x] = Counter(viz).most_common(1)[0][0]                          # (b) isolado no branco: branco vizinho
        else:
            c = q[y, x, :3].astype(float); u = c[2] / 255; t = np.clip((c[0] - 165 * u) / 90, 0.05, 1.2); s = np.clip(u / t, 0, 1)
            o[y, x, :3] = np.clip(curva(np.array([s]))[0] * t, 0, 255).round()  # (c) lettering / área limpa: curva laranja da etapa 3
        n += 1
    cores = np.unique(o.reshape(-1, 4), axis=0)
    if len(cores) > 256:                                                          # P8: aproxima só as cores NOVAS menos usadas
        resto = {tuple(c) for c in o[~m].reshape(-1, 4)}; novas = {}
        for y, x in zip(*np.where(m)):
            k = tuple(o[y, x])
            if k not in resto:
                novas[k] = novas.get(k, 0) + 1
        sobra = len(resto | set(novas)) - 256; trocar = sorted(novas, key=novas.get)[:sobra]
        alvo = np.array(sorted(resto | (set(novas) - set(trocar))), int)
        for k in trocar:
            d = (((alvo - np.array(k)) ** 2) * np.array([1, 1, 1, 2])).sum(-1); sub = alvo[d.argmin()]
            o[(o == np.array(k)).all(-1) & m] = sub
    return o.astype(np.uint8), n
