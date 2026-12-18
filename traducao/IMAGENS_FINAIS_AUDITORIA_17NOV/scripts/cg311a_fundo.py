#!/usr/bin/env python3
"""CG311A — fundo v2 (21/11). Nada é integrado; o v1 (método em lote) fica preservado.
Defeito do v1: na faixa superior, a área CLARA em "V" (fundo branco visto através da faixa, entre a mão e o braço) foi cortada reta na
linha 219, criando uma aresta horizontal que não existe no original.
Prova (pixels visíveis do JP, fora da pegada do texto): linhas 214–218 mostram a área clara com a borda esquerda em x ≈ 228→230 e a direita
em x ≈ 256→251; a linha 230 mostra a ponta meio acesa (x 233–234, R 177); os pixels escuros visíveis nas linhas 224, 228 e 229 caem todos
fora do "V" prolongado.
Reconstrução (INFERIDA por modelo, não exata), só nos pixels da pegada do texto JP, linhas 214–231, x 214–263:
  * borda esquerda = reta ajustada às posições subpixel medidas (f = 0,5) nas linhas visíveis; borda direita = curva de 2º grau pelas medidas
    e pela ponta observada (linha 230, x ≈ 234), onde as duas bordas se encontram;
  * cobertura de cada pixel = fração do pixel dentro do "V" (área), limitada a [0,1];
  * cor = cor escura da linha + cobertura × (cor clara − cor escura), cor clara/escura medidas nas linhas visíveis; cor final = a mais
    próxima já existente na textura (mesmo alfa);
  * validação: os pixels visíveis das linhas 214–218 e 224–230 previstos pelo modelo × valores reais.
Faixa inferior: varredura de resíduos nas linhas de cor única (x 318–469, trecho do texto); nada encontrado = v1 mantido.
  build/venv/bin/python cg311a_fundo.py
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

N = "CG311A"; Y0, Y1, X0, X1 = 214, 232, 214, 264


def main():
    a = C.jp(N).astype(int); v1 = np.array(Image.open(C.SAI / f"{N}_fundo_limpo.png").convert("RGBA")).astype(int); fp = C.pegada_sup()
    # cor da faixa lisa em cada linha: v1 em x 220 (fora do V; onde há pixel visível do JP nessa linha, é igual a ele)
    escuro = {y: v1[y, 220, :3].astype(float) for y in range(Y0, Y1)}
    # cor clara = média dos pixels internos visíveis (linhas 215–218, longe das bordas)
    inter = [a[y, x, :3] for y in range(215, 219) for x in range(233, 248) if not fp[y, x]]
    claro = np.mean(inter, 0)
    def frac(y, x):
        return float(np.clip((a[y, x, 0] - escuro[y][0]) / (claro[0] - escuro[y][0]), -0.2, 1.2))
    # bordas subpixel nas linhas 214–218 (cruzamento de f = 0,5), só em pixels visíveis
    esq, dir_ = [], []
    for y in range(214, 219):
        f = [frac(y, x) for x in range(X0, X1)]; ok = [not fp[y, x] for x in range(X0, X1)]
        for i in range(len(f) - 1):
            if ok[i] and ok[i + 1] and (f[i] - 0.5) * (f[i + 1] - 0.5) <= 0 and f[i] != f[i + 1]:
                xc = X0 + i + 0.5 + (0.5 - f[i]) / (f[i + 1] - f[i])
                (esq if f[i + 1] > f[i] else dir_).append((y, xc))
    pe = np.polyfit([p[0] for p in esq], [p[1] for p in esq], 1)
    # ponta observada: linha 230, x 233–234 meio acesa → a borda esquerda (reta) chega lá em y ≈ 230,5; a direita é uma curva (2º grau)
    # que passa pelas medidas e termina nesse mesmo ponto (uma reta passaria por x 240–241 na linha 229, que o JP mostra escuros)
    y_ponta = 230.5; ponta = (y_ponta, float(np.polyval(pe, y_ponta)))
    pd = np.polyfit([p[0] for p in dir_] + [ponta[0]] * 3, [p[1] for p in dir_] + [ponta[1]] * 3, 2)
    def cobertura(y, x):
        """fração do pixel [x, x+1)×[y, y+1) dentro do V (média de 4×4 subamostras)"""
        s = 0
        for dy in (0.125, 0.375, 0.625, 0.875):
            yl, yr = np.polyval(pe, y + dy - 0.5), np.polyval(pd, y + dy - 0.5)
            if yr <= yl:
                continue
            for dx in (0.125, 0.375, 0.625, 0.875):
                s += yl <= x + dx <= yr
        return s / 16
    def prever(y, x):
        return escuro[y] + cobertura(y, x) * (claro - escuro[y])
    # validação nos pixels visíveis
    val = []
    for y in list(range(214, 219)) + list(range(224, 231)):
        for x in range(X0, X1):
            if not fp[y, x]:
                val.append(float(np.abs(prever(y, x) - a[y, x, :3]).max()))
    pal = np.unique(a.reshape(-1, 4), axis=0); out = v1.copy(); mud = []
    for y in range(Y0, Y1):
        for x in range(X0, X1):
            if not fp[y, x]:
                continue
            cand = pal[pal[:, 3] == a[y, x, 3]]; novo = cand[int(np.abs(cand - np.r_[prever(y, x), a[y, x, 3]]).max(1).argmin())]
            if (novo != out[y, x]).any():
                mud.append(dict(x=x, y=y, v1=[int(v) for v in out[y, x]], v2=[int(v) for v in novo]))
            out[y, x] = novo
    # faixa inferior: resíduos (pixel ≠ moda numa linha de cor única ≥ 90 %), x 300–470, y 229–252
    residuos = []
    for y in range(229, 253):
        seg = out[y, 318:470]; u, cnt = np.unique(seg.reshape(-1, 4), axis=0, return_counts=True)       # trecho do texto (fora da ponta curva)
        if len(u) > 1 and cnt.max() >= 0.9 * cnt.sum():
            moda = u[cnt.argmax()]
            residuos += [(318 + i, y) for i in range(seg.shape[0]) if (seg[i] != moda).any()]
    p = C.SAI / f"{N}_fundo_limpo_v2.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p)
    zona = np.zeros(a.shape[:2], bool); zona[Y0:Y1, X0:X1] = True; zona &= fp
    info = dict(defeito_v1="área clara em V cortada reta na linha 219", bordas=dict(esquerda=[round(float(v), 3) for v in pe], direita=[round(float(v), 3) for v in pd],
                medidas_esq=[(y, round(x, 2)) for y, x in esq], medidas_dir=[(y, round(x, 2)) for y, x in dir_],
                ponta=[round(v, 2) for v in ponta]), cor_clara=[round(float(v), 1) for v in claro],
                validacao_px_visiveis=dict(n=len(val), max=round(max(val), 1), media=round(float(np.mean(val)), 2)), px_inferidos_alterados=len(mud),
                residuos_faixa_inferior=residuos, fora_da_zona_igual_ao_v1=bool((out[~zona] == v1[~zona]).all()), alfa_igual_JP=bool((out[..., 3] == a[..., 3]).all()),
                cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), md5=hashlib.md5(p.read_bytes()).hexdigest(), alterados=mud)
    json.dump(info, open(C.TST / f"{N}_fundo_v2.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in info.items() if k != "alterados"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
