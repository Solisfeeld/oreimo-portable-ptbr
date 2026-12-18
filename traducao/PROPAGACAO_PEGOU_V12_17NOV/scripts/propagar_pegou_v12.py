#!/usr/bin/env python3
"""Propagação do "Pegou!" v12 (17/11, autorizada pelo Mike) — candidatas ISOLADAS, nada oficial é alterado.

Usa o gerador congelado da v12 SEM alteração: importa RETOMADA_CORRECOES_15NOV/scripts/pegou_v12.py (conferido, md5 a md5,
igual à cópia congelada _intermediarias/pegou_ESCOLHIDA_v12_atual/) e monta o desenho-mestre com os parâmetros da escolha
(altura 44, largura 118, hastes 50 %). Cada cut-in = o mesmo corpo de refazer_pegou.main() (estilo do "Get!" do próprio
cut-in, composição, teto da cor pré-multiplicada, libimagequant 256 cores, conserto dos pixels mal quantizados), com
rp.camada = pegou_v12.camada_v12 — exatamente o caminho que gerou as 3 amostras escolhidas. O corpo foi copiado aqui só para
poder trocar a BASE dos dois emblemas (ícone LUTAR/DEFENDER aprovado); a prova de que a cópia é fiel é a reprodução
byte a byte das 3 amostras (D1 05, D1 10, D2 113), feita antes de gravar qualquer candidata (o script aborta se divergir).

Posição (a ÚNICA coisa que muda por cut-in; translação de px inteiros): o "Get!" JP é o mesmo desenho, na mesma caixa, em
59 dos 63 cut-ins do D1 e em 53 (+3 de máscara contaminada) dos 56 do D2 (medição de 16/11, get_d{1,2}.json) ⇒ mesma caixa,
mesma posição da amostra aprovada do disco (D1: CUT_ORN05/10 → X 1, Y 75; D2: CUT_ORN113 → X 2, Y 78); caixa transladada
(D1 23/28/29/57: +1, +4) ⇒ posição transladada, dentro dos limites da v12 (contorno e sombra no quadro: y1 ≤ 128 − 2 − dy da
sombra). Implementado pela própria regra da v12 (camada_v12) aplicada à máscara do "Get!" da amostra transladada + o ajuste
−1 da amostra. A medida pixel a pixel (medir_png_letreiro) do centro visual PT − JP é só REGISTRADA: varia ±0,4 px com a arte
atrás das letras, não com o "Get!" (por isso não decide a posição). Exceção: D1 CUT_ORN47 ("Get!" próprio, condensado) —
regra da v12 + ajuste −2…+2 pela medida pixel a pixel; candidata só isolada (edição do Mike preservada na oficial).

  build/venv/bin/python propagar_pegou_v12.py DISCO SAIDA [--ks 5,10]      (um processo por disco: o Disco 2 troca o módulo)
Saída: SAIDA/D{n}/CUT_ORNk.png, SAIDA/medidas_d{n}.json, SAIDA/log_d{n}.txt; D1 47 vai para SAIDA/excecoes/ (só candidata).
"""
import argparse, contextlib, hashlib, io, json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
RC = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"
CONG = RC / "_intermediarias/pegou_ESCOLHIDA_v12_atual"
sys.path.insert(0, str(RC / "scripts"))
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))

