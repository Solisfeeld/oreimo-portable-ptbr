#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — pé do P + lado esquerdo copiado do EN (anexo 21 do Mike). Só leitura.
  K  JP × EN × PT antes do vermelho × PT vermelho × retoque (anexo 21) × nova: 1× e 3× em xadrez, preto, branco e cinza
  L  as mesmas seis a 6× (xadrez e cinza)
  M  zooms: personagem e fumaça a 12× e 24×, pé do P a 24×, junção a 12× (cabeça–P, braço, mão, base)
  N  mapas: categorias, máscara de cópia, diferenças, P 8× e cor da personagem antes/depois
  build/venv/bin/python folha_podre_lado_esquerdo_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, rgba, pm, FS, FT  # noqa: E402
import podre_lado_esquerdo_pe_P_03dez as LE  # noqa: E402

D = C / "podre_lado_esquerdo_03dez"
V = {"JP": B / "jp/image_ornament__ORN149.gim.png", "EN": B / "en/image_ornament__ORN149.gim.png",
     "PT antes do vermelho": C / "podre_E_posicao_03dez/ORN149_ornament_E_posicao.png",
     "PT vermelho corrigido": C / "podre_vermelho_03dez/ORN149_ornament_vermelho.png",
     "retoque do Mike (anexo 21)": None, "NOVA (candidata)": D / "ORN149_ornament_lado_esquerdo.png"}
FUNDOS = {"xadrez": "xadrez", "preto": (0, 0, 0), "branco": (255, 255, 255), "cinza": (128, 128, 128)}


def anexo_zoom(esc, caixa=None):
    """anexo na resolução nativa (~3×), amostrado por vizinho mais próximo na escala pedida (registro do LE.REG21)"""
    sx, sy, tx, ty = LE.REG21; x0, y0, x1, y1 = caixa or (0, 0, 128, 128)
    a = np.array(Image.open(LE.ANEXO).convert("RGB")).astype(float)
    if esc == 1:
        o = rgba(D / "anexo21_na_grade_128.png")[y0:y1, x0:x1, :3]
    else:
        j = np.arange((x1 - x0) * esc); i = np.arange((y1 - y0) * esc)
        x = x0 + (j + 0.5) / esc - 0.5; y = y0 + (i + 0.5) / esc - 0.5
        u = np.clip(np.round((x + 0.5) * sx - 0.5 + tx), 0, a.shape[1] - 1).astype(int); v = np.clip(np.round((y + 0.5) * sy - 0.5 + ty), 0, a.shape[0] - 1).astype(int)
        o = a[v[:, None], u[None, :]]
        if esc >= 12:
            o[::esc] *= 0.86; o[:, ::esc] *= 0.86
    return Image.fromarray(np.clip(np.round(o), 0, 255).astype(np.uint8))


def celula(nome, esc, caixa=None, fundo="xadrez"):
    return anexo_zoom(esc, caixa) if V[nome] is None else cel(V[nome], esc, caixa, fundo=fundo)


def quatro_fundos(nome, esc):
    ims = [celula(nome, esc, fundo=f) for f in FUNDOS.values()]
    if V[nome] is None:
        ims = ims[:1]
    w = sum(i.width for i in ims) + 6 * (len(ims) - 1); o = Image.new("RGB", (w, ims[0].height), (70, 70, 70)); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + 6
    return o


def calor(d, base, ganho=4.0):
    t = np.clip(d * ganho / 255, 0, 1); b = 30 + 0.18 * pm(base)[..., :3]
    cor = np.stack([np.clip(t * 3, 0, 1) * 255, np.clip(t * 3 - 1, 0, 1) * 255, np.clip(t * 3 - 2, 0, 1) * 255], -1)
    out = np.where((d > 0)[..., None], np.maximum(cor, 60 * (d > 0)[..., None] * np.array([1, 0, 0])), b)
    return np.dstack([out, np.full(d.shape, 255.0)])


