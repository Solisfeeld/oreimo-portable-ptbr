#!/usr/bin/env python3
"""ORN149 PODRE — A27m3: A27m2 com os 5 px de canal vermelho corrigidos (04/12, autorizado pelo Mike: opção B). Correção técnica; nada formalizado.

Origem: matriz A27m2 aprovada (sha256 cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca), copiada; SÓ 5 px mudam:
  (38,98) canal D–R, alfa 11 (furo)        (37,98) canal D–R, alfa 111       (25,72) canal P–O, alfa 109
  (28,69) canal P–O, alfa 111              (32,84) canal O–D, alfa 162
Critério = o da K3.2 (canais_podre_03dez.corrige, sem alteração), régua do ROTTEN original:
  - cada px é reclassificado individualmente (largura do canal pelas máscaras 8× da A27m = A27m2; mínimo do ROTTEN para a largura);
  - novo valor = média ponderada por alfa dos vizinhos 8-conexos de contorno VERMELHO PURO (R ≥ 200, G e B ≤ 16, α ≥ 128), fora das letras
    e fora dos outros px defeituosos; levada à cor JÁ EXISTENTE na imagem mais próxima (sem cor nova, sem requantização);
  - nada de regra global: a lista de entrada é exatamente esta (assert), e o script recusa se a diferença final não for exatamente esses 5 px.
Depois: reclassificação com o alfa novo (0 descontinuidade/furo), lista de px isolados de alfa < 200 antes/depois.
Medidas e simulações de pequeno e cut-in pelas mesmas funções da A27m2 (RFN.medidas).
Saída: candidatas/d2/records/podre_lettering_J_A27m3_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27m3_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_A27m_04dez as AM  # noqa: E402
import canais_podre_03dez as CN  # noqa: E402
A, RFN, RF, DV = AM.A, AM.RFN, AM.RF, AM.DV; JD = AM.JD; JP_ = AM.JP_; ld = AM.ld; move = AM.move; V = AM.V
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27m3_04dez"))
DM = RFN.REC / "podre_lettering_J_A27m_04dez/A27m"; DM2 = RFN.REC / "podre_lettering_J_A27m2_04dez/A27m2"
A27M2 = DM2 / "ORN149_ornament_J_A27m2.png"; SHA_A27M2 = "cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca"
ALVO = {(38, 98): "canal D–R", (37, 98): "canal D–R", (25, 72): "canal P–O", (28, 69): "canal P–O", (32, 84): "canal O–D"}
ALFA_ESPERADO = {(38, 98): 11, (37, 98): 111, (25, 72): 109, (28, 69): 111, (32, 84): 162}


def cena(L, pers, RS):
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        c, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, L))
    return c["novo"]["h"], c["novo"]["cl"]


def isolados(a, itens):
    r = []
    for i in itens:
        y, x = i["y"], i["x"]
        if a[y, x, 3] < 200 and min(a[y + dy, x + dx, 3] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx) >= 200:
            r.append(dict(px=[y, x], rgba=a[y, x].astype(int).tolist(), classe=i["classe"]))
    return r


def vizinhos_usados(img, y, x, L, defeito):
    let = np.logical_or.reduce([CN.cov(m) >= 0.5 for m in L.values()]); v = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            yy, xx = y + dy, x + dx
            if (dy or dx) and not let[yy, xx] and not defeito[yy, xx]:
                p = img[yy, xx].astype(int)
                if p[3] >= 128 and p[0] >= 200 and max(p[1], p[2]) <= 16:
                    v.append(dict(px=[yy, xx], rgba=p.tolist()))
    return v


def main():
    assert RFN.sha(A27M2) == SHA_A27M2
    RS = RF.Restricoes(); Jm = ld(JP_); o2 = np.array(ld(A27M2)).astype(np.uint8)
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    L = dict(np.load(DM / "letras_8x.npz")); h, cl = cena(L, pers, RS)
    it = CN.classifica(o2, L, h, cl, o2[..., 3].astype(float)); por = {(i["y"], i["x"]): i for i in it}
    defe = {k for k, i in por.items() if i["classe"] in ("descontinuidade", "furo", "quantizacao")}
    assert defe == set(ALVO), sorted(defe)                                        # exatamente os 5 apresentados ao Mike
    assert all(int(o2[k][3]) == a for k, a in ALFA_ESPERADO.items())
    sel = [por[k] for k in sorted(ALVO)]
    dmask = np.zeros((128, 128), bool)
    for y, x in ALVO:
        dmask[y, x] = True
    o3, feitos = CN.corrige(o2, sel, o2[..., 3].astype(float), L)
    dif = (o3 != o2).any(-1); assert {tuple(p) for p in np.argwhere(dif).tolist()} == set(ALVO), np.argwhere(dif).tolist()
    pal2 = {tuple(c) for c in np.unique(o2.reshape(-1, 4), axis=0).tolist()}
    assert all(tuple(o3[k].tolist()) in pal2 for k in ALVO)                     # nenhuma cor nova
    it3 = CN.classifica(o3, L, h, cl, o3[..., 3].astype(float))
    d3 = [i for i in it3 if i["classe"] in ("descontinuidade", "furo", "quantizacao")]; assert not d3, d3
    Jt = move(Jm, V[0], V[1]); en = RS.EN
    px = []
    for f in feitos:
        y, x = f["y"], f["x"]; i = por[(y, x)]
        px.append(dict(px=[y, x], onde=ALVO[(y, x)], classe_antes=i["classe"], largura_canal_px=i["largura_px"],
                       alfa_minimo_ROTTEN=i["minimo_rotten_para_a_largura"], A27m2=f["antes"], A27m3=f["depois"], alvo_media_vizinhos=f["alvo"],
                       erro_paleta=round(float(np.abs(np.array(f["depois"], float) - np.array(f["alvo"])).max()), 1),
                       vizinhos_de_contorno_vermelho_usados=vizinhos_usados(o2, y, x, L, dmask), J_transladada=Jt[y, x].astype(int).tolist(),
                       classe_depois=next((j["classe"] for j in it3 if (j["y"], j["x"]) == (y, x)), "fora dos canais (α ≥ limiar)")))
    # medidas e simulações (as mesmas da A27m/A27m2)
    import podre_lettering_J_A27m2_04dez as M2  # noqa: F401  (mesma geração de L, reg e cr)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz")); zr = np.load(AM.DR / "O_P_8x_posicao_J.npz"); base = RF.ld(RF.BASE)
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    LJm = dict(LJ, O=zr["O_novo"], P=zr["P_A27_peP"]); RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    Lv = {k: move(m, V[0], V[1]) for k, m in LJm.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv))
    velho = RF.RC.de_pm(comps["antes"]["x"]); zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J; bp = base.copy(); bp[zpe] = velho[zpe]
    _, Lg, reg, cr, _ = RFN.gera(V, LA, LJm, bp, RSp, cranH, pers, Jm)
    assert all((Lg[k] == L[k]).all() for k in "PODRE")
    OUT.mkdir(parents=True, exist_ok=False); dd = OUT / "A27m3"; dd.mkdir()
    p = dd / "ORN149_ornament_J_A27m3.png"; RF.salva(p, o3)
    m, sp, ct = RFN.medidas(o3, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    pq, cu = dd / "SIMULACAO_pequeno_64x48_J_A27m3_nao_e_derivado.png", dd / "SIMULACAO_cutin_pegou_limpo_J_A27m3_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[dif] = (255, 170, 0, 255); RF.salva(dd / "px_alterados_vs_A27m2.png", mp)
    b = p.read_bytes()
    m.update(descricao="A27m3: A27m2 com os 5 px de canal vermelho corrigidos pelo critério da K3.2 (régua do ROTTEN)", correcao_canais=px,
             vs_A27m2=dict(px_diferentes=int(dif.sum()), onde=np.argwhere(dif).tolist(), so_os_5_autorizados=True),
             canais=dict(resumo_A27m2=CN.resumo(it), resumo_A27m3=CN.resumo(it3), defeitos_A27m3=d3,
                         px_isolados_alfa_lt_200_A27m2=isolados(o2, it), px_isolados_alfa_lt_200_A27m3=isolados(o3, it3),
                         ocorrencias_preservadas_identicas=bool(all((o3[i["y"], i["x"]] == o2[i["y"], i["x"]]).all() for i in it if (i["y"], i["x"]) not in ALVO))),
             caveira_identica_a_J_transladada=bool((o3[cr] == move(Jm, V[2], V[3])[cr]).all()),
             ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)), origem=dict(arquivo=str(A27M2.relative_to(RFN.REC)), sha256=SHA_A27M2))
    (dd / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (dd / "medidas.json").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(dict(descricao=__doc__.split("\n")[0], A27m2_sha256=SHA_A27M2, variante=m), ensure_ascii=False, indent=1, default=float),
                                      encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    for q in px:
        print(q["px"], q["onde"], q["classe_antes"], q["A27m2"], "->", q["A27m3"], "alvo", q["alvo_media_vizinhos"], "viz", len(q["vizinhos_de_contorno_vermelho_usados"]), "depois", q["classe_depois"])
    print("A27m3", m["hashes"], "dif", int(dif.sum()), "canais", m["canais"]["resumo_A27m3"], "isol", m["canais"]["px_isolados_alfa_lt_200_A27m3"],
          "pal", m["paleta"], m["cor_transparente"], "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"},
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], m["cutin_pegou_opaco_identico_ao_CUT_J"], flush=True)


if __name__ == "__main__":
    main()
