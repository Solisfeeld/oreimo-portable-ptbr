#!/usr/bin/env python3
"""D1 CG201A — COMPARAÇÃO ANTES DA RECONSTRUÇÃO (22/11). Só leitura; nada é criado além de medidas e folhas.
Compara: CG201A JP (D1) · CG201A EN (D1) · CG201A PT atual (entrega 01/11 / candidata 13/11) · CG302A JP (D2) · CG302A PT APROVADA.
Medidas (mesmo modelo da família CG30x: sombra s = K·w(x−1,y−1); C = B·(1−s)(1−w) + 255·w):
  1. dimensões, alfa, paleta;  2. fundo fora das faixas (diferenças D1×D2);  3. geometria das faixas linha a linha (bordas diagonais);
  4. cor da faixa B(y) (perfil vertical, uniformidade horizontal) e razão D1/D2;  5. branco do texto: w estimado por pixel com B(y) e
  comparação D1×D2 (posição e forma de cada glifo);  6. sombra K estimada;  7. antisserrilhado (níveis intermediários de w).
Saídas: candidatas/_CG201A_D1/medidas_comparacao.json, folhas/CG201A_D1_comparacao_*.png
  build/venv/bin/python cg201a_d1_comparacao.py
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
AUD = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"
SAI = OUT / "candidatas/_CG201A_D1"; FOL = OUT / "folhas"
APROV = OUT / "candidatas/_pt_CG30x/CG302A_pt_APROVADA_maiusculas_V1_21nov.png"; APROV_MD5 = "c216d5ce0067c1ac207239a9ab657c77"
SUP = dict(y0=213, y1=232); INF = dict(y0=229, y1=251)


def rec(d, chave):
    return next(r for r in csv.DictReader(open(AUD / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t") if r["chave"] == chave)


def png(px):
    return np.array(Image.open(AUD / "png" / f"{px}.png").convert("RGBA")).astype(float)


def faixa_mask(a):
    rgb = a[..., :3]; return (rgb.max(-1) - rgb.min(-1)) > 40          # pixel colorido (faixa); branco/cinza = fora ou texto


def bordas(a, y0, y1):
    m = faixa_mask(a); out = {}
    for y in range(y0, y1):
        xs = np.where(m[y])[0]; out[y] = (int(xs.min()), int(xs.max()), int(len(xs))) if len(xs) else None
    return out


def perfil_B(a, y0, y1, x0, x1):
    """cor da faixa por linha (mediana numa coluna-amostra sem texto) + variação horizontal"""
    B = {}
    for y in range(y0, y1):
        seg = a[y, x0:x1, :3]; m = faixa_mask(a)[y, x0:x1]
        B[y] = (np.median(seg[m], 0).round(1).tolist() if m.any() else None, float(seg[m].std(0).max()) if m.sum() > 1 else None)
    return B


def w_estimado(a, B, y0, y1, x0, x1):
    """w ≈ (C − B)/(255 − B), média nos 3 canais, só onde C ≥ B (sombra = negativo → 0)"""
    W = np.zeros((y1 - y0, x1 - x0))
    for y in range(y0, y1):
        if B[y][0] is None:
            continue
        b = np.array(B[y][0]); c = a[y, x0:x1, :3]
        W[y - y0] = np.clip(((c - b) / np.maximum(255 - b, 1)).mean(-1), 0, 1)
    return W


def sombra_K(a, W, B, y0, x0):
    """K estimado: pixels com w≈0 cuja vizinha (x−1,y−1) é texto → s = 1 − C/B; K = s / w(x−1,y−1)"""
    ks = []
    for y in range(1, W.shape[0]):
        if B[y0 + y][0] is None:
            continue
        b = np.array(B[y0 + y][0])
        for x in range(1, W.shape[1]):
            if W[y, x] < 0.02 and W[y - 1, x - 1] > 0.9:
                c = a[y0 + y, x0 + x, :3]; ks.append(float((1 - c / np.maximum(b, 1)).mean()))
    return (float(np.median(ks)), len(ks)) if ks else (None, 0)


def palavras(W, lim=0.5, vao=4):
    """blocos de tinta separados por ≥ vao colunas sem tinta → (x0, x1) relativos"""
    cols = (W > lim).any(0); xs = np.where(cols)[0]
    if not len(xs):
        return []
    bl, ini, ult = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - ult > vao:
            bl.append((int(ini), int(ult))); ini = x
        ult = x
    bl.append((int(ini), int(ult))); return bl


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    r1 = rec("1", "image_event/CG201A.gim"); r2 = rec("2", "image_event/CG302A.gim")
    assert hashlib.md5(APROV.read_bytes()).hexdigest() == APROV_MD5
    J1, E1, P1 = png(r1["px_jp"]), png(r1["px_en"]), png(r1["px_entrega_d1"]); J2 = png(r2["px_jp"]); A2 = np.array(Image.open(APROV).convert("RGBA")).astype(float)
    M = dict(origem=dict(CG201A_jp=r1["px_jp"], CG201A_en_igual_jp=r1["px_en"] == r1["px_jp"], CG201A_pt_entrega_igual_jp=r1["px_entrega_d1"] == r1["px_jp"],
                         CG201A_pt_cand13nov_igual_jp=r1["px_cand13nov_d1"] == r1["px_jp"], ocorrencias_d1=int(r1["ocorrencias"]), CG302A_jp=r2["px_jp"],
                         CG302A_aprovada=str(APROV.relative_to(ROOT)), CG302A_aprovada_md5=APROV_MD5))
    M["dimensoes"] = dict(CG201A=list(J1.shape[1::-1]), CG302A=list(J2.shape[1::-1]), aprovada=list(A2.shape[1::-1]))
    M["alfa"] = dict(CG201A_transparentes=int((J1[..., 3] == 0).sum()), CG302A_transparentes=int((J2[..., 3] == 0).sum()),
                     mesma_mascara_alfa=bool((J1[..., 3] == J2[..., 3]).all()), px_alfa_diferente=int((J1[..., 3] != J2[..., 3]).sum()))
    M["cores_distintas"] = dict(CG201A=int(len(np.unique(J1.reshape(-1, 4), axis=0))), CG302A=int(len(np.unique(J2.reshape(-1, 4), axis=0))))
    # fundo fora das faixas
    d = (J1 != J2).any(-1); fora = d.copy(); fora[205:256] = False
    ys, xs = np.where(fora)
    M["fundo_fora_das_faixas"] = dict(px_diferentes=int(fora.sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None,
                                     nota="ver folha: logotipo/selo do disco")
    # geometria
    g1, g2 = bordas(J1, 205, 256), bordas(J2, 205, 256)
    M["geometria_faixas"] = {y: dict(D1=g1[y], D2=g2[y]) for y in range(205, 256) if g1[y] or g2[y]}
    # cor da faixa: amostras sem texto (superior x 20–90; inferior x 480–508)
    Bs1, Bs2 = perfil_B(J1, SUP["y0"], SUP["y1"], 20, 90), perfil_B(J2, SUP["y0"], SUP["y1"], 20, 90)
    Bi1, Bi2 = perfil_B(J1, INF["y0"], INF["y1"], 480, 508), perfil_B(J2, INF["y0"], INF["y1"], 480, 508)
    M["cor_faixa_superior"] = {y: dict(D1=Bs1[y][0], D1_var_horiz=Bs1[y][1], D2=Bs2[y][0], D2_var_horiz=Bs2[y][1]) for y in Bs1}
    M["cor_faixa_inferior"] = {y: dict(D1=Bi1[y][0], D1_var_horiz=Bi1[y][1], D2=Bi2[y][0], D2_var_horiz=Bi2[y][1]) for y in Bi1}
    # texto: w estimado e comparação
    res = {}
    for nome, (y0, y1, x0, x1, B1, B2) in {"superior (Changing Perspective)": (SUP["y0"], SUP["y1"], 95, 262, Bs1, Bs2),
                                          "inferior (Another Story if route)": (INF["y0"] + 4, INF["y1"], 315, 480, Bi1, Bi2)}.items():
        W1, W2 = w_estimado(J1, B1, y0, y1, x0, x1), w_estimado(J2, B2, y0, y1, x0, x1)
        corr = float(np.corrcoef(W1.ravel(), W2.ravel())[0, 1])
        dif = np.abs(W1 - W2)
        k1, n1 = sombra_K(J1, W1, B1, y0, x0); k2, n2 = sombra_K(J2, W2, B2, y0, x0)
        niv = lambda W: int(((W > 0.08) & (W < 0.92)).sum())
        res[nome] = dict(correlacao_w=round(corr, 4), dif_w_media=round(float(dif.mean()), 4), dif_w_max=round(float(dif.max()), 3),
                         px_w_dif_maior_0_25=int((dif > 0.25).sum()), palavras_D1=palavras(W1), palavras_D2=palavras(W2), deslocamento_x=[a[0] - b[0] for a, b in zip(palavras(W1), palavras(W2))],
                         K_D1=round(k1, 3) if k1 else None, K_D1_amostras=n1, K_D2=round(k2, 3) if k2 else None, K_D2_amostras=n2, K_modelo_CG30x=0.465,
                         antisserrilhado_px_intermediarios=dict(D1=niv(W1), D2=niv(W2)), tinta_px=dict(D1=int((W1 > 0.5).sum()), D2=int((W2 > 0.5).sum())))
        np.save(SAI / f"w_{'sup' if 'superior' in nome else 'inf'}_D1.npy", W1); np.save(SAI / f"w_{'sup' if 'superior' in nome else 'inf'}_D2.npy", W2)
    M["texto"] = res
    # o que a CG302A aprovada mudou em relação à CG302A JP (região)
    da = (A2 != J2).any(-1); ys, xs = np.where(da)
    M["CG302A_aprovada_vs_jp"] = dict(px_diferentes=int(da.sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], fora_y205_256=int(da[:205].sum() + da[256:].sum()))
    json.dump(M, open(SAI / "medidas_comparacao.json", "w"), ensure_ascii=False, indent=1)
    # ---------- folhas
    comp = lambda a: Image.alpha_composite(Image.new("RGBA", (a.shape[1], a.shape[0]), (190, 190, 190, 255)), Image.fromarray(a.astype(np.uint8), "RGBA")).convert("RGB")
    ims = [("CG201A JP (D1)", J1), ("CG201A EN (D1) = JP" if M["origem"]["CG201A_en_igual_jp"] else "CG201A EN", E1),
           ("CG201A PT atual (entrega 01/11) = JP — não há PT" if M["origem"]["CG201A_pt_entrega_igual_jp"] else "CG201A PT entrega", P1),
           ("CG302A JP (D2)", J2), ("CG302A PT APROVADA (21/11, V1)", A2)]
    P = [FL.rot("D1 CG201A × D2 CG302A — comparação antes da reconstrução (22/11). Nada reconstruído.", 2700, FL.FB, 24),
         FL.lado([FL.pilha([FL.rot(t, 512), comp(a)], 0) for t, a in ims], 12)]
    for t, box, e in (("faixa SUPERIOR 4× (x 0–290, y 205–236)", (0, 205, 290, 236), 4), ("faixa INFERIOR 4× (x 285–512, y 226–256)", (285, 226, 512, 256), 4)):
        P.append(FL.rot(t + " — D1 JP · D2 JP · D2 PT aprovada", 2700, FL.FB, 18))
        P.append(FL.pilha([FL.lado([FL.rot(n, 260), comp(a).crop(box).resize(((box[2] - box[0]) * e, (box[3] - box[1]) * e), Image.NEAREST)], 8)
                           for n, a in (ims[0], ims[3], ims[4])], 4))
    FL.pilha(P, 10).save(FOL / "CG201A_D1_comparacao_1_geral_e_faixas.png")
    # mapa das diferenças D1×D2 e w lado a lado
    Q = [FL.rot("Diferenças D1 CG201A × D2 CG302A (JP): vermelho = pixel diferente; e branco do texto w estimado (D1 | D2 | |D1−D2|), 4×", 2700, FL.FB, 20)]
    dm = np.zeros(J1.shape[:2] + (3,), np.uint8); dm[...] = 30; dm[(J1[..., 3] > 0)] = (80, 80, 80); dm[d] = (255, 40, 40)
    Q.append(Image.fromarray(dm).resize((1024, 544), Image.NEAREST))
    for s in ("sup", "inf"):
        W1, W2 = np.load(SAI / f"w_{s}_D1.npy"), np.load(SAI / f"w_{s}_D2.npy")
        tile = lambda W: Image.fromarray((W * 255).astype(np.uint8)).resize((W.shape[1] * 4, W.shape[0] * 4), Image.NEAREST).convert("RGB")
        Q.append(FL.lado([FL.pilha([FL.rot(n, 300), tile(W)], 0) for n, W in (("w D1", W1), ("w D2", W2), ("|D1−D2|", np.abs(W1 - W2)))], 10))
    FL.pilha(Q, 10).save(FOL / "CG201A_D1_comparacao_2_diferencas_e_texto.png")
    print(json.dumps({k: M[k] for k in ("origem", "dimensoes", "alfa", "cores_distintas", "fundo_fora_das_faixas", "texto", "CG302A_aprovada_vs_jp")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
