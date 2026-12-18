#!/usr/bin/env python3
"""PIC1 — 'Disco' V2 (22/11, pedido do Mike: o 'Disco' da variante 1 ficou 'zoadinho').
Diagnóstico (medido): a v1 (redução do contorno + reforço de contraste) tem só 4 linhas úteis (o 'Disc' original tem 5–6), s/c/o viram
blocos de 3 linhas e o 'i' perde o pingo (lê 'l'). Correção MANUAL na resolução nativa (autorizada para perda de qualidade na redução):
as 5 letras desenhadas pixel a pixel seguindo o 'Disc' original do PIC1 — mesma altura (maiúscula 5 linhas, minúsculas 4, pingo do 'i'
separado na linha acima, como no original), hastes de 1 px cheias com o mesmo branco, dentro da caixa de 18 px do 'Disc' (D 4 · i 1 ·
s 3 · c 3 · o 3 + 1 px entre letras), mesma linha de base e mesmo eixo. Base = PIC1 aprovado (intacto; só a palavra do círculo muda);
número (inclusive o antisserrilhado que encosta na palavra), círculo, créditos e arte = base. Saída: candidatas/_PIC1_DISCO_V2/
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion
sys.path.insert(0, str(Path(__file__).parent))
import circulos_disco as CD  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_PIC1_DISCO_V2"; FIN = OUT / "candidatas/_PIC1_FINAIS_22nov"
# glifos (linhas relativas ao topo da maiúscula = 0; a linha -1 só para o pingo do 'i'); valores = cobertura do branco
D = [[1.0, 0.95, 0.7, 0.1], [1.0, 0.0, 0.25, 0.95], [1.0, 0.0, 0.0, 1.0], [1.0, 0.0, 0.25, 0.95], [1.0, 0.95, 0.7, 0.1]]
I_ = {-1: [0.85], 0: [0.0], 1: [1.0], 2: [1.0], 3: [1.0], 4: [1.0]}
S = [[0.7, 1.0, 0.9], [1.0, 0.55, 0.1], [0.1, 0.55, 1.0], [0.9, 1.0, 0.7]]          # linhas 1–4 (altura de x)
C = [[0.5, 1.0, 0.9], [1.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.5, 1.0, 0.9]]
O = [[0.5, 1.0, 0.5], [1.0, 0.0, 1.0], [1.0, 0.0, 1.0], [0.5, 1.0, 0.5]]


def palavra(x0, ytopo, shape):
    w = np.zeros(shape)
    for r, lin in enumerate(D):
        w[ytopo + r, x0:x0 + 4] = lin
    xi = x0 + 5
    for r, lin in I_.items():
        w[ytopo + r, xi] = lin[0]
    for x, g in ((x0 + 7, S), (x0 + 11, C), (x0 + 15, O)):
        for r, lin in enumerate(g):
            w[ytopo + 1 + r, x:x + 3] = lin
    return w


def main():
    SAI.mkdir(exist_ok=True); R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json")); res = {}
    for d, rec, bp, jp_p, jan, dest in CD.OCORR:
        if rec != "PIC1":
            continue
        k = f"{d}_PIC1"; info = R[k]; base = np.array(Image.open(FIN / f"{d}_PIC1_FINAL_APROVADO_22nov.png").convert("RGB")).astype(float)
        jp = np.array(Image.open(jp_p).convert("RGB")).astype(int)
        cc, disco, cx, cy, Rr = CD.circulo(jp, jan); inter = binary_erosion(disco, iterations=max(1, int(round(Rr / 7))))
        cc = np.array(info["cor_circulo"], float); ys = info["linha_palavra_numero"]; bb = info["tinta_Disc_original"]
        x0, x1 = bb["x"]; assert x1 - x0 + 1 == 18, bb
        # topo da maiúscula = linha da primeira linha cheia do D original (a borda de cima do 'Disc' tem meio-tom na linha anterior)
        a = np.clip(((jp - cc) * (255 - cc)).sum(-1) / ((255 - cc) ** 2).sum(), 0, 1)
        # alinhamento pela LINHA DE BASE: última linha cheia (≥ 0,9) da haste do D original = última linha da maiúscula nova (5 linhas)
        col_d = a[bb["y"][0]:bb["y"][1] + 1, x0:x0 + 3].max(1); ybase = bb["y"][0] + int(np.where(col_d >= 0.9)[0].max()); ytopo = ybase - 4
        w = palavra(x0, ytopo, a.shape)
        regiao = inter.copy(); regiao[ys:] = False
        assert not (w > 0)[~regiao].any(), "a palavra sairia da região da palavra"
        o = base.copy(); o[regiao] = cc; m = w > 0; o[m] = cc + w[m][:, None] * (255 - cc)
        o = np.clip(np.round(o), 0, 255).astype(np.uint8)
        # (1ª saída *_V2_manual_22nov.png = intermediária: no D1 ficava 1 linha acima da base)
        p = SAI / f"{d}_PIC1_Disco_V2_22nov.png"; assert not p.exists(); Image.fromarray(o, "RGB").save(p)
        dif = (o.astype(int) != base.astype(int)).any(-1); yy, xx = np.where(dif); tw = np.where(w > 0.04)
        res[d] = dict(arquivo=str(p.relative_to(OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                      tinta=dict(x=[int(tw[1].min()), int(tw[1].max())], y=[int(tw[0].min()), int(tw[0].max())]), caixa_Disc=bb, topo_maiuscula=ytopo, linha_de_base=ybase,
                      px_alterados_vs_aprovado=int(dif.sum()), area_alterada=[int(xx.min()), int(xx.max()), int(yy.min()), int(yy.max())],
                      fora_da_regiao_da_palavra=int((dif & ~regiao).sum()))
    json.dump(res, open(SAI / "pic1_disco_v2_final.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
