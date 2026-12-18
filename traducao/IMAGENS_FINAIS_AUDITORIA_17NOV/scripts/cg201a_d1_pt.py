#!/usr/bin/env python3
"""D1 CG201A — CANDIDATA ÚNICA PT (22/11), autorizada pelo Mike: "Mudança de Perspectiva" / "História Alternativa", com a tipografia
DEFINITIVAMENTE APROVADA da CG302A V1 (D2). Nada é integrado nem promovido; CG301A–CG312A e a CG302A V1 são só LIDAS.

Passos (cada um com conferência):
 1. TIPOGRAFIA REAPROVEITADA, sem redesenho: camadas brancas w de cada letra = candidatas/_testes_CG30x/CG302A_pt_manual_glifos.npz (as
    MESMAS da aprovação, incluindo o A de "Another" e o P de "Perspective"), posições = CG302A_maiusculas_V1.json ("letras/depois" das 2
    faixas: kerning, espaço entre palavras, P-e 1, A-l 1, fim da superior em x 249, início da inferior em x 321), linha de base da faixa
    (AU.BANDA). PROVA de que são as camadas certas: com elas, o fundo limpo aprovado da CG302A e o K do arquivo, o mesmo compositor
    reproduz a CG302A V1 aprovada (paleta da própria aprovada) — o número de px diferentes é registrado.
 2. FUNDO LIMPO DO D1 (só pixels do D1): mesmo algoritmo dos fundos das CG30x (cg30x_fundos_todos.reconstruir), pegadas medidas NO D1
    (superior: pixels de y 216–231, x 100–257 com cor ≠ da coluna 40 da mesma linha, dilatados 1 px; inferior: pegada_inf no D1);
    conferência do método: aplicado à CG302A JP, reproduz o fundo limpo aprovado da CG302A (px diferentes registrados).
 3. SOMBRA: geometria (+1,+1) da família; intensidade K de CADA faixa medida no D1 com o mesmo k_imagem que deu o K das CG30x
    (conferido na CG302A JP: tem de dar ≈ 0,502 / 0,500).
 4. COMPOSIÇÃO: C = B·(1−s)(1−w) + 255·w, s = K·w(x−1,y−1), B = fundo limpo do D1; cada pixel → a cor MAIS PRÓXIMA da paleta da
    CG201A JP com o mesmo alfa (nenhuma cor nova, nada do laranja do D2); fora do texto PT e da pegada do texto EN = JP byte a byte.
 5. CONFERÊNCIAS técnicas + 8 destinos (global + 7 cópias por cena) — sem substituir nada.
Saídas: candidatas/_CG201A_D1/CG201A_D1_fundo_limpo.png, CG201A_D1_pt_candidata_22nov.png, candidata.json; folhas/CG201A_D1_candidata_*.png
  build/venv/bin/python cg201a_d1_pt.py
"""
import csv, hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402
import cg30x_variantes_espacamento as V  # noqa: E402

ROOT = C.ROOT; OUT = C.OUT; SAI = OUT / "candidatas/_CG201A_D1"; FOL = OUT / "folhas"
APROV = OUT / "candidatas/_pt_CG30x/CG302A_pt_APROVADA_maiusculas_V1_21nov.png"; APROV_MD5 = "c216d5ce0067c1ac207239a9ab657c77"
V1 = OUT / "candidatas/_variantes_CG30x_capitalizacao/CG302A_maiusculas_V1.json"
GLIFOS = C.TST / "CG302A_pt_manual_glifos.npz"
JP1 = ROOT / "build/imagens/jp/image_event__CG201A.gim.png"; EN1 = ROOT / "build/imagens/en/image_event__CG201A.gim.png"
AUD = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(int)


def pegada_sup_de(a):
    m = np.zeros(a.shape[:2], bool); y0, y1, x0, x1 = 216, 231, 100, 257
    m[y0:y1 + 1, x0:x1 + 1] = (a[y0:y1 + 1, x0:x1 + 1] != a[y0:y1 + 1, 40:41]).any(-1)
    return binary_dilation(m)


def limpar(a):
    fps = pegada_sup_de(a); fpi, _ = C.pegada_inf(a); out = a.copy(); cls = np.zeros(a.shape[:2], np.int8); info = {}
    for nome, fp, xlim, yt, yb in (("superior", fps, (0, 259), 209, 235), ("inferior", fpi, (319, 479), 224, 255)):
        o, c, _ = C.reconstruir(out, fp, xlim, yt, yb); out[fp] = o[fp]; cls[fp] = c[fp]
        info[nome] = dict(pegada_px=int(fp.sum()), exatos=int((c[fp] == 1).sum()), modelo=int((c[fp] == 2).sum()), incertos=int((c[fp] == 3).sum()))
    return out, fps | fpi, cls, info


