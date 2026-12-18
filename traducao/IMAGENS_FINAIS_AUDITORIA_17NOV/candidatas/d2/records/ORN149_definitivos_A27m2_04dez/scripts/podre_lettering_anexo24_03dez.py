#!/usr/bin/env python3
"""ORN149 PODRE — disposição das letras pelo retoque do Mike no Paint (anexo 24, 03/12). Só o ícone principal; nada formalizado.
Base = podre_lettering_anexo23_03dez/ORN149_ornament_anexo23.png (sha256 e93fae7e…), a candidata mais recente — o anexo 24 foi
feito sobre ela (fora das letras, rms 0,54 contra ela). Mesmo método do anexo 23 (podre_lettering_anexo23_03dez.py), com uma diferença:
a transformação é medida e aplicada A PARTIR DAS MÁSCARAS 8× APROVADAS (as da candidata cc4b2865…, antes do anexo 23), para que O, R
e E tenham uma única reamostragem no total; a variação em relação à candidata do anexo 23 também é medida (só para a tabela).
O compositor 'antes' usa as letras da base (anexo 23), para que o delta seja exato.

1) REGISTRO do anexo (referencias_mike/ORN149_ref_lettering_anexo24_03dez.png, 569×451, opaco, fundo cinza 128 = transparência):
   recorte ampliado ≈6× do ícone. Ponto de partida pelos centroides do P e da caveira (inalterados); ajuste (sx, sy, tx, ty) por
   mínimos quadrados da vermelhidão R − G (o cinza e o branco dão 0) fora da área das letras.
2) MEDIDA por letra: a máscara 8× atual de cada letra é girada em torno do próprio centroide e transladada (dx, dy, θ) até casar com a
   brancura do anexo ((G − 150)/90, só com R − G < 60: o cinza 128 do fundo não conta como branco), erro quadrático truncado (os traços brancos grosseiros do Paint — preenchimento das
   seleções giradas e bordas — viram outliers), busca em grade + Nelder–Mead. Escala livre como conferência: 0,965–0,982 para todas,
   inclusive o P, que não foi mexido (viés do limiar de brancura) → nenhuma mudança de dimensão; aplicado rígido.
3) APLICAÇÃO (uma única reamostragem por letra, na grade 8× das letras):
   * (anexo 24: limiar de ângulo 0,75°, ver LIM_TH) |θ| < limiar e |d| < 0,1 px → letra intacta (P: ruído da medida; o pé novo e a fumaça do anexo 22 ficam como estão);
   * |θ| < 0,5° → só translação, arredondada a 1/8 px e feita por deslocamento inteiro da máscara (sem reamostrar) (D);
   * demais (O, R, E): rotação + translação; a máscara 8× suavizada (gaussiana σ 1/8 px) é reamostrada bilinear UMA vez e limiarizada
     em 0,5 (a mesma técnica dos polígonos das correções anteriores) — desenho, contraformas, irregularidades e perna do R preservados.
4) EFEITOS: contorno vermelho, cabinhos de fumaça (plumas do EN ancoradas no topo de cada letra), fumaça do P (variante B), vórtice
   entre as letras e fundo reconstruído sob as letras — tudo pelo MESMO compositor da base (podre_pe_P_R_rotten_03dez), com os mesmos
   parâmetros, para as letras atuais ('antes') e as novas. Região aplicada = px em que a saída do compositor muda, fora da personagem e
   da caveira; dentro dela: base + (novo − antes) em pré-multiplicado (preserva os ajustes próprios da base); fora dela: base copiada.
5) PALETA: só os px alterados, nas cores da base fora deles (paleta_refinada); px que o compositor quer opacos e a quantização deixaria
   com alfa < 255 → cor opaca mais próxima.
Saída: candidatas/d2/records/podre_lettering_anexo23_03dez/
  build/venv/bin/python podre_lettering_anexo23_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi, optimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_pe_P_R_rotten_03dez as PR  # noqa: E402

A22, LE, DD = PR.A22, PR.LE, PR.DD
EP = LE.EP; LC, PP, FDR, X, MA, RC, FD = EP.LC, EP.PP, EP.FDR, EP.X, EP.MA, EP.RC, EP.FD
REC, IF, K = PR.REC, PR.IF, PR.K
BASE = REC / "podre_lettering_anexo23_03dez/ORN149_ornament_anexo23.png"
SHA_BASE = "e93fae7e6b1ef15497fc9d96fe394d5c0416126e32ea064cd6cec9d0a63fb861"
L23 = REC / "podre_lettering_anexo23_03dez/letras_8x.npz"
ANEXO = IF / "referencias_mike/ORN149_ref_lettering_anexo24_03dez.png"
SHA_ANEXO = "a65bb38f95e1762d057ebde03a8afd4ad1c1ad493c72285772e24a25d733c9b4"
OUT = REC / "podre_lettering_anexo24_03dez"
INICIO = (6.0, -205.9, -25.8)          # s, tx, ty pelos centroides do P (19,7; 60,4 ↔ 94,9; 159,0) e da caveira (52,0; 73,7 ↔ 287,4; 239,3)
LIM_TH, LIM_D = 0.75, 0.1        # 0,75°: no mesmo ajuste, o P (não mexido) mede −0,47° (−0,92° com escala livre) → rotações menores são ruído
TC = PR.TC


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


# ---------------- 1) registro ----------------
def registro(an, base):
    fa = ndi.uniform_filter(an[..., 0] - an[..., 1], 5); fb = (base[..., 0] - base[..., 1]) * base[..., 3] / 255
    H, W = fa.shape; Y, Xg = np.mgrid[0:128, 0:128]; fixo = ~((Xg >= 44) & (Y <= 72)) & ~((Xg >= 60) & (Y < 75))

    def custo(p):
        sx, sy, tx, ty = p; u = (Xg + 0.5) * sx - 0.5 + tx; v = (Y + 0.5) * sy - 0.5 + ty
        ok = (u >= 0) & (u <= W - 1) & (v >= 0) & (v <= H - 1) & fixo
        return float(np.mean((ndi.map_coordinates(fa, [v[ok], u[ok]], order=1) - fb[ok]) ** 2))
    s0, tx0, ty0 = INICIO
    best = min(((custo((s0, s0, tx0 + tx, ty0 + ty)), s0, tx0 + tx, ty0 + ty) for tx in np.arange(-6, 6.1, 0.5) for ty in np.arange(-6, 6.1, 0.5)))
    r = optimize.minimize(custo, [best[1], best[1], best[2], best[3]], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-3, maxiter=4000))
    return [float(v) for v in r.x], float(np.sqrt(r.fun))


# ---------------- 2) medida ----------------
def transforma(m, dx, dy, th, sc=1.0, suave=True):
    """saída = R(θ)·(entrada − c)·sc + c + d, na grade 8×; θ > 0 = anti-horário na tela"""
    cy, cx = ndi.center_of_mass(m); t = np.radians(th); c, s = np.cos(t), np.sin(t)
    Ri = np.array([[c, -s], [s, c]]).T / sc; off = np.array([cy, cx]) - Ri @ (np.array([cy, cx]) + np.array([dy * K, dx * K]))
    f = ndi.gaussian_filter(m.astype(np.float32), 1.0) if suave else m.astype(np.float32)
    return ndi.affine_transform(f, Ri, offset=off, order=1)


def medir(an, reg, letras):
    sx, sy, tx, ty = reg; G, Rr = an[..., 1], an[..., 0]; wa = np.clip((G - 150) / 90, 0, 1) * (Rr - G < 60); res = {}
    for k in "PODRE":
        m = letras[k]; ys, xs = np.nonzero(m)
        y0, y1 = max(0, ys.min() // K - 8), min(128, ys.max() // K + 9); x0, x1 = max(0, xs.min() // K - 8), min(128, xs.max() // K + 9)
        win = m[y0 * K:y1 * K, x0 * K:x1 * K].astype(np.float32)
        yy = (np.arange(y0 * K, y1 * K) + 0.5) / K - 0.5; xx = (np.arange(x0 * K, x1 * K) + 0.5) / K - 0.5
        V, U = np.meshgrid((yy + 0.5) * sy - 0.5 + ty, (xx + 0.5) * sx - 0.5 + tx, indexing="ij")
        A = ndi.gaussian_filter(ndi.map_coordinates(wa, [V, U], order=1, mode="nearest"), 3)
        T0 = ndi.gaussian_filter(win, 3); sup = ndi.binary_dilation(win > 0.5, iterations=10); cy, cx = ndi.center_of_mass(win)

        def warp(p):
            dx, dy, th = p[:3]; sc = p[3] if len(p) > 3 else 1.0; t = np.radians(th); c, s = np.cos(t), np.sin(t)
            Ri = np.array([[c, -s], [s, c]]).T / sc; off = np.array([cy, cx]) - Ri @ (np.array([cy, cx]) + np.array([dy * K, dx * K]))
            return ndi.affine_transform(T0, Ri, offset=off, order=1)

        def custo(p):
            T = warp(p); su = ndi.binary_dilation(T > 0.5, iterations=10) | sup
            return float(np.mean(np.minimum((A - T)[su] ** 2, 0.3)))
        best = min(((custo((dx, dy, th)), dx, dy, th) for th in range(-30, 31, 3) for dx in np.arange(-6, 6.1, 1.0) for dy in np.arange(-6, 6.1, 1.0)))
        x0_ = np.array(best[1:]); r = optimize.minimize(custo, x0_, method="Nelder-Mead", options=dict(
            xatol=1e-3, fatol=1e-6, maxiter=600, initial_simplex=x0_ + np.array([[0, 0, 0], [0.5, 0, 0], [0, 0.5, 0], [0, 0, 2]])))
        x1_ = list(r.x) + [1.0]; rs = optimize.minimize(custo, x1_, method="Nelder-Mead", options=dict(
            xatol=1e-4, fatol=1e-7, maxiter=800, initial_simplex=np.array(x1_) + np.array([[0, 0, 0, 0], [0.3, 0, 0, 0], [0, 0.3, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0.03]])))
        res[k] = dict(dx=round(float(r.x[0]), 3), dy=round(float(r.x[1]), 3), theta=round(float(r.x[2]), 2),
                      erro=round(float(r.fun), 4), erro_sem_mudar=round(custo((0, 0, 0)), 4),
                      escala_livre=dict(dx=round(float(rs.x[0]), 3), dy=round(float(rs.x[1]), 3), theta=round(float(rs.x[2]), 2), escala=round(float(rs.x[3]), 3)))
        print(k, res[k], flush=True)
    return res


# ---------------- 3) aplicação ----------------
def aplica(letras, med):
    novo, modo = {}, {}
    for k in "PODRE":
        m, d = letras[k], med[k]
        if abs(d["theta"]) < LIM_TH and abs(d["dx"]) < LIM_D and abs(d["dy"]) < LIM_D:
            novo[k] = m.copy(); modo[k] = dict(modo="intacta", dx=0.0, dy=0.0, theta=0.0)
        elif abs(d["theta"]) < LIM_TH:
            iy, ix = int(round(d["dy"] * K)), int(round(d["dx"] * K))
            assert not m[:max(0, -iy)].any() and not m[m.shape[0] - max(0, iy):].any()
            novo[k] = np.roll(np.roll(m, iy, 0), ix, 1); modo[k] = dict(modo="translação inteira 8×", dx=ix / K, dy=iy / K, theta=0.0)
        else:
            novo[k] = transforma(m, d["dx"], d["dy"], d["theta"]) >= 0.5
            modo[k] = dict(modo="rotação + translação (1 reamostragem)", dx=d["dx"], dy=d["dy"], theta=d["theta"])
        assert novo[k].any()
    return novo, modo


def composicoes(letras_antes, letras_novas):
    jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
    rt, letras_en, vis_en = LC.VE.en_info(en, ff, info); h_en = np.where(rt.cw < 0.5, rt.h, 0) * (rt.h > 0)
    _, _, bgD, _, _ = EP.letras_e_compor()
    proibido = ndi.binary_dilation(pers | cranH, iterations=1); g = lambda c: 1 - (1 - c) ** X.GAMA_FUMACA
    res = {}; cab0 = dict(LC.CABINHOS)
    for nome, mx in (("antes", letras_antes), ("novo", letras_novas)):
        pecas = {k: PP.desce(m) for k, m in mx.items()}
        bg2, w = MA.suaviza_traços(bgD, pecas, proibido); bg2[bg2[..., 3] == 0] = (255, 255, 255, 0)
        cab = g(PP.cabinhos_rampa(h_en, letras_en, pecas)); cabT = g(FDR.cabinho_T(h_en, letras_en, pecas))
        alvo0 = FDR.ALVO
        try:
            FDR.ALVO = ("D", "R", "P")
            LC.CABINHOS.clear(); LC.CABINHOS.update({"P": "R"}); plumaR = g(PP.cabinhos_rampa(h_en, letras_en, pecas))
            LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
            h, _, _ = FDR.h_composta(pecas, en, info, cab, np.maximum(cabT, plumaR))
        finally:
            FDR.ALVO = alvo0; LC.CABINHOS.clear(); LC.CABINHOS.update(cab0)
        x, hv, cl = FDR.compoe2(bg2, pers, cranH, pecas, h)
        res[nome] = dict(x=x, h=hv, cl=cl, w=w, bg2=bg2, cab=np.maximum(cab, cabT), letras=mx)
    return res, pers, cranH


def letras_atuais():
    """= letras novas do anexo 23 (as da base)"""
    z = np.load(L23); return {k: z[f"novo_{k}"] for k in "PODRE"}


def letras_origem():
    """= máscaras 8× aprovadas antes do anexo 23 (candidata cc4b2865…); a transformação final parte delas (uma única reamostragem)"""
    z = np.load(L23); return {k: z[f"antes_{k}"] for k in "PODRE"}


def espacos(L):
    return {f"{a}–{b}": EP.espaco_RE(L[a], L[b]) for a, b in ("PO", "OD", "DR", "RE")}


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE and hashlib.sha256(ANEXO.read_bytes()).hexdigest() == SHA_ANEXO
    base = ld(BASE); an = np.array(Image.open(ANEXO).convert("RGB")).astype(float)
    mL = np.load(A22.MASC); Cc, J = mL["C"], mL["juncao"]
    regF22 = np.load(REC / "podre_fumaca_pe_P_anexo22_03dez/mascaras.npz")["regiao_fumaca"]
    regPe = np.load(REC / "podre_pe_P_R_rotten_03dez/mascaras.npz")["regiao_pe"]
    reg_an, rms = registro(an, base.astype(float)); print("registro", reg_an, rms, flush=True)
    L0 = letras_atuais(); LO = letras_origem()
    med_rel = medir(an, reg_an, L0)          # o que o retoque mudou em relação à candidata do anexo 23 (para a tabela)
    med = medir(an, reg_an, LO)              # transformação total a partir das máscaras aprovadas (a que é aplicada)
    L1, modo = aplica(LO, med)
    comps, pers, cranH = LE.com_vermelho(lambda: composicoes(L0, L1))
    A, N = comps["antes"], comps["novo"]; velho, novo = RC.de_pm(A["x"]), RC.de_pm(N["x"]); pmi = A22.pmf
    reg = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH)
    pd = np.clip(pmi(base) + pmi(novo) - pmi(velho), 0, 255); pd[..., :3] = np.minimum(pd[..., :3], pd[..., 3:])
    alvo_d = np.dstack([np.where(pd[..., 3:] > 0, pd[..., :3] * 255 / np.maximum(pd[..., 3:], 1e-6), 255), pd[..., 3]]).round().clip(0, 255).astype(np.uint8)
    alvo = base.copy(); alvo[reg] = alvo_d[reg]
    fixas = np.unique(base[~reg].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[reg], 256 - len(fixas))
    o = base.copy(); o[reg] = q
    pal0 = np.unique(o.reshape(-1, 4), axis=0); ppm = pmi(pal0); trocas = 0
    for yy, xx in zip(*np.nonzero(reg & (alvo[..., 3] == 255) & (o[..., 3] < 255))):
        dd = np.abs(ppm - pmi(alvo[yy, xx][None])[0]).max(-1); dd[pal0[:, 3] < 255] = 1e9; o[yy, xx] = pal0[int(np.argmin(dd))]; trocas += 1
    o[o[..., 3] == 0] = TC
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_anexo24.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    alt = (o != base).any(-1)

    def mapa(mk, c):
        im = np.zeros((128, 128, 4), np.uint8); im[..., 3] = 255; im[mk] = c + (255,); return im
    sx, sy, tx, ty = reg_an; H, W = an.shape[:2]; Y, Xg = np.mgrid[0:128, 0:128]; acc = np.zeros((128, 128, 3)); n = np.zeros((128, 128))
    for dy in range(6):
        for dx in range(6):
            u = np.round(Xg * sx + tx + dx).astype(int); v = np.round(Y * sy + ty + dy).astype(int); ok = (u >= 0) & (u < W) & (v >= 0) & (v < H)
            acc[ok] += an[v[ok], u[ok]]; n += ok
    an128 = np.dstack([np.clip(np.round(acc / np.maximum(n, 1)[..., None]), 0, 255), np.where(n == 36, 255, 0)]).astype(np.uint8)
    camadas = {"px_alterados.png": mapa(alt, (255, 170, 0)), "mascara_regiao.png": mapa(reg, (255, 255, 255)), "anexo24_na_grade_128.png": an128}
    for nome, C_ in (("antes", A), ("novo", N)):
        hv = C_["h"] * (1 - C_["cl"])
        camadas[f"lettering_{nome}.png"] = RC.de_pm(np.concatenate([np.full(3, 255.) * C_["cl"][..., None], C_["cl"][..., None] * 255], -1))
        camadas[f"contorno_fumaca_{nome}.png"] = RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1))
    for arq, im in camadas.items():
        q_ = OUT / arq; Image.fromarray(im, "RGBA").save(q_); q_.chmod(0o444)
    np.savez_compressed(OUT / "letras_8x.npz", **{f"antes_{k}": v for k, v in L0.items()}, **{f"novo_{k}": v for k, v in L1.items()}); (OUT / "letras_8x.npz").chmod(0o444)
    Yr = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    letras_todas = np.logical_or.reduce([PP.desce(m) > 0 for m in list(L0.values()) + list(L1.values())])
    dist = ndi.distance_transform_edt(~letras_todas)
    eP = np.abs(pmi(o) - pmi(alvo)).max(-1)[reg]; ys, xs = np.nonzero(alt); pal = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, anexo=str(ANEXO.relative_to(IF)), anexo_sha256=SHA_ANEXO,
               registro_anexo=dict(sx=reg_an[0], sy=reg_an[1], tx=reg_an[2], ty=reg_an[3], rms_vermelhidao=round(rms, 2)),
               medida_relativa_a_candidata_anexo23=med_rel, medida_a_partir_das_mascaras_aprovadas=med, aplicado_sobre_as_mascaras_aprovadas=modo, limiares=dict(theta_graus=LIM_TH, desloc_px=LIM_D),
               geometria={"aprovadas_cc4b": {k: EP.V.geom(LO[k]) for k in "PODRE"}, "antes": {k: EP.V.geom(L0[k]) for k in "PODRE"}, "novo": {k: EP.V.geom(L1[k]) for k in "PODRE"}},
               area_8x={k: [int(LO[k].sum()), int(L0[k].sum()), int(L1[k].sum())] for k in "PODRE"},
               espacos=dict(aprovadas_cc4b=espacos(LO), antes=espacos(L0), novo=espacos(L1)),
               letra_ate_borda_direita_px={k: [round(128 - (np.nonzero(L0[k].any(0))[0].max() + 1) / K, 3), round(128 - (np.nonzero(L1[k].any(0))[0].max() + 1) / K, 3)] for k in "PODRE"},
               px_regiao=int(reg.sum()), px_alterados=int(alt.sum()), caixa_alterada=[int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())],
               alterados_a_mais_de_6px_das_letras=int((alt & (dist > 6)).sum()),
               fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
               regioes_anteriores_intactas=dict(fumaca_P_anexo22=bool((o[regF22] == base[regF22]).all()), pe_do_P=bool((o[regPe] == base[regPe]).all()),
                                                copia_EN=bool((o[Cc] == base[Cc]).all()), juncao=bool((o[J] == base[J]).all()),
                                                personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all())),
               P_intacta_8x=bool(np.array_equal(L0["P"], L1["P"])),
               brilho_vermelho_forte_r36=[int((verm(base) & (Yr < 36)).sum()), int((verm(o) & (Yr < 36)).sum())],
               paleta=dict(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), cores=int(len(pal)), ate_256=bool(len(pal) <= 256),
                           erro_medio=round(float(eP.mean()), 2), erro_max=round(float(eP.max()), 1), trocas_por_alfa=trocas),
               dimensoes=list(o.shape[:2]), transparentes=int((o[..., 3] == 0).sum()),
               cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
               ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps({k: v for k, v in res.items() if k not in ("geometria",)}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
