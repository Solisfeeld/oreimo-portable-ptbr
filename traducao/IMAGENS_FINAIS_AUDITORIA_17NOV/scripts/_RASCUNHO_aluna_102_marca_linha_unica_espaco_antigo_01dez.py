#!/usr/bin/env python3
"""ORN102 — CANDIDATA B (01/12, pedido do Mike): marca d'água "FUNDAMENTAL" numa linha (como "MIDDLE" no EN), em vez de "FUNDA / MENTAL" (A,
aprovada em 18/11). Mesma tipografia da marca aprovada (Saira, wdth 74, peso 701, espaço entre letras proporcional — sem comprimir/esticar),
no MAIOR tamanho em que a palavra cabe com 2 px de margem de cada lado (margem aprovada), centrada na altura da marca do EN; opacidade =
regra aprovada (min(f, spray/2)); texto principal, spray e brilho: as camadas gravadas (idênticas à A). Pequeno 64×48 pelo algoritmo
registrado (records_pequenos, base EN). Aprovados intactos. Saída: candidatas/d2/records/aluna_en/linha_unica_01dez/
  build/venv/bin/python aluna_102_marca_linha_unica_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import records_pequenos as RP  # noqa: E402

N = M.SAI; OUT = N / "linha_unica_01dez"
WD, WG, TR0, CAP0 = 74.0, 701.0, 2.0, 30.24; MARGEM = 2.0


def largura(t, cap):
    _, l, r, _ = M.tinta(t, WD, WG, cap, TR0 * cap / CAP0, k=8); return (r - l) / 8


def main():
    OUT.mkdir(exist_ok=True)
    val = json.load(open(N / "validacao_EN.json")); me = val["102"]["marca_EN"]; centro = me["topo"] + me["versal_px"] / 2
    lo, hi = 8.0, CAP0
    for _ in range(30):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if largura("FUNDAMENTAL", c) <= 128 - 2 * MARGEM else (lo, c)
    cap = lo; tr = TR0 * cap / CAP0; w = largura("FUNDAMENTAL", cap); y = centro - cap / 2
    d = M.decompor(102); mw = M.marca("FUNDAMENTAL", [cap, 64.0 - w / 2, y, tr, WD, 1.0, WG], k=M.K)
    F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy"); f = me["alfa_constante_letras"] / 255
    out = M.compor(d, F, f, mw, tc, val["102"]["brilho"], vazada=True); out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    orn = M.p8(out); p = OUT / "ORN102_ornament_B_linha_unica.png"; assert not p.exists(); Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN102.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN102.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN102_main_B_linha_unica.png"; assert not p2.exists(); pq.save(p2); p2.chmod(0o444)
    xs = np.where((mw > 0.004).any(0))[0]
    res = dict(marca="FUNDAMENTAL (1 linha)", versal_px=round(cap, 2), versal_MIDDLE_EN_px=me["versal_px"], versal_FUNDA_MENTAL_aprovada_px=27.73,
               espaco_entre_letras=round(tr, 2), wdth=WD, peso=WG, x=[round(64 - w / 2, 2), round(64 + w / 2, 2)], topo=round(y, 2),
               margem_efetiva=dict(esq=int(xs.min()), dir=int(127 - xs.max())), cores_ornamento=len(np.unique(orn.reshape(-1, 4), axis=0)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