def amostras_cor(med):
    """tabela de amostras: cor média (pré-mult. por α) da personagem por região — EN, JP, PT vermelho, nova"""
    regs = med["cores_personagem"]; cols = ["EN", "JP", "PT_vermelho", "nova"]
    W, H, L = 150, 46, 250; out = Image.new("RGB", (L + W * len(cols), 30 + H * len(regs)), (70, 70, 70)); d = ImageDraw.Draw(out)
    for j, c in enumerate(cols):
        d.text((L + W * j + 6, 6), c.replace("_", " "), font=FT, fill=(255, 230, 120))
    for i, (nome, r) in enumerate(regs.items()):
        y = 30 + H * i; d.text((6, y + 14), nome, font=FS, fill=(230, 230, 230))
        for j, c in enumerate(cols):
            rgb = tuple(int(round(v)) for v in r[c]); x = L + W * j
            d.rectangle([x + 4, y + 4, x + 54, y + H - 4], fill=rgb)
            d.text((x + 60, y + 14), "%d,%d,%d" % rgb, font=FS, fill=(230, 230, 230))
    return out


def main():
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8")); cp, pa, jn, pe = med["copia"], med["paleta"], med["juncao"], med["pe_P"]
    nomes = list(V)
    nota0 = (f"Original copiado: EN, px RGBA diretos (sem reamostrar/filtrar/ajustar cor). {cp['px_copiados']} px na máscara; "
             f"{cp['copiados_sem_alteracao']} saem idênticos ao EN; {cp['alterados_pela_paleta']} mudam só pela paleta (≤ 256 cores; "
             f"máx. {cp['dif_pre_mult']['max']} pré-mult., média {cp['dif_pre_mult']['media']}).")
    # ---- K: 1× e 3×
    lin = [(f"1×\n{' / '.join(FUNDOS)}", [quatro_fundos(n, 1) for n in nomes])]
    for f, fv in FUNDOS.items():
        lin.append((f"3× {f}", [celula(n, 3, fundo=fv) for n in nomes]))
    folha(nomes, lin, "ORN149 PODRE — pé do P + lado esquerdo do original (anexo 21, 03/12) — candidata, não formalizada",
          D / "ORN149_PODRE_lado_esquerdo_K_03dez.png",
          [nota0, "Coluna 5: retoque do Mike na resolução dele (opaco; o xadrez e a linha azul estão no próprio anexo, só 1 fundo).",
           "PT antes do vermelho = podre_E_posicao_03dez (E aprovado); PT vermelho = podre_vermelho_03dez (base desta candidata)."])
    # ---- L: 6×
    folha(nomes, [("6× xadrez", [celula(n, 6) for n in nomes]), ("6× cinza", [celula(n, 6, fundo=(128, 128, 128)) for n in nomes])],
          "ORN149 PODRE — lado esquerdo do original + pé do P — 6×", D / "ORN149_PODRE_lado_esquerdo_L_03dez.png", [nota0])
    # ---- M: zooms
    Z = [("rosto 12×\ny 8–39, x 14–45", 12, (14, 8, 46, 40)), ("olhos e sorriso 24×\ny 18–33, x 22–37", 24, (22, 18, 38, 34)),
         ("auréola e fumaça 12×\ny 0–31, x 0–31", 12, (0, 0, 32, 32)), ("fumaça e vórtice 12×\ny 64–95, x 0–31", 12, (0, 64, 32, 96)),
         ("fumaça 24×\ny 40–55, x 0–15", 24, (0, 40, 16, 56)), ("pé do P 24×\ny 30–45, x 48–63", 24, (48, 30, 64, 46)),
         ("junção cabeça–P 12×\ny 0–31, x 32–63", 12, (32, 0, 64, 32)), ("junção pescoço 12×\ny 36–67, x 36–67", 12, (36, 36, 68, 68)),
         ("junção sob o braço 12×\ny 80–111, x 36–67", 12, (36, 80, 68, 112)), ("mão 12×\ny 48–79, x 72–103", 12, (72, 48, 104, 80)),
         ("junção base 12×\ny 96–127, x 36–67", 12, (36, 96, 68, 128))]
    folha(nomes, [(r, [celula(n, e, cx) for n in nomes]) for r, e, cx in Z],
          "ORN149 PODRE — personagem, fumaça, pé do P e junção (12× e 24×)", D / "ORN149_PODRE_lado_esquerdo_M_03dez.png",
          [nota0, f"Junção: costura que acompanha a linha azul (x por 8 linhas: {cp['costura_x_por_8_linhas']}); a personagem inteira vem do EN "
                  f"(corpo, braço e mão); a caveira e o encaixe do P na cabeça ficam do PT; {jn['px']} px de transição (3 px, só fora da personagem)."])
    # ---- N: mapas
    nova, ptv, en = rgba(V["NOVA (candidata)"]), rgba(V["PT vermelho corrigido"]), rgba(V["EN"])
    z = np.load(D / "mascaras.npz"); Cm = z["C"]
    d_pt = np.abs(pm(nova) - pm(ptv)).max(-1); d_en = np.where(Cm, np.abs(pm(nova) - pm(en)).max(-1), 0)
    cat, msk = rgba(D / "mapa_categorias.png"), rgba(D / "mascara_copia_EN.png")
    col = ["categorias", "máscara de cópia", "|nova − PT vermelho|", "|nova − EN| na cópia (paleta)"]
    lin = [("ícone 3×", [cel(cat, 3, fundo=(0, 0, 0)), cel(msk, 3, fundo=(0, 0, 0)), cel(calor(d_pt, nova), 3), cel(calor(d_en, nova, 20), 3)]),
           ("pé do P 12×\ny 28–43, x 48–63", [cel(cat, 12, (48, 28, 64, 44), fundo=(0, 0, 0)), cel(msk, 12, (48, 28, 64, 44), fundo=(0, 0, 0)),
                                              cel(calor(d_pt, nova), 12, (48, 28, 64, 44)), Image.open(D / "P_pe_8x.png").convert("RGB").resize((384, 384), Image.NEAREST)])]
    folha(col, lin, "ORN149 PODRE — mapas: categorias, máscara de cópia, diferenças e pé do P (8×)", D / "ORN149_PODRE_lado_esquerdo_N_03dez.png",
          ["Categorias: azul = cópia do EN (branco = px copiado que mudou na paleta); laranja = pé do P; verde = junção; magenta = PT que mudou só pela paleta.",
           "Máscara: branco = copiado do EN; vermelho = letras/contorno/fumaça do PT; amarelo = vizinhança do ROTTEN; roxo = caveira; ciano = encaixe P–cabeça.",
           "|nova − EN|: ganho 20 (máx. %s). P 8× (y 28–43, x 48–63): branco = P novo; vermelho = só no antigo; azul = só no novo; verde = isolinha 0,5 do anexo." % cp["dif_pre_mult"]["max"],
           f"Pé do P: base y {pe['perfil_antes']['base_y']} → {pe['perfil_novo']['base_y']} (anexo {pe['perfil_anexo']['base_y']}); largura em y 38,5 "
           f"{pe['perfil_antes']['38.5']} → {pe['perfil_novo']['38.5']} (anexo {pe['perfil_anexo']['38.5']}); IoU com o anexo {pe['iou_antigo_com_anexo_na_zona']} → {pe['iou_com_anexo_na_zona']}.",
           f"Paleta: {pa['cores_exatas_necessarias']} cores exatas necessárias → {pa['cores_final']}; PT que fica: {pa['PT_que_fica']['alterados']} px mudaram "
           f"(máx. {pa['PT_que_fica']['max']}; letras/contorno/fumaça/caveira: {pa['PT_que_fica']['alterados_nas_letras_contorno']})."])
    tab = amostras_cor(med); p = D / "ORN149_PODRE_lado_esquerdo_N2_cor_personagem_03dez.png"
    out = Image.new("RGB", (tab.width + 28, tab.height + 60), (70, 70, 70)); d = ImageDraw.Draw(out)
    d.text((14, 10), "ORN149 — cor média da personagem por região (pré-mult. por α; px opacos da personagem)", font=FT, fill=(255, 255, 255))
    out.paste(tab, (14, 40)); out.save(p)
    for n in ("K", "L", "M", "N"):
        q = D / f"ORN149_PODRE_lado_esquerdo_{n}_03dez.png"; dst = IF / "folhas" / q.name
        if not dst.exists():
            shutil.copy2(q, dst)
    dst = IF / "folhas" / p.name
    if not dst.exists():
        shutil.copy2(p, dst)


if __name__ == "__main__":
    main()
