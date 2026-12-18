#!/usr/bin/env python3
"""NÃO — candidata F (30/11): retoque ULTRALOCAL sobre a D (pedido colado pelo Mike). Só os resíduos acima do O e do til.
Causa: a limpeza da D tirou os vestígios das letras do EN só da parte OPACA da faixa; na borda de cima (alfa < 255) sobraram restos do 'O' do EN.
Correção, só na região acima do O e do til (128: x 55–100, y ≤ 46; 64×48: x 18–40, y ≤ 17) e só em pixels da borda (alfa < 255) onde o EN tinha letra
(cobertura bruta > 0,02): o fundo volta ao verde da faixa; o branco do lettering é recomposto com a MESMA cobertura da D; alfa inalterado.
Tudo o mais = D byte a byte (conferido). Uso: simnao_nao_f_30nov.py SAIDA_DIR"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_nao_d_30nov as D  # noqa: E402
import simnao_en_30nov as M  # noqa: E402

REG = {"ornament": (55, 0, 101, 47), "main": (18, 0, 41, 18)}


def main():
    sai = Path(sys.argv[1]); N, A2, O, T2, w = D.geometria(); med = {}
    for nome, (W, H, esc), en_p in (("ornament", (128, 128, 1.0), "en/image_ornament__ORN101.gim.png"), ("main", (64, 48, 0.375), "en/image_main__ORN101.gim.png")):
        en = np.array(Image.open(M.B / en_p).convert("RGBA")).astype(float)
        Dimg = np.array(Image.open(sai / f"ORN101_{nome}_NAO_D.png").convert("RGBA"))
        c = np.maximum(D.render(N + A2 + O, w, W, H, esc), D.render([T2], D.TIL, W, H, esc)) * (en[..., 3] > 0)
        craw = np.clip((en[..., 2] - 86) / (253 - 86), 0, 1)
        x0, y0, x1, y1 = REG[nome]; zona = np.zeros(c.shape, bool); zona[y0:y1, x0:x1] = True
        alvo = zona & (en[..., 3] > 0) & (en[..., 3] < 255) & (craw > 0.02)
        rgb = M.VERDE * (1 - c[..., None]) + M.BRANCO * c[..., None]
        out = Dimg.copy(); out[alvo, :3] = np.clip(rgb[alvo] + 0.5, 0, 255).astype(np.uint8)
        mud = (out != Dimg).any(-1)
        assert not (mud & ~alvo).any() and (out[..., 3] == Dimg[..., 3]).all() and len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
        soltos = mud & (c < 0.002); fundo_til = mud & (c >= 0.002)
        # conferência: nenhum pixel claro sem lettering na região (opaca ou borda)
        co = np.clip((out[..., 2].astype(float) - 86) / (253 - 86), 0, 1)
        restam = zona & (out[..., 3] > 0) & (c < 0.002) & (co > 0.05)
        med[nome] = dict(pixels_alterados=int(mud.sum()), soltos_removidos=[[int(x), int(y)] for y, x in zip(*np.where(soltos))],
                         fundo_recomposto_sob_o_til=[[int(x), int(y)] for y, x in zip(*np.where(fundo_til))], soltos_restantes_na_regiao=int(restam.sum()),
                         resto_da_imagem_identico_a_D=True, cores=int(len(np.unique(out.reshape(-1, 4), axis=0))))
        q = sai / f"ORN101_{nome}_NAO_F.png"; assert not q.exists(), q; Image.fromarray(out, "RGBA").save(q); q.chmod(0o444)
        f = sai / f"mapa_F_{nome}.npy"; assert not f.exists(); np.save(f, np.stack([soltos, fundo_til])); f.chmod(0o444)
    j = sai / "medidas_nao_F.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1)); j.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False))


if __name__ == "__main__":
    main()
