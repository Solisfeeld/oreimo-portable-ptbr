#!/usr/bin/env python3
"""ORN149 PODRE — ajuste do lettering pelo retoque do Mike (anexo 25, 03/12): D maior e inclinado, O deslocado, espaçamentos
reequilibrados. Só o ícone principal; derivados NÃO gerados; nada formalizado.

Base = matriz aprovada do anexo 24 (podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png, sha256 96185d67…).
Anexo 25 = referencias_mike/ORN149_ref_lettering_anexo25_03dez.png (254×249, RGB): o cut-in a ≈2× (bilinear) com o O e o D
mexidos no Paint (bordas brancas finas da seleção girada = outliers, não desenho).

1) REGISTRO: escala ≈2 (sx, sy, tx, ty) por mínimos quadrados da vermelhidão R − G fora das letras e acima do "Pegou!" (y < 74),
   truncada (|Δ| ≤ 80). rms ≈ 9,8 (a imagem é bilinear e tem cantos arredondados).
2) MEDIDA por letra (a mesma de podre_lettering_anexo24_03dez.medir, sobre as letras ATUAIS = matriz aprovada): P, R, E não mudam no
   retoque (erro quase igual ao de não mexer: queda ≤ 2,6 %; mapa de diferença nulo) → intactas. O e D mudam.
   Escala: a escala livre tem viés pelo limiar de brancura; calibrada pelas letras de tamanho inalterado (P, O, R, E: média VIES).
   Escala do D = escala livre do D / VIES.
3) ESPAÇAMENTO (pedido explícito): com O e D exatamente como no retoque, P–O fica 1,23 px (apertado) e O–D/D–R 2,30/1,98 (folgados).
   Reequilíbrio por busca em passos de 1/8 px: O e D em torno da posição do retoque, E com compensação mínima (≤ 0,25 px);
   P e R fixos; critério = amplitude dos 4 vãos (menor distância entre máscaras) + 0,25 × desvio total (E pesa 2×). Ver equilibrio().
4) APLICAÇÃO (a partir das máscaras 8× aprovadas — uma única reamostragem por letra):
   * P, R: intactas (as da matriz aprovada; pé do P e perna do R preservados);
   * O: translação inteira na grade 8× (a O aprovada é a original cc4b; sem reamostrar);
   * D: rotação + escala + translação, UMA reamostragem a partir da D original (cc4b2865…, a mesma da matriz, que só tinha sido
     transladada por inteiro);
   * E: translação inteira na grade 8× (sem reamostrar).
5) EFEITOS e PALETA: idênticos ao anexo 24 (mesmo compositor, mesmos parâmetros; delta pré-multiplicado só onde a saída muda, fora da
   personagem, da caveira, da região do pé do P e da fumaça do anexo 22 — o contorno do O, agora mais perto, mudaria 2 px vermelhos na
   beira do pé (x 59): ficam byte a byte; paleta_refinada com as cores da base fixas fora da região).
Saída: candidatas/d2/records/podre_lettering_anexo25_03dez/
  build/venv/bin/python podre_lettering_anexo25_03dez.py"""
import hashlib, itertools, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi, optimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_anexo24_03dez as A24  # noqa: E402

PR, A22, LE, DD, EP = A24.PR, A24.A22, A24.LE, A24.DD, A24.EP
X, PP, RC, FD = A24.X, A24.PP, A24.RC, A24.FD
REC, IF, K, TC = A24.REC, A24.IF, A24.K, A24.TC
BASE = REC / "podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png"
SHA_BASE = "96185d67667e882da57a85cd8c041ebc6205175ad8c8ed95505d2218430b3b83"
L24 = REC / "podre_lettering_anexo24_03dez/letras_8x.npz"; L23 = REC / "podre_lettering_anexo23_03dez/letras_8x.npz"
ANEXO = IF / "referencias_mike/ORN149_ref_lettering_anexo25_03dez.png"
SHA_ANEXO = "28f9f22765366839a672362f2be631f763699dbd5a7d8f6597cdfce31af10b16"
OUT = REC / "podre_lettering_anexo25_03dez"
INICIO = (2.0, 2.0, -3.0, -7.0)
LIM_MUDOU = 0.10          # queda relativa mínima do erro para considerar que o retoque mexeu na letra (P, R, E: ≤ 0,026)
LIM_TH = A24.LIM_TH       # 0,75°


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def registro(an, base):
    fa = an[..., 0] - an[..., 1]; fb = (base[..., 0] - base[..., 1]) * base[..., 3] / 255
    H, W = fa.shape; Y, Xg = np.mgrid[0:128, 0:128]; fixo = ~((Xg >= 44) & (Y <= 72)) & ~((Xg >= 60) & (Y < 75)) & (Y < 74)

    def custo(p):
        sx, sy, tx, ty = p; u = (Xg + 0.5) * sx - 0.5 + tx; v = (Y + 0.5) * sy - 0.5 + ty
        ok = (u >= 0) & (u <= W - 1) & (v >= 0) & (v <= H - 1) & fixo
        return float(np.mean(np.minimum((ndi.map_coordinates(fa, [v[ok], u[ok]], order=1) - fb[ok]) ** 2, 80 ** 2)))
    r = optimize.minimize(custo, list(INICIO), method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-3, maxiter=4000))
    return [float(v) for v in r.x], float(np.sqrt(r.fun))


