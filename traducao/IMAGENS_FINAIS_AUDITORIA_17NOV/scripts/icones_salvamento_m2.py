#!/usr/bin/env python3
"""M de "SALVAMENTO" — 2ª correção (22/11, pedido do Mike: o M ainda está estranho; fidelidade VISUAL ao M da REFERÊNCIA MIKE).
Problemas do M anterior (medidos na grade nativa): o afinamento herdado da legenda aprovada deixou as DIAGONAIS com 1 px (na referência
têm a espessura das hastes) e o VÉRTICE virou um filete de 1 coluna (linhas 69–73), em vez do V largo que afina até a base; a haste
esquerda tinha uma coluna fraca constante ao lado.
Novo M: o glifo COMPLETO da referência (componente conectado), SEM afinamento, largura = a escala uniforme da família (0,8834), altura →
10 linhas (reamostragem contínua), fase horizontal = a de maior SIMETRIA do próprio M (não a semelhança com o M anterior), fase vertical =
a das maiúsculas aprovadas (linha 64 ≈ 0,51 · linha 74 ≈ 0,31). Correções MANUAIS na grade nativa (documentadas abaixo):
  - hastes: núcleo 1,0 em toda a altura 65–73 (a captura clareia a metade de baixo das hastes: 0,7–0,8);
  - vértice: termina na base como na referência (soma por linha da referência × 0,883: 73 → 1,3; 74 → 0,4);
  - simetria exata (média com o espelho: só tira o ruído da captura; o desenho do Mike é simétrico).
VARIANTE A = esse M (bordas externas das hastes com o meio-tom da própria referência, 0,6).
VARIANTE B = o mesmo desenho com a BORDA EXTERNA da haste no pixel (coluna externa 1,0 e meio-tom interno, como N/E aprovados);
             mesmo peso de haste na base (1,6), junção com a diagonal cheia.
Nada de partes de outras letras. V corrigido (x 86) e as demais letras: pixel a pixel.
Saídas: candidatas/_ICONES_SISTEMA/*_M2A_22nov.png, *_M2B_22nov.png, glifo_M2A.npy, glifo_M2B.npy, m2.json
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import icones_salvamento_v as V  # noqa: E402
import icones_sistema_pt as I  # noqa: E402

HR = 16; Y0 = V.Y0; SAI = V.SAI; IM = 12


def r(y):
    return y - 62


def m_referencia(hi, m, t0, b0, f):
    mv = m[IM]; cols = np.where(mv.any(0))[0]; g = (hi * mv)[:, cols.min():cols.max() + 1]
    fy = 10 * HR / (b0 - t0 + 1)
    gz = cv2.resize(g, (int(round(g.shape[1] * f)), int(round(g.shape[0] * fy))), interpolation=cv2.INTER_AREA)
    out = np.zeros((g.shape[0], gz.shape[1]), np.float32); off = (64 - Y0) * HR - int(round(t0 * fy))
    a, b = max(0, off), min(g.shape[0], off + gz.shape[0]); out[a:b] = gz[a - off:b - off]
    G = I.glifos(I.cobertura()); alvo = float(np.mean([G[c][0][2].max() for c in "NATLDE"])); alvo74 = float(np.mean([G[c][0][12].max() for c in "NATLDE"]))
    res = []
    for ph in range(HR):
        for dy in range(HR):
            o2 = np.zeros_like(out); o2[dy:] = out[:out.shape[0] - dy]; n = V.nativo(o2, ph)[62 - Y0:78 - Y0]
            cs = np.where(n.max(0) > 0.04)[0]; n = n[:, cs.min():cs.max() + 1]
            sim = float(np.corrcoef(n.ravel(), n[:, ::-1].ravel())[0, 1]); e = abs(n[2].max() - alvo) + abs(n[12].max() - alvo74)
            res.append((e > 0.12, -sim + e, ph, dy, n, sim, e))
    res.sort(key=lambda x: (x[0], x[1])); best = res[0]
    return best[4], dict(fase_h=best[2], desloc_v_subpx=best[3], simetria=round(best[5], 4), fy=round(fy, 4), alvo64=round(alvo, 3), alvo74=round(alvo74, 3))


def variante_A(M0):
    A = M0.copy()
    A[r(65):r(74), 1] = 1.0; A[r(65):r(74), 6] = 1.0                       # núcleo das hastes uniforme
    A[r(72), 3:5] = np.maximum(A[r(72), 3:5], 0.9); A[r(73), 3:5] = 0.65; A[r(74), 3:5] = 0.2   # vértice até a base
    return (A + A[:, ::-1]) / 2


def variante_B(A):
    B = A.copy(); n = B.shape[1]
    for y in range(r(65), r(74)):
        B[y, 0] = 1.0; B[y, 1] = 0.6 + 0.4 * min(1.0, A[y, 2])              # borda externa no pixel; interna cheia na junção com a diagonal
    B[r(64), 0], B[r(64), 1] = 0.5, 0.3; B[r(74), 0], B[r(74), 1] = 0.3, 0.2
    B[:, n // 2:] = B[:, :n - n // 2][:, ::-1]                              # espelho
    return B


def medidas(g):
    return dict(max_64=round(float(g[r(64)].max()), 2), max_74=round(float(g[r(74)].max()), 2), soma_linhas_64_74=[round(float(g[y].sum()), 2) for y in range(r(64), r(75))],
                largura_colunas=int(g.shape[1]), haste_base=round(float(g[r(72), :2].sum()), 2), haste_topo=round(float(g[r(66), :2].sum()), 2), tinta=round(float(g.sum()), 2))


def main():
    hi, m, t0, b0, R = V.captura(); f = R["altura"]["fator_uniforme"]
    G = I.glifos(I.cobertura()); Vn = np.load(SAI / "glifo_V_corrigido.npy"); Mold = np.load(SAI / "glifo_M_corrigido.npy")
    letras = R["composicao"]["letras"]
    M0, fase = m_referencia(hi, m, t0, b0, f); A = variante_A(M0); B = variante_B(A)

    def compor(Mg, xm):
        W = np.zeros((16, 144)); cam = {}
        for i, (c, x) in enumerate(letras):
            g = Vn if c == "V" else (Mg if c == "M" else G[c][0]); xx = 86 if c == "V" else (xm if c == "M" else x)
            L = V.camada_letra(g, xx); cam[i] = L; W = 1 - (1 - W) * (1 - L)
        return W, cam

    def pintar(jp, W, cor):
        o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
        return np.clip(np.round(o), 0, 255).astype(np.uint8)
    iM = [i for i, (c, _) in enumerate(letras) if c == "M"][0]; iA, iE = iM - 1, iM + 1
    W0, cam0 = compor(Mold, 100)
    jp1 = np.array(Image.open(I.PX / f"{I.JP['D1_save_ICON0']}.png").convert("RGB")).astype(float)
    prova = int((pintar(jp1, W0, I.COR_D1).astype(int) != np.array(Image.open(SAI / "D1_save_ICON0_DADOS_DE_SALVAMENTO_Mcorrigido_22nov.png").convert("RGB")).astype(int)).any(-1).sum())
    antes = dict(AM=V.medir_par(cam0[iA], cam0[iM]), ME=V.medir_par(cam0[iM], cam0[iE]))
    Rm = dict(prova_recomposicao_candidata_anterior_px=prova, fase=fase, M_referencia_bruto=medidas(M0), M_anterior=medidas(Mold), vaos_M_anterior=antes,
              aprovadas_N=medidas(G["N"][0]))
    for nome, Mg in (("M2A", A), ("M2B", B)):
        ops = []
        for xm in (99, 100, 101):
            _, cam = compor(Mg, xm); am = V.medir_par(cam[iA], cam[iM]); me = V.medir_par(cam[iM], cam[iE])
            ops.append(dict(x=xm, AM=am, ME=me, ok=am["pontes"] == 0 and me["pontes"] == 0 and am["min_por_linha"] >= 1 and me["min_por_linha"] >= 1,
                            equilibrio=round(abs(am["medio"] - me["medio"]), 2)))
        boas = [o for o in ops if o["ok"]] or ops; xe = min(boas, key=lambda o: (o["equilibrio"], abs(o["x"] - 100)))["x"]
        W1, cam1 = compor(Mg, xe); np.save(SAI / f"glifo_{nome}.npy", Mg)
        Rm[nome] = dict(medidas=medidas(Mg), opcoes_posicao=ops, posicao=xe, outras_letras_inalteradas_px=int(sum(int((cam1[i] != cam0[i]).any()) for i in cam1 if i != iM)))
        for arq, base, cor in (("D1_save_ICON0_DADOS_DE_SALVAMENTO", "D1_save_ICON0", I.COR_D1), ("D2_save_ICON0_DADOS_DE_SALVAMENTO", "D2_save_ICON0", I.COR_D2)):
            jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float); o = pintar(jp, W1, cor)
            p = SAI / f"{arq}_{nome}_22nov.png"; Image.fromarray(o, "RGB").save(p)
            old = np.array(Image.open(SAI / f"{arq}_Mcorrigido_22nov.png").convert("RGB")).astype(int); d = (o.astype(int) != old).any(-1); ys, xs = np.where(d)
            Rm[nome][arq[:2]] = dict(arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), px_dif_da_anterior=int(d.sum()), colunas=[int(xs.min()), int(xs.max())],
                                     fora_da_legenda=int((o.astype(int) != jp.astype(int)).any(-1)[:I.Y0].sum() + (o.astype(int) != jp.astype(int)).any(-1)[I.Y1:].sum()))
    json.dump(Rm, open(SAI / "m2.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(Rm, ensure_ascii=False, indent=1, default=float)[:3000])
    for nome, g in (("referência bruta (sem afinamento, fase simétrica)", M0), ("M2A", A), ("M2B", B)):
        print(nome)
        for y in range(r(63), r(76)):
            print("  %d " % (y + 62) + " ".join("." if v < 0.05 else ("#" if v > 0.95 else str(int(v * 10))) for v in g[y]))


if __name__ == "__main__":
    main()
