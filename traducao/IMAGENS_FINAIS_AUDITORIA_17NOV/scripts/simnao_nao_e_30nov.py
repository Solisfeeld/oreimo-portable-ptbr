#!/usr/bin/env python3
"""NÃO — candidata E (30/11, retoque final pedido pelo Mike) a partir da D. Só dois ajustes locais:
1) resíduos: nenhum pixel fora de cor na parte opaca da faixa (conferido); os pontos que pareciam soltos eram o branco das letras pintado sobre a BORDA
   SEMITRANSPARENTE da faixa (128: base do O em (87–89, 65–66); 64×48: o til na linha 15) → esses pixels voltam à arte original da faixa (EN);
2) til: mesma curva do Figma e mesma posição; traço 3,2 → 2,9 px no 128 (vão til–Ã 1,0 → 1,24 px; 2 px até a parte transparente) e 3,2 → 2,6 (na escala
   do 128) no 64×48, sem nada sobre a borda.
Só os pixels cuja cobertura muda são substituídos; N, O, Ã e faixa = D byte a byte no resto. Uso: simnao_nao_e_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_nao_d_30nov as D  # noqa: E402
import simnao_en_30nov as M  # noqa: E402

TIL = {"ornament": 2.9, "main": 2.6}; ALFA_MIN = 230


def main():
    sai = Path(sys.argv[1]); N, A2, O, T2, w = D.geometria(); med = {}
    for nome, (W, H, esc), en_p in (("ornament", (128, 128, 1.0), "en/image_ornament__ORN101.gim.png"), ("main", (64, 48, 0.375), "en/image_main__ORN101.gim.png")):
        en = np.array(Image.open(M.B / en_p).convert("RGBA")).astype(float)
        Dimg = np.array(Image.open(sai / f"ORN101_{nome}_NAO_D.png").convert("RGBA"))
        cl = D.render(N + A2 + O, w, W, H, esc)
        ctD = D.render([T2], D.TIL, W, H, esc); ctE = D.render([T2], TIL[nome], W, H, esc)
        cD = np.maximum(cl, ctD) * (en[..., 3] > 0)
        cE = np.maximum(cl, ctE) * (en[..., 3] >= ALFA_MIN)
        cheia, _, _ = D.compor(en, cE)
        muda = np.abs(cE - cD) > 1e-4
        out = Dimg.copy(); out[muda] = cheia[muda]
        borda = muda & (en[..., 3] < ALFA_MIN)                              # resíduos sobre a borda → arte do EN
        out[borda] = en[borda].astype(np.uint8)
        til = muda & ~borda
        assert len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
        assert (out[..., 3] == en[..., 3].astype(np.uint8)).all()
        intocado = ~muda; assert (out[intocado] == Dimg[intocado]).all()
        cA = D.render(A2, w, W, H, esc); dA = ndi.distance_transform_edt(~(cA > 0.5)); dist = ndi.distance_transform_edt(en[..., 3] >= 128)
        med[nome] = dict(traco_til=[D.TIL, TIL[nome]], vao_til_A=round(float(dA[ctE > 0.5].min()) - 1, 2), til_ate_transparente=round(float(dist[ctE > 0.05].min()), 2),
                         residuos_borda_restaurados=[[int(x), int(y)] for y, x in zip(*np.where(borda))], px_til_alterados=int(til.sum()),
                         px_N_O_A_alterados_fora_da_borda=int((muda & ~borda & (ctE < 0.002) & (ctD < 0.002)).sum()),
                         cores=int(len(np.unique(out.reshape(-1, 4), axis=0))))
        q = sai / f"ORN101_{nome}_NAO_E.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
        for nm, arr in (("residuos", borda), ("til", til)):
            f = sai / f"mapa_E_{nm}_{nome}.npy"; assert not f.exists(); np.save(f, arr); f.chmod(0o444)
    j = sai / "medidas_nao_E.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