def camada(Z, letras, faixa, shape):
    """= cg30x_estudo_maiusculas.desenhar.compor (mesma origem vertical e mesma união 1−(1−a)(1−b))"""
    oy = AU.BANDA[faixa][4] - 15; W = np.zeros(shape)
    for c, xn in letras:
        g = Z[c]; n0 = int(np.where((g > 0.5).any(0))[0].min()); x0 = xn - n0
        sl = W[oy:oy + g.shape[0], x0:x0 + g.shape[1]]; W[oy:oy + g.shape[0], x0:x0 + g.shape[1]] = 1 - (1 - sl) * (1 - g)
    return W


def compor(base, B, Ws, Ks, pal_ref, regiao_extra):
    """compõe as faixas: pixels tocados pelo texto PT (w ou sombra > 0,002) ∪ regiao_extra (pegada EN) recebem o modelo; cor = a mais
    próxima de pal_ref com o mesmo alfa (critério do pipeline: menor desvio máximo por canal)"""
    out = base.copy(); toc = np.zeros(base.shape[:2], bool); q = []
    novo = B[..., :3].astype(float).copy()
    for faixa, W in Ws.items():
        y0, y1 = AU.BANDA[faixa][0], AU.BANDA[faixa][1]
        s = np.zeros_like(W); s[1:, 1:] = Ks[faixa] * W[:-1, :-1]
        m = np.zeros_like(W, bool); m[y0:y1] = ((W > 0.002) | (s > 0.002))[y0:y1]
        novo[m] = (B[..., :3] * ((1 - s) * (1 - W))[..., None] + 255 * W[..., None])[m]; toc |= m
    reg = toc | regiao_extra
    pal = np.unique(pal_ref.reshape(-1, 4), axis=0)
    for y, x in zip(*np.where(reg)):
        alvo = np.r_[novo[y, x], base[y, x, 3]]; cand = pal[pal[:, 3] == base[y, x, 3]]
        c = cand[int(np.abs(cand - alvo).max(1).argmin())]; out[y, x] = c; q.append(float(np.abs(c[:3] - novo[y, x]).max()))
    return out, reg, toc, q


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    J1, E1 = rgba(JP1), rgba(EN1)
    r1 = next(r for r in csv.DictReader(open(AUD / "recursos_d1.tsv", encoding="utf-8"), delimiter="\t") if r["chave"] == "image_event/CG201A.gim")
    assert (J1 == rgba(AUD / "png" / f"{r1['px_jp']}.png")).all(), "PNG JP do D1 ≠ enumeração"
    assert hashlib.md5(APROV.read_bytes()).hexdigest() == APROV_MD5
    A2 = rgba(APROV); J2 = C.jp("CG302A"); B2_aprov = rgba(C.SAI / "CG302A_fundo_limpo.png")
    R = {}
    # ---- 1. tipografia aprovada
    Zf = np.load(GLIFOS); Z = {chr(int(k[1:])): Zf[k] for k in Zf.files}
    letras = json.load(open(V1))["letras"]; pos = {f: letras[f]["depois"] for f in ("superior", "inferior")}
    texto = {f: "".join(c for c, _ in pos[f]) for f in pos}
    W = {f: camada(Z, pos[f], f, J1.shape[:2]) for f in pos}
    Kd2 = {"superior": V.K["CG302A"][0], "inferior": V.K["CG302A"][1]}
    # prova: recompor a V1 sobre o fundo limpo aprovado da CG302A (paleta da própria aprovada) — região = texto PT ∪ pegada JP
    _, fp2, _, _ = limpar(J2)
    rep, _, _, _ = compor(B2_aprov, B2_aprov, W, Kd2, A2, fp2)
    dif = (rep != A2).any(-1)
    R["1_tipografia"] = dict(fonte_glifos=str(GLIFOS.relative_to(ROOT)), posicoes=str(V1.relative_to(ROOT)), letras_por_faixa={f: len(pos[f]) for f in pos},
                             texto_sem_espacos=texto, superior_fim_tinta_x=int(np.where((W["superior"] > 0.5).any(0))[0].max()),
                             inferior_inicio_nucleo_x=int(np.where((W["inferior"] > 0.5).any(0))[0].min()),
                             prova_reproducao_CG302A_V1=dict(px_diferentes=int(dif.sum()), dif_max=int(np.abs(rep - A2)[dif].max()) if dif.any() else 0,
                                                              nota="recomposição da V1 aprovada a partir do fundo limpo aprovado + estas camadas/posições + K do arquivo"))
    # ---- 2. fundo limpo do D1
    B1, fp1, cls1, inf1 = limpar(J1)
    t2, _, _, _ = limpar(J2); R["2_fundo"] = dict(D1=inf1, cores_novas=len(set(map(tuple, B1.reshape(-1, 4))) - set(map(tuple, J1.reshape(-1, 4)))),
                                                  px_alterados=int((B1 != J1).any(-1).sum()), fora_da_pegada_alterados=int(((B1 != J1).any(-1) & ~fp1).sum()),
                                                  conferencia_metodo_CG302A=dict(px_diferentes_do_fundo_limpo_aprovado=int((t2 != B2_aprov).any(-1).sum())),
                                                  cores_laranja_do_D2=int(sum(1 for c in set(map(tuple, B1[fp1])) if c[0] > c[1] + 30)))
    pB1 = SAI / "CG201A_D1_fundo_limpo.png"; Image.fromarray(B1.astype(np.uint8), "RGBA").save(pB1)
    # ---- 3. sombra
    K1 = {f: AU.k_imagem(J1.astype(float), B1.astype(float), f) for f in ("superior", "inferior")}
    K2m = {f: AU.k_imagem(J2.astype(float), B2_aprov.astype(float), f) for f in ("superior", "inferior")}
    R["3_sombra"] = dict(K_D1_medido=K1, K_CG302A_medido_mesmo_metodo=K2m, K_CG302A_tabela_aprovada=Kd2, K_cabecalho_cg30x_pt=0.465,
                         geometria="(+1,+1)")
    # ---- 4. composição D1
    out, reg, toc, q = compor(B1, B1, W, {f: round(K1[f], 3) for f in K1}, J1, fp1)
    p = SAI / "CG201A_D1_pt_candidata_22nov.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p); b = p.read_bytes()
    # ---- 5. conferências
    fmt = imagens_pt._formatos((ROOT / "build/extraido/disco1_jp/RES.DAT").read_bytes(), {"CG201A.gim"})["CG201A.gim"]
    gim, aviso = encode_to_gim(b, fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    alt = (out != J1).any(-1); ys, xs = np.where(alt)
    resto_en = fp1 & ~toc & (out != B1).any(-1)                       # pegada EN fora do texto PT tem de ser o fundo limpo
    w_cand = {f: AU.extrair_w(out.astype(float), B1.astype(float), f) for f in W}; w_apr = {f: AU.extrair_w(A2.astype(float), B2_aprov.astype(float), f) for f in W}
    integ = {}
    for f in W:
        y0, y1, x0, x1, _ = AU.BANDA[f]; a_, b_ = w_cand[f][y0:y1, x0:x1], w_apr[f][y0:y1, x0:x1]
        integ[f] = dict(correlacao_w_candidata_x_CG302A_V1=round(float(np.corrcoef(a_.ravel(), b_.ravel())[0, 1]), 4), dif_media=round(float(np.abs(a_ - b_).mean()), 4),
                        px_dif_maior_0_2=int((np.abs(a_ - b_) > 0.2).sum()), nucleo_px=dict(candidata=int((a_ > 0.5).sum()), aprovada=int((b_ > 0.5).sum())))
    destinos = []
    for r in csv.DictReader(open(AUD / "ocorrencias_d1.tsv", encoding="utf-8"), delimiter="\t"):
        if r["versao"] == "jp" and r["nome"] == "CG201A.gim":
            destinos.append(dict(caminho=r["caminho"], md5_gim=r["md5_gim"], px=r["px"]))
    R["5_conferencias"] = dict(dimensoes=list(out.shape[1::-1]), alfa_identico_JP=bool((out[..., 3] == J1[..., 3]).all()),
                              cores=int(len(np.unique(out.reshape(-1, 4), axis=0))), cores_fora_da_paleta_JP=len(set(map(tuple, out.reshape(-1, 4))) - set(map(tuple, J1.reshape(-1, 4)))),
                              px_alterados=int(alt.sum()), regiao_alterada=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                              alterados_fora_de_texto_PT_e_pegada_EN=int((alt & ~reg).sum()), residuo_EN_px=int(resto_en.sum()),
                              quantizacao=dict(max=round(max(q), 1), media=round(float(np.mean(q)), 2), p99=round(float(np.percentile(q, 99)), 1)),
                              formato_gim_JP=fmt, ciclo_png_gim_png_px=int((dd != out).any(-1).sum()), aviso_quantizacao_gim=bool(aviso),
                              integridade_glifos=integ, md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(),
                              destinos_CG201A=destinos, destinos_nota="8 destinos (1 global + 7 cópias por cena), todos com o mesmo GIM JP; NENHUM substituído")
    json.dump(R, open(SAI / "candidata.json", "w"), ensure_ascii=False, indent=1, default=float)
    np.save(SAI / "regiao_modificada.npy", alt)
    print(json.dumps({k: (v if k != "5_conferencias" else {kk: vv for kk, vv in v.items() if kk != "destinos_CG201A"}) for k, v in R.items()}, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
