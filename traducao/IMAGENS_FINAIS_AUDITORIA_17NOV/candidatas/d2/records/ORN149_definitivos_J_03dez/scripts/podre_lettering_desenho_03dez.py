#!/usr/bin/env python3
"""ORN149 PODRE — exploração de DESENHO das letras sobre a F1 (03/12, complemento "liberdade criativa e tipográfica integral").
Só o ícone; pequeno e cut-in só como SIMULAÇÃO; nada formalizado; F1, H, I e derivados intactos (não sobrescreve nada).

LEITURA: além do ritmo (já explorado na I), o ROTTEN é uma família CONDENSADA — largura/altura O 0,74 · T 0,71 · E 0,55 · N 0,87 —
enquanto as letras da F1 depois do P são largas: O 0,86 · D 0,82 · R 0,76 · E 0,81. O P da F1 já é condensado (0,58): hoje ele é
a única letra "da família do ROTTEN"; O, D, R e E parecem de outra fonte, mais redonda.
J (proposta de desenho): O, D, R e E redesenhados como família condensada — proporção vertical 1,15 (O, D), 1,06 (R: preserva a
contraforma, 14,5 px²) e 1,20 (E) aplicada à máscara de origem; D coluna alta (28,0; traço 4,5), R leve, E fecha; peso
redistribuído (O 3,95, D 4,6, R 3,8, E 4,1); O em pé (24,6°), E levemente aberto (th −2). Uma única reamostragem por letra a partir
das máscaras de origem; render pelo mesmo compositor e a mesma base do anexo 25 da F1 (nenhum render em cadeia).
P: examinado e mantido (já condensado; ver LEIA-ME e composicao_03dez/medidas.json: qualquer mudança o tira da posição aprovada
atrás da cabeça ou fecha o P–O).
Controles: F1 (cópia byte a byte) e I (re-renderizada; assert de identidade com a I já apresentada).
Saída: candidatas/d2/records/podre_lettering_desenho_03dez/{F1,I,J}/
  build/venv/bin/python podre_lettering_desenho_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_rodada_final_03dez as RF  # noqa: E402
import podre_derivados_F1_03dez as DV  # noqa: E402
import podre_lettering_composicao_03dez as CP  # noqa: E402
from auditoria_podre_C_03dez import defeitos  # noqa: E402

K, REC = RF.K, RF.REC
D1, F1P, SHA_F1 = CP.D1, CP.F1P, CP.SHA_F1
OUT = REC / "podre_lettering_desenho_03dez"
NOMES = ("F1", "I", "J")
SPEC = {"F1": CP.SPEC["F1"], "I": CP.SPEC["I"],
        "J": dict(O=dict(s=0.98, asp=1.15, th=2, base=41.5, piso=1.7, peso=3.95), D=dict(s=1.08, asp=1.15, base=41.5, peso=4.6),
                  R=dict(s=0.96, asp=1.06, th=5.43, base=54.0, peso=3.8), E=dict(s=0.96, asp=1.2, th=-2, base=64.5, peso=4.1, dx=0.25))}
DESCR = {"F1": "controle — matriz F1 aprovada, intacta", "I": CP.DESCR["I"] + " (controle da rodada anterior)",
         "J": "família condensada como o ROTTEN: O, D, R, E estreitados e com peso redistribuído; D coluna, R leve, E fecha; P mantido"}
IGUAL_A = {"I": REC / "podre_lettering_composicao_03dez/I/ORN149_ornament_I.png"}


def tapa_furos(o, reg):
    """Furo de alfa no contorno vermelho entre letras (o fundo transparente de fora da arte "vaza" por 1 px quando o vão P–O abre):
    pixel da região das letras com alfa < 64 e os 8 vizinhos com alfa >= 150 recebe a média ponderada por alfa dos vizinhos, levada à
    cor MAIS PRÓXIMA JÁ EXISTENTE na imagem (a paleta não ganha cor nova). Os alfas parciais naturais do contorno (91–127, também na F1)
    não entram. Só pixels isolados; registrado em medidas.json."""
    o = o.copy(); a = o[..., 3].astype(int); viz = ndi.convolve((a >= 150).astype(int), np.ones((3, 3)), mode="constant") - (a >= 150)
    alvo = reg & (a < 64) & (viz == 8); pal = np.unique(o[o[..., 3] > 0].reshape(-1, 4), axis=0).astype(float); feitos = []
    for y, x in np.argwhere(alvo):
        v = o[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2].reshape(-1, 4).astype(float); w = v[:, 3:4] / 255
        m = np.concatenate([(v[:, :3] * w).sum(0) / w.sum(), [v[:, 3].mean()]]); m[3] = max(m[3], a[y, x])
        c = pal[np.argmin(((pal - m) ** 2).sum(1))].astype(np.uint8)
        feitos.append(dict(y=int(y), x=int(x), antes=o[y, x].tolist(), depois=c.tolist())); o[y, x] = c
    return o, feitos


def main():
    assert hashlib.sha256(F1P.read_bytes()).hexdigest() == SHA_F1
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); F1 = RF.ld(F1P)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LF1 = dict(np.load(D1 / "letras_8x.npz"))
    LO = dict(RF.redesenho({k: np.load(RF.L23)[f"antes_{k}"] for k in "PODRE"}),
              D=np.load(REC / "podre_lettering_rodada_final_03dez/letras_redesenho_8x.npz")["referencia_D"])
    # controle: a mesma fonte e o mesmo compositor reproduzem a F1 byte a byte
    Lc = CP.layout(SPEC["F1"], LO, LF1["P"], RS); assert all(np.array_equal(Lc[k], LF1[k]) for k in "PODRE")
    o_c, _, _, _, _, _ = RF.render(LA, LF1, base, RS); assert (o_c == F1).all()
    jp, en, ff, info, bg, pers, cranH, p0 = RF.LC.fundo_e_mascaras()
    OUT.mkdir(exist_ok=False); res = dict(descricao=DESCR, pequeno_brancura_nos_vaos={}, base_render="podre_lettering_anexo25_03dez (a mesma da F1)", F1_sha256=SHA_F1,
                                          controle_reproduz_F1_byte_a_byte=True)
    pe8 = np.kron(pers, np.ones((K, K), bool)); dpers = ndi.distance_transform_edt(~pe8) / K
    res["P_deslocamentos_inteiros"] = [dict(dy=dy, dx=dx, sobreposicao_personagem_px2=round(float((Pm & pe8).sum()) / K ** 2, 2), folga_personagem=round(float(dpers[Pm].min()), 2),
                                            topo=round(np.nonzero(Pm.any(1))[0].min() / K, 2), P_O_menor=RF.par(Pm, LF1["O"])["menor"])
                                       for dy in (-1, 0, 1) for dx in (-1, 0, 1) for Pm in [np.roll(np.roll(LF1["P"], dy * K, 0), dx * K, 1)]]
    res["EN"] = dict(letras={k: dict(RF.geo(m), **CP.radial(m), traco_p50=RF.anatomia(m)["traco_p50"], larg_sobre_alt=round(RF.geo(m)["larg"] / RF.geo(m)["alt"], 2)) for k, m in RS.EN.items()},
                     vaos=RF.kern(RS.EN, [("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N")]))
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    for n in NOMES:
        d = OUT / n; d.mkdir()
        if n == "F1":
            L = LF1; o = F1.copy(); shutil.copyfile(F1P, d / "ORN149_ornament_F1.png"); (d / "ORN149_ornament_F1.png").chmod(0o444)
            reg = np.zeros((128, 128), bool); pal = None
        else:
            L = CP.layout(SPEC[n], LO, LF1["P"], RS); assert np.array_equal(L["P"], LF1["P"])
            o, reg, comps, _, _, pal = RF.render(LA, L, base, RS)
            if n not in IGUAL_A:
                o, tapados = tapa_furos(o, reg); res.setdefault("furos_tapados", {})[n] = tapados
            RF.salva(d / f"ORN149_ornament_{n}.png", o)
            if n in IGUAL_A:   # irmã já apresentada: tem de sair idêntica
                assert (d / f"ORN149_ornament_{n}.png").read_bytes() == IGUAL_A[n].read_bytes(), n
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
        res["pequeno_brancura_nos_vaos"][n] = {a + b_: DV.vale_entre(L, a, b_, sp)["brancura_no_vao"] for a, b_ in ("PO", "OD", "DR", "RE")}
        ct, _, _ = DV.cut_A(Lp, op, o); RF.salva(d / "SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png", ct)
        b = p.read_bytes(); paleta = np.unique(o.reshape(-1, 4), axis=0)
        regF1 = np.array(Image.open(D1 / "mascara_regiao.png").convert("L")) > 0
        r = dict(candidata=DESCR[n], spec=SPEC[n], letras=CP.medidas_letras(L, RS), vaos=RF.kern(L),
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
        res[n]["letras"] = {k: dict({q: v[q] for q in ("alt", "larg", "inclinacao_graus", "traco_p50", "topo", "base", "raio", "angulo")}, larg_sobre_alt=round(v["larg"] / v["alt"], 2)) for k, v in r["letras"].items()}
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({n: {k: res[n][k] for k in ("px_diferentes_de_F1", "fora_das_regioes_identico_a_F1", "regioes_protegidas_identicas_a_F1", "P_personagem", "ciclo_gim", "hashes")}
                      for n in NOMES}, ensure_ascii=False, default=float))



if __name__ == "__main__":
    main()
