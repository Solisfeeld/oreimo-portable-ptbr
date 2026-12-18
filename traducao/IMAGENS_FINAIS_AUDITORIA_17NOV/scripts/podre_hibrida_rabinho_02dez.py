#!/usr/bin/env python3
"""ORN149 PODRE — híbrida com o RABINHO do R recuperado (02/12, pedido do Mike). Base = candidata híbrida
(podre_hibrida_02dez/ORN149_ornament_hibrida.png); referência do rabinho = PT refinada (podre_borda_en_02dez/ORN149_ornament_borda_en.png).
Rabinho = a pequena ponta no fim da barriga do R, para baixo/direita (x 105, y 44), separada da barriga por um entalhe (x 104); o engrossamento
da híbrida preencheu o entalhe e a ponta se fundiu à barriga.
Correção: as duas imagens são decompostas em branco (c) + camada vermelha (Q) como em podre_o_peso_02dez; num disco centrado em (105, 44,5)
usa-se c e Q da refinada (peso 1 até 2 px; transição linear até 4 px), fora dele a híbrida intacta — o resto do R continua engrossado e a
borda vermelha da ponta é a da refinada (padrão do ROTTEN). P, O, D, E e tudo o mais: bytes da híbrida.
P8: os px alterados vão para a cor mais próxima da paleta da híbrida (256 cores; nenhuma cor nova, nenhum outro px muda).
Saída: candidatas/d2/records/podre_hibrida_rabinho_02dez/ORN149_ornament_hibrida_rabinho.png + medidas.json
  build/venv/bin/python podre_hibrida_rabinho_02dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402
import podre_contorno_02dez as CT  # noqa: E402

IF = M.IF; HIB = M.C / "podre_hibrida_02dez/ORN149_ornament_hibrida.png"; OUT = M.C / "podre_hibrida_rabinho_02dez"
CENTRO, R0, R1 = (105.0, 44.5), 2.0, 4.0
YY, XX = np.mgrid[0:128, 0:128]


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); fundo, info = RC.fundo_limpo(jp, en)
    fundo = fundo.astype(np.float32); prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
    ref = RC.ler(M.BASE); hib = RC.ler(HIB); h8 = hib.astype(np.uint8)
    cr, Qr = M.decompoe(ref, prot); ch, Qh = M.decompoe(hib, prot)
    w = np.clip((R1 - np.hypot(XX - CENTRO[0], YY - CENTRO[1])) / (R1 - R0), 0, 1) * ~prot
    c = w * cr + (1 - w) * ch; Q = w[..., None] * Qr + (1 - w[..., None]) * Qh
    bruto = np.where((w > 0)[..., None], RC.de_pm(c[..., None] * 255 + (1 - c[..., None]) * Q), h8)
    mud = (bruto != h8).any(-1); pal = np.unique(h8.reshape(-1, 4), axis=0); q, err = PR.refina(pal, bruto[mud], 0)
    o = h8.copy(); o[mud] = q; p = OUT / "ORN149_ornament_hibrida_rabinho.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); dif = (vis(o) != vis(h8)).any(-1)
    wb = lambda x: np.clip(np.minimum(x[..., 1], x[..., 2]).astype(float) / 255 * x[..., 3] / 255, 0, 1)
    nucleo = w >= 1; janela = w > 0
    lab, ids, cel = M.letras(ch); outras = np.isin(cel, [ids[k] for k in "PODE"]) & M.regiao()
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    res = dict(base=str(HIB.relative_to(IF)), base_sha256=hashlib.sha256(HIB.read_bytes()).hexdigest(), referencia_rabinho=str(M.BASE.relative_to(IF)),
               centro=CENTRO, raio_pleno=R0, raio_transicao=R1, px_janela=int(janela.sum()), px_alterados=int(dif.sum()),
               px_alterados_fora_da_janela=int((dif & ~janela).sum()), P_O_D_E_identicas_a_hibrida=bool(not (dif & outras).any()),
               branco_no_nucleo_vs_refinada_max=round(float(np.abs(wb(o.astype(float)) - wb(ref))[nucleo].max()), 3),
               rabinho_branco_x103_107_y44=dict(refinada=[round(float(v), 2) for v in wb(ref)[44, 103:108]], hibrida=[round(float(v), 2) for v in wb(hib)[44, 103:108]],
                                                corrigida=[round(float(v), 2) for v in wb(o.astype(float))[44, 103:108]]),
               aneis_sobre_escuro=dict(EN=BE.aneis_escuro(en, cw_en, fundo, info), corrigida=BE.aneis_escuro(o, M.decompoe(o.astype(np.float32), prot)[0], fundo, info)),
               contraformas=CT.medidas(o, CT.regiao())["contraformas"], personagem_intacta=bool((vis(o)[info["personagem"]] == vis(h8)[info["personagem"]]).all()),
               caveira_intacta=bool((o[info["caveira"]] == h8[info["caveira"]]).all()), transparentes=dict(hibrida=int((h8[..., 3] == 0).sum()), corrigida=int((o[..., 3] == 0).sum())),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(p))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
