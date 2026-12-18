#!/usr/bin/env python3
"""ORN100/101 (D2) — 'SIM' / 'NÃO' em caixa-alta (desenho do Figma do Mike), pelo MÉTODO da F14 (ferramentas/disco2_imagens.sim_nao:
inpaint do texto JP e do alfa na faixa verde; Kaushan Script branca, na área e na inclinação do original; superamostragem 4×).
Os PNG exportados do Figma não estão no projeto; referência = captura enviada pelo Mike (1.png, 322×124, ícones pequenos ampliados ~2,4×).
Única diferença pedida: no 'SIM' o M segue a proporção do S final de 'YES' no EN (S 22 px × E 29 px de altura → 0,76), centrado na linha
do texto (como o S do YES). 'NÃO' = desenho do Figma (caixa-alta, mesmo método). Derivados: pequeno 64×48 (ornamentos.pequeno) e cut-in
(ornamentos.corte, com o 'Pegou!' vigente — será refeito com a matriz corrigida quando aprovada).
Versões 'Sim/Não' antigas = REJEITADAS (não usadas). Saída: candidatas/d2/simnao_29nov/.  Rodar com build/venv/bin/python."""
import sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw
R = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(R / "ferramentas"))
import disco2_imagens as D2I  # noqa: E402  (configura ornamentos para o D2)
import ornamentos  # noqa: E402
import arte_texto as at  # noqa: E402
OUT = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/simnao_29nov"
ESC_M = 22 / 29                                   # S/E do 'YES' do EN (alturas medidas)


def compor(k, texto, menor_final=None):
    """= disco2_imagens.sim_nao, com a opção de a ÚLTIMA letra sair na escala menor_final (centrada na linha do texto)."""
    jp = ornamentos.grande(k); a = np.array(jp); m = D2I._branco(jp); ys, xs = np.where(m)
    caixa = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    m8 = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1)
    rgb = cv2.inpaint(np.ascontiguousarray(a[..., :3]).astype(np.uint8), m8, 3, cv2.INPAINT_TELEA)
    alfa = cv2.inpaint(np.ascontiguousarray(a[..., 3]).astype(np.uint8), m8, 3, cv2.INPAINT_TELEA)
    limpo = a.copy(); limpo[..., :3] = np.where(m8[..., None] > 0, rgb, a[..., :3]); limpo[..., 3] = np.where(m8 > 0, np.where(alfa > 128, 255, 0), a[..., 3])
    incl = np.degrees(np.arctan(np.polyfit(xs, ys, 1)[0])); ss = 4; W = H = 128 * ss
    alvo_h = (caixa[3] - caixa[1]) * 0.80 * ss; tam = 10
    while True:
        f = at._fonte("pincel_fino", tam * ss); bb = ImageDraw.Draw(Image.new("L", (W, H))).textbbox((0, 0), texto, font=f)
        if bb[3] - bb[1] >= alvo_h or bb[2] - bb[0] >= (caixa[2] - caixa[0]) * ss * 0.95: break
        tam += 1
    lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    cx, cy = (caixa[0] + caixa[2]) / 2 * ss, (caixa[1] + caixa[3]) / 2 * ss
    if menor_final:
        ini, fim = texto[:-1], texto[-1]; fm = at._fonte("pincel_fino", int(round(tam * ss * menor_final)))
        b1 = d.textbbox((0, 0), ini, font=f); adv = f.getlength(ini); b2 = d.textbbox((0, 0), fim, font=fm)
        larg = adv + (b2[2] - b2[0]) + b2[0]; x0 = cx - (b1[0] + larg) / 2
        cy_ini = (b1[1] + b1[3]) / 2
        d.text((x0, cy - cy_ini), ini, font=f, fill=255)
        d.text((x0 + adv, cy - (b2[1] + b2[3]) / 2), fim, font=fm, fill=255)            # centro vertical da letra menor na linha do texto
    else:
        bb = d.textbbox((0, 0), texto, font=f); d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), texto, font=f, fill=255)
    lay = lay.rotate(-incl, resample=Image.BICUBIC, center=(cx, cy)).resize((128, 128), Image.LANCZOS)
    al = np.array(lay).astype(float)[..., None] / 255; out = limpo.astype(float)
    out[..., :3] = out[..., :3] * (1 - al) + 255 * al; out[..., 3] = np.maximum(out[..., 3], al[..., 0] * 255)
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGBA"), dict(caixa=[int(v) for v in caixa], inclinacao=round(float(incl), 1), tamanho=tam)


def main():
    info = {}
    for k, txt, esc in ((100, "SIM", ESC_M), (101, "NÃO", None)):
        g, inf = compor(k, txt, esc)
        sai = {f"image_ornament@ORN{k}.png": g, f"image_main@ORN{k}.png": ornamentos.pequeno(k, g, base=k), f"CUT_ORN{k}_pegou_vigente.png": ornamentos.corte(k, g)}
        for nome, im in sai.items():
            p = OUT / nome
            if p.exists():
                assert np.array_equal(np.array(Image.open(p).convert("RGBA")), np.array(im.convert("RGBA"))), f"{p} já existe com outro conteúdo"
            else:
                im.save(p); p.chmod(0o444)
        info[k] = dict(texto=txt, escala_ultima_letra=esc, **inf); print(k, info[k])


if __name__ == "__main__":
    main()