def equilibrio(L, base_O, base_D):
    """L = letras com O e D já na posição do retoque. Busca offsets inteiros 8× (O: dy 0..4, dx 2..7; D: dy −2..2, dx −1..3;
    E: 0..2 / 0..2) que deixam os 4 vãos mais iguais com o menor desvio. Devolve (oy, ox, dy, dx, ey, ex), vãos, tabela dos 10 melhores."""
    E = {k: ndi.distance_transform_edt(~L[k]) for k in "PODRE"}
    Bn = {k: np.array(np.nonzero(L[k] & ~ndi.binary_erosion(L[k]))).T for k in "PODRE"}

    def gap(a, oa, b, ob):
        q = Bn[b] + (np.array(ob) - np.array(oa)); ok = (q >= 0).all(1) & (q < 1024).all(1)
        return float(E[a][q[ok, 0], q[ok, 1]].min()) / K
    res = []
    for oy, ox, dy, dx, ey, ex in itertools.product(range(0, 5), range(2, 8), range(-2, 3), range(-1, 4), range(0, 3), range(0, 3)):
        g = [gap("P", (0, 0), "O", (oy, ox)), gap("O", (oy, ox), "D", (dy, dx)), gap("D", (dy, dx), "R", (0, 0)), gap("R", (0, 0), "E", (ey, ex))]
        dev = np.hypot(oy, ox) / K + np.hypot(dy, dx) / K + 2 * np.hypot(ey, ex) / K
        res.append((float(np.ptp(g)) + 0.25 * dev, float(np.ptp(g)), float(dev), (oy, ox, dy, dx, ey, ex), g))
    res.sort(key=lambda r: r[0])
    return res[0][3], res[0][4], [dict(criterio=round(r[0], 4), amplitude=round(r[1], 3), desvio=round(r[2], 3), offsets_8x=r[3],
                                       vaos=[round(v, 3) for v in r[4]]) for r in res[:10]]


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE and hashlib.sha256(ANEXO.read_bytes()).hexdigest() == SHA_ANEXO
    base = ld(BASE); an = np.array(Image.open(ANEXO).convert("RGB")).astype(float)
    mL = np.load(A22.MASC); Cc, J = mL["C"], mL["juncao"]
    regF22 = np.load(REC / "podre_fumaca_pe_P_anexo22_03dez/mascaras.npz")["regiao_fumaca"]
    regPe = np.load(REC / "podre_pe_P_R_rotten_03dez/mascaras.npz")["regiao_pe"]
    reg_an, rms = registro(an, base.astype(float)); print("registro", reg_an, rms, flush=True)
    z24, z23 = np.load(L24), np.load(L23)
    L0 = {k: z24[f"novo_{k}"] for k in "PODRE"}          # letras da matriz aprovada (anexo 24)
    LO = {k: z23[f"antes_{k}"] for k in "PODRE"}         # máscaras originais aprovadas (cc4b2865…)
    assert np.array_equal(L0["O"], LO["O"]) and np.array_equal(L0["P"], LO["P"]) and np.array_equal(L0["D"], np.roll(LO["D"], -5, 0))
    med = A24.medir(an, reg_an, L0)
    mexeu = {k: (med[k]["erro_sem_mudar"] - med[k]["erro"]) / med[k]["erro_sem_mudar"] > LIM_MUDOU for k in "PODRE"}
    assert mexeu == dict(P=False, O=True, D=True, R=False, E=False), mexeu
    vies = float(np.mean([med[k]["escala_livre"]["escala"] for k in "PORE"]))
    dD = med["D"]["escala_livre"]; escD = dD["escala"] / vies; dO = med["O"]
    assert abs(dO["theta"]) < LIM_TH                     # O: só translação
    # posição do retoque (O inteiro 8×; D contínuo, a partir da D original: a matriz já tinha dy −5/8)
    oy0, ox0 = int(round(dO["dy"] * K)), int(round(dO["dx"] * K))
    Lr = dict(L0); Lr["O"] = np.roll(np.roll(L0["O"], oy0, 0), ox0, 1)
    Lr["D"] = A24.transforma(LO["D"], dD["dx"], -5 / K + dD["dy"], dD["theta"], escD) >= 0.5
    esp_retoque = A24.espacos(Lr)
    (oy, ox, dy, dx, ey, ex), vaos_busca, top = equilibrio(Lr, oy0, ox0)
    L1 = dict(L0)
    L1["O"] = np.roll(np.roll(L0["O"], oy0 + oy, 0), ox0 + ox, 1)
    L1["D"] = A24.transforma(LO["D"], dD["dx"] + dx / K, -5 / K + dD["dy"] + dy / K, dD["theta"], escD) >= 0.5
    L1["E"] = np.roll(np.roll(L0["E"], ey, 0), ex, 1)
    for k in "OE":
        assert L1[k].sum() == L0[k].sum()
    aplicado = dict(P=dict(modo="intacta", dx=0.0, dy=0.0, theta=0.0, escala=1.0),
                    O=dict(modo="translação inteira 8×", dx=(ox0 + ox) / K, dy=(oy0 + oy) / K, theta=0.0, escala=1.0),
                    D=dict(modo="rotação + escala + translação (1 reamostragem a partir da D original)", dx=round(dD["dx"] + dx / K, 3),
                           dy=round(dD["dy"] + dy / K, 3), theta=dD["theta"], escala=round(escD, 4), dy_a_partir_da_original=round(-5 / K + dD["dy"] + dy / K, 3)),
                    R=dict(modo="intacta", dx=0.0, dy=0.0, theta=0.0, escala=1.0),
                    E=dict(modo="translação inteira 8× (compensação mínima de espaçamento)", dx=ex / K, dy=ey / K, theta=0.0, escala=1.0))
    print("aplicado", aplicado, flush=True)
    comps, pers, cranH = LE.com_vermelho(lambda: A24.composicoes(L0, L1))
    A, N = comps["antes"], comps["novo"]; velho, novo = RC.de_pm(A["x"]), RC.de_pm(N["x"]); pmi = A22.pmf
    reg = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH) & ~regPe & ~regF22   # pé do P e fumaça do anexo 22 byte a byte
    pd = np.clip(pmi(base) + pmi(novo) - pmi(velho), 0, 255); pd[..., :3] = np.minimum(pd[..., :3], pd[..., 3:])
    alvo_d = np.dstack([np.where(pd[..., 3:] > 0, pd[..., :3] * 255 / np.maximum(pd[..., 3:], 1e-6), 255), pd[..., 3]]).round().clip(0, 255).astype(np.uint8)
    alvo = base.copy(); alvo[reg] = alvo_d[reg]
    fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[reg], 256 - len(fixas))
    o = base.copy(); o[reg] = q
    pal0 = np.unique(o.reshape(-1, 4), axis=0); ppm = pmi(pal0); trocas = 0
    for yy, xx in zip(*np.nonzero(reg & (alvo[..., 3] == 255) & (o[..., 3] < 255))):
        d_ = np.abs(ppm - pmi(alvo[yy, xx][None])[0]).max(-1); d_[pal0[:, 3] < 255] = 1e9; o[yy, xx] = pal0[int(np.argmin(d_))]; trocas += 1
    o[o[..., 3] == 0] = TC
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_anexo25.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    alt = (o != base).any(-1)

    def mapa(mk, c):
        im = np.zeros((128, 128, 4), np.uint8); im[..., 3] = 255; im[mk] = c + (255,); return im
    sx, sy, tx, ty = reg_an; H, W = an.shape[:2]; Y, Xg = np.mgrid[0:128, 0:128]
    u = (Xg + 0.5) * sx - 0.5 + tx; v = (Y + 0.5) * sy - 0.5 + ty; ok = (u >= 0) & (u <= W - 1) & (v >= 0) & (v <= H - 1)
    an128 = np.dstack([np.stack([ndi.map_coordinates(ndi.uniform_filter(an[..., c], 2), [v, u], order=1) for c in range(3)], -1).clip(0, 255).round(),
                       np.where(ok, 255, 0)]).astype(np.uint8)
    camadas = {"px_alterados.png": mapa(alt, (255, 170, 0)), "mascara_regiao.png": mapa(reg, (255, 255, 255)), "anexo25_na_grade_128.png": an128}
    for nome, C_ in (("antes", A), ("novo", N)):
        hv = C_["h"] * (1 - C_["cl"])
        camadas[f"lettering_{nome}.png"] = RC.de_pm(np.concatenate([np.full(3, 255.) * C_["cl"][..., None], C_["cl"][..., None] * 255], -1))
        camadas[f"contorno_fumaca_{nome}.png"] = RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))
    for arq, im in camadas.items():
        q_ = OUT / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
    np.savez_compressed(OUT / "letras_8x.npz", **{f"antes_{k}": v for k, v in L0.items()}, **{f"retoque_{k}": v for k, v in Lr.items()},
                        **{f"novo_{k}": v for k, v in L1.items()}); (OUT / "letras_8x.npz").chmod(0o444)
    Yr = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    letras_todas = np.logical_or.reduce([PP.desce(m) > 0 for m in list(L0.values()) + list(L1.values())])
    dist = ndi.distance_transform_edt(~letras_todas)
    eP = np.abs(pmi(o) - pmi(alvo)).max(-1)[reg]; ys, xs = np.nonzero(alt); pal = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, anexo=str(ANEXO.relative_to(IF)), anexo_sha256=SHA_ANEXO,
               registro_anexo=dict(sx=reg_an[0], sy=reg_an[1], tx=reg_an[2], ty=reg_an[3], rms_vermelhidao=round(rms, 2)),
               medida_relativa_a_matriz=med, letra_mexida_no_retoque=mexeu, vies_escala_livre=round(vies, 4),
               espacos_so_retoque=esp_retoque, equilibrio=dict(offsets_8x_sobre_o_retoque=dict(O=[oy, ox], D=[dy, dx], E=[ey, ex]),
                                                              vaos_busca=[round(v_, 3) for v_ in vaos_busca], melhores=top),
               aplicado=aplicado, limiares=dict(theta_graus=LIM_TH, queda_relativa_do_erro=LIM_MUDOU),
               geometria={"antes": {k: EP.V.geom(L0[k]) for k in "PODRE"}, "retoque": {k: EP.V.geom(Lr[k]) for k in "PODRE"},
                          "novo": {k: EP.V.geom(L1[k]) for k in "PODRE"}},
               area_8x={k: [int(L0[k].sum()), int(Lr[k].sum()), int(L1[k].sum())] for k in "PODRE"},
               espacos=dict(antes=A24.espacos(L0), so_retoque=esp_retoque, novo=A24.espacos(L1)),
               letra_ate_borda_direita_px={k: [round(128 - (np.nonzero(L0[k].any(0))[0].max() + 1) / K, 3), round(128 - (np.nonzero(L1[k].any(0))[0].max() + 1) / K, 3)] for k in "PODRE"},
               px_regiao=int(reg.sum()), px_alterados=int(alt.sum()), caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
               alterados_a_mais_de_6px_das_letras=int((alt & (dist > 6)).sum()),
               fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
               regioes_anteriores_intactas=dict(fumaca_P_anexo22=bool((o[regF22] == base[regF22]).all()), pe_do_P=bool((o[regPe] == base[regPe]).all()),
                                                copia_EN=bool((o[Cc] == base[Cc]).all()), juncao=bool((o[J] == base[J]).all()),
                                                personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all())),
               P_intacta_8x=bool(np.array_equal(L0["P"], L1["P"])), R_intacta_8x=bool(np.array_equal(L0["R"], L1["R"])),
               brilho_vermelho_forte_r36=[int((verm(base) & (Yr < 36)).sum()), int((verm(o) & (Yr < 36)).sum())],
               paleta=dict(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), cores=int(len(pal)), ate_256=bool(len(pal) <= 256),
                           erro_medio=round(float(eP.mean()), 2), erro_max=round(float(eP.max()), 1), trocas_por_alfa=trocas),
               dimensoes=list(o.shape[:2]), transparentes=int((o[..., 3] == 0).sum()),
               cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
               ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({k: v for k, v in res.items() if k not in ("geometria", "equilibrio", "medida_relativa_a_matriz")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
