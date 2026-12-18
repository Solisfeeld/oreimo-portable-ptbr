#!/usr/bin/env python3
"""CG303A–CG311A — CAPITALIZAÇÃO DA FAIXA SUPERIOR: "Mudança de perspectiva" → "Mudança de Perspectiva" (21/11). Só proposta.
Um arquivo por vez (argumento). Parte da APROVADA VIGENTE do arquivo e troca SÓ o "p" pelo "P" AUTÊNTICO de "Perspective" (máscara CP;
o mesmo glifo da CG302A V1 aprovada), com a MESMA regra escolhida pelo Mike na CG302A (V1): espaço e␣P = vão visual de 5 px (tinta > 0,15),
"Pe" = 1; faixa alinhada à direita (fim x 249 fixo) → "Mudança de" desliza 1 px para a esquerda; demais vãos e ajustes aprovados intactos.
Faixa inferior NÃO é tocada (conferido byte a byte). Desenho = mesmo método das variantes aprovadas (fundo limpo aprovado do arquivo,
sombra K do arquivo, paleta da própria aprovada, fora da região redesenhada = aprovada byte a byte).
Saídas: candidatas/_variantes_CG30x_capitalizacao/<CG>_maiusculas_sup.png + .json + folhas/<CG>_capitalizacao.png
  build/venv/bin/python cg30x_capitalizacao_sup.py CG303A
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402
import cg30x_variantes_espacamento as V  # noqa: E402
import cg30x_estudo_maiusculas as EM  # noqa: E402
import cg302a_capitalizacao as CC  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
DEST = C.OUT / "candidatas/_variantes_CG30x_capitalizacao"
BANDA_INF = (228, 256, 300, 480)                         # y0, y1, x0, x1 — região da faixa inferior (conferência de intacta)


def main(N):
    apr_nome = AU.APROV[N]; assert "maiusculas" not in apr_nome, "o arquivo já tem a capitalização"
    apr = AU.rgba(C.OUT / "candidatas/_pt_CG30x" / apr_nome).astype(int); B = AU.fundo(N).astype(int)
    Zf = np.load(C.TST / f"{N}_pt_manual_glifos.npz"); Z = {chr(int(k[1:])): Zf[k] for k in Zf.files}
    Z302 = np.load(C.TST / "CG302A_pt_manual_glifos.npz")
    if "P" not in Z:
        Z["P"] = Z302["c80"]                                                     # o MESMO P (máscara CP) da CG302A V1 aprovada
    assert np.array_equal(Z["P"], Z302["c80"]), "P diferente do da CG302A"
    EM.VAO_ORIG.clear(); EM.VAO_ORIG.update({"Pe": ("Pe", 1)})                 # a regra da V1 escolhida na CG302A
    letras = AU.pos_vigentes(N, "superior"); idx = [i for i, (c, _) in enumerate(letras) if c == "p"][0]
    novas, d = EM.trocar(letras, Z, "superior", idx, "P")
    ref302 = AU.pos_vigentes("CG302A", "superior"); assert [list(x) for x in novas] == [list(x) for x in ref302], "posições ≠ CG302A V1 aprovada"
    out, reg, q, _, _ = EM.desenhar(apr, B, Z, "superior", letras, novas, V.K[N][0])
    p = DEST / f"{N}_maiusculas_sup.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p); b = p.read_bytes()
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{N}.gim"})
    gim, aviso = encode_to_gim(b, fmt[f"{N}.gim"])
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    alt = (out != apr).any(-1); ys, xs = np.where(alt); y0, y1, x0, x1 = BANDA_INF
    pares = {f"{letras[i - 1][0]}{'␣' if i == idx else ''}{letras[i][0]}→{novas[i - 1][0]}{'␣' if i == idx else ''}{novas[i][0]}":
             dict(antes=CC.par_pt(Z, letras, i), depois=CC.par_pt(Z, novas, i)) for i in (idx, idx + 1)}
    orig = {"g␣P (CP)": CC.par_original("CP", 8), "Pe (CP)": CC.par_original("CP", 9)}
    info = dict(arquivo=N, aprovada_base=apr_nome, md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(), px_alterados=int(alt.sum()),
                regiao=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], faixa_inferior_intacta=bool((out[y0:y1, x0:x1] == apr[y0:y1, x0:x1]).all()),
                nada_alterado_abaixo_de_y237=bool(not alt[237:].any()), alfa_identico=bool((out[..., 3] == apr[..., 3]).all()),
                cores=len(np.unique(out.reshape(-1, 4), axis=0)), cores_aprovada=len(np.unique(apr.reshape(-1, 4), axis=0)),
                cores_novas=len({tuple(c) for c in out.reshape(-1, 4)} - {tuple(c) for c in apr.reshape(-1, 4)}), quantizacao_max=round(max(q), 1),
                quantizacao_media=round(float(np.mean(q)), 2), ciclo_gim_px=int((dd != out).any(-1).sum()), aviso_gim=bool(aviso), sombra_K=V.K[N][0],
                troca={k: v for k, v in d.items()}, posicoes_iguais_a_CG302A_V1=True, pares=pares, pares_originais={k: v[1] for k, v in orig.items()},
                letras=dict(antes=letras, depois=novas))
    json.dump(info, open(DEST / f"{N}_maiusculas_sup.json", "w"), indent=1, ensure_ascii=False, default=float)
    print({k: v for k, v in info.items() if k not in ("pares", "pares_originais", "letras", "troca")})
    for k, v in pares.items():
        print(" ", k, "antes", v["antes"], "| depois", v["depois"])
    for k, v in orig.items():
        print("  ORIGINAL", k, v[1])
    folha(N, apr, out, info, orig)


def folha(N, apr, out, info, orig):
    def br(im):
        f = Image.new("RGBA", im.size, (255, 255, 255, 255)); return Image.alpha_composite(f, im.convert("RGBA")).convert("RGB")
    jp = br(Image.open(C.JP2 / f"image_event__{N}.gim.png")); en = br(Image.open(C.EN2 / f"image_event__{N}.gim.png"))
    vig = br(Image.fromarray(apr.astype(np.uint8), "RGBA")); nov = br(Image.fromarray(out.astype(np.uint8), "RGBA"))
    c302 = br(Image.open(C.OUT / "candidatas/_pt_CG30x/CG302A_pt_APROVADA_maiusculas_V1_21nov.png"))
    LARG = 3000; t = info["troca"]
    itens = [("JP original", jp), ("EN original", en), ("PT VIGENTE (aprovada)", vig), ("PT com “Mudança de Perspectiva”", nov)]
    P_ = [rot(f"{N} — CAPITALIZAÇÃO DA FAIXA SUPERIOR “Mudança de Perspectiva” (proposta; NÃO aprovada) · P autêntico de “Perspective” · mesma regra da CG302A V1 aprovada", LARG, FL.FB, 26),
          rot(f"p→P em x {t['letra_nova'][1]} · fim da faixa x 249 fixo · “Mudança de” desliza −1 px (início {t['x_inicio_antigo']}→{t['x_inicio_novo']}) · posições IDÊNTICAS às da CG302A V1 aprovada · "
              f"{info['px_alterados']} px alterados (x {info['regiao'][0]}–{info['regiao'][2]}, y {info['regiao'][1]}–{info['regiao'][3]})", LARG),
          rot(f"verificação: faixa inferior intacta {info['faixa_inferior_intacta']} · nada alterado abaixo de y 237 {info['nada_alterado_abaixo_de_y237']} · alfa idêntico {info['alfa_identico']} · cores {info['cores']} (aprovada {info['cores_aprovada']}, novas {info['cores_novas']}) · "
              f"sombra K {info['sombra_K']} (a do arquivo) · quantização máx./média {info['quantizacao_max']}/{info['quantizacao_media']} · PNG→GIM→PNG {info['ciclo_gim_px']} px · md5 {info['md5']}", LARG)]
    P_.append(rot("CARTÃO INTEIRO 1×", LARG, FL.FB, 22))
    P_.append(lado([pilha([rot(tt, 480), im.crop((0, 0, 480, 272))], 0) for tt, im in itens], 20))
    P_.append(rot("FAIXAS 4× (x 60–480, y 205–256)", LARG, FL.FB, 22))
    for tt, im in itens:
        P_.append(pilha([rot(tt, LARG), im.crop((60, 205, 480, 256)).resize((1680, 204), Image.NEAREST)], 0))
    P_.append(rot("12× — faixa superior (x 80–262) · + a CG302A V1 aprovada para conferir que a faixa comum ficou igual", LARG, FL.FB, 22))
    for tt, im in itens + [("CG302A V1 APROVADA (referência da faixa comum)", c302)]:
        P_.append(pilha([rot(tt, LARG), im.crop((80, 211, 262, 237)).resize((182 * 12, 26 * 12), Image.NEAREST)], 0))
    P_.append(rot("PARES AFETADOS 24× — vigente · nova · par ORIGINAL equivalente (mesma composição JP)", LARG, FL.FB, 22))
    def txt(m):
        return f"núcleo {m['vao_nucleo']} · ef. {m['efetivo']} · visual {m['vao_visual_tinta015']} · encost. {m['encostados']} · compart. {m['compartilhados']} · pontes {m['pontes']}"
    la, ln = info["letras"]["antes"], info["letras"]["depois"]; idx = [i for i, (c, _) in enumerate(ln) if c == "P"][0]
    for j, (i, o) in enumerate(((idx, "g␣P (CP)"), (idx + 1, "Pe (CP)"))):
        k = list(info["pares"])[j]; m = info["pares"][k]
        P_.append(rot(f"{k}: vigente {txt(m['antes'])}  |  nova {txt(m['depois'])}", LARG, FL.FB, 15))
        P_.append(rot(f"      ORIGINAL {o}: {txt(orig[o][1])}", LARG, FL.FB, 15))
        jan = lambda im, a, b_: im.crop((a - 4, 213, b_ + 14, 233)).resize(((b_ + 18 - a) * 24, 20 * 24), Image.NEAREST)
        rng = orig[o][2]
        P_.append(lado([pilha([rot("vigente", 300), jan(vig, la[i - 1][1], la[i][1])], 0), pilha([rot("nova", 300), jan(nov, ln[i - 1][1], ln[i][1])], 0),
                        pilha([rot(f"original {o}", 300), jp.crop((100 + rng[0] - 3, 213, 100 + rng[1] + 3, 233)).resize(((rng[1] - rng[0] + 6) * 24, 20 * 24), Image.NEAREST)], 0)], 20))
    alt = (out != apr).any(-1); mp = np.full((272, 480, 3), 255, np.uint8); mp[np.array(vig)[:, :480].sum(-1) < 700] = (210, 210, 210); mp[alt[:, :480]] = (230, 0, 0)
    P_.append(rot(f"MAPA DOS PIXELS MODIFICADOS (vermelho): {info['px_alterados']} px — só “Mudança de P”; faixa inferior sem nenhum pixel alterado", LARG, FL.FB, 22))
    P_.append(Image.fromarray(mp[200:260, 60:480]).resize((1680, 240), Image.NEAREST))
    o_ = FL.F / f"{N}_capitalizacao.png"; pilha(P_, 10).save(o_); print(o_, Image.open(o_).size)


if __name__ == "__main__":
    main(sys.argv[1])