EMBLEMA = {153: RC / "recursos/emblema/d2_ORN153_ornament_v2.png", 154: RC / "recursos/emblema/d2_ORN154_ornament_v2.png"}
AMOSTRAS = {("1", 5): "D1/CUT_ORN05.png", ("1", 10): "D1/CUT_ORN10.png", ("2", 113): "D2/CUT_ORN113.png"}
AJ_AMOSTRA = -1          # escolhido em 16/11 nas 3 amostras (--ajuste-x 5:-1,10:-1,113:-1)
ADJS = (-2, -1, 0, 1, 2)
# caixa do "Get!" JP de cada cut-in: medição de 16/11 (medir_get_todos.py → _intermediarias/pegou_v12/get_d{1,2}.json).
# 117, 118 e 137 (D2): a máscara foi contaminada pela arte laranja / corações (caixas 13–127×62–123, 13–114×65–123,
# 13–114×80–121); conferido visualmente (folha validacao/D2_117_118_137_posicao_pela_mascara_contaminada_ANTES.png: JP | v4 | 1ª passada): o "Get!" é o padrão do disco.
CAIXA_FORCADA = {("2", 117): (13, 114, 80, 123), ("2", 118): (13, 114, 80, 123), ("2", 137): (13, 114, 80, 123)}
AMOSTRA_DISCO = {"1": 5, "2": 113}


def md5b(b):
    return hashlib.md5(b).hexdigest()


def md5f(p):
    return md5b(Path(p).read_bytes())


