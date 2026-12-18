#!/usr/bin/env python3
"""ORN149 PODRE — K3.1 (03/12, EXPERIMENTAL; nada formalizado). K3 da rodada K com UMA correção pontual: o pixel (y=23, x=70) do canal
vermelho da junção P–O. Nenhuma regra global: só esse pixel muda; letras (formas, tamanhos, posições, inclinações, pesos, vãos) intactas.

Diagnóstico (ver LEIA-ME): o canal vermelho entre o P e o O corre em diagonal (20,72)→(21,71)→(22,71)→(23,70)→(24,69)→(25,68). Na J o
canal tinha alfa 246 → 202 → 112 → 246 (transição suave); na K3 o O ficou 3 % maior e o canal virou 254 → 255 → 112 → 246, e o 112
passou a ler como um ponto 1 px escuro/transparente no meio do contorno. No EN, canais vermelhos fechados entre duas letras são
opacos ou quase (alfa ≥ 233, ver medidas.json → canais_entre_letras); o JP não tem letra nesse ponto (kanji).
Correção: média ponderada por alfa dos dois vizinhos do PRÓPRIO canal (22,71) e (24,69), levada à cor mais próxima JÁ EXISTENTE na
paleta da K3 (a paleta não ganha cor).

Saída: candidatas/d2/records/podre_lettering_K3.1_03dez/ (pasta nova). Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados
(DV.pequeno = refino localizado; DV.cut_A = cut-in A com a camada limpa do "Pegou!"); conferido que os mesmos métodos reproduzem
byte a byte o main e o CUT aprovados da J.
  build/venv/bin/python podre_lettering_K3_1_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_composicao_03dez as CP  # noqa: E402
import podre_lettering_K_03dez as PK  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

K = 8; REC = PK.REC; KD = PK.OUT; OUT = REC / "podre_lettering_K3.1_03dez"
K3P = KD / "K3/ORN149_ornament_K3.png"; SHA_K3 = "b68f1e198fb877b9e507d4857cef07125739ca242292bd5c024f1cf33b5aaf00"
JD = REC / "ORN149_definitivos_J_03dez"; SHA_J = PK.SHA_J
JMAIN, JCUT = JD / "ORN149_main.png", JD / "CUT_ORN149.png"
PX = (23, 70); CANAL = ((22, 71), (24, 69))
MIOLO = PK.MIOLO; B = DV.DF.B
V8 = np.ones((3, 3), bool)


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def corrige(o):
    """só o pixel PX; alvo = média ponderada por alfa dos 2 vizinhos do canal; cor mais próxima já existente na paleta"""
    v = np.array([o[y, x] for y, x in CANAL], float); w = v[:, 3:4] / 255
    alvo = np.concatenate([(v[:, :3] * w).sum(0) / w.sum(), [v[:, 3].mean()]])
    pal = np.unique(o[o[..., 3] > 0].reshape(-1, 4), axis=0).astype(float); d = np.sqrt(((pal - alvo) ** 2).sum(1)); ordem = np.argsort(d)
    c = pal[ordem[0]].astype(np.uint8); n = o.copy(); n[PX] = c
    return n, dict(pixel=list(PX), antes=o[PX].tolist(), depois=c.tolist(), vizinhos_do_canal={str(p): o[p].tolist() for p in CANAL},
                   alvo_media_ponderada=[round(float(x), 2) for x in alvo], distancia_ao_alvo=round(float(d[ordem[0]]), 2),
                   outras_cores_proximas=[[*map(int, pal[i]), round(float(d[i]), 2)] for i in ordem[1:5]])


def canais(img, branco_g=200):
    """alfa dos px vermelhos (R − max(G,B) > 120) com letra branca (G > 200, α > 200) a ≤ 2 px à esquerda E à direita na mesma linha:
    o 'canal' de contorno fechado entre duas letras"""
    a = img.astype(int); red = (a[..., 0] - np.maximum(a[..., 1], a[..., 2]) > 120) & (a[..., 3] > 0); wh = (a[..., 1] > branco_g) & (a[..., 3] > 200)
    esq = np.zeros_like(wh); dir_ = np.zeros_like(wh)
    for s in (1, 2):
        esq[:, s:] |= wh[:, :-s]; dir_[:, :-s] |= wh[:, s:]
    m = red & esq & dir_; al = a[..., 3][m]
    return dict(n=int(m.sum()), alfa_min=int(al.min()) if len(al) else None, alfa_p10=float(np.percentile(al, 10)) if len(al) else None,
                alfa_p50=float(np.median(al)) if len(al) else None, abaixo_de_128=int((al < 128).sum()),
                px_abaixo_de_128=[[int(y), int(x), int(a[y, x, 3])] for y, x in np.argwhere(m & (a[..., 3] < 128))])


def anel(o, Lu, pers, cranH):
    """anel 1,5–3 px em volta das letras (fora da personagem e da caveira): % vermelho opaco e px com alfa < 128"""
    u = np.array(Image.fromarray((Lu * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 128
    d = ndi.distance_transform_edt(~u); r = (d >= 1.5) & (d <= 3) & ~pers & ~cranH; a = o.astype(int)
    verm = (a[..., 0] - np.maximum(a[..., 1], a[..., 2]) > 120) & (a[..., 3] >= 200)
    return dict(px=int(r.sum()), vermelho_opaco_pct=round(100 * float((verm & r).sum()) / r.sum(), 1), alfa_abaixo_128=int((r & (a[..., 3] < 128)).sum()))


def miolo_branco(img, caixa=MIOLO):
    a = img.astype(int); return int(((a[..., 1] > 200) & (a[..., 3] > 200))[caixa].sum())


def main():
    assert sha(K3P) == SHA_K3 and sha(PK.JP_) == SHA_J
    OUT.mkdir(exist_ok=False)
    k3 = ld(K3P); Jm = ld(PK.JP_); o, corr = corrige(k3)
    assert int((o != k3).any(-1).sum()) == 1
    p = OUT / "ORN149_ornament_K3.1.png"; RF.salva(p, o)
    for f in ("letras_8x.npz", "mascara_regiao.png", "mascaras_letras_8x.png", *[f"mascara_{k}_8x.png" for k in "PODRE"]):
        shutil.copy2(KD / "K3" / f, OUT / f)
    L = dict(np.load(OUT / "letras_8x.npz")); LJ = dict(np.load(KD / "J/letras_8x.npz"))
    RS = RF.Restricoes(); jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    reg = np.array(Image.open(OUT / "mascara_regiao.png").convert("L")) > 0
    regJ = np.array(Image.open(REC / "podre_lettering_desenho_03dez/J/mascara_regiao.png").convert("L")) > 0
    regF1 = np.array(Image.open(CP.D1 / "mascara_regiao.png").convert("L")) > 0
    # ---- simulações pelos métodos aprovados (conferidos contra os derivados aprovados da J)
    _, _, spJ, _, _, _ = DV.pequeno(Jm); cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]; ctJ, _, _ = DV.cut_A(Lp, op, Jm)
    metodos_reproduzem_J = dict(pequeno=bool((spJ == ld(JMAIN)).all()), cut_in=bool((ctJ == ld(JCUT)).all())); assert all(metodos_reproduzem_J.values())
    _, _, sp, _, _, _ = DV.pequeno(o); ct, _, _ = DV.cut_A(Lp, op, o)
    pp, pc = OUT / "SIMULACAO_pequeno_64x48_K3.1_nao_e_derivado.png", OUT / "SIMULACAO_cutin_pegou_limpo_K3.1_nao_e_derivado.png"
    RF.salva(pp, sp); RF.salva(pc, ct)
    spK3, ctK3 = ld(KD / "K3/SIMULACAO_pequeno_64x48_nao_e_derivado.png"), ld(KD / "K3/SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png")
    # ---- mapas
    for nome, a, b in (("px_alterados_vs_K3", o, k3), ("px_alterados_vs_J", o, Jm)):
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(a != b).any(-1)] = (255, 170, 0, 255); RF.salva(OUT / f"{nome}.png", mp)
    # ---- medidas
    pqEN = ld(B / "en/image_main__ORN149.gim.png"); pqJ = ld(JMAIN)
    vao = lambda LL, img, pares: {f"{a}–{b}": DV.vale_entre(LL, a, b, img)["brancura_no_vao"] for a, b in pares}
    miolo_l = lambda Lk, img: round(float(ndi.map_coordinates(img[..., 1].astype(float) * img[..., 3] / 255, np.array(np.nonzero(
        np.array(Image.fromarray((Lk * 255).astype(np.uint8)).resize((128, 128), Image.BOX)) >= 250)) * 48 / 128, order=1).mean()), 1)
    PO = ("PO", "OD", "DR", "RE"); PEN = (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))
    pe8 = np.kron(pers, np.ones((K, K), bool)); ca8 = np.kron(cranH, np.ones((K, K), bool))
    dpe, dca = ndi.distance_transform_edt(~pe8) / K, ndi.distance_transform_edt(~ca8) / K
    prox = lambda LL: {k: dict(personagem=round(float(dpe[m].min()), 2), caveira=round(float(dca[m].min()), 2)) for k, m in LL.items()}
    Lu = lambda LL: np.logical_or.reduce(list(LL.values()))
    enic = ld(B / "en/image_ornament__ORN149.gim.png")
    fora = ~(reg | regJ | regF1)
    letras = CP.medidas_letras(L, RS); letrasJ = CP.medidas_letras(LJ, RS); letrasEN = CP.medidas_letras(RS.EN, RS)
    sel = lambda v: {q: v[q] for q in ("alt", "larg", "inclinacao_graus", "traco_p50", "topo", "base", "esquerda", "raio", "angulo")}
    b = p.read_bytes(); pal = np.unique(o.reshape(-1, 4), axis=0)
    r = dict(descricao="K3.1 = K3 (rodada K) + correção pontual do pixel (23,70); EXPERIMENTAL, nada formalizado", K3_sha256=SHA_K3, J_sha256=SHA_J,
             correcao=corr, px_diferentes_de_K3=int((o != k3).any(-1).sum()), px_diferentes_de_J=int((o != Jm).any(-1).sum()),
             metodos_de_simulacao_reproduzem_os_derivados_aprovados_da_J=metodos_reproduzem_J,
             letras=dict(K3_1={k: sel(v) for k, v in letras.items()}, J={k: sel(v) for k, v in letrasJ.items()}, EN={k: sel(v) for k, v in letrasEN.items()}),
             larg_sobre_alt=dict(K3_1={k: round(v["larg"] / v["alt"], 2) for k, v in letras.items()}, J={k: round(v["larg"] / v["alt"], 2) for k, v in letrasJ.items()}),
             vaos=dict(K3_1=RF.kern(L), J=RF.kern(LJ), EN_ROTTEN=RF.kern(RS.EN, PEN)),
             contraformas_px2={n: {k: round(float((ndi.binary_fill_holes(m) & ~m).sum()) / K ** 2, 1) for k, m in LL.items()} for n, LL in (("K3_1", L), ("J", LJ))},
             menores_distancias_nao_adjacentes={n: {a + b_: round(float(ndi.distance_transform_edt(~LL[a])[LL[b_]].min()) / K, 2)
                                                    for a, b_ in (("P", "D"), ("O", "R"), ("D", "E"), ("P", "R"))} for n, LL in (("K3_1", L), ("J", LJ))},
             proximidade_mao_e_caveira_px={"K3_1": prox(L), "J": prox(LJ)},
             ocupacao_miolo=dict(caixa="y 42–77, x 82–114",
                                 massa_de_letra_px2={n: round(float(Lu(LL)[MIOLO[0].start * K:MIOLO[0].stop * K, MIOLO[1].start * K:MIOLO[1].stop * K].sum()) / K ** 2, 1)
                                                     for n, LL in (("K3_1", L), ("J", LJ))},
                                 px_brancos_no_icone={"K3_1": miolo_branco(o), "J": miolo_branco(Jm), "EN": miolo_branco(enic)},
                                 px_brancos_no_cutin={"K3_1": miolo_branco(ct), "J": miolo_branco(ld(JCUT))}),
             anel_vermelho_1_5_a_3px={"K3_1": anel(o, Lu(L), pers, cranH), "K3": anel(k3, Lu(L), pers, cranH), "J": anel(Jm, Lu(LJ), pers, cranH)},
             canais_entre_letras={"K3_1": canais(o), "K3": canais(k3), "J": canais(Jm), "EN": canais(enic)},
             pequeno=dict(metrica="brancura no vão = G·α/255 (0–255) do pequeno 64×48, interpolada no ponto médio do menor segmento entre as duas letras "
                                  "(máscaras 8×). 0 = vão totalmente vermelho/escuro (aberto); 255 = branco pleno. Referência = brancura no miolo das próprias letras no pequeno (medida abaixo, ≈ 180–220): MAIOR = MAIS FECHADO; o vão só some quando se aproxima do miolo das letras.",
                          brancura_nos_vaos={"K3_1": vao(L, sp, PO), "K3": vao(L, spK3, PO), "J": vao(LJ, pqJ, PO), "EN_ROTTEN": vao(RS.EN, pqEN, PEN)},
                          brancura_no_miolo_das_letras={"K3_1": {k: miolo_l(L[k], sp) for k in "PODRE"}, "J": {k: miolo_l(LJ[k], pqJ) for k in "PODRE"},
                                                        "EN_ROTTEN": {k: miolo_l(RS.EN[k], pqEN) for k in RS.EN}},
                          px_diferentes_de_K3_sim=int((sp != spK3).any(-1).sum()), px_diferentes_do_main_J=int((sp != pqJ).any(-1).sum()),
                          cores=int(len(np.unique(sp.reshape(-1, 4), axis=0))),
                          cor_transparente=[list(map(int, c)) for c in np.unique(sp[sp[..., 3] == 0].reshape(-1, 4), axis=0)],
                          ciclo_gim=DV.DF.ciclo_gim(pp, "image_main/ORN149.gim"), sha256=sha(pp)),
             cut_in=dict(px_diferentes_de_K3_sim=int((ct != ctK3).any(-1).sum()), px_diferentes_do_CUT_J=int((ct != ld(JCUT)).any(-1).sum()),
                         pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JCUT)[op > 0]).all()),
                         cores=int(len(np.unique(ct.reshape(-1, 4), axis=0))),
                         cor_transparente=[list(map(int, c)) for c in np.unique(ct[ct[..., 3] == 0].reshape(-1, 4), axis=0)],
                         ciclo_gim=DV.DF.ciclo_gim(pc, "image_cutin/CUT_ORN149.gim"), sha256=sha(pc)),
             fora_das_regioes_identico_a_J=bool((o[fora] == Jm[fora]).all()),
             regioes_protegidas_identicas_a_J=dict(personagem=bool((o[pers] == Jm[pers]).all()), caveira=bool((o[cranH] == Jm[cranH]).all()),
                                                   copia_EN=bool((o[RS.Cc] == Jm[RS.Cc]).all()), juncao=bool((o[RS.J] == Jm[RS.J]).all()),
                                                   pe_do_P=bool((o[RS.regPe] == Jm[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == Jm[RS.regF22]).all())),
             P_identico_a_J=bool(np.array_equal(L["P"], LJ["P"])),
             paleta=dict(cores=int(len(pal)), ate_256=bool(len(pal) <= 256), cores_novas_vs_K3=int(len({tuple(c) for c in pal} - {tuple(c) for c in np.unique(k3.reshape(-1, 4), axis=0)}))),
             transparentes=int((o[..., 3] == 0).sum()), cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
             ciclo_gim=RF.EP.BE.ciclo_gim(p), defeitos={"K3_1": defeitos(o, reg | regJ | regF1), "K3": defeitos(k3, reg | regJ | regF1), "J": defeitos(Jm, regJ | regF1)},
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    shutil.copy2(Path(__file__), OUT / (Path(__file__).name + ".txt"))
    print(json.dumps({k: r[k] for k in ("correcao", "px_diferentes_de_K3", "px_diferentes_de_J", "paleta", "ciclo_gim", "hashes", "fora_das_regioes_identico_a_J",
                                         "regioes_protegidas_identicas_a_J", "metodos_de_simulacao_reproduzem_os_derivados_aprovados_da_J")}, ensure_ascii=False, default=float))
    print(json.dumps(r["defeitos"]["K3_1"], default=float)); print(json.dumps(r["pequeno"]["brancura_nos_vaos"], ensure_ascii=False))
    print(json.dumps(r["canais_entre_letras"], default=float)); print(json.dumps(r["anel_vermelho_1_5_a_3px"]))
    print(json.dumps(r["ocupacao_miolo"], ensure_ascii=False)); print(json.dumps(r["proximidade_mao_e_caveira_px"]))
    print(json.dumps({k: r["pequeno"][k] for k in ("px_diferentes_de_K3_sim", "px_diferentes_do_main_J", "cores", "cor_transparente", "ciclo_gim")}, default=float))
    print(json.dumps({k: r["cut_in"][k] for k in ("px_diferentes_de_K3_sim", "px_diferentes_do_CUT_J", "pegou_opaco_identico_ao_CUT_J", "cores", "cor_transparente", "ciclo_gim")}, default=float))


if __name__ == "__main__":
    main()
