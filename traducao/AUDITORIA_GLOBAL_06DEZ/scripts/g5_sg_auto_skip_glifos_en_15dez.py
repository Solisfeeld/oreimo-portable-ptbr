#!/usr/bin/env python3
"""G-5 (P11, indicadores de modo, `image_main/sg_auto_skip.gim` 128×56) — CANDIDATA com o lettering no tamanho do original.

Pedido do Mike de 15/12 (`AG/PROMPT_MIKE_15DEZ_G5_NOVA_CANDIDATA_FONTE_MENOR.md`): a fonte PT da v1/v2 é grande demais (altura-x 7 px,
letras largas) e aperta o topo da faixa; reduzir para a proporção do JP/EN.

Método (sem fonte nova, sem reamostragem):
* as letras PT são montadas com os PRÓPRIOS glifos do texto EN de cada disco (o JP já é em inglês): pixels RGBA copiados crus da
  textura original do disco. O degradê da faixa é igual linha a linha nas 3 faixas (verificado pelo script), então um glifo copiado
  de outra faixa, na mesma linha relativa, mantém exatamente os pixels do original — antisserrilhado, peso, cores, alfa e degradê;
* letras que o EN não tem: **l** = haste do "k" (linhas 4–7) + haste do "i" (linhas 8–13), mesma fase de sub-pixel;
  **r** = haste + ombro do "m" (só a linha do topo da altura-x, como a perna curta do r desta família geométrica);
* "pular & auto" (complemento do Mike, 15/12: o original usa "&"): o trecho "& auto" é o bloco original do "skip & auto" do
  disco (& próprio de cada disco, espaçamento &–auto intacto); "pular" -> "&" com a mesma distância do "skip" -> "&" do EN;
* espaçamento = regra medida no EN: distância de 2 colunas entre a última coluna forte (cobertura ≥ 0,4) de uma letra e a primeira
  da seguinte; espaço entre palavras nas faixas 0 e 1 = 5 (no EN: 5 e 6);
* base: textura JP do disco (D2: como a v1 aprovada; D1: como a candidata recomposta, que recupera o degradê contínuo do JP);
  o ■ amarelo e tudo em x < 38 ficam idênticos ao JP; o texto EN é apagado com a cor da faixa daquela linha.
  Base do texto = linhas 13/31/49 e altura-x 8–13 / 26–31 / 44–49, iguais ao EN (= base do ■).

Uso: g5_sg_auto_skip_glifos_en_15dez.py SAIDA_DIR
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
from PIL import Image

AG = Path(__file__).resolve().parents[1]
REF = AG / "P11_modo_pular/referencias_extraidas"
FX = (0, 18, 36)                      # deslocamento vertical de cada faixa (base 13/31/49)
X_TEXTO, X_FIM = 38, 104  # área do texto (a faixa vai até x 107; o EN termina em x 96)
LIM = 0.05                            # cobertura mínima considerada tinta (abaixo = ruído de paleta)

# glifos: nome -> lista de (faixa_origem, x0, x1, linha_rel0, linha_rel1, dx) — colunas/linhas inclusivas, linhas relativas à faixa 0
G = {
    "m0": [(0, 63, 71, 3, 16, 0)], "o0": [(0, 72, 78, 3, 16, 0)], "d0": [(0, 80, 85, 3, 16, 0)], "e0": [(0, 87, 93, 3, 16, 0)],
    "p0": [(0, 52, 58, 3, 16, 0)],
    "m1": [(1, 65, 74, 3, 16, 0)], "o1": [(1, 76, 81, 3, 16, 0)], "d1": [(1, 83, 89, 3, 16, 0)],
    "auto1": [(1, 38, 61, 3, 16, 0)], "u1": [(1, 46, 51, 3, 16, 0)], "a1": [(1, 38, 44, 3, 16, 0)],
    "amp_auto2": [(2, None, None, 3, 16, 0)],                   # bloco "& auto" da faixa 2, colunas medidas no script por disco
    "p2": [(2, 52, 58, 3, 16, 0)],
    "l": [(0, 43, 44, 4, 7, 0), (0, 49, 50, 8, 13, 0)],
    "r": [(0, 63, 64, 3, 16, 0), (0, 65, 67, 7, 8, 2)],
}
TEXTOS = {
    0: ["m0", "o0", "d0", "o0", " ", "p0", "u1", "l", "a1", "r"],
    1: ["m0", "o0", "d0", "o0", " ", "auto1"],      # "mod" nítido da faixa 0 nas duas faixas (o "mode" da faixa 1 do EN tem fase borrada)
    2: ["p2", "u1", "l", "a1", "r", " ", "amp_auto2"],     # "pular & auto" (complemento de 15/12): "& auto" = bloco original do EN
}
ESP_LETRA = 2
CRU = {"amp_auto2"}   # blocos copiados crus, inclusive os tons residuais < 5 % (pedido de 15/12: "&" idêntico ao original)
ESP_PALAVRA = {0: 5, 1: 5, 2: None}   # distância forte–forte entre palavras (EN: 5/6); faixa 2 = a do "skip &" do EN do disco


def rgba(p):
    return np.array(Image.open(p).convert("RGBA"))


def fundo_linhas(J):
    return {y: J[y, 105].copy() for y in range(56)}


def cobertura(J, F):
    """0..1 por distância à cor da faixa (só para medir colunas fortes/ruído; a cor final é sempre a do pixel original)."""
    d = np.abs(J[..., :3].astype(float) - np.array([F[y][:3] for y in range(56)])[:, None, :]).max(-1)
    amp = np.array([max(1.0, np.abs(np.array([255, 255, 0.]) - F[y][:3]).max()) for y in range(56)])[:, None]
    c = np.clip(d / amp, 0, 1)
    c[:, :X_TEXTO] = 0
    return c


def bloco_amp_auto2(c):
    """-> (x0, x1) do bloco "& auto" da faixa 2 e a distância forte–forte "p" -> "&" do EN (mesmo disco)."""
    sub = c[FX[2] + 3:FX[2] + 17, :]
    col = sub.max(0) >= LIM
    xs = [x for x in range(60, 107) if col[x]]
    forte = np.where(sub.max(0) >= 0.4)[0]
    p_fim = max(x for x in forte if x <= 58)
    amp_ini = min(x for x in forte if x >= 60)
    return xs[0], xs[-1], int(amp_ini - p_fim)


def recortar(J, F, c, nome):
    """-> (pixels RGBA [14 linhas rel 3..16, largura], máscara de tinta, cobertura) do glifo, com fundo da faixa 0 fora da tinta."""
    partes = G[nome]
    larg = max(p[5] + (p[2] - p[1] + 1) for p in partes)
    px = np.zeros((14, larg, 4), np.uint8); mk = np.zeros((14, larg), bool); cv = np.zeros((14, larg))
    for k, x0, x1, r0, r1, dx in partes:
        for r in range(r0, r1 + 1):
            ys = FX[k] + r
            for x in range(x0, x1 + 1):
                if c[ys, x] >= (0 if nome in CRU else LIM):
                    px[r - 3, dx + x - x0] = J[ys, x]; mk[r - 3, dx + x - x0] = True; cv[r - 3, dx + x - x0] = c[ys, x]
    return px, mk, cv


def fortes(cv):
    cols = np.where(cv.max(0) >= 0.4)[0]
    return cols[0], cols[-1]


def compor(J):
    F = fundo_linhas(J)
    c = cobertura(J, F)
    a0, a1, esp = bloco_amp_auto2(c)
    print(f"   bloco '& auto' da faixa 2: x {a0}-{a1}; distância forte p->& no EN: {esp}")
    G["amp_auto2"] = [(2, a0, a1, 3, 16, 0)]
    ESP_PALAVRA[2] = esp
    for k in range(3):                       # o degradê da faixa tem de ser igual nas 3 faixas (linhas relativas 3..16)
        for r in range(3, 17):
            assert np.array_equal(F[r], F[FX[k] + r]), (k, r)
    out = J.copy()
    for y in range(56):                      # apaga o texto EN (x ≥ 38) com a cor da faixa da linha
        m = np.zeros(128, bool); m[X_TEXTO:X_FIM + 1] = True
        out[y, m] = F[y]
    usados, conflitos, extensao = {}, 0, {}
    for k, seq in TEXTOS.items():
        x_cursor = None   # última coluna forte posicionada
        dest_cv = np.zeros((14, 128))
        for nome in seq:
            if nome == " ":
                x_cursor += ESP_PALAVRA[k] - ESP_LETRA
                continue
            px, mk, cv = recortar(J, F, c, nome)
            f0, f1 = fortes(cv)
            if x_cursor is None:
                x0 = 39 - int(np.where(cv.max(0) >= 0.6)[0][0])          # 1ª letra: 1ª coluna sólida em x 39 (AA em x 38), como no EN
            else:
                x0 = x_cursor + ESP_LETRA - f0
            for r in range(14):
                for i in range(px.shape[1]):
                    if not mk[r, i]:
                        continue
                    x, y = x0 + i, FX[k] + 3 + r
                    assert X_TEXTO <= x <= X_FIM, (k, nome, x)
                    if dest_cv[r, x] > 0:
                        conflitos += 1
                        if cv[r, i] <= dest_cv[r, x]:
                            continue
                    out[y, x] = px[r, i]; dest_cv[r, x] = cv[r, i]
            x_cursor = x0 + f1
            usados[nome] = usados.get(nome, 0) + 1
        tinta = np.where(dest_cv.max(0) > 0)[0]
        extensao[k] = (int(tinta[0]), int(tinta[-1]))
    return out, conflitos, extensao


def medir(A):
    F = fundo_linhas(A)
    c = cobertura(A, F)
    res = []
    for k in range(3):
        sub = c[FX[k]:FX[k] + 18, X_TEXTO:107]
        linhas = np.where(sub.max(1) >= 0.4)[0]
        cols = np.where(sub.max(0) >= LIM)[0]
        res.append((int(linhas[0]) + FX[k], int(linhas[-1]) + FX[k], int(cols[0]) + X_TEXTO, int(cols[-1]) + X_TEXTO,
                    round(float(sub.sum()), 1)))
    return res


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    for disco in ("d2", "d1"):
        J = rgba(REF / f"{disco}jp_sg_auto_skip.png")
        out, conf, ext = compor(J)
        cores_j = {tuple(v) for v in J.reshape(-1, 4)}
        novas = {tuple(v) for v in out.reshape(-1, 4)} - cores_j
        igual_esq = np.array_equal(out[:, :X_TEXTO], J[:, :X_TEXTO]) and np.array_equal(out[:, X_FIM + 1:], J[:, X_FIM + 1:])
        nome = saida / f"{disco}_sg_auto_skip_G5_CAND_glifos_EN_originais.png"
        Image.fromarray(out, "RGBA").save(nome)
        print(f"{disco}: {nome.name} md5 {hashlib.md5(nome.read_bytes()).hexdigest()} | x<38 e x>104 = JP: {igual_esq} | "
              f"alfa fora do texto = JP: {np.array_equal(out[..., 3][J[..., 3] == 0], J[..., 3][J[..., 3] == 0])} | "
              f"cores fora do JP: {len(novas)} | cores: {len(np.unique(out.reshape(-1, 4), axis=0))} | "
              f"sobreposições de AA: {conf} | extensão da tinta por faixa: {ext}")
        for rot, A in (("JP/EN", J), ("nova", out)):
            print(f"   {rot:6s} (linha topo forte, linha base forte, x0, x1, massa) por faixa: {medir(A)}")


if __name__ == "__main__":
    main()
