#!/usr/bin/env python3
"""ORN149 PODRE — rodada EXPERIMENTAL K (03/12): interpretação do retoque manual do Mike (referências/ORN149_retoque_K_Mike_03dez.png,
md5 0a2d9b39…) + complemento do mesmo dia: "preencher mais o centro da composição" (vazio perto da mão e da caveira).
A J continua aprovada, formalizada (22NOV_ao) e intacta; aqui só candidatas e SIMULAÇÕES (pequeno/cut-in); nada formalizado.

LEITURA DO RETOQUE (alinhado: é o cut-in ampliado 3× bilinear, deslocado (−2, −8); máscaras brancas sem as áreas auxiliares):
  P e O iguais à J; D, R e E DESCEM — D ≈ +4,5 px (e ≈ 1,5 px à esquerda), R ≈ +3,5 px, E ≈ +2,5 px e mais alto — a palavra começa a
  descer mais cedo, acompanhando o arco do vórtice; o D ganha presença por ficar mais baixo e mais pesado (as formas brancas extras são
  o fundo da seleção transformada, não letra; o traço depois do E é auxiliar).
PROPOSTAS (mesma fonte de letras da J/F1 — O, R, E cc4b corrigidas, D da referência; UMA reamostragem por letra a partir das máscaras de
origem; render pelo mesmo compositor e a mesma base do anexo 25 — nenhum render em cadeia; P intacto em todas):
  J   controle, cópia byte a byte da matriz aprovada (e o mesmo compositor a reproduz byte a byte — assert);
  K1  interpretação fiel do retoque (posições e tamanhos medidos);
  K2  refinada + miolo, EQUILIBRADA: D, R e E descem num arco concêntrico ao vórtice contornando a caveira e a mão; D "coluna" em pé
      (12°) e pesada (5,0); O 1,03× e 1,5 px mais baixo (acompanha a descida); R 1,00× junto à mão; E alto e estreito fechando acima do "Pegou!";
  K3  criativa, MASSA MÁXIMA: o mesmo arco com o D CO-DOMINANTE (1,18×, quase a altura do P) e o R maior (1,06×); O na altura da J.
ESPAÇAMENTO (pedido do Mike, 03/12): padrão óptico do ROTTEN — menor distância ≈ 1,6–2,0 px e vão médio ≈ 3,4–3,7 px. Em K2/K3 o x de cada
letra minimiza |vão médio − 3,55| + 1,5·|menor − 1,85|; os parâmetros saíram de uma busca (scripts/podre_lettering_K_busca_03dez.py) que
maximiza a massa de letra no miolo vazio (x 82–114, y 42–77) com TODOS os vãos em 1,5–2,25 / 3,1–4,1 px. A 1ª passagem (espaçamento fora
disso) está preservada em podre_lettering_K_03dez_v1_rascunho/.
Posicionamento de K2/K3 (layout_miolo): o de CP.layout + proibição de chegar a < 1,25 px da personagem (mão) e da caveira (regiões
protegidas: o render não as altera, então letra ali seria cortada) e de passar de y 77 (início do "Pegou!" no cut-in).
Saída: candidatas/d2/records/podre_lettering_K_03dez/{J,K1,K2,K3}/   (não sobrescreve nada)
  build/venv/bin/python podre_lettering_K_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_composicao_03dez as CP  # noqa: E402
import podre_lettering_desenho_03dez as DS  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

K, REC = RF.K, RF.REC
OUT = REC / "podre_lettering_K_03dez"
JP_ = REC / "ORN149_definitivos_J_03dez/ORN149_ornament.png"; SHA_J = "cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40"
LJ_ = REC / "podre_lettering_desenho_03dez/J/letras_8x.npz"
RETOQUE = RF.IF / "referencias_mike/ORN149_retoque_K_Mike_03dez.png"; MD5_RETOQUE = "0a2d9b396ca90ade28f2301323c629ce"
RETOQUE_ALINHAMENTO = dict(escala=3.0, filtro="bilinear", deslocamento_y=-2, deslocamento_x=-8,
                           nota="retoque(y, x) = cut-in 3×(y + 2, x + 8); erro médio 2,9 níveis na faixa do Pegou (não editada)")
FOLGA, LIM_PEGOU, ALVO_MENOR = 1.25, 77.0, 1.85   # ALVO_MENOR: menor distância do ROTTEN (R–O 1,96 · O–T1 2,02 · T1–T2 1,90 · T2–E 1,59)
MIOLO = (slice(42, 77), slice(82, 114))   # vazio central (direita da caveira, acima/à direita da mão, abaixo do RE da J)
O_J = DS.SPEC["J"]["O"]
NOMES = ("J", "K1", "K2", "K3")
SPEC = {"J": DS.SPEC["J"],
        "K1": dict(O=O_J, D=dict(s=1.10, asp=1.15, base=46, peso=4.8), R=dict(s=0.98, asp=1.06, th=5.43, base=57.5, peso=3.9),
                   E=dict(s=1.0, asp=1.26, th=-5, base=67, peso=4.2)),
        "K2": dict(O=dict(s=1.03, asp=1.15, th=2, base=43, peso=3.95), D=dict(s=1.12, asp=1.25, th=12, base=48.5, peso=5.0),
                   R=dict(s=1.0, asp=1.15, th=5.43, base=62.5, peso=3.9), E=dict(s=0.96, asp=1.34, th=-4, base=75.5, peso=4.25)),
        "K3": dict(O=dict(s=1.03, asp=1.15, th=2, base=41.5, peso=3.95), D=dict(s=1.18, asp=1.25, th=8, base=48.5, peso=5.0),
                   R=dict(s=1.06, asp=1.15, th=5.43, base=62.5, peso=3.9), E=dict(s=0.96, asp=1.34, th=-4, base=75.5, peso=4.25))}
EM_ARCO = {"K2", "K3"}
DESCR = {"J": "controle — matriz J aprovada e formalizada (22NOV_ao), intacta",
         "K1": "interpretação fiel do retoque do Mike: D, R e E mais baixos (D +4,5, R +3,5, E +2,5 e mais alto), D mais pesado",
         "K2": "refinada + miolo, equilibrada: arco concêntrico ao vórtice contornando caveira e mão; D coluna em pé; R junto à mão; E fecha acima do Pegou; vãos do ROTTEN",
         "K3": "criativa, massa máxima: mesmo arco com D co-dominante (1,18×) e R maior (1,06×); vãos do ROTTEN"}


def layout_miolo(spec, LO, P, RS):
    """CP.layout + proibição: < FOLGA px da personagem (mão) e da caveira, e y ≥ LIM_PEGOU (com margem para o ajuste de peso)."""
    L = {"P": P}; proib = (RS.dp < FOLGA) | (RS.dc < FOLGA); proib[int(LIM_PEGOU * K):] = True
    pn = (RS.dp < FOLGA + 0.75) | (RS.dc < FOLGA + 0.75); pn[int((LIM_PEGOU - 0.75) * K):] = True
    for k in "ODRE":
        sp = spec[k]; c = RF.centro8(LO[k]) / K
        M = RF.coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), c[0], c[1])
        M = np.roll(M, int(round((sp["base"] - RF.base_y(M)) * K)), 0)
        prev = L[RF.ANTERIOR[k]]; viz = ndi.binary_dilation(prev, iterations=4); alvo = sp.get("alvo", RF.ALVO); piso = sp.get("piso", RF.PISO)
        todas = np.logical_or.reduce(list(L.values())); vizo = ndi.binary_dilation(todas, iterations=int(RF.PISO * K))
        x0prev = np.nonzero(prev.any(0))[0].min(); amenor = sp.get("alvo_menor", ALVO_MENOR)

        def nota(dx):
            Mi = np.roll(M, dx, 1)
            if (Mi[:, :K].any() or Mi[:, int((128 - RF.MARGEM) * K):].any() or (viz & Mi).any() or np.nonzero(Mi.any(0))[0].min() <= x0prev
                    or (pn & Mi).any()):
                return None
            p = RF.par(prev, Mi)
            if p["vao_medio"] is None:
                return None
            return abs(p["vao_medio"] - alvo) + 1.5 * abs(p["menor"] - amenor) + (10 if (vizo & Mi).any() and k != "O" else 0)
        gr = [(n, dx) for dx in range(-320, 321, 8) if (n := nota(dx)) is not None]
        assert gr, f"{k}: nenhuma posição cabe"
        d0 = min(gr)[1]; _, dx = min((n, dx) for dx in range(d0 - 8, d0 + 9) if (n := nota(dx)) is not None)
        cyx = RF.centro8(np.roll(M, dx, 1))
        L[k] = RF.coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), (cyx[0] + 0.5) / K - 0.5, (cyx[1] + 0.5) / K - 0.5)
        if "peso" in sp:
            L[k] = CP.peso(L[k], sp["peso"])
        assert not (proib & L[k]).any(), f"{k}: invade mão/caveira/Pegou"
    return L


def retoque_128():
    """retoque do Mike levado à grade do ícone (média das células 3×3 do cut-in 3×), sobre cinza 128 — só para comparação"""
    ref = np.array(Image.open(RETOQUE).convert("RGB")).astype(float)
    fr = np.full((384, 384, 3), 128.); fr[2:367, 8:381] = ref[:, :373]
    return fr.reshape(128, 3, 128, 3, 3).mean((1, 3)).round().astype(np.uint8), fr.astype(np.uint8)


def main():
    assert hashlib.sha256(JP_.read_bytes()).hexdigest() == SHA_J and hashlib.md5(RETOQUE.read_bytes()).hexdigest() == MD5_RETOQUE
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = RF.ld(JP_); F1 = RF.ld(CP.F1P)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LF1 = dict(np.load(CP.D1 / "letras_8x.npz")); LJ = dict(np.load(LJ_))
    LO = dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}),
              D=np.load(REC / "podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"])
    # controle: o mesmo compositor reproduz a J byte a byte
    Lc = CP.layout(SPEC["J"], LO, LF1["P"], RS); assert all(np.array_equal(Lc[k], LJ[k]) for k in "PODRE")
    o_c, reg_c, _, _, _, _ = RF.render(LA, Lc, base, RS); o_c, _ = DS.tapa_furos(o_c, reg_c); assert (o_c == Jm).all()
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    OUT.mkdir(exist_ok=False)
    r128, r384 = retoque_128(); Image.fromarray(r128).save(OUT / "retoque_Mike_na_grade_128.png"); Image.fromarray(r384).save(OUT / "retoque_Mike_alinhado_384.png")
    res = dict(descricao=DESCR, base_render="podre_lettering_anexo25_03dez (a mesma da F1 e da J)", J_sha256=SHA_J, controle_reproduz_J_byte_a_byte=True,
               retoque=dict(arquivo=str(RETOQUE.relative_to(RF.IF)), md5=MD5_RETOQUE, alinhamento=RETOQUE_ALINHAMENTO),
               restricoes_miolo=dict(folga_personagem_caveira_px=FOLGA, limite_inferior_y=LIM_PEGOU), pequeno_brancura_nos_vaos={})
    pe8 = np.kron(pers, np.ones((K, K), bool)); dpers = ndi.distance_transform_edt(~pe8) / K
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    regJ = np.array(Image.open(REC / "podre_lettering_desenho_03dez/J/mascara_regiao.png").convert("L")) > 0
    regF1 = np.array(Image.open(CP.D1 / "mascara_regiao.png").convert("L")) > 0
    for n in NOMES:
        d = OUT / n; d.mkdir()
        if n == "J":
            L = LJ; o = Jm.copy(); shutil.copyfile(JP_, d / "ORN149_ornament_J.png"); (d / "ORN149_ornament_J.png").chmod(0o444)
            reg = regJ; pal = None; tapados = []
        else:
            L = (layout_miolo if n in EM_ARCO else CP.layout)(SPEC[n], LO, LF1["P"], RS); assert np.array_equal(L["P"], LF1["P"])
            o, reg, comps, _, _, pal = RF.render(LA, L, base, RS); o, tapados = DS.tapa_furos(o, reg)
            RF.salva(d / f"ORN149_ornament_{n}.png", o)
        p = d / f"ORN149_ornament_{n}.png"
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != Jm).any(-1)] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_J.png", mp)
        mr = np.zeros((128, 128, 4), np.uint8); mr[..., 3] = 255; mr[reg] = 255; RF.salva(d / "mascara_regiao.png", mr)
        cores = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
        mk = np.zeros((1024, 1024, 4), np.uint8); mk[..., 3] = 255
        for k, m in L.items():
            mk[m] = cores[k] + (255,)
        RF.salva(d / "mascaras_letras_8x.png", mk)
        for k, m in L.items():
            mi = np.zeros((1024, 1024, 4), np.uint8); mi[..., 3] = 255; mi[m] = (255, 255, 255, 255); RF.salva(d / f"mascara_{k}_8x.png", mi)
        _, _, sp, _, _, _ = DV.pequeno(o); RF.salva(d / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", sp)
        res["pequeno_brancura_nos_vaos"][n] = {a + b_: DV.vale_entre(L, a, b_, sp)["brancura_no_vao"] for a, b_ in ("PO", "OD", "DR", "RE")}
        ct, _, _ = DV.cut_A(Lp, op, o); RF.salva(d / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png", ct)
        letra_sob_pegou = int(((o[..., 3] > 0) & reg & (op if op.dtype == bool else op > 0)).sum())
        b = p.read_bytes(); paleta = np.unique(o.reshape(-1, 4), axis=0)
        fora = ~(reg | regJ | regF1)
        r = dict(candidata=DESCR[n], spec=SPEC[n], posicionamento="layout_miolo" if n in EM_ARCO else "CP.layout (o mesmo da J)",
                 letras=CP.medidas_letras(L, RS), vaos=RF.kern(L),
                 contraformas_px2={k: round(float((ndi.binary_fill_holes(m) & ~m).sum()) / K ** 2, 1) for k, m in L.items()},
                 menores_distancias_nao_adjacentes={a + b_: round(float(ndi.distance_transform_edt(~L[a])[L[b_]].min()) / K, 2)
                                                   for a, b_ in (("P", "D"), ("O", "R"), ("D", "E"), ("P", "R"))},
                 ocupacao_miolo_px2=round(float(sum(m[MIOLO[0].start * K:MIOLO[0].stop * K, MIOLO[1].start * K:MIOLO[1].stop * K].sum() for m in L.values())) / K ** 2, 1),
                 px_diferentes_de_J=int((o != Jm).any(-1).sum()),
                 fora_das_regioes_identico_a_J=bool((o[fora] == Jm[fora]).all()),
                 regioes_protegidas_identicas_a_J=dict(personagem=bool((o[pers] == Jm[pers]).all()), caveira=bool((o[cranH] == Jm[cranH]).all()),
                                                       copia_EN=bool((o[RS.Cc] == Jm[RS.Cc]).all()), juncao=bool((o[RS.J] == Jm[RS.J]).all()),
                                                       pe_do_P=bool((o[RS.regPe] == Jm[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == Jm[RS.regF22]).all())),
                 P_personagem=dict(sobreposicao_px2=round(float((L["P"] & pe8).sum()) / K ** 2, 2), folga_px=round(float(dpers[L["P"]].min()), 2)),
                 px_da_regiao_de_letras_sob_o_pegou_opaco=letra_sob_pegou, furos_tapados=tapados,
                 paleta=dict(pal or {}, cores=int(len(paleta)), ate_256=bool(len(paleta) <= 256)), dimensoes=list(o.shape[:2]),
                 transparentes=int((o[..., 3] == 0).sum()), cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
                 ciclo_gim=RF.EP.BE.ciclo_gim(p), defeitos=defeitos(o, reg | regJ | regF1),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res[n] = {k: r[k] for k in ("vaos", "ocupacao_miolo_px2", "contraformas_px2", "px_diferentes_de_J", "fora_das_regioes_identico_a_J", "regioes_protegidas_identicas_a_J",
                                    "P_personagem", "px_da_regiao_de_letras_sob_o_pegou_opaco", "paleta", "ciclo_gim", "defeitos", "hashes")}
        res[n]["letras"] = {k: dict({q: v[q] for q in ("alt", "larg", "inclinacao_graus", "traco_p50", "topo", "base", "raio", "angulo", "esquerda")},
                                    larg_sobre_alt=round(v["larg"] / v["alt"], 2), folgas=v["folgas"]) for k, v in r["letras"].items()}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({n: {k: res[n][k] for k in ("px_diferentes_de_J", "fora_das_regioes_identico_a_J", "regioes_protegidas_identicas_a_J", "ciclo_gim", "defeitos", "hashes")}
                      for n in NOMES}, ensure_ascii=False, default=float))
    print(json.dumps(res["pequeno_brancura_nos_vaos"]))


if __name__ == "__main__":
    main()
