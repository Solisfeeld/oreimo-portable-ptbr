#!/usr/bin/env python3
"""ÍCONES 144×80 — círculo 'Disco' V3: PIXEL ART MANUAL na grade nativa (22/11, pedido do Mike: as variantes por redução viraram borrão).
Limite físico (medido): acima do número há 4 linhas livres e 10–12 px de largura interna; 5 letras separadas por 1 px exigiriam ≥ 14 px.
Desenho (11 × 4): D alto (3 col × 4 lin; coluna direita clara para separar do i) · i (pingo claro na linha de cima + haste de 3 lin) · 1 px · s, c, o com 2 col × 3 lin cada
(c aberto à direita no meio, o fechado), encostados entre si com separação tonal. Posição: a que cabe inteira no interior do círculo
(sem a borda), acima da linha do número, com o centro mais próximo do eixo do círculo. Base = ícone FINAL aprovado (intacto); só a palavra
do círculo muda; legendas, número, círculo e arte = base. Saída: candidatas/_ICONES_DISCO_V3/ (candidatas; nada promovido)."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion
sys.path.insert(0, str(Path(__file__).parent))
import circulos_disco as CD  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; FIN = OUT / "candidatas/_ICONES_FINAIS_22nov"; SAI = OUT / "candidatas/_ICONES_DISCO_V3"
G = np.array([  # 4 linhas × 11 colunas (cobertura do branco) — cabe nas 11 colunas livres da linha de cima do círculo
    [1.0, 1.0, 0.3, 0.6, 0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    [1.0, 0.0, 0.7, 1.0, 0, 0.5, 1.0, 1.0, 0.7, 0.9, 0.9],
    [1.0, 0.0, 0.7, 1.0, 0, 0.6, 0.6, 1.0, 0.0, 1.0, 0.9],
    [1.0, 1.0, 0.3, 1.0, 0, 1.0, 0.5, 1.0, 0.7, 0.9, 0.9]])
G2 = G.copy(); G2[0, 0] = 0.0      # D com o canto superior esquerdo arredondado — só quando a forma cheia não cabe (círculos do D2, 1 px menores)


def main():
    SAI.mkdir(exist_ok=True); R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json")); res = {}
    for d, rec, bp, jp_p, jan, dest in CD.OCORR:
        if rec == "PIC1":
            continue
        k = f"{d}_{rec}"; info = R[k]; base = np.array(Image.open(FIN / f"{k}_FINAL_APROVADO_22nov.png").convert("RGB")).astype(float)
        jp = np.array(Image.open(jp_p).convert("RGB")).astype(int); _, disco, cx, cy, Rr = CD.circulo(jp, jan); inter = binary_erosion(disco, iterations=1)
        cc = np.array(info["cor_circulo"], float); ys = info["linha_palavra_numero"]; bb = info["tinta_Disc_original"]
        livre = inter.copy(); livre[ys:] = False                       # acima da linha que encosta no número
        melhor = None
        for gi, GG in enumerate((G, G2)):
          for y0 in range(bb["y"][0] - 1, bb["y"][0] + 2):
              for x0 in range(bb["x"][0] - 3, bb["x"][0] + 3):
                  if x0 < 0 or y0 < 0 or x0 + GG.shape[1] > livre.shape[1] or y0 + 4 > livre.shape[0]:
                      continue
                  m = np.zeros(livre.shape, bool); m[y0:y0 + 4, x0:x0 + GG.shape[1]] = GG > 0
                  if (m & ~livre).any():
                      continue
                  # 1 px de folga do contorno: nenhuma tinta vizinha a pixel fora do interior
                  viz = np.zeros_like(m); viz[1:] |= m[:-1]; viz[:-1] |= m[1:]; viz[:, 1:] |= m[:, :-1]; viz[:, :-1] |= m[:, 1:]
                  folga = not (viz & ~inter).any()
                  c = (gi, not folga, abs(x0 + GG.shape[1] / 2 - cx) + 0.3 * abs(y0 - bb["y"][0]))
                  if melhor is None or c < melhor[0]:
                      melhor = (c, x0, y0, folga, GG)
        _, x0, y0, folga, GG = melhor
        w = np.zeros(livre.shape); w[y0:y0 + 4, x0:x0 + GG.shape[1]] = GG
        o = base.copy(); o[livre] = cc; t = w > 0; o[t] = cc + w[t][:, None] * (255 - cc); o = np.clip(np.round(o), 0, 255).astype(np.uint8)
        p = SAI / f"{k}_Disco_V3_22nov.png"
        if p.exists():
            assert np.array_equal(np.array(Image.open(p).convert("RGB")), o), f"{p} já existe com outro conteúdo"
        else:
            Image.fromarray(o, "RGB").save(p)
        dif = (o.astype(int) != base.astype(int)).any(-1)
        res[k] = dict(arquivo=str(p.relative_to(OUT)), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                      posicao=dict(x=[x0, x0 + G.shape[1] - 1], y=[y0, y0 + 3]), caixa_Disc=bb, folga_1px_do_contorno=folga, D_canto_arredondado=bool(GG[0, 0] == 0), centro_palavra=x0 + G.shape[1] / 2, centro_circulo=round(cx, 2),
                      px_alterados_vs_aprovado=int(dif.sum()), fora_da_regiao=int((dif & ~livre).sum()), destinos=dest)
        print(k, res[k]["posicao"], "folga", folga, "px", res[k]["px_alterados_vs_aprovado"], "fora", res[k]["fora_da_regiao"], res[k]["md5"])
    json.dump(res, open(SAI / "icones_disco_v3.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
