#!/usr/bin/env python3
"""ORN149 PODRE — MICROACABAMENTO (02/12, pedido do Mike; composição aprovada).
Base OBRIGATÓRIA: candidatas/d2/records/podre_R_final_02dez/ORN149_ornament_final.png. Fora da região editada a saída COPIA a base; dentro
dela, só cores da paleta da base (nada de requantizar a imagem inteira).

Inspeção (1×–24×, contra o ROTTEN) — o que é defeito real e o que não é:
  * Pontos escuros sob o bojo do P, entre P e O e no miolo do O: NÃO são resíduo de edição — vêm da própria camada do vórtice (pontas em
    "V" dos vãos entrando no brilho; mesmos valores no fundo_limpo). O problema real é de contraste: dentro das contraformas e nas frestas
    entre letras o PT mostra esses traços quase pretos (canal R 11–46), cortados pelo filete de 1 px, e por isso parecem pontos soltos.
    No ROTTEN os traços nessas regiões são vermelho-escuro (R ≥ ~90 nas frestas, ~145–214 nos miolos), contínuos.
    Correção: só nos miolos (P, O, D, R) e nas frestas estreitas entre letras dentro do brilho, o contraste do vórtice é reduzido para o
    nível do ROTTEN (escuro × 0,45 em direção ao vermelho do brilho). Os traços continuam lá, contínuos — sem vermelho chapado. Onde o
    entorno é o campo escuro do vórtice (ex.: vãos do E, à direita), nada muda.
  * Perna do R, pontas do E, brancos das letras: todos os 773 px de cobertura total são branco puro; transições de 1 px iguais às das
    demais letras → sem alteração.
  * Vórtice inferior direito: dissipação gradual, sem fragmentos; 0 px isolados e 0 buracos de alfa na imagem → sem alteração.
  * Bordas e cabinhos: mesmo cálculo aprovado → sem alteração (exceto onde o O desce, na candidata B).
Candidatas:
  A  ORN149_ornament_micro.png     — só a correção de contraste nas contraformas/frestas.
  B  ORN149_ornament_micro_PO.png  — A + O 0,5 px mais baixo (máscara 8× deslocada 4 sub-px, sem reamostrar): P–O 1,41 → 1,80;
                                     O–D 2,34 → 2,18 (= D–R). Mover o P para a esquerda daria o mesmo ganho, mas mexe no encaixe atrás da cabeça.
Saída: candidatas/d2/records/podre_microacabamento_02dez/
  build/venv/bin/python podre_microacabamento_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_R_final_02dez as RF  # noqa: E402

PP = RF.PP; LC, M, RC, FD, BE = PP.LC, PP.M, PP.RC, PP.FD, PP.BE
IF = M.IF; OUT = M.C / "podre_microacabamento_02dez"; BASE = M.C / "podre_R_final_02dez/ORN149_ornament_final.png"
K = PP.K; DESLOC_O8 = (4, 0)                         # candidata B: O 0,5 px para baixo
FATOR = 0.55                                         # fração do escuro levada ao vermelho (fica 0,45 do contraste)
VERM_BRILHO = np.array([226.0, 0.0, 0.0])            # vermelho do brilho no fundo_limpo


def confinados(pecas):
    mk = {k: c >= 0.5 for k, c in pecas.items()}; todas = np.logical_or.reduce(list(mk.values()))
    dk = np.sort(np.stack([ndi.distance_transform_edt(~m) for m in mk.values()]), 0); d1, d2 = dk[0], dk[1]
    miolo = np.zeros((128, 128), bool); fresta = (d1 > 0) & (d1 + d2 <= 7.0)
    for m in mk.values():
        miolo |= ndi.binary_fill_holes(m) & ~m
    return miolo & ~todas, fresta & ~todas & ~miolo


def suaviza_traços(bg, pecas, proibido):
    """reduz o contraste do vórtice só nos miolos e nas frestas dentro do brilho (premultiplicado)"""
    pm = LC.pmf(bg); a = bg[..., 3] / 255
    verm = np.clip((bg[..., 0] - np.maximum(bg[..., 1], bg[..., 2])) / 226.0, 0, 1) * a
    entorno = ndi.gaussian_filter(verm, 2.5)                                     # fração de brilho vermelho em volta
    miolo, fresta = confinados(pecas)
    w = miolo.astype(float) + fresta * np.clip((entorno - 0.55) / 0.15, 0, 1)
    w = np.clip(ndi.gaussian_filter(w, 0.5) * 1.3, 0, 1) * (miolo | fresta | ndi.binary_dilation(miolo | fresta)) * ~proibido
    alvo = np.concatenate([VERM_BRILHO, [255.0]])
    pm2 = pm + (alvo[None, None, :] - pm) * (FATOR * w)[..., None]
    return RC.de_pm(pm2).astype(np.float64), w


def gera(nome, m8, base, ctx, x_base):
    bg, pers, cranH, en, info, h_en, letras_en = ctx
    pecas = {k: PP.desce(m) for k, m in m8.items()}
    proibido = ndi.binary_dilation(pers | cranH, iterations=1)
    bg2, w = suaviza_traços(bg, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
    cab = PP.cabinhos_rampa(h_en, letras_en, pecas)
    x1, h1, cl1 = LC.compoe(bg2, pers, cranH, pecas, en, info, extra=cab)
    novo = RC.de_pm(x1); velho = RC.de_pm(x_base)
    regiao = ndi.binary_dilation(np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0, iterations=1)
    pal = np.unique(base.reshape(-1, 4), axis=0); qn, err = LC.para_paleta(novo[regiao], pal)
    o = base.copy(); o[regiao] = qn
    # pixels efetivamente alterados (após a paleta) e o motivo
    alt = (o != base).any(-1); por_traço = alt & (w > 0.01)
    hv = h1 * (1 - cl1)
    return o, dict(pecas=pecas, bg2=bg2, cl=cl1, hv=hv, cab=cab, regiao=regiao, alt=alt, por_traço=por_traço, err=err)


def main():
    base = np.array(Image.open(BASE).convert("RGBA"))
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    pecas_b = {k: (np.roll(np.roll(c, LC.DESLOC[k][0], 0), LC.DESLOC[k][1], 1) if k in LC.DESLOC else c) for k, c in p0.items()}
    rt, letras_en, _ = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    m8a = {k: PP.limpa(PP.sobe(c)) for k, c in pecas_b.items()}; m8a["P"] = PP.limpa(PP.haste_P(m8a["P"]))
    m8 = dict(m8a); m8["R"] = np.roll(np.roll(m8a["R"], RF.DESLOC_R8[0], 0), RF.DESLOC_R8[1], 1)
    m8 = {k: PP.limpa(RF.alisa(m)) for k, m in m8.items()}                      # = versão base (R final)
    pecas_f = {k: PP.desce(m) for k, m in m8.items()}
    x_f, _, _ = LC.compoe(bg, pers, cranH, pecas_f, en, info, extra=PP.cabinhos_rampa(h_en, letras_en, pecas_f))
    OUT.mkdir(exist_ok=False)
    ctx = (bg, pers, cranH, en, info, h_en, letras_en)
    oA, dA = gera("A", m8, base, ctx, x_f)
    m8B = dict(m8); m8B["O"] = np.roll(np.roll(m8["O"], DESLOC_O8[0], 0), DESLOC_O8[1], 1)
    oB, dB = gera("B", m8B, base, ctx, x_f)
    pmf = LC.pmf; res = dict(base=str(BASE.relative_to(IF)), fator_contraste=1 - FATOR)
    for tag, o, d, m in (("micro", oA, dA, m8), ("micro_PO", oB, dB, m8B)):
        cl, hv = d["cl"], d["hv"]
        mapa = np.zeros((128, 128, 4), np.uint8); mapa[..., 3] = 255
        mapa[d["alt"]] = (255, 170, 0, 255); mapa[d["por_traço"]] = (0, 140, 255, 255)
        camadas = {f"ORN149_ornament_{tag}.png": o, f"fundo_{tag}.png": RC.de_pm(pmf(d["bg2"])),
                   f"lettering_{tag}.png": RC.de_pm(np.concatenate([np.full(3, 255.) * cl[..., None], cl[..., None] * 255], -1)),
                   f"contorno_fumaca_{tag}.png": RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)),
                   f"cabinhos_{tag}.png": RC.de_pm(np.concatenate([FD.VERM * (d["cab"] * (1 - cl))[..., None], (d["cab"] * (1 - cl))[..., None] * 255], -1)),
                   f"px_alterados_{tag}.png": mapa}
        for nome, im in camadas.items():
            p = OUT / nome; Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)
        gap8 = lambda a_, b_: round(float(ndi.distance_transform_edt(~m[a_])[m[b_]].min()) / K, 2)
        fora = ~d["regiao"]
        ys, xs = np.where(d["alt"])
        res[tag] = dict(dimensoes=list(o.shape[:2]), folgas_8x=dict(P_O=gap8("P", "O"), O_D=gap8("O", "D"), D_R=gap8("D", "R"), R_E=gap8("R", "E")),
                        px_alterados=int(d["alt"].sum()), px_alterados_contraste_traços=int(d["por_traço"].sum()),
                        px_alterados_outros=int((d["alt"] & ~d["por_traço"]).sum()),
                        caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())] if len(ys) else None,
                        fora_da_regiao_identico=bool((o[fora] == base[fora]).all()),
                        erro_paleta=dict(medio=round(float(d["err"].mean()), 2), max=round(float(d["err"].max()), 1)),
                        transparentes=dict(nova=int((o[..., 3] == 0).sum()), base=int((base[..., 3] == 0).sum())),
                        personagem_intacta=bool((o[pers] == base[pers]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()),
                        cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), ciclo_gim=BE.ciclo_gim(OUT / f"ORN149_ornament_{tag}.png"))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
