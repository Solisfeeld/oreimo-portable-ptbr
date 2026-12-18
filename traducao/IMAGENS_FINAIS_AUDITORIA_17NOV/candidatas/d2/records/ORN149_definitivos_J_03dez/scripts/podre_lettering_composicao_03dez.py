#!/usr/bin/env python3
"""ORN149 PODRE — reavaliação artística e composicional do lettering sobre a F1 (03/12, pedido do Mike + complemento de liberdade
tipográfica integral). Só o ícone; pequeno e cut-in aparecem só como SIMULAÇÃO; nada formalizado; F1 e derivados intactos.

LEITURA DO ROTTEN (medidas das máscaras 8× do EN, centro do vórtice (66,4; 63,7)):
  alturas R 34,5 · O 19,1 · T1 26,6 · T2 19,1 · E 21,4 · N 24,1  → grande, pequeno, ALTO, pequeno, médio, médio-grande (alternância);
  traço   R 5,75 · O 3,25 · T1 5,59 · T2 3,26 · E 3,34 · N 4,0    → o peso acompanha o tamanho (letras altas pesadas, pequenas leves);
  raio ao centro do vórtice 43,7 / 37,6 / 50,0 / 45,2 / 39,4 / 55,1 → as letras alternam dentro/fora do arco: a ondulação é radial,
  não uma escada diagonal. F1: alturas 32,8 / 19,4 / 24,0 / 22,4 / 24,0 (depois do P, hierarquia plana, D = E), traço 4,78 e
  3,95–4,19 (uniforme), raios 45,8 / 37,0 / 44,5 / 42,6 / 51,3.
PROPOSTAS (mesma fonte de letras da F1 — O, R, E cc4b corrigidas, D da referência; uma única reamostragem de colocação a partir das
máscaras de origem; render pelo mesmo compositor, a partir da mesma base do anexo 25, como a F1 — nenhuma re-renderização em cadeia):
  F1  controle, cópia byte a byte;
  H   refinamento conservador: O 4° mais em pé (37,6° → 33,4°; "caía"), traço do O mantido (3,95 → 4,0), O afastado do P (menor
      distância 1,33 → 1,85; no pequeno o P e o O deixam de se tocar), D 1,04× (quebra o empate D = E), E +0,25 px (fase da grade do
      pequeno: R–E 173 → 143); R e disposição da F1;
  I   composição livre pelo princípio do ROTTEN: D vira a "coluna" (1,10×, alt. 26,4, traço 4,6 — como o T1), R menor e mais leve
      (0,96×, base 53,5 — como o T2) e mais perto do centro do vórtice, E fecha a palavra (traço 4,25), O em pé, mais leve (3,8) e
      afastado do P. Hierarquia P > D > E > R > O; raios 45,8 / 36,4 / 47,0 / 45,2 / 52,0 (dentro/fora como o EN).
P (examinado; intacto nas três): já coincide com o R do ROTTEN (topo 7,25 × 7,38; esquerda 52,75 × 54; alt. 32,75 × 34,5; base
40 × 41,9). Deslocamentos inteiros (tabela em medidas.json): à esquerda invade a personagem (perde a borda vermelha — defeito da F);
à direita ou para baixo fecha o P–O (0,6–0,7 px); para cima abre o P–O, mas obriga a mover o pé e a fumaça do anexo 22 aprovados
(regiões byte a byte) e encosta a fumaça na borda. Escala: idem. O ganho (P–O) é obtido movendo o O, sem tocar nessas regiões.
Testados e descartados: R da referência na composição I (mais estreito, mas em pé: o E não aninha sob a perna e não cabe na margem
direita de 3,5 px); D 1,12–1,14× com traço 4,7–4,8 (compete com o P como inicial); R 0,92× (contraforma 11–13 px², fecha no pequeno).
J não foi gerada: nenhuma outra disposição testada foi genuinamente melhor (ver LEIA-ME).
Saída: candidatas/d2/records/podre_lettering_composicao_03dez/{F1,H,I}/   (não sobrescreve nada)
  build/venv/bin/python podre_lettering_composicao_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

K, REC = RF.K, RF.REC
D1 = REC / "podre_lettering_F1_03dez"; F1P = D1 / "ORN149_ornament_F1.png"
SHA_F1 = "0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a"
OUT = REC / "podre_lettering_composicao_03dez"
SPEC = {"F1": RF.SPEC["C"],
        "H": dict(O=dict(th=4, base=41.0, piso=1.7, peso=3.95), D=dict(s=1.04, base=42.5), R=dict(s=1.02, th=5.43, base=56.5), E=dict(s=0.96, base=64.0, dx=0.25)),
        "I": dict(O=dict(s=0.97, th=4, base=41.5, piso=1.7, peso=3.9), D=dict(s=1.10, base=41.5, peso=4.5), R=dict(s=0.96, th=5.43, base=53.5, peso=3.8),
                  E=dict(s=1.0, base=64.0, peso=4.1))}
DESCR = {"F1": "controle — matriz F1 aprovada, intacta",
         "H": "refinamento conservador: O mais em pé e afastado do P, D 1,04×",
         "I": "composição livre pelo ritmo do ROTTEN: D coluna, R menor e leve, E fecha, O em pé; peso acompanha o tamanho"}


def peso(M, alvo):
    """ajuste do traço (p50) por offset de distância na grade 8× — sem reamostrar"""
    for _ in range(3):
        g = (alvo - RF.traco(M)) / 2
        if abs(g) < 0.04:
            break
        M = (ndi.distance_transform_edt(~M) <= g * K) if g > 0 else (ndi.distance_transform_edt(M) > -g * K)
        M = ndi.gaussian_filter(M.astype(np.float32), 1.0) >= 0.5
    return M


def layout(spec, LO, P, RS):
    """como RF.compoe, com alvo/piso por par, piso contra TODAS as letras já postas e ajuste de peso; uma reamostragem por letra"""
    L = {"P": P}
    for k in "ODRE":
        sp = spec[k]; c = RF.centro8(LO[k]) / K
        M = RF.coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), c[0], c[1])
        M = np.roll(M, int(round((sp["base"] - RF.base_y(M)) * K)), 0)
        prev = L[RF.ANTERIOR[k]]; viz = ndi.binary_dilation(prev, iterations=4); alvo = sp.get("alvo", RF.ALVO); piso = sp.get("piso", RF.PISO)
        todas = np.logical_or.reduce(list(L.values())); vizo = ndi.binary_dilation(todas, iterations=int(piso * K))
        x0prev = np.nonzero(prev.any(0))[0].min()

        def nota(dx):
            Mi = np.roll(M, dx, 1)
            if Mi[:, :K].any() or Mi[:, int((128 - RF.MARGEM) * K):].any() or (viz & Mi).any() or np.nonzero(Mi.any(0))[0].min() <= x0prev:
                return None
            p = RF.par(prev, Mi)
            if p["vao_medio"] is None:
                return None
            return abs(p["vao_medio"] - alvo) + (10 if p["menor"] < piso else 0) + (10 if (vizo & Mi).any() else 0)
        gr = [(n, dx) for dx in range(-240, 241, 8) if (n := nota(dx)) is not None]
        assert gr, f"{k}: nenhuma posição cabe"
        d0 = min(gr)[1]; _, dx = min((n, dx) for dx in range(d0 - 8, d0 + 9) if (n := nota(dx)) is not None)
        dx += int(round(sp.get("dx", 0) * K))   # ajuste óptico manual, em 1/8 px
        cyx = RF.centro8(np.roll(M, dx, 1))
        L[k] = RF.coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), (cyx[0] + 0.5) / K - 0.5, (cyx[1] + 0.5) / K - 0.5)
        if "peso" in sp:
            L[k] = peso(L[k], sp["peso"])
    return L


def radial(m):
    c0 = np.array(RF.X.CENTRO); ys, xs = np.nonzero(m); cy, cx = ys.mean() / K, xs.mean() / K
    return dict(raio=round(float(np.hypot(cy - c0[0], cx - c0[1])), 1), angulo=round(float(np.degrees(np.arctan2(-(cy - c0[0]), cx - c0[1]))), 1))


def medidas_letras(L, RS):
    return {k: dict(RF.geo(m), **RF.anatomia(m), **radial(m), esquerda=round(np.nonzero(m.any(0))[0].min() / K, 2), folgas=RS.folgas(m)) for k, m in L.items()}


def main():
    assert hashlib.sha256(F1P.read_bytes()).hexdigest() == SHA_F1
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); F1 = RF.ld(F1P)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LF1 = dict(np.load(D1 / "letras_8x.npz"))
    LO = dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}),
              D=np.load(REC / "podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"])
    # controle: a mesma fonte e o mesmo compositor reproduzem a F1 byte a byte
    Lc = layout(SPEC["F1"], LO, LF1["P"], RS); assert all(np.array_equal(Lc[k], LF1[k]) for k in "PODRE")
    o_c, _, _, _, _, _ = RF.render(LA, LF1, base, RS); assert (o_c == F1).all()
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    OUT.mkdir(exist_ok=False); res = dict(descricao=DESCR, base_render="podre_lettering_anexo25_03dez (a mesma da F1)", F1_sha256=SHA_F1,
                                          controle_reproduz_F1_byte_a_byte=True)
    pe8 = np.kron(pers, np.ones((K, K), bool)); dpers = ndi.distance_transform_edt(~pe8) / K
    res["P_deslocamentos_inteiros"] = [dict(dy=dy, dx=dx, sobreposicao_personagem_px2=round(float((Pm & pe8).sum()) / K ** 2, 2), folga_personagem=round(float(dpers[Pm].min()), 2),
                                            topo=round(np.nonzero(Pm.any(1))[0].min() / K, 2), P_O_menor=RF.par(Pm, LF1["O"])["menor"])
                                       for dy in (-1, 0, 1) for dx in (-1, 0, 1) for Pm in [np.roll(np.roll(LF1["P"], dy * K, 0), dx * K, 1)]]
    res["EN"] = dict(letras={k: dict(RF.geo(m), **radial(m), traco_p50=RF.anatomia(m)["traco_p50"]) for k, m in RS.EN.items()},
                     vaos=RF.kern(RS.EN, [("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N")]))
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    for n in ("F1", "H", "I"):
        d = OUT / n; d.mkdir()
        if n == "F1":
            L = LF1; o = F1.copy(); shutil.copyfile(F1P, d / "ORN149_ornament_F1.png"); (d / "ORN149_ornament_F1.png").chmod(0o444)
            reg = np.zeros((128, 128), bool); pal = None
        else:
            L = layout(SPEC[n], LO, LF1["P"], RS); assert np.array_equal(L["P"], LF1["P"])
            o, reg, comps, _, _, pal = RF.render(LA, L, base, RS); RF.salva(d / f"ORN149_ornament_{n}.png", o)
        p = d / f"ORN149_ornament_{n}.png"
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != F1).any(-1)] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_F1.png", mp)
        mr = np.zeros((128, 128, 4), np.uint8); mr[..., 3] = 255; mr[reg] = 255; RF.salva(d / "mascara_regiao.png", mr)
        cores = {"P": (0, 255, 255), "O": (255, 255, 0), "D": (0, 255, 0), "R": (255, 0, 255), "E": (0, 140, 255)}
        mk = np.zeros((1024, 1024, 4), np.uint8); mk[..., 3] = 255
        for k, m in L.items():
            mk[m] = cores[k] + (255,)
        RF.salva(d / "mascaras_letras_8x.png", mk)
        _, _, sp, _, _, _ = DV.pequeno(o); RF.salva(d / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", sp)
        ct, _, _ = DV.cut_A(Lp, op, o); RF.salva(d / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png", ct)
        b = p.read_bytes(); paleta = np.unique(o.reshape(-1, 4), axis=0)
        regF1 = np.array(Image.open(D1 / "mascara_regiao.png").convert("L")) > 0
        r = dict(candidata=DESCR[n], spec=SPEC[n], letras=medidas_letras(L, RS), vaos=RF.kern(L),
                 menores_distancias_nao_adjacentes={a + b_: round(float(ndi.distance_transform_edt(~L[a])[L[b_]].min()) / K, 2)
                                                   for a, b_ in (("P", "D"), ("O", "R"), ("D", "E"), ("P", "R"))},
                 px_diferentes_de_F1=int((o != F1).any(-1).sum()),
                 fora_das_regioes_identico_a_F1=bool((o[~(reg | regF1)] == F1[~(reg | regF1)]).all()),
                 regioes_protegidas_identicas_a_F1=dict(personagem=bool((o[pers] == F1[pers]).all()), caveira=bool((o[cranH] == F1[cranH]).all()),
                                                        copia_EN=bool((o[RS.Cc] == F1[RS.Cc]).all()), juncao=bool((o[RS.J] == F1[RS.J]).all()),
                                                        pe_do_P=bool((o[RS.regPe] == F1[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == F1[RS.regF22]).all())),
                 P_personagem=dict(sobreposicao_px2=round(float((L["P"] & pe8).sum()) / K ** 2, 2), folga_px=round(float(dpers[L["P"]].min()), 2)),
                 paleta=dict(pal or {}, cores=int(len(paleta)), ate_256=bool(len(paleta) <= 256)), dimensoes=list(o.shape[:2]),
                 transparentes=int((o[..., 3] == 0).sum()), cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
                 ciclo_gim=RF.EP.BE.ciclo_gim(p), defeitos=defeitos(o, reg | regF1),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(r, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res[n] = {k: r[k] for k in ("vaos", "px_diferentes_de_F1", "fora_das_regioes_identico_a_F1", "regioes_protegidas_identicas_a_F1", "P_personagem", "ciclo_gim", "hashes")}
        res[n]["letras"] = {k: {q: v[q] for q in ("alt", "larg", "inclinacao_graus", "traco_p50", "topo", "base", "raio", "angulo")} for k, v in r["letras"].items()}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({n: {k: res[n][k] for k in ("px_diferentes_de_F1", "fora_das_regioes_identico_a_F1", "regioes_protegidas_identicas_a_F1", "P_personagem", "ciclo_gim", "hashes")}
                      for n in ("F1", "H", "I")}, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
