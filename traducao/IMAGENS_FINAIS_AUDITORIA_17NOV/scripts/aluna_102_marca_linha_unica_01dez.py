#!/usr/bin/env python3
"""ORN102 — CANDIDATA B (01/12, pedido do Mike): marca d'água "FUNDAMENTAL" numa linha (como "MIDDLE" no EN), em vez de "FUNDA / MENTAL"
(opção A = aprovada em 18/11: entrelinha/ORN102_entrelinha_A_menos2px_ornament.png = records/ORN102_ornament.png).
Mesma regra tipográfica da aprovada (aluna_espacamento/aluna_entrelinha): Saira wdth 74 / peso 701, vão REAL de 1 px entre as letras,
2 px de margem de cada lado, sem esticar nem comprimir; tamanho = o MAIOR em que a palavra cabe (limite da largura, como na A);
linha centrada no mesmo centro vertical do bloco aprovado (centro da marca EN do 103); opacidade, texto principal, spray e brilho =
os aprovados (mesmas camadas). P8 PARCIAL: a aprovada é recomposta pelo mesmo método (confere byte a byte com o arquivo aprovado) e só os
px cuja composição muda com a marca são requantizados (paleta da aprovada + vagas por ganho, como no PODRE); o resto é a aprovada
(rascunho _RASCUNHO_..._p8_global: P8 global mexia até 21 níveis fora da marca). Pequeno 64×48 pelo algoritmo registrado (records_pequenos, base EN). Aprovados intactos.
Rascunho anterior (espaço entre letras proporcional, antigo): _RASCUNHO_aluna_102_marca_linha_unica_espaco_antigo_01dez.py.
Saída: candidatas/d2/records/aluna_en/linha_unica_01dez/
  build/venv/bin/python aluna_102_marca_linha_unica_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_espacamento as A  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

N = M.SAI; OUT = N / "linha_unica_01dez"; GAP = 1.0; PAL = "FUNDAMENTAL"


def main():
    OUT.mkdir(exist_ok=False)
    val = json.load(open(N / "validacao_EN.json")); mh = val["103"]["marca_EN"]; centro = mh["topo"] + mh["versal_px"] / 2
    lim = 128 - 2 * A.MARGEM - 0.25                                   # mesmo limite da aprovada
    lo, hi = 6.0, 40.0
    for _ in range(40):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if A.layout(PAL, c, GAP)[1] <= lim else (lo, c)
    cap = round(lo, 3); y = centro - cap / 2
    mw = A.desenha([(PAL, y)], cap, GAP)
    d = M.decompor(102); F = np.load(N / "spray_EN102.npy"); tc = np.load(N / "camada_texto_102.npy")
    out = M.compor(d, F, val["102"]["marca_EN"]["alfa_constante_letras"] / 255, mw, tc, val["102"]["brilho"], vazada=True)
    out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    ma = np.load(N / "entrelinha/camada_marca_102_A.npy")
    outA = M.compor(d, F, val["102"]["marca_EN"]["alfa_constante_letras"] / 255, ma, tc, val["102"]["brilho"], vazada=True)
    outA[d["a"][..., 3] == 0] = (255, 255, 255, 0)
    apr = np.array(Image.open(M.OUT / "candidatas/d2/records/ORN102_ornament.png").convert("RGBA"))
    assert (M.p8(outA) == apr).all(), "recomposição da aprovada não confere"
    mud = (out != outA).any(-1)
    fixas = np.unique(apr[~mud].reshape(-1, 4), axis=0); q, err, _ = PD.paleta_gulosa(fixas, out[mud], 256 - len(fixas))
    orn = apr.copy(); orn[mud] = q; orn[orn[..., 3] == 0] = (255, 255, 255, 0)
    p = OUT / "ORN102_ornament_B_linha_unica.png"; Image.fromarray(orn, "RGBA").save(p); p.chmod(0o444)
    np.save(OUT / "camada_marca_102_B_linha_unica.npy", mw)
    B = M.ROOT / "build/imagens/disco2"; bpq = Image.open(B / "en/image_main__ORN102.gim.png").convert("RGBA")
    pq = RP.na_paleta(RP.pequeno(Image.open(B / "en/image_ornament__ORN102.gim.png").convert("RGBA"), bpq, Image.fromarray(orn, "RGBA")), bpq)
    p2 = OUT / "ORN102_main_B_linha_unica.png"; pq.save(p2); p2.chmod(0o444)
    xs = np.where((mw > 0.004).any(0))[0]; yy = np.where((mw > 0.5).any(1))[0]
    ap = json.load(open(N / "entrelinha/medidas_entrelinha.json"))["A"]
    res = dict(marca=f"{PAL} (1 linha)", versal_px=cap, vao_letras_px=GAP, largura_px=round(A.layout(PAL, cap, GAP)[1], 2),
               vaos_reais_px=A.vaos_reais(PAL, cap, GAP), margens=[int(xs.min()), int(127 - xs.max())], linha_y=[int(yy.min()), int(yy.max())],
               topo=round(y, 2), comparacao=dict(versal_A_aprovada_px=ap["versal_px"], versal_MIDDLE_EN_px=val["102"]["marca_EN"]["versal_px"],
                                                  razao_B_sobre_A=round(cap / ap["versal_px"], 3)),
               px_alterados=int(mud.sum()), erro_quant_pre_mult=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               fora_da_marca_identico=bool((orn[~mud] == apr[~mud]).all()), cores_ornamento=int(len(np.unique(orn.reshape(-1, 4), axis=0))), cores_pequeno=int(len(np.unique(np.array(pq).reshape(-1, 4), axis=0))))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
