#!/usr/bin/env python3
"""ORN149 PODRE — refino de posição da J (pedido do Mike, 04/12, 2ª rodada). EXPERIMENTAL; nada formalizado.

Pedido: partir da J; preservar desenho, ângulo, tamanho, peso, espaçamento e posição relativa das letras; descer PODRE e caveira (perto de
4 px, menos se 4 px judiar do P); junção P × cabeça/cabelo limpa como no EN (sem P mordido, sem encostar); caveira um pouco mais respirada.

Diagnóstico da J_d4 (1ª rodada): o contorno da cabeça e a linha do ombro descem na diagonal para a direita. Descendo 4 px na vertical, o P
cobria 1,78 px² da cópia EN (contorno), que o render protege → P mordido no pé e a folga à cabeça caía a 0,12 px; a caveira chegava a 0 px
da cópia EN da mão.
Solução (posição do conjunto, sem redesenho):
  1. Lettering: translação rígida de (dy, dx) px inteiros (dy·8, dx·8 na grade 8×) — forma, antisserrilhado, vãos, ângulo idênticos aos da J.
     Um pequeno dx para a direita acompanha a diagonal da cabeça/ombro: o P desce sem tocar no contorno. Os retoques do P protegidos pelo
     render (pé do P, anexo 21; fumaça acima do P, anexo 22) vão junto; a região antiga recebe o valor do compositor.
  2. Caveira: movida DENTRO DA CENA do compositor (fundo 1× e máscara da caveira), não colada depois: o compositor passa a protegê-la na
     posição nova (sem desbastar as letras perto da posição antiga). O fundo em volta da caveira é vermelho uniforme (239,0,0) — o lugar
     liberado recebe esse vermelho. Na base do render, a caveira (máscara + 1 px) é a da J transladada, px por px; o anel em volta da
     posição antiga recebe o composto da cena nova (sem resto da caveira).
  3. Render, paleta e tapa-furos: os mesmos da J (RF.render + DS.tapa_furos). Controle: deslocamento nulo reproduz a J byte a byte.
Variantes em VARIANTES. Pequeno e cut-in = SIMULAÇÕES pelos métodos aprovados (não são derivados).
Saída: candidatas/d2/records/podre_lettering_J_refino_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_refino_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_desce_04dez as JD_  # noqa: E402
RF, DV, DS, K31, defeitos = JD_.RF, JD_.DV, JD_.DS, JD_.K31, JD_.defeitos
K = RF.K; REC = RF.REC; JD = JD_.JD; JP_ = JD_.JP_; SHA_J = JD_.SHA_J; MIOLO = JD_.MIOLO; ld = JD_.ld; sha = JD_.sha
OUT = Path(os.environ.get("OREIMO_SAIDA", REC / "podre_lettering_J_refino_04dez"))
VERMELHO = np.array([239.0, 0.0, 0.0, 255.0])
# nome: (letras dy, dx, caveira dy, dx)
VARIANTES = {"R1": (4, 2, 4, -1), "R2": (4, 2, 4, -2), "R3": (3, 1, 3, -1)}
DESCR = {"R1": "lettering 4 px abaixo e 2 px à direita; caveira 4 px abaixo e 1 px à esquerda",
         "R2": "lettering 4 px abaixo e 2 px à direita; caveira 4 px abaixo e 2 px à esquerda",
         "R3": "lettering 3 px abaixo e 1 px à direita; caveira 3 px abaixo e 1 px à esquerda (mais contida)"}


def move(m, dy, dx):
    """translação inteira sem dar a volta na borda (máscaras 1× ou 8×; imagens 1×)"""
    k = K if m.shape[0] == 128 * K else 1; ty, tx = dy * k, dx * k
    if m.ndim == 2 and m.dtype == bool:
        assert not (m[-ty:].any() if ty > 0 else m[:-ty].any() if ty < 0 else False)
        assert not (m[:, -tx:].any() if tx > 0 else m[:, :-tx].any() if tx < 0 else False)
    return np.roll(np.roll(m, ty, 0), tx, 1)


class Cena:
    """LC.fundo_e_mascaras com a caveira movida (fundo 1× e máscara); o resto idêntico"""

    def __init__(self, sy, sx, pers, Cc):
        self.sy, self.sx, self.pers, self.Cc = sy, sx, pers, Cc; self.orig = RF.LC.fundo_e_mascaras

    def __call__(self):
        jp, en, ff, info, bg, pers, cranH, pecas = self.orig()
        if not (self.sy or self.sx):
            return jp, en, ff, info, bg, pers, cranH, pecas
        S = ndi.binary_dilation(cranH, np.ones((3, 3))); S1 = move(S, self.sy, self.sx); cr1 = move(cranH, self.sy, self.sx)
        anel = ndi.binary_dilation(S, iterations=2) & ~S & ~pers
        assert (np.abs(bg[anel] - VERMELHO).max() < 1e-9), "fundo em volta da caveira não é o vermelho uniforme"
        assert not (cr1 & (pers | self.Cc)).any() and not (S1 & pers).any()
        bg2 = bg.copy(); bg2[S] = VERMELHO; bg2[S1] = move(bg, self.sy, self.sx)[S1]
        return jp, en, ff, info, bg2, pers, cr1, pecas

    def __enter__(self):
        RF.LC.fundo_e_mascaras = self; return self

    def __exit__(self, *a):
        RF.LC.fundo_e_mascaras = self.orig


def gera(v, LA, LJ, base, RS, cranH, pers, Jm):
    dy, dx, sy, sx = v
    L = {k: move(m, dy, dx) for k, m in LJ.items()}
    RSs = copy.copy(RS); RSs.regPe = move(RS.regPe, dy, dx); RSs.regF22 = move(RS.regF22, dy, dx)
    prot0 = RS.regPe | RS.regF22; prot1 = RSs.regPe | RSs.regF22; livre = prot0 & ~prot1
    with Cena(sy, sx, pers, RS.Cc):
        bs = base.copy(); bs[prot1] = move(base, dy, dx)[prot1]
        S = ndi.binary_dilation(cranH, np.ones((3, 3))); S1 = move(S, sy, sx); cr1 = move(cranH, sy, sx)
        if dy or dx or sy or sx:
            comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, L)); velho = RF.RC.de_pm(comps["antes"]["x"])
            bs[livre] = velho[livre]
            anel = ndi.binary_dilation(cranH, iterations=3) & ~S1 & ~pers & ~RS.Cc & ~RS.J & ~prot1 if (sy or sx) else np.zeros_like(cranH)
            bs[anel] = velho[anel]                                  # em volta da posição antiga: a cena nova (sem caveira)
            cola = S1 & ~RS.Cc & ~pers
            bs[cola] = move(Jm, sy, sx)[cola]                       # caveira + 1 px: os px da J transladados
        else:
            anel = cola = np.zeros_like(cranH)
        o, reg, comps, pers_, cr, pal = RF.render(LA, L, bs, RSs)
    assert (cr == cr1).all() and (pers_ == pers).all()
    o, tapados = DS.tapa_furos(o, reg)
    info = dict(regioes_do_P_transladadas_px=int(prot1.sum()), regiao_antiga_liberada_px=int(livre.sum()), furos_tapados=tapados, paleta_render=pal,
                caveira=dict(anel_recomposto_px=int(anel.sum()), bloco_J_transladado_px=int(cola.sum()),
                             identica_a_J_transladada=bool((o[cr1] == move(Jm, sy, sx)[cr1]).all())))
    return o, L, reg, cr1, info


def medidas(o, L, v, RS, pers, cranH, cr, Jm, reg, Lp, op):
    up = lambda m: np.kron(m, np.ones((K, K), bool)); dc = ndi.distance_transform_edt(~up(cr)) / K; dp, dce = RS.dp, RS.dce
    dCcH = ndi.distance_transform_edt(~RS.Cc); dPH = ndi.distance_transform_edt(~pers)
    cov = lambda m: m.reshape(128, K, 128, K).mean((1, 3))
    _, _, sp, _, _, _ = DV.pequeno(o); ct, _, _ = DV.cut_A(Lp, op, o)
    opy = np.argwhere(op); E8 = L["E"]; ex = np.nonzero(E8.any(0))[0] / K
    peg = int(opy[(opy[:, 1] >= ex.min()) & (opy[:, 1] <= ex.max())][:, 0].min()); Eb = (np.nonzero(E8.any(1))[0].max() + 1) / K
    tud = np.logical_or.reduce(list(L.values()))
    fora = ~(ndi.binary_dilation(reg, np.ones((3, 3)), iterations=2) | ndi.binary_dilation(cranH | cr, np.ones((3, 3)), iterations=3))
    lim = lambda m, eixo: (np.nonzero(m.any(1 - eixo))[0][[0, -1]] + np.array([0, 1])) / K
    return dict(
        deslocamento=dict(letras_dy=v[0], letras_dx=v[1], caveira_dy=v[2], caveira_dx=v[3]),
        letras={k: dict(topo=round(float(lim(m, 0)[0]), 2), base=round(float(lim(m, 0)[1]), 2), esq=round(float(lim(m, 1)[0]), 2), dir=round(float(lim(m, 1)[1]), 2)) for k, m in L.items()},
        margem_direita_E=round(128 - float(lim(L["E"], 1)[1]), 2), vaos=RF.kern(L), forma_identica_a_J=True,
        P=dict(folga_personagem=round(float(dp[L["P"]].min()), 2), folga_copia_EN=round(float(dce[L["P"]].min()), 2),
               cobertura_sobre_copia_EN_px2=round(float(cov(L["P"])[RS.Cc].sum()), 2), cobertura_sobre_personagem_px2=round(float(cov(L["P"])[pers].sum()), 2)),
        caveira=dict(topo=int(np.argwhere(cr)[:, 0].min()), base=int(np.argwhere(cr)[:, 0].max()), esq=int(np.argwhere(cr)[:, 1].min()), dir=int(np.argwhere(cr)[:, 1].max()),
                     distancia_personagem=round(float(dPH[cr].min()), 2), distancia_copia_EN=round(float(dCcH[cr].min()), 2),
                     distancia_letras={k: round(float(dc[m].min()), 2) for k, m in L.items() if k in "ODR"}),
        miolo=dict(massa_de_letra_px2=round(float(tud[MIOLO[0].start * K:MIOLO[0].stop * K, MIOLO[1].start * K:MIOLO[1].stop * K].sum()) / K ** 2, 1),
                   px_brancos_no_icone=K31.miolo_branco(o), px_brancos_no_cutin=K31.miolo_branco(ct)),
        E_base=round(Eb, 2), folga_E_pegou_px=round(peg - Eb, 2),
        pequeno_brancura_nos_vaos={a + "–" + b: DV.vale_entre(L, a, b, sp)["brancura_no_vao"] for a, b in ("PO", "OD", "DR", "RE")},
        personagem_identica_a_J=bool((o[pers] == Jm[pers]).all()), copia_EN_identica_a_J=bool((o[RS.Cc] == Jm[RS.Cc]).all()),
        juncao_identica_a_J=bool((o[RS.J] == Jm[RS.J]).all()),
        px_diferentes_da_J=int((o != Jm).any(-1).sum()), px_diferentes_fora=int(((o != Jm).any(-1) & fora).sum()),
        paleta=int(len(np.unique(o.reshape(-1, 4), axis=0))), transparentes=int((o[..., 3] == 0).sum()),
        cor_transparente=np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0).tolist(),
        defeitos=defeitos(o, ndi.binary_dilation(reg | cranH | cr, np.ones((3, 3)))), auditoria_estrita_canais=K31.canais(o)), sp, ct


def main():
    assert sha(JP_) == SHA_J
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz"))
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    o0, _, reg0, _, _ = gera((0, 0, 0, 0), LA, LJ, base, RS, cranH, pers, Jm); assert (o0 == Jm).all(), "controle: J não reproduzida"
    OUT.mkdir(parents=True, exist_ok=False)
    res = dict(descricao=__doc__.split("\n")[0], J_sha256=SHA_J, controle_deslocamento_nulo_reproduz_J_byte_a_byte=True,
               base_render="podre_lettering_anexo25_03dez (a mesma da J)", variantes={})
    mJ, _, _ = medidas(Jm, LJ, (0, 0, 0, 0), RS, pers, cranH, cranH, Jm, reg0, Lp, op); res["J"] = mJ
    for n, v in VARIANTES.items():
        d = OUT / n; d.mkdir()
        o, L, reg, cr, info_g = gera(v, LA, LJ, base, RS, cranH, pers, Jm)
        p = d / f"ORN149_ornament_J_{n}.png"; RF.salva(p, o)
        m, sp, ct = medidas(o, L, v, RS, pers, cranH, cr, Jm, reg, Lp, op)
        pq, cu = d / f"SIMULACAO_pequeno_64x48_J_{n}_nao_e_derivado.png", d / f"SIMULACAO_cutin_pegou_limpo_J_{n}_nao_e_derivado.png"
        RF.salva(pq, sp); RF.salva(cu, ct)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != Jm).any(-1)] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_J.png", mp)
        b = p.read_bytes()
        m.update(descricao=DESCR[n], geracao=info_g, ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
                 cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
                 cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res["variantes"][n] = m
        print(n, v, m["hashes"]["sha256"][:16], "px≠J", m["px_diferentes_da_J"], "fora", m["px_diferentes_fora"], "P", m["P"], "cav", m["caveira"],
              "margemE", m["margem_direita_E"], "miolo", m["miolo"], "E–Pegou", m["folga_E_pegou_px"], "pq", m["pequeno_brancura_nos_vaos"],
              "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"}, "pal", m["paleta"], m["cor_transparente"],
              "cav=J", info_g["caveira"]["identica_a_J_transladada"], "pers/Cc/J", m["personagem_identica_a_J"], m["copia_EN_identica_a_J"], m["juncao_identica_a_J"],
              "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], flush=True)
    print("J", "P", mJ["P"], "cav", mJ["caveira"], "margemE", mJ["margem_direita_E"], "miolo", mJ["miolo"], "E–Pegou", mJ["folga_E_pegou_px"])
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)


if __name__ == "__main__":
    main()
