#!/usr/bin/env python3
"""ORN149 PODRE — candidata HÍBRIDA (02/12, pedido do Mike), base = PT refinada (podre_borda_en_02dez/ORN149_ornament_borda_en.png).
  O = posição/altura da candidata A (anexo 5: 3 px para cima, 1 px à direita — mesmo deslocamento de podre_o_peso_02dez).
  P, O, R = branco encorpado da candidata B (PESO 0,75 px para fora, miolos/concavidades/vãos protegidos; camada vermelha empurrada o mesmo
           para fora, para a faixa vermelha continuar no padrão do ROTTEN).
  D, E = como na PT refinada / candidata A (desenho, peso e borda vermelha): a dilatação e o empurrão da camada vermelha só atuam nas células
         (px mais perto de cada letra) de P, O e R.
  P sem escorrido e atrás da cabeça (herdado da refinada). Mesma decomposição, deslocamento, quantização (P8 parcial, 256 cores) e conferências
  de podre_o_peso_02dez. Pequeno e cut-in NÃO gerados.
Saída: candidatas/d2/records/podre_hibrida_02dez/ORN149_ornament_hibrida.png + medidas.json
  build/venv/bin/python podre_hibrida_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_o_peso_02dez as M  # noqa: E402
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402
import podre_contorno_02dez as CT  # noqa: E402

IF = M.IF; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", M.C / "podre_hibrida_02dez")); SEL = "POR"


def por_letra(c):
    lab, ids, cel = M.letras(c); r = {}
    for k in M.ORD:
        m = lab == ids[k]; d = ndi.distance_transform_edt(m); rid = m & (d >= ndi.maximum_filter(d, 3)) & (d >= 1)
        r[k] = dict(branco_px=int(m.sum()), traco=round(float(2 * np.median(d[rid])), 2))
    return r, cel, ids


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); fundo, info = RC.fundo_limpo(jp, en)
    fundo = fundo.astype(np.float32); base = RC.ler(M.BASE); b8 = base.astype(np.uint8)
    prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
    longe = ~ndi.binary_dilation(info["caveira"], iterations=3) & ~ndi.binary_dilation(info["personagem"], iterations=2)
    c, Q = M.decompoe(base, prot); cA, QA, zA = M.move_o(c, Q, prot, longe); cH, QH, zH = M.engrossa(cA, QA, prot, sel=SEL)
    out = cH[..., None] * 255 + (1 - cH[..., None]) * QH
    bruto = np.where(((zA | zH) & ~prot & longe)[..., None], RC.de_pm(out), b8); o, err = M.quantiza(bruto, b8, longe)
    p = OUT / "ORN149_ornament_hibrida.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    A = np.array(Image.open(M.C / "podre_o_peso_02dez/A/ORN149_ornament_A.png").convert("RGBA")).astype(float)
    Bc = np.array(Image.open(M.C / "podre_o_peso_02dez/B/ORN149_ornament_B.png").convert("RGBA")).astype(float)
    pl, cel, ids = por_letra(cH); dDE = np.isin(cel, [ids["D"], ids["E"]]) & M.regiao(); dPOR = np.isin(cel, [ids[k] for k in SEL]) & M.regiao()
    dif = lambda X, m: np.abs(BE.pm(o.astype(float)) - BE.pm(X)).max(-1)[m]
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); m = CT.medidas(o, CT.regiao())
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    res = dict(base=str(M.BASE.relative_to(IF)), base_sha256=hashlib.sha256(M.BASE.read_bytes()).hexdigest(), deslocamento_O_px=M.DESLOC_O,
               peso_px=M.PESO, letras_encorpadas=SEL,
               por_letra=dict(hibrida=pl, refinada=por_letra(c)[0], A=por_letra(cA)[0]),
               D_E_vs_candidata_A=dict(px_celulas=int(dDE.sum()), dif_max=round(float(dif(A, dDE).max()), 1), px_dif_maior_que_4=int((dif(A, dDE) > 4).sum())),
               P_O_R_vs_candidata_B=dict(px_celulas=int(dPOR.sum()), dif_p50=round(float(np.median(dif(Bc, dPOR))), 1), px_dif_maior_que_4=int((dif(Bc, dPOR) > 4).sum())),
               aneis_sobre_escuro=dict(EN=BE.aneis_escuro(en, cw_en, fundo, info), hibrida=BE.aneis_escuro(o, cH, fundo, info)),
               contraformas=m["contraformas"], folgas=M.folgas(cH), px_alterados_vs_refinada=int((vis(o) != vis(b8)).any(-1).sum()),
               personagem_intacta=bool((vis(o)[info["personagem"]] == vis(b8)[info["personagem"]]).all()),
               caveira_intacta=bool((o[info["caveira"]] == b8[info["caveira"]]).all()), transparentes=int((o[..., 3] == 0).sum()),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=BE.ciclo_gim(p))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
