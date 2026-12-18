#!/usr/bin/env python3
"""CG302A — VARIANTE DE CAPITALIZAÇÃO para avaliação (21/11): "História Alternativa" + "Mudança de Perspectiva". Só estudo; nada aprovado.
Parte da APROVADA VIGENTE (CG302A_pt_APROVADA_sup_ud_de_21nov.png) e troca SÓ duas letras pelas maiúsculas AUTÊNTICAS da mesma
composição JP do disco: "A" de "Another" (máscara AS) e "P" de "Perspective" (máscara CP, o mesmo glifo já gravado na aprovação).
Colocação = regra do pipeline aprovado (cg302a_pt.compor): espaço = vão visual de 5 px (tinta > 0,15); par novo = par original
análogo ("An" = 1, "Pe" = 1); TODOS os demais vãos e ajustes aprovados (i-a +1, n-a +1, s-ã, u-d −1, d-e +1 …) intactos — as letras
seguintes só deslizam em bloco (inferior alinhada à esquerda em x 321; superior alinhada à direita, fim em x 249). Desenho pelo
mesmo método das variantes aprovadas (fundo limpo aprovado, sombra K do arquivo, paleta da própria aprovada, fora da região = byte a byte).
Conferência MANUAL dos pares novos contra os pares ORIGINAIS da mesma composição JP (medidos nas máscaras):
  "a␣A" × espaços originais "r␣S" / "y␣i" · "Al" × "An" · "e␣P" × "g␣P" (o mesmo P) · "Pe" × "Pe" (o mesmo par do original)
DUAS VARIANTES (nenhuma escolhida): V1 = regra do pipeline ("Al" 1, "Pe" 1) · V2 = kerning casado com os pares ORIGINAIS medidos
("Al" 0 ≈ "An" 2,23; "Pe" 0 ≈ "Pe" 3,89 — no original o P e o e de "Perspective" se tocam).
Saídas: candidatas/_variantes_CG30x_capitalizacao/CG302A_maiusculas_V1.png / _V2.png + .json + folhas/CG302A_capitalizacao.png
  build/venv/bin/python cg302a_capitalizacao.py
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
import cg30x_pt as P  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
N = "CG302A"; DEST = C.OUT / "candidatas/_variantes_CG30x_capitalizacao"
ORIGEM_MASC = {"CP": (214, 100), "AS": (230, 318)}       # (y, x) da máscara na textura


def camada(g, xn, L=520):
    W = np.zeros((g.shape[0], L)); n0 = int(np.where((g > 0.5).any(0))[0].min()); W[:, xn - n0:xn - n0 + g.shape[1]] = g; return W


def medir(A, B):
    na, nb = np.where((A > 0.5).any(0))[0].max(), np.where((B > 0.5).any(0))[0].min(); comp = 1 - (1 - A) * (1 - B); lin = []; ef = []; pontes = 0
    for y in range(A.shape[0]):
        ra, rb = np.where(A[y] > 0.5)[0], np.where(B[y] > 0.5)[0]
        if len(ra) and len(rb):
            xa, xb = ra.max(), rb.min(); lin.append(int(xb - xa - 1)); pontes += int((comp[y, xa + 1:xb] > 0.5).sum())
            ef.append(float((1 - comp[y, xa + 1:xb]).sum()) if xb > xa + 1 else 0.0)
    la, lb = np.where((A > 0.15).any(0))[0].max(), np.where((B > 0.15).any(0))[0].min()
    ta, tb = A > 0.02, B > 0.02; viz = np.zeros_like(ta)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            viz |= np.roll(np.roll(ta, dy, 0), dx, 1)
    return dict(vao_nucleo=int(nb - na - 1), min_por_linha=min(lin) if lin else None, efetivo=round(float(np.mean(np.minimum(ef, 12))), 2) if ef else None,
                vao_visual_tinta015=int(lb - la - 1), compartilhados=int((ta & tb).sum()), encostados=int((viz & tb).sum()), pontes=pontes)


def par_original(k, i):
    """par i-1, i da máscara original k (cada letra = seu núcleo ± antisserrilhado; só a coluna entre os núcleos pode ser das duas)"""
    M = np.load(C.TST / "mascaras.npz")[k]; info = json.load(open(C.TST / "mascaras.json"))[k]; seg = P.segmentar(M, info["texto"])
    (ca, _, _, (a0, a1), _), (cb, _, _, (b0, b1), _) = seg[i - 1], seg[i]
    A = np.zeros_like(M); B = np.zeros_like(M); fa = min(a1 + 1, b0 - 1); ib = max(b0 - 1, a1 + 1)
    A[:, a0 - 1:fa + 1] = M[:, a0 - 1:fa + 1]; B[:, ib:b1 + 2] = M[:, ib:b1 + 2]
    return ca + cb, medir(A, B), (a0, b1)


def par_pt(Z, letras, i):
    (ca, xa), (cb, xb) = letras[i - 1], letras[i]; return medir(camada(Z[ca], xa), camada(Z[cb], xb))


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    apr = AU.rgba(C.OUT / "candidatas/_pt_CG30x" / AU.APROV[N]).astype(int); B = AU.fundo(N).astype(int)
    assert AU.APROV[N] == "CG302A_pt_APROVADA_sup_ud_de_21nov.png"
    Zf = np.load(C.TST / f"{N}_pt_manual_glifos.npz"); Z = {chr(int(k[1:])): Zf[k] for k in Zf.files}; Gj = EM.glifo_A(); Z["A"] = Gj["A"]["w"]
    assert np.array_equal(Gj["P"]["w"], Z["P"])
    orig = {"g␣P (CP)": par_original("CP", 8), "Pe (CP)": par_original("CP", 9), "pe (CP)": par_original("CP", 13),
            "r␣S (AS)": par_original("AS", 7), "y␣i (AS)": par_original("AS", 12), "An (AS)": par_original("AS", 1)}
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {f"{N}.gim"})
    res = {}
    for nome, vaos in (("V1", {"Al": ("An", 1), "Pe": ("Pe", 1)}), ("V2", {"Al": ("An", 0), "Pe": ("Pe", 0)})):
        EM.VAO_ORIG.clear(); EM.VAO_ORIG.update(vaos)
        out = apr.copy(); det = {}; antes_depois = {}
        for faixa, idx, nova in (("inferior", 8, "A"), ("superior", 9, "P")):
            letras = AU.pos_vigentes(N, faixa); novas, d = EM.trocar(letras, Z, faixa, idx, nova)
            out, reg, q, _, _ = EM.desenhar(out, B, Z, faixa, letras, novas, V.K[N][0 if faixa == "superior" else 1])
            det[faixa] = dict(d, letras_antes=letras, letras_depois=novas, quantizacao_max=round(max(q), 1))
            antes_depois[faixa] = {f"{letras[i - 1][0]}{'␣' if i == idx else ''}{letras[i][0]}→{novas[i - 1][0]}{'␣' if i == idx else ''}{novas[i][0]}":
                                   dict(antes=par_pt(Z, letras, i), depois=par_pt(Z, novas, i)) for i in (idx, idx + 1)}
        p = DEST / f"{N}_maiusculas_{nome}.png"; Image.fromarray(out.astype(np.uint8), "RGBA").save(p); b = p.read_bytes()
        gim, aviso = encode_to_gim(b, fmt[f"{N}.gim"])
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        alt = (out != apr).any(-1); ys, xs = np.where(alt)
        info = dict(variante=nome, vaos_novos={k: v[1] for k, v in vaos.items()}, aprovada_base=AU.APROV[N], md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(),
                    px_alterados=int(alt.sum()), regiao=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                    alfa_identico=bool((out[..., 3] == apr[..., 3]).all()), cores=len(np.unique(out.reshape(-1, 4), axis=0)), cores_aprovada=len(np.unique(apr.reshape(-1, 4), axis=0)),
                    cores_novas=len({tuple(c) for c in out.reshape(-1, 4)} - {tuple(c) for c in apr.reshape(-1, 4)}), ciclo_gim_px=int((dd != out).any(-1).sum()), aviso_gim=bool(aviso),
                    trocas={k: {kk: vv for kk, vv in v.items() if kk not in ("letras_antes", "letras_depois")} for k, v in det.items()},
                    pares_pt=antes_depois, pares_originais={k: v[1] for k, v in orig.items()},
                    letras={k: dict(antes=v["letras_antes"], depois=v["letras_depois"]) for k, v in det.items()})
        json.dump(info, open(DEST / f"{N}_maiusculas_{nome}.json", "w"), indent=1, ensure_ascii=False, default=float)
        res[nome] = (out, info)
        print(nome, {k: v for k, v in info.items() if k not in ("trocas", "pares_pt", "pares_originais", "letras")})
        for f, dd_ in antes_depois.items():
            for k, v in dd_.items():
                print("  ", f, k, "depois", v["depois"])
    folha(apr, res, orig)


def folha(apr, res, orig):
    def br(im):
        f = Image.new("RGBA", im.size, (255, 255, 255, 255)); return Image.alpha_composite(f, im.convert("RGBA")).convert("RGB")
    jp = br(Image.open(C.JP2 / f"image_event__{N}.gim.png")); en = br(Image.open(C.EN2 / f"image_event__{N}.gim.png"))
    vig = br(Image.fromarray(apr.astype(np.uint8), "RGBA")); v1 = br(Image.fromarray(res["V1"][0].astype(np.uint8), "RGBA")); v2 = br(Image.fromarray(res["V2"][0].astype(np.uint8), "RGBA"))
    i1, i2 = res["V1"][1], res["V2"][1]; LARG = 3200
    itens = [("JP original", jp), ("EN original", en), ("PT VIGENTE (aprovada)", vig), ("V1 — maiúsculas, regra do pipeline (Al 1 · Pe 1)", v1), ("V2 — maiúsculas, kerning dos pares originais (Al 0 · Pe 0)", v2)]
    P_ = [rot("CG302A — CAPITALIZAÇÃO “Mudança de Perspectiva” / “História Alternativa” — DUAS VARIANTES PARA AVALIAÇÃO (nenhuma aprovada) · A e P = glifos autênticos da composição JP", LARG, FL.FB, 26)]
    for nome, inf in (("V1", i1), ("V2", i2)):
        ti, ts = inf["trocas"]["inferior"], inf["trocas"]["superior"]
        P_.append(rot(f"{nome}: inferior a→A (de “Another”) em x {ti['letra_nova'][1]}, “lternativa” desliza {ti['deslocamento_bloco']:+d} px (início x 321 fixo; fim {ti['x_fim_antigo']}→{ti['x_fim_novo']}) · "
                      f"superior p→P (de “Perspective”), fim x 249 fixo, início {ts['x_inicio_antigo']}→{ts['x_inicio_novo']} · {inf['px_alterados']} px alterados · alfa idêntico {inf['alfa_identico']} · "
                      f"cores novas {inf['cores_novas']} · quantização máx. {ti['quantizacao_max']}/{ts['quantizacao_max']} · PNG→GIM→PNG {inf['ciclo_gim_px']} px · md5 {inf['md5']}", LARG))
    P_.append(rot("Sombra = K do arquivo (mesmo modelo da aprovada) · fora da região redesenhada = aprovada byte a byte · base das maiúsculas = a da composição (y 227 / 244)", LARG))
    P_.append(rot("CARTÃO INTEIRO 1×", LARG, FL.FB, 22))
    P_.append(lado([pilha([rot(t[:40], 480), im.crop((0, 0, 480, 272))], 0) for t, im in itens[:3]], 20))
    P_.append(lado([pilha([rot(t[:60], 480), im.crop((0, 0, 480, 272))], 0) for t, im in itens[3:]], 20))
    P_.append(rot("FAIXAS 4× (x 60–480, y 205–256)", LARG, FL.FB, 22))
    for t, im in itens:
        P_.append(pilha([rot(t, LARG), im.crop((60, 205, 480, 256)).resize((1680, 204), Image.NEAREST)], 0))
    P_.append(rot("12× — superior “de Perspectiva” (x 80–262) e inferior “História Alternativa” (x 318–460)", LARG, FL.FB, 22))
    for t, im in itens:
        P_.append(pilha([rot(f"{t} — superior", LARG), im.crop((80, 211, 262, 237)).resize((182 * 12, 26 * 12), Image.NEAREST)], 0))
    for t, im in itens:
        P_.append(pilha([rot(f"{t} — inferior", LARG), im.crop((318, 228, 460, 254)).resize((142 * 12, 26 * 12), Image.NEAREST)], 0))
    P_.append(rot("PARES AFETADOS 24× — vigente · V1 · V2 · par ORIGINAL equivalente da mesma composição JP (medidas: vão de núcleo · efetivo · vão visual · encostados · compartilhados)", LARG, FL.FB, 22))
    def jan(im, faixa, a, b):
        y0, y1 = (213, 233) if faixa == "superior" else (230, 250); xa, xb = a - 4, b + 14
        return im.crop((xa, y0, xb, y1)).resize(((xb - xa) * 24, (y1 - y0) * 24), Image.NEAREST)
    def jan_orig(k, rng):
        y, x = ORIGEM_MASC[k]; y0, y1 = (213, 233) if k == "CP" else (230, 250)
        return jp.crop((x + rng[0] - 3, y0, x + rng[1] + 3, y1)).resize(((rng[1] - rng[0] + 6) * 24, (y1 - y0) * 24), Image.NEAREST)
    def txt(m):
        return f"núcleo {m['vao_nucleo']} · ef. {m['efetivo']} · visual {m['vao_visual_tinta015']} · encost. {m['encostados']} · compart. {m['compartilhados']}"
    for faixa, i, j, oriks in (("superior", 9, 0, ("g␣P (CP)",)), ("superior", 10, 1, ("Pe (CP)",)), ("inferior", 8, 0, ("r␣S (AS)", "y␣i (AS)")), ("inferior", 9, 1, ("An (AS)",))):
        k1 = list(i1["pares_pt"][faixa])[j]; k2 = list(i2["pares_pt"][faixa])[j]
        m0, m1, m2 = i1["pares_pt"][faixa][k1]["antes"], i1["pares_pt"][faixa][k1]["depois"], i2["pares_pt"][faixa][k2]["depois"]
        P_.append(rot(f"{k1}:  vigente {txt(m0)}  |  V1 {txt(m1)}  |  V2 {txt(m2)}", LARG, FL.FB, 15))
        P_.append(rot("      " + "  |  ".join(f"ORIGINAL {o}: {txt(orig[o][1])}" for o in oriks), LARG, FL.FB, 15))
        la, l1, l2 = i1["letras"][faixa]["antes"], i1["letras"][faixa]["depois"], i2["letras"][faixa]["depois"]
        P_.append(lado([pilha([rot("vigente", 300), jan(vig, faixa, la[i - 1][1], la[i][1])], 0), pilha([rot("V1", 300), jan(v1, faixa, l1[i - 1][1], l1[i][1])], 0),
                        pilha([rot("V2", 300), jan(v2, faixa, l2[i - 1][1], l2[i][1])], 0)] +
                       [pilha([rot(f"original {o}", 300), jan_orig(o.split("(")[1][:2], orig[o][2])], 0) for o in oriks], 20))
    for nome, (out, inf) in res.items():
        alt = (out != apr).any(-1); mp = np.full((272, 480, 3), 255, np.uint8); mp[np.array(vig)[:, :480].sum(-1) < 700] = (210, 210, 210); mp[alt[:, :480]] = (230, 0, 0)
        P_.append(rot(f"MAPA DOS PIXELS MODIFICADOS — vigente → {nome}: {inf['px_alterados']} px, x {inf['regiao'][0]}–{inf['regiao'][2]}, y {inf['regiao'][1]}–{inf['regiao'][3]}", LARG, FL.FB, 20))
        P_.append(Image.fromarray(mp[200:260, 60:480]).resize((1680, 240), Image.NEAREST))
    o = FL.F / "CG302A_capitalizacao.png"; pilha(P_, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
