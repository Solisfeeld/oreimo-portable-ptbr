#!/usr/bin/env python3
"""SELO "Disco 1/2" — V5 (22/11): mesma construção da V4 ('Disc' do EN + 'o', contorno em alta, escala uniforme), mas pela REGRA DA
CAIXA (Mike, 22/11): a tinta de 'Disco' tem de caber na caixa ocupada pela tinta de 'Disc' no EN (x 15–43, comum aos 2 discos;
linhas ≤ 16), mesma linha de base e mesmo eixo. A V4 (aprovada antes, x 14–45) passava 1 px à esquerda e 1–2 px à direita.
A V4 fica intacta (histórico); V5 = CANDIDATA. Correção manual do vão do 'i' como na V4 (linha entre pingo e haste → 0).
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import disco_reduzido as DR  # noqa: E402
import disco_en_o as DV  # noqa: E402

SAI = DR.SAI; HR = DR.HR; CX0, CX1, YMAX = 15, 43, 16


def main():
    Ps = {d: DR.preparar(d) for d in "12"}
    for k in ("bx", "cxw", "cyw"):
        Ps["2"][k] = Ps["1"][k]
    esc = None
    for s1000 in range(890, 700, -5):
        s = s1000 / 1000; ok = []
        for fx in range(-8, 9):
            for fy in range(-4, 5):
                t = []
                for d in "12":
                    P = Ps[d]; n = DR.rasterizar(P["H"], s, P["bx"] + fx / HR, fy / HR, P["cxw"], P["cyw"])
                    full = np.zeros_like(P["W"]); full[DR.Y0:DR.Y1, DR.X0:DR.X1] = n; ys, xs = np.where(full > 0.04)
                    if xs.min() < CX0 or xs.max() > CX1 or ys.max() > YMAX or not P["op"][full > 0.04].all():
                        break
                    t.append((n, full))
                if len(t) == 2:
                    ok.append((sum(DR.nitidez(x[0]) for x in t), fx, fy, t))
        if ok:
            esc = (s, max(ok, key=lambda c: c[0])); break
    s, (nit, fx, fy, ts) = esc; R = dict(regra="tinta (>0,04) dentro de x 15–43 e linhas ≤ 16 (caixa do 'Disc' EN)", escala=s, fase=dict(x=fx, y=fy))
    for d, (n, full) in zip("12", ts):
        P = Ps[d]; a, cor, op = P["a"], P["cor"], P["op"]
        # vão do 'i' (como na V4): coluna(s) da haste do 'i' = as de maior cobertura média nas linhas 12–16 entre x 20 e 27
        # vão do 'i' — CORREÇÃO MANUAL explícita (V5b): mesmo transform nos 2 discos → haste do 'i' em x 24, pingo na linha 9, haste a partir
        # da 11; a linha 10 (entre os dois) vai a 0 em x 23–25 (no D2 o pingo encostava na haste: 'DIsco')
        assert full[9, 24] >= 0.5 and full[11:15, 24].min() >= 0.8, "posição do 'i' mudou: rever a correção manual"
        corr = []
        for x in range(23, 26):
            if full[10, x] > 0:
                corr.append((10, x, round(float(full[10, x]), 2))); full[10, x] = 0.0
        rampa = sorted({tuple(q) for q in a[op][:, :3].tolist()})
        rampa = np.array([q for q in rampa if abs(DV.cobertura(np.array([[list(q) + [255]]]), cor)[0, 0] * (255 - cor) + cor - np.array(q)).max() <= 3])
        rc = DV.cobertura(np.concatenate([rampa, np.full((len(rampa), 1), 255)], 1)[None], cor)[0]
        o = a.copy(); area = np.zeros(op.shape, bool); area[5:18, :] = True; area &= op; o[area, :3] = cor.astype(int)
        for y, x in zip(*np.where(full > 0.02)):
            o[y, x, :3] = rampa[int(np.argmin(np.abs(rc - full[y, x])))]
        p = SAI / f"D{d}_sg_title_disc_V5b_caixa_22nov.png"     # (saídas intermediárias *_V5_caixa_s805*_22nov.png: sem/com vão parcial do i — histórico)
        assert not p.exists(); Image.fromarray(o.astype(np.uint8), "RGBA").save(p)
        ys, xs = np.where(full > 0.04)
        R[f"D{d}"] = dict(arquivo=p.name, md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                          tinta=dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())]), eixo=round(float((xs.min() + xs.max() + 1) / 2), 2),
                          correcao_vao_i=corr, numero_identico=bool((o[18:] == a[18:]).all()), alfa_identico=bool((o[..., 3] == a[..., 3]).all()),
                          cores_novas=len({tuple(q) for q in o[op][:, :3].tolist()} - {tuple(q) for q in a[op][:, :3].tolist()}))
        np.save(SAI / f"D{d}_V5b_cobertura.npy", full)
    json.dump(R, open(SAI / "V5b_caixa.json", "w"), ensure_ascii=False, indent=1, default=float); print(json.dumps(R, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
