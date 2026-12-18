#!/usr/bin/env python3
"""ORN149 K3.1 — auditoria SÓ LEITURA dos canais vermelhos entre letras (03/12). Nada é corrigido aqui.
Critério (mais estrito que auditoria_podre_C.defeitos): px com alfa < 128 a ≤ 2,5 px de DUAS letras diferentes (máscaras 8× reduzidas
por BOX ao 128) — ou seja, dentro do canal de contorno entre duas letras vizinhas. Referência: no EN, os canais fechados entre letras são
opacos (alfa ≥ 242). Mede J, K3, K3.1 e EN; classifica cada px como "já igual na J", "novo na K3" e mostra os vizinhos.
Também localiza as diferenças do cut-in K3.1 × K3 (requantização da paleta). Saída: podre_lettering_K3.1_03dez/auditoria_canais.json
  build/venv/bin/python auditoria_canais_K3_1_03dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_K3_1_03dez as K31  # noqa: E402
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

K = 8; O = K31.OUT; KD = K31.KD; B = K31.B


def reduz(m):
    return np.array(Image.fromarray((m * 255).astype(np.uint8)).resize((128, 128), Image.BOX)).astype(float) / 255


def canal(img, L, dist=2.5):
    a = img.astype(int); d = {k: ndi.distance_transform_edt(reduz(m) < 0.5) for k, m in L.items()}
    perto = sum((v <= dist).astype(int) for v in d.values()) >= 2
    dentro = np.logical_or.reduce([reduz(m) >= 0.5 for m in L.values()])
    m = perto & ~dentro & (a[..., 3] < 128); out = []
    for y, x in np.argwhere(m):
        ks = sorted(d, key=lambda k: d[k][y, x])[:2]
        out.append(dict(y=int(y), x=int(x), rgba=a[y, x].tolist(), entre="–".join(ks), vizinhos_alfa=a[y - 1:y + 2, x - 1:x + 2, 3].tolist()))
    return out


def main():
    k31, k3, J = (K31.ld(p) for p in (O / "ORN149_ornament_K3.1.png", KD / "K3/ORN149_ornament_K3.png", K31.PK.JP_))
    en = K31.ld(B / "en/image_ornament__ORN149.gim.png")
    L = dict(np.load(O / "letras_8x.npz")); LJ = dict(np.load(KD / "J/letras_8x.npz")); RS = RF.Restricoes()
    res = {n: canal(img, LL) for n, img, LL in (("K3_1", k31, L), ("K3", k3, L), ("J", J, LJ), ("EN", en, RS.EN))}
    for it in res["K3_1"]:
        y, x = it["y"], it["x"]; it["mesmo_px_na_J"] = J[y, x].tolist(); it["igual_a_J"] = bool((J[y, x] == k31[y, x]).all())
    c31, c3 = K31.ld(O / "SIMULACAO_cutin_pegou_limpo_K3.1_nao_e_derivado.png"), K31.ld(KD / "K3/SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png")
    pm = lambda I: I[..., :3].astype(float) * I[..., 3:] / 255; dd = np.abs(pm(c31) - pm(c3)).max(-1); mm = (c31 != c3).any(-1)
    r = dict(criterio="alfa < 128, fora das letras, a ≤ 2,5 px de duas letras diferentes (canal entre letras)", canais=res,
             resumo={n: dict(px=len(v), alfa_abaixo_de_32=sum(i["rgba"][3] < 32 for i in v)) for n, v in res.items()},
             cutin_K3_1_x_K3=dict(px=int(mm.sum()), dif_premult_max=round(float(dd.max()), 1), dif_premult_media=round(float(dd[mm].mean()), 2),
                                 acima_de_8=[[int(y), int(x), round(float(dd[y, x]), 1)] for y, x in np.argwhere(dd > 8)],
                                 causa="o cut-in A requantiza a imagem inteira para 256 cores; mudar 1 px muda a escolha de algumas cores da paleta"))
    (O / "auditoria_canais.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8"); (O / "auditoria_canais.json").chmod(0o444)
    print(json.dumps(r["resumo"], ensure_ascii=False)); print(json.dumps(r["cutin_K3_1_x_K3"], ensure_ascii=False))
    for n in ("K3_1", "J"):
        for i in res[n]:
            print(n, i["y"], i["x"], i["rgba"], i["entre"], i.get("igual_a_J", ""))


if __name__ == "__main__":
    main()
