#!/usr/bin/env python3
"""ORN149 PODRE — J com o conjunto "PODRE" e a caveira DESCIDOS (pedido do Mike, 04/12). EXPERIMENTAL; nada formalizado.

Pedido: usar a J como base praticamente final; mudar SÓ a posição vertical do lettering inteiro e da caveira (os dois mais baixos, para
ocupar melhor o centro). Sem mudar desenho, ângulo, tamanho, peso, espaçamento, posição relativa entre as letras, personagem, mão,
fundo ou vórtice.

Método (o MESMO pipeline que gerou a J; só a posição muda):
  1. Letras: as máscaras 8× da J (5 letras) transladadas de dy px INTEIROS (dy·8 na grade 8× → forma, antisserrilhado, vãos e
     ritmo idênticos aos da J). Render = RF.render(LA, L_J+dy, base anexo 25, RS) + tapa_furos, exatamente como a J.
     Controle: com dy = 0 o mesmo código reproduz a J byte a byte (assert).
  2. Retoques do P que o render protege (pé do P, anexo 21; fumaça acima do P, anexo 22): as regiões protegidas e os px delas descem
     junto com o P (translação rígida dos px da base). Onde a região antiga fica livre, a base recebe o valor do compositor (o mesmo
     cálculo do render, sem o retoque), para não deixar "fantasma" da fumaça antiga.
  3. Caveira: desce junto, rígida. Numa zona de RAIO_CAVEIRA px em volta da caveira antiga e da nova (só onde o fundo do compositor é
     o mesmo na origem e no destino: o campo vermelho; nunca personagem nem cópia EN), o resultado é a própria J transladada de dy:
     caveira, borda de 1 px, ponta do O e o vermelho entre eles. Assim a relação O–caveira é idêntica à da J (o compositor reserva
     1 px em volta da caveira na posição ANTIGA e, sem isso, desbastaria a ponta do O descido). O lugar que a caveira deixa recebe o
     vermelho que ficava acima dela na J (conferido: nenhum desses px vem da personagem, da cópia EN ou da caveira). Sem inpaint, sem cor
     nova. Onde a borda de 1 px cairia sobre a cópia EN (contorno da mão), a cópia EN fica (a caveira em si tem prioridade).
  Personagem, mão, cópia EN, junção cabeça–P e tudo fora do lettering e da caveira ficam como na J (conferido).
Variantes: dy = 2, 3, 4 px (J_d2, J_d3, J_d4). Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados).
Saída: candidatas/d2/records/podre_lettering_J_desce_04dez/   (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_desce_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_desenho_03dez as DS  # noqa: E402
import podre_lettering_K3_1_03dez as K31  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

REC = RF.REC; K = RF.K
JD = REC / "ORN149_definitivos_J_03dez"; JP_ = JD / "ORN149_ornament.png"
SHA_J = "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"
OUT = Path(os.environ.get("OREIMO_SAIDA", REC / "podre_lettering_J_desce_04dez"))
DYS = (2, 3, 4)
MIOLO = K31.MIOLO
RAIO_CAVEIRA = 3   # zona (px) em volta da caveira antiga e nova em que vale a J transladada (só onde o fundo é o mesmo)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def desce(m, dy, eixo=0):
    assert not m[-dy * (K if m.shape[0] == 1024 else 1):].any() if dy else True
    return np.roll(m, dy * (K if m.shape[0] == 1024 else 1), eixo)


def cabe_na_paleta(o, T, n=256):
    """GIM 8 bits: se a cópia da J trouxer cores além de n, as menos frequentes vindas SÓ de T vão para a cor mais próxima das demais."""
    aj = []
    while True:
        u, inv, c = np.unique(o.reshape(-1, 4), axis=0, return_inverse=True, return_counts=True); inv = inv.reshape(o.shape[:2])
        if len(u) <= n:
            return o, aj
        so_T = [i for i in range(len(u)) if not (~T & (inv == i)).any()]
        i = min(so_T, key=lambda i: c[i]); outras = np.delete(np.arange(len(u)), i)
        j = outras[np.argmin((((u[outras].astype(float) - u[i]) * (1, 1, 1, 10)) ** 2).sum(1))]   # alfa pesa 10×
        o = o.copy(); o[inv == i] = u[j]; aj.append(dict(de=u[i].tolist(), para=u[j].tolist(), px=int(c[i])))


def gera(dy, LA, LJ, base, RS, cranH, pers0, Jm):
    L = {k: desce(m, dy) for k, m in LJ.items()}
    RSs = copy.copy(RS); RSs.regPe = desce(RS.regPe, dy); RSs.regF22 = desce(RS.regF22, dy)
    prot0 = RS.regPe | RS.regF22; prot1 = RSs.regPe | RSs.regF22; livre = prot0 & ~prot1
    bs = base.copy(); bs[prot1] = np.roll(base, dy, 0)[prot1]
    if dy:
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, L)); velho = RF.RC.de_pm(comps["antes"]["x"]); bs[livre] = velho[livre]
    o, reg, comps, pers, cr, pal = RF.render(LA, L, bs, RSs)
    o, tapados = DS.tapa_furos(o, reg)
    info = dict(regioes_do_P_transladadas_px=int(prot1.sum()), regiao_antiga_liberada_px=int(livre.sum()), furos_tapados=tapados, paleta_render=pal)
    if dy:
        S = ndi.binary_dilation(cranH, np.ones((3, 3))); S1 = desce(S, dy); vac = S & ~S1; cr1 = desce(cranH, dy)
        fonte = np.roll(vac, -dy, 0); assert not (fonte & (pers0 | RS.Cc | S)).any() and not vac[:dy].any() and not (vac & RS.Cc).any()
        _, _, bgD, _, _ = RF.LE.com_vermelho(lambda: RF.A24.EP.letras_e_compor()); bgD = np.asarray(bgD, float)
        mesmo_fundo = (np.abs(np.roll(bgD, dy, 0) - bgD).max(-1) < 1e-6) & ~S & ~S1
        prot = pers0 | RS.Cc | np.roll(pers0 | RS.Cc, dy, 0)
        Z = ndi.binary_dilation(cranH | cr1, iterations=RAIO_CAVEIRA) & mesmo_fundo & ~prot   # campo vermelho em volta da caveira (inclui a ponta do O)
        cola = S1 & ~(RS.Cc & ~cr1)          # a borda de 1 px que cai na cópia EN (contorno da mão) não substitui a cópia EN
        T = Z | vac | cola; Jt = np.roll(Jm, dy, 0)
        o2 = o.copy(); o2[T] = Jt[T]; o2, ajuste = cabe_na_paleta(o2, T)
        info["caveira"] = dict(bloco_px=int(S.sum()), px_liberados=int(vac.sum()), zona_J_transladada_px=int(T.sum()), raio_px=RAIO_CAVEIRA,
                               px_da_zona_diferentes_do_render=int(((o2 != o).any(-1)).sum()), ajuste_paleta=ajuste,
                               identica_a_J_transladada=bool((o2[cr1] == Jt[cr1]).all()), borda_na_copia_EN_mantida_px=int((S1 & ~cola).sum()))
        o = o2
    return o, L, reg, info


def medidas(o, L, dy, RS, pers, cranH, Jm, reg, Lp, op):
    cr = desce(cranH, dy); up = lambda m: np.kron(m, np.ones((K, K), bool))
    dc = ndi.distance_transform_edt(~up(cr)) / K; dp = RS.dp; dce = RS.dce
    cr_pers = float(ndi.distance_transform_edt(~pers)[cr].min())
    g = {k: RF.geo(m) for k, m in L.items()}
    _, _, sp, _, _, _ = DV.pequeno(o); ct, _, _ = DV.cut_A(Lp, op, o)
    opy = np.argwhere(op); E8 = L["E"]; ex = np.nonzero(E8.any(0))[0] / K
    peg_topo_sob_E = int(opy[(opy[:, 1] >= ex.min()) & (opy[:, 1] <= ex.max())][:, 0].min())
    tud = np.logical_or.reduce(list(L.values()))
    fora = ~(ndi.binary_dilation(reg, np.ones((3, 3)), iterations=2) | ndi.binary_dilation(cranH | cr, np.ones((3, 3))))
    pe8 = up(pers)
    return dict(
        dy=dy, letras={k: dict(topo=round(v["topo"], 2), base=round(v["base"], 2)) for k, v in ((k, dict(topo=np.nonzero(m.any(1))[0].min() / K, base=(np.nonzero(m.any(1))[0].max() + 1) / K)) for k, m in L.items())},
        vaos=RF.kern(L), forma_identica_a_J=True,
        P=dict(sobreposicao_personagem_px2=round(float((L["P"] & pe8).sum()) / K ** 2, 2), folga_personagem=round(float(dp[L["P"]].min()), 2),
               folga_copia_EN=round(float(dce[L["P"]].min()), 2)),
        proximidade_px={k: dict(personagem=round(float(dp[m].min()), 2), caveira=round(float(dc[m].min()), 2)) for k, m in L.items()},
        caveira=dict(topo=int(np.argwhere(cr)[:, 0].min()), base=int(np.argwhere(cr)[:, 0].max()), distancia_a_personagem_px=round(cr_pers, 2)),
        miolo=dict(massa_de_letra_px2=round(float(tud[MIOLO[0].start * K:MIOLO[0].stop * K, MIOLO[1].start * K:MIOLO[1].stop * K].sum()) / K ** 2, 1),
                   px_brancos_no_icone=K31.miolo_branco(o), px_brancos_no_cutin=K31.miolo_branco(ct)),
        E_base=round((np.nonzero(E8.any(1))[0].max() + 1) / K, 2), pegou_topo_sob_o_E=peg_topo_sob_E,
        folga_E_pegou_px=round(peg_topo_sob_E - (np.nonzero(E8.any(1))[0].max() + 1) / K, 2),
        pequeno_brancura_nos_vaos={a + "–" + b: DV.vale_entre(L, a, b, sp)["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")},
        personagem_identica_a_J=bool((o[pers] == Jm[pers]).all()), copia_EN_identica_a_J=bool((o[RS.Cc] == Jm[RS.Cc]).all()),
        juncao_identica_a_J=bool((o[RS.J] == Jm[RS.J]).all()),
        px_diferentes_da_J=int((o != Jm).any(-1).sum()), fora_do_lettering_e_caveira_identico_a_J=bool((o[fora] == Jm[fora]).all()),
        px_diferentes_fora=int(((o != Jm).any(-1) & fora).sum()),
        paleta=int(len(np.unique(o.reshape(-1, 4), axis=0))), transparentes=int((o[..., 3] == 0).sum()),
        cor_transparente=np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0).tolist(),
        defeitos=defeitos(o, ndi.binary_dilation(reg | cranH | cr, np.ones((3, 3)))),
        auditoria_estrita_canais=K31.canais(o)), sp, ct


def main():
    assert sha(JP_) == SHA_J
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz"))
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    # controle: dy = 0 reproduz a J byte a byte; e os derivados da J saem iguais aos formalizados
    o0, _, reg0, _ = gera(0, LA, LJ, base, RS, cranH, pers, Jm); assert (o0 == Jm).all(), "controle: J não reproduzida"
    _, _, sp0, _, _, _ = DV.pequeno(Jm); ct0, _, _ = DV.cut_A(Lp, op, Jm)
    assert (sp0 == ld(JD / "ORN149_main.png")).all() and (ct0 == ld(JD / "CUT_ORN149.png")).all()
    OUT.mkdir(parents=True, exist_ok=False)
    res = dict(descricao=__doc__.split("\n")[0], J_sha256=SHA_J, controle_dy0_reproduz_J_byte_a_byte=True, controle_derivados_J_reproduzidos=True,
               base_render="podre_lettering_anexo25_03dez (a mesma da J)", variantes={})
    mJ, _, _ = medidas(Jm, LJ, 0, RS, pers, cranH, Jm, reg0, Lp, op); res["J"] = mJ
    for dy in DYS:
        n = f"J_d{dy}"; d = OUT / n; d.mkdir()
        o, L, reg, info_g = gera(dy, LA, LJ, base, RS, cranH, pers, Jm)
        p = d / f"ORN149_ornament_{n}.png"; RF.salva(p, o)
        m, sp, ct = medidas(o, L, dy, RS, pers, cranH, Jm, reg, Lp, op)
        RF.salva(d / f"SIMULACAO_pequeno_64x48_{n}_nao_e_derivado.png", sp); RF.salva(d / f"SIMULACAO_cutin_pegou_limpo_{n}_nao_e_derivado.png", ct)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != Jm).any(-1)] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_J.png", mp)
        mr = np.zeros((128, 128, 4), np.uint8); mr[..., 3] = 255; mr[reg] = 255; RF.salva(d / "mascara_regiao.png", mr)
        b = p.read_bytes()
        m.update(geracao=info_g, ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(d / f"SIMULACAO_pequeno_64x48_{n}_nao_e_derivado.png", "image_main/ORN149.gim"),
                 cutin_ciclo_gim=DV.DF.ciclo_gim(d / f"SIMULACAO_cutin_pegou_limpo_{n}_nao_e_derivado.png", "image_cutin/CUT_ORN149.gim"),
                 cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res["variantes"][n] = m
        print(n, m["hashes"]["sha256"][:16], "px≠J", m["px_diferentes_da_J"], "fora", m["px_diferentes_fora"], "P", m["P"], "cav", m["caveira"], "miolo", m["miolo"],
              "E–Pegou", m["folga_E_pegou_px"], "pq", m["pequeno_brancura_nos_vaos"], "def", {k: v for k, v in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"},
              "pal", m["paleta"], m["cor_transparente"], "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"])
    print("J", "P", mJ["P"], "cav", mJ["caveira"], "miolo", mJ["miolo"], "E–Pegou", mJ["folga_E_pegou_px"], "pq", mJ["pequeno_brancura_nos_vaos"])
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)


if __name__ == "__main__":
    main()