def confere_congelado():
    soma = {l.split()[1]: l.split()[0] for l in (CONG / "MD5SUMS").read_text().splitlines() if l.strip()}
    for f in ("pegou_v9.py", "pegou_v10.py", "pegou_v11.py", "pegou_v12.py", "ajuste_letras_ref5.py"):
        assert md5f(RC / "scripts" / f) == soma[f], f"script ativo ≠ congelado: {f}"
    assert md5f(RC / "_intermediarias/pegou_v11/ajuste_ref5.json") == soma["ajuste_ref5.json"], "ajuste_ref5.json ≠ congelado"
    return soma


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("disco", choices=("1", "2")); ap.add_argument("saida"); ap.add_argument("--ks", default="")
    # ajuste fino 17/11 (pedido do Mike): base trocada (emblemas 14 px, cartão ORN118) e topo no topo do "Get!" (D1 23/28/29/57)
    ap.add_argument("--base", action="append", default=[], help="k=PNG: base (ícone) aprovada/candidata no lugar do ícone JP")
    ap.add_argument("--proporcao", default="", help="d,T: AMOSTRA de proporção (17/11) — descendente do g × d e palavra escalada só na "
                                                    "vertical até T px (proporcao_mestre.transforma); só depois da prova de reprodução")
    ap.add_argument("--topo-get", default="", help="k,...: letra com o topo no topo do 'Get!' JP mesmo que a sombra encoste na borda "
                                                   "(como o próprio 'Get!' JP desses cut-ins)")
    a = ap.parse_args()
    soma = confere_congelado()
    for b in a.base:
        kk, pp = b.split("=", 1); EMBLEMA[int(kk)] = Path(pp).resolve()
    TOPO_GET = {int(v) for v in a.topo_get.split(",") if v}
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    log = open(sai / f"log_d{a.disco}.txt", "w", encoding="utf-8")

    def L(*x):
        s = " ".join(str(v) for v in x); print(s); log.write(s + "\n"); log.flush()

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pegou_v12 as v12
        rp = v12.rp
        if a.disco == "2":
            import disco2_imagens as d2
        import ornamentos as o
    L("importação:", buf.getvalue().strip().replace("\n", " | ")[:300])
    # ---------------- desenho-mestre (idêntico a pegou_v12.main)
    with contextlib.redirect_stdout(buf):
        img, par = v12.mestre(44, 118, 0.5)
    HR, K = v12.HR, v12.K
    m1 = v12.para_1x(img)
    m4 = cv2.resize(np.pad(img.astype(np.float32), ((HR, HR), (HR, HR)))[:m1.shape[0] * HR, :m1.shape[1] * HR],
                    (m1.shape[1] * K, m1.shape[0] * K), interpolation=cv2.INTER_AREA)
    v12.MESTRE.update(m1=m1, m4=m4, par=par)
    np.save(sai / "mestre_1x.npy", m1)
    assert md5f(sai / "mestre_1x.npy") == soma["mestre_1x.npy"], "mestre ≠ congelado"
    L(f"mestre: {par['larg']:.0f} × {par['alt']:.0f} px, c {par['c']:.4f}, k {par['k']:.4f}, md5 mestre_1x.npy = congelado ({soma['mestre_1x.npy']})")
    rp.camada = v12.camada_v12

    # ---------------- bases (iguais às de refazer_pegou.main)
    with contextlib.redirect_stdout(buf):
        if a.disco == "2":
            bases = {k: d2.sim_nao(k, t)[0] for k, t in d2.SIM_NAO.items()}
            artes = {}
            ks = list(d2.CUTS)
            desce = 1.0
        else:
            limpa29 = o.novo(so_base=True)
            bases, artes = {29: limpa29}, {29: limpa29}
            ks = list(range(1, 65))           # inclui o 47 → só candidata isolada (exceção)
            desce = 2.0
    if a.ks:
        ks = [int(k) for k in a.ks.split(",")]

    def compor(k, adj, base=None, miolo_pos=None, sombra_pos=None):
        """corpo de refazer_pegou.main() para um k (com camada_v12), base trocável. miolo_pos: máscara do "Get!" usada SÓ
        para a posição (camada_v12 lê de est só miolo/espessura/sombra); a composição usa sempre o estilo do próprio cut-in"""
        v12.AJUSTE_X.clear(); v12.AJUSTE_X[k] = adj
        est = o.estilo_get(k, artes.get(k))
        est_pos = est if miolo_pos is None else {**est, "miolo": miolo_pos}
        if sombra_pos is not None:
            est_pos = {**est_pos, "sombra": sombra_pos}
        cl, cf, info = rp.camada(est_pos, 1.0, 24, 0.85, desce)
        Bpm = o._pm(base if base is not None else bases.get(k, o.grande(k))) / 255
        P = o._compor_get(est, cl, cf, Bpm)
        if sombra_pos is not None:
            # a sombra que passa da borda de baixo "dá a volta" para o topo na composição (deslocamento circular): as linhas
            # 0–5 (onde a letra nunca chega) voltam à base — a sombra além da borda é simplesmente cortada, como no "Get!" JP
            P[:6] = Bpm[:6]
        P[..., :3] = np.minimum(P[..., :3], P[..., 3:4])
        im = Image.fromarray(o._de_pm(P * 255), "RGBA")
        orig = np.array(im).astype(int)
        q = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE)
        im = q.convert("RGBA")
        qa = np.array(im).astype(int)
        ruins = np.abs(qa - orig).max(-1) > 60
        n_ruins = int(ruins.sum())
        if ruins.any():
            pal = np.unique(qa.reshape(-1, 4), axis=0)
            pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
            alvo = orig[ruins]
            idx = ((pre(alvo.astype(float))[:, None] - pre(pal.astype(float))[None]) ** 2).sum(2).argmin(1)
            qa[ruins] = pal[idx]
            im = Image.fromarray(qa.astype(np.uint8), "RGBA")
        # métricas no espaço pré-multiplicado (RGB de pixel 100 % transparente não conta)
        prem = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
        erro_q = float(np.abs(prem(np.array(im).astype(float)) - prem(orig.astype(float))).max())
        n_vis = int((ruins & ((orig[..., 3] > 0) | (qa[..., 3] > 0))).sum())
        return im, est, cl, cf, dict(info), n_vis, round(erro_q, 1)

    # ---------------- medida pixel a pixel (cópia fiel de medir_png_letreiro.mascara)
    def base_medida(k):
        if a.disco == "2":
            return d2.sim_nao(k, d2.SIM_NAO[k])[0] if k in d2.SIM_NAO else o.grande(k)
        return artes.get(k) if artes.get(k) is not None else o.grande(k)

    def mascara(img, est, B):
        C = o._pm(img) / 255
        m = np.zeros((128, 128), bool)
        for y in range(60, 128):
            G, al = est["miolo_par"](y)
            Gc, _ = est["contorno_par"](y)
            fill = np.asarray(G)[None, :] + (1 - al) * B[y, :, :3]
            d_f = np.abs(C[y, :, :3] - fill).max(-1)
            d_c = np.abs(C[y, :, :3] - np.asarray(Gc)[None, :]).max(-1)
            d_b = np.abs(C[y, :, :3] - B[y, :, :3]).max(-1)
            m[y] = (d_f < d_c) & (d_f < d_b) & (d_f < 0.22)
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))).astype(bool)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
        keep = [i for i in range(1, n) if st[i, 4] >= 6]
        return np.isin(lab, keep)

    def medida(m):
        ys, xs = np.where(m)
        if not len(xs):
            return None
        x0, x1, y0, y1 = int(xs.min()), int(xs.max() + 1), int(ys.min()), int(ys.max() + 1)
        return dict(x0=x0, x1=x1, y0=y0, y1=y1, larg=x1 - x0, alt=y1 - y0,
                    cvx=float(((x0 + x1) / 2 + xs.mean() + 0.5) / 2), cvy=float(ys.mean() + 0.5))

    # ---------------- 1) prova: reprodução byte a byte das amostras escolhidas
    for (d, k), rel in AMOSTRAS.items():
        if d != a.disco:
            continue
        im, *_ = compor(k, AJ_AMOSTRA)
        b = io.BytesIO(); im.save(b, "PNG")
        ok = md5b(b.getvalue()) == soma[rel]
        L(f"reprodução da amostra {rel}: {'IDÊNTICA' if ok else 'DIVERGE'} (md5 {md5b(b.getvalue())})")
        assert ok, f"a cópia do corpo do gerador não reproduz {rel}"

    # ---------------- 1b) amostra de proporção: troca o mestre (só eixo vertical) DEPOIS da prova de reprodução
    if a.proporcao:
        from proporcao_mestre import transforma
        d_, T_ = (float(v) for v in a.proporcao.split(","))
        img2, pinfo = transforma(img, HR, d_, T_)
        m1 = v12.para_1x(img2)
        m4 = cv2.resize(np.pad(img2.astype(np.float32), ((HR, HR), (HR, HR)))[:m1.shape[0] * HR, :m1.shape[1] * HR],
                        (m1.shape[1] * K, m1.shape[0] * K), interpolation=cv2.INTER_AREA)
        v12.MESTRE.update(m1=m1, m4=m4)
        np.save(sai / "mestre_1x_proporcao.npy", m1)
        L(f"AMOSTRA DE PROPORÇÃO: {pinfo}; mestre 1× {v12.medidas_1x(m1)}")
    # ---------------- 2) propagação
    (sai / f"D{a.disco}").mkdir(exist_ok=True)
    GET = json.load(open(RC / f"_intermediarias/pegou_v12/get_d{a.disco}.json"))
    ka = AMOSTRA_DISCO[a.disco]
    est_amostra = o.estilo_get(ka, artes.get(ka))
    CAIXA_AMOSTRA = tuple(GET[str(ka)][c] for c in ("x0", "x1", "y0", "y1"))
    L(f"amostra do disco: CUT_ORN{ka}, caixa do Get! {CAIXA_AMOSTRA}")
    med = {}
    ref_cl = ref_cf = None
    for k in ks:
        est = o.estilo_get(k, artes.get(k))
        B = o._pm(base_medida(k)) / 255
        with contextlib.redirect_stdout(buf):
            jp = o._png(f"image_cutin__CUT_ORN{k:02d}.gim.png")
        mj = medida(mascara(jp, est, B))
        cand = {}
        esp, (dxs, dys, _, _) = est["espessura"], est["sombra"]
        caixa = CAIXA_FORCADA.get((a.disco, k)) or (tuple(GET[str(k)][c] for c in ("x0", "x1", "y0", "y1")) if str(k) in GET else None)
        if caixa is not None:
            # mesma caixa de "Get!" (ou caixa transladada) ⇒ mesma posição da amostra aprovada do disco, transladada:
            # posição pela regra da v12 aplicada à máscara do "Get!" DA AMOSTRA (transladada pela diferença das caixas) + o
            # ajuste da amostra (−1). Os limites do quadro (contorno e sombra) continuam valendo (camada_v12).
            dx, dy = caixa[0] - CAIXA_AMOSTRA[0], caixa[2] - CAIXA_AMOSTRA[2]
            mpos = np.roll(np.roll(est_amostra["miolo"], dy, 0), dx, 1)
            regra = "caixa do Get! = amostra" + ("" if (dx, dy) == (0, 0) else f" transladada ({dx:+d},{dy:+d})")
            adjs = (AJ_AMOSTRA,)
        else:
            mpos, regra, adjs = None, "regra da v12 + medida pixel a pixel (Get! próprio)", ADJS
        spos = None
        if k in TOPO_GET:
            # limite vertical da v12 (y1 ≤ 128 − espessura − dy da sombra) desligado só para a posição: a letra vai à faixa do
            # "Get!" (topo = topo do "Get!"); a sombra real é desenhada e a borda do quadro corta o que passar, como no JP
            spos = (est["sombra"][0], -est["espessura"]) + tuple(est["sombra"][2:])
            regra += " · topo no topo do Get! (limite inferior da v12 desligado)"
        v12.AJUSTE_X.clear()
        X0 = v12.camada_v12({**est, **({} if mpos is None else {"miolo": mpos}), **({} if spos is None else {"sombra": spos})},
                            1.0, 24, 0.85, desce)[2]["X"]   # regra, sem ajuste
        hm, wm = v12.MESTRE["m1"].shape
        bx = np.where((v12.MESTRE["m1"] >= 0.5).any(0))[0]
        for adj in adjs:
            # limites da v12 (os mesmos de camada_v12: contorno e sombra no quadro) e do próprio quadro — fora deles, descartado
            Xa = X0 + adj
            if Xa < 0 or Xa + wm > 128 or Xa + bx.min() < esp or Xa + bx.max() + 1 > 128 - esp - dxs:
                cand[adj] = dict(valido=False, X=Xa); continue
            with contextlib.redirect_stdout(buf):
                im, _, cl, cf, info, n_ruins, erro_q = compor(k, adj, miolo_pos=mpos, sombra_pos=spos)
            mp = medida(mascara(im, est, B))
            cand[adj] = dict(valido=True, X=info["X"], Y=info["Y"], info=info, pt=mp,
                             dcx=None if (mp is None or mj is None) else mp["cvx"] - mj["cvx"], n_ruins=n_ruins, erro_q=erro_q,
                             _im=im, _cl=cl, _cf=cf)
        if caixa is not None:
            escolhido = AJ_AMOSTRA
            assert cand[escolhido]["valido"], (k, cand)
        else:
            validos = [(abs(c["dcx"]), abs(adj), adj) for adj, c in cand.items() if c["valido"] and c["dcx"] is not None]
            escolhido = min(validos)[2] if validos else 0
        c = cand[escolhido]
        nome = f"CUT_ORN{k:02d}.png" if a.disco == "1" else f"CUT_ORN{k}.png"
        if a.disco == "1" and k == 47:
            dest = sai / "excecoes/CUT_ORN47"; dest.mkdir(parents=True, exist_ok=True)
            arq = dest / "CUT_ORN47_v12_candidata.png"
        else:
            arq = sai / f"D{a.disco}" / nome
        c["_im"].save(arq)
        if k in EMBLEMA and (a.disco == "2" or k not in (153, 154)):
            # emblema: MESMA camada e posição; base = ícone LUTAR/DEFENDER aprovado (d2_ORN15x_ornament_v2.png)
            with contextlib.redirect_stdout(buf):
                ime, _, cle, cfe, infoe, nre, eqe = compor(k, escolhido, base=Image.open(EMBLEMA[k]).convert("RGBA"), miolo_pos=mpos, sombra_pos=spos)
            assert np.array_equal(cle, c["_cl"]) and np.array_equal(cfe, c["_cf"]) and infoe["X"] == c["X"]
            (sai / "D2/_sem_emblema").mkdir(exist_ok=True)
            arq.rename(sai / "D2/_sem_emblema" / nome)       # versão com o kana JP: só para a medida da posição
            ime.save(arq)
            c["n_ruins"], c["erro_q"] = nre, eqe
            c["base"] = ("emblema " if k in (153, 154) else "base trocada ") + str(EMBLEMA[k].relative_to(ROOT))
        # identidade da camada da letra (translação pura do mestre) e do contorno (= do 1º cut-in)
        X, Y = c["X"], c["Y"]; h, w = m1.shape
        cl_ok = bool(np.array_equal(c["_cl"][Y:Y + h, X:X + w], m1) and np.isclose(c["_cl"].sum(), m1.sum()))
        ys, xs = np.where(c["_cf"] > 0)
        crop_cf = c["_cf"][ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        if ref_cf is None:
            ref_cf = (crop_cf, est["espessura"])
        cf_ok = bool(est["espessura"] == ref_cf[1] and crop_cf.shape == ref_cf[0].shape and np.array_equal(crop_cf, ref_cf[0]))
        esp, (dxs, dys, sg, sa) = est["espessura"], est["sombra"]
        med[k] = dict(arquivo=str(arq.relative_to(sai)), md5=md5f(arq), escolhido=escolhido, X=X, Y=Y, regra_posicao=regra,
                      caixa_get=None if caixa is None else list(caixa), caixa_forcada=(a.disco, k) in CAIXA_FORCADA,
                      letra_x=list(c["info"]["letra_x"]), letra_y=list(c["info"]["letra_y"]),
                      contorno_x=[int(xs.min()), int(xs.max() + 1)], contorno_y=[int(ys.min()), int(ys.max() + 1)],
                      espessura=int(esp), sombra=[float(dxs), float(dys)],
                      camada_letra_identica=cl_ok, contorno_identico=cf_ok,
                      jp=mj, pt=c["pt"], dcx=c["dcx"], n_pixels_requantizados=c["n_ruins"], erro_quant_max=c["erro_q"],
                      centro_get_x=float(c["info"]["centro_get_x"]), meio_get_y=float(c["info"]["meio_get_y"]),
                      base=c.get("base", "29: ornamentos.novo(so_base=True)" if (a.disco == "1" and k == 29) else
                                 ("Sim/Não PT (disco2_imagens.sim_nao)" if (a.disco == "2" and k in (100, 101)) else "ícone JP (ornamentos.grande)")),
                      candidatos={str(adj): (None if not cc["valido"] else dict(X=cc["X"], dcx=None if cc["dcx"] is None else round(cc["dcx"], 3),
                                                                             larg=None if cc["pt"] is None else cc["pt"]["larg"]))
                                  for adj, cc in cand.items()})
        L(f"{nome:<15} [{regra}] ajuste {escolhido:+d} X {X} Y {Y} | letra x {c['info']['letra_x']} y {c['info']['letra_y']} | "
          f"centro visual PT−JP {c['dcx']:+.2f} (JP larg {mj and mj['larg']}, PT larg {c['pt'] and c['pt']['larg']}) | "
          f"camada idêntica {cl_ok} contorno idêntico {cf_ok} | requant visíveis {c['n_ruins']} erro quant. máx (pré-mult.) {c['erro_q']}")
    json.dump(med, open(sai / f"medidas_d{a.disco}.json", "w"), indent=1)
    L(f"FIM disco {a.disco}: {len(med)} cut-ins")


if __name__ == "__main__":
    main()
