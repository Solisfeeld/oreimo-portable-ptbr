#!/usr/bin/env python3
"""ORN149 PODRE — rodada final de refinamento artístico do lettering (03/12). Só o ícone; derivados NÃO gerados; nada formalizado.

Propostas (todas a partir das máscaras 8× aprovadas cc4b — uma única reamostragem por letra; P intacta em todas):
  A  controle: candidata atual (podre_lettering_anexo25_03dez, sha256 2ecd399e…), cópia byte a byte;
  B  refinamento da atual: mesma disposição em escada, com R um pouco maior, E menor e mais leve no fim, vãos ópticos;
  C  melhor combinação: "POD" na linha de base do P (1ª versão / arte do Mike 18/11 / ROTTEN, em que ROT divide a base ≈ 41)
     + RE descendo + D ampliado e inclinado do anexo 25 + vãos ópticos;
  D  adaptação autoral pelo ritmo do ROTTEN: P↔R (grande), O↔O (pequeno, oval), D↔T1 (alto, pilar), R↔T2 (pequeno, mais em pé),
     E↔N (médio, inclinação própria). Alturas alternadas, sem redução progressiva.

Vão óptico (par): além da menor distância entre as máscaras, o vão médio por linha (limitado a CAP = 5 px, ignora o espaço
"aberto" sob a barriga do P e do R). Alvo 3,55 px = média do ROTTEN (R–O 3,44; O–T 3,50; T–T 3,74; T–E 2,36; E–N 3,74).
Piso da menor distância 1,3 px (o ROTTEN vai de 0,79 a 2,02). Para cada letra (O, D, R, E, nesta ordem) a posição x é a que deixa o
vão médio mais perto do alvo, sem tocar a anterior (folga ≥ 4/8 px) e a ≥ MARGEM px da borda direita; y pela linha de base pedida.

Efeitos, contorno, fumaça e paleta: o mesmo compositor do anexo 24/25 (podre_lettering_anexo24_03dez.composicoes): delta
pré-multiplicado só onde a composição muda, fora da personagem, da caveira, da cópia EN, da junção, do pé do P e da fumaça do anexo 22;
fundo descoberto = o fundo limpo já existente (nada redesenhado); paleta_refinada com as cores da base fixas fora da região.
Saída: candidatas/d2/records/podre_lettering_rodada_final_03dez/{A,B,C,D}/  (não sobrescreve nada)
  build/venv/bin/python podre_lettering_rodada_final_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_anexo24_03dez as A24  # noqa: E402
import podre_derivados_anexo24_03dez as DA  # noqa: E402

PR, A22, LE, DD, EP, X, PP, RC, FD, LC = A24.PR, A24.A22, A24.LE, A24.DD, A24.EP, A24.X, A24.PP, A24.RC, A24.FD, A24.LC
REC, IF, K, TC = A24.REC, A24.IF, A24.K, A24.TC
BASE = REC / "podre_lettering_anexo25_03dez/ORN149_ornament_anexo25.png"
SHA_BASE = "2ecd399ed1960ab53b56de93f871e48a8a917c50585c4d00fe9c545fd3c5857d"
L25 = REC / "podre_lettering_anexo25_03dez/letras_8x.npz"; L23 = REC / "podre_lettering_anexo23_03dez/letras_8x.npz"
OUT = REC / "podre_lettering_rodada_final_03dez"
CAP, ALVO, PISO, MARGEM = 5.0, 3.55, 1.3, 4.5
ANTERIOR = {"O": "P", "D": "O", "R": "D", "E": "R"}
# s = escala, th = rotação (° anti-horário; + inclina para a esquerda, − para a direita), base = linha de base (px do ícone)
SPEC = {
    "B": dict(O=dict(base=43.0), D=dict(s=1.049, th=5.22, base=44.0), R=dict(s=1.03, th=5.43, base=56.0), E=dict(s=0.95, th=-2, base=63.5)),
    "C": dict(O=dict(base=41.0), D=dict(s=1.049, th=5.22, base=42.5), R=dict(s=1.04, th=5.43, base=56.5), E=dict(s=0.97, base=64.0)),
    "D": dict(O=dict(s=0.95, base=41.5), D=dict(s=1.17, th=7, base=44.0), R=dict(s=0.96, th=8, base=54.5), E=dict(s=0.95, th=-4, base=62.0)),
}
DESCR = {"A": "controle — candidata atual (anexo 25), intacta", "B": "refinamento profundo da atual (escada, vãos ópticos, R maior, E mais leve)",
         "C": "melhor combinação — POD na base do P, RE descendo, D do anexo 25", "D": "adaptação autoral pelo ritmo do ROTTEN (D alto, R pequeno e em pé)"}


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def centro8(m):
    return np.array(ndi.center_of_mass(m))


def coloca(src, s=1.0, asp=1.0, th=0.0, cy=None, cx=None):
    """src 8×: escala s, rotação th, centroide → (cy, cx) em px do ícone. Uma reamostragem (linear, pré-suavizada σ 1/8 px)."""
    c = centro8(src); t = np.radians(th); co, si = np.cos(t), np.sin(t)
    A = np.array([[co, -si], [si, co]]) @ np.diag([s * np.sqrt(asp), s / np.sqrt(asp)]); Ai = np.linalg.inv(A)
    tgt = np.array([(cy + 0.5) * K - 0.5, (cx + 0.5) * K - 0.5]) if cy is not None else c
    f = ndi.gaussian_filter(src.astype(np.float32), 1.0)
    return ndi.affine_transform(f, Ai, offset=c - Ai @ tgt, order=1) >= 0.5


def par(a, b):
    """a à esquerda de b (8×): menor distância (px), vão médio por linha (0..CAP px) e linhas em comum."""
    d = ndi.distance_transform_edt(~a); bb = b & ~ndi.binary_erosion(b); md = d[bb].min() / K
    rows = np.intersect1d(np.nonzero(a.any(1))[0], np.nonzero(b.any(1))[0]); g = []
    for y in rows[::2]:
        g.append((np.nonzero(b[y])[0].min() - np.nonzero(a[y])[0].max() - 1) / K)
    return dict(menor=round(float(md), 3), vao_medio=round(float(np.mean(np.clip(g, 0, CAP))), 3) if g else None,
                linhas_comuns_px=round(len(rows) / K, 2))


def kern(L, pares=("PO", "OD", "DR", "RE")):
    return {f"{a}–{b}": par(L[a], L[b]) for a, b in pares}


def geo(m):
    ys, xs = np.nonzero(m); cy, cx = ys.mean() / K, xs.mean() / K
    ev, evec = np.linalg.eigh(np.cov(np.vstack([xs / K - cx, ys / K - cy]))); v = evec[:, 1]
    dt = ndi.distance_transform_edt(m); sk = (dt == ndi.maximum_filter(dt, 5)) & (dt > 2)
    return dict(centro=[round(cy, 2), round(cx, 2)], alt=round((ys.max() - ys.min() + 1) / K, 2), larg=round((xs.max() - xs.min() + 1) / K, 2),
                area=round(len(ys) / K ** 2, 1), inclinacao_graus=round(float(90 - np.degrees(np.arctan2(-v[1], v[0])) % 180), 1),
                peso_traco=round(2 * float(np.median(dt[sk])) / K, 2), topo=round(ys.min() / K, 2), base=round((ys.max() + 1) / K, 2),
                dir=round((xs.max() + 1) / K, 2))


def base_y(m):
    return (np.nonzero(m.any(1))[0].max() + 1) / K


class Restricoes:
    def __init__(self):
        jp, en, ff, info, bg, pers, cranH, p0 = LC.fundo_e_mascaras()
        mL = np.load(A22.MASC); self.Cc, self.J = mL["C"], mL["juncao"]
        self.regF22 = np.load(REC / "podre_fumaca_pe_P_anexo22_03dez/mascaras.npz")["regiao_fumaca"]
        self.regPe = np.load(REC / "podre_pe_P_R_rotten_03dez/mascaras.npz")["regiao_pe"]
        up = lambda m: np.kron(m, np.ones((K, K), bool))
        self.dc = ndi.distance_transform_edt(~up(cranH)) / K; self.dp = ndi.distance_transform_edt(~up(pers)) / K
        self.dce = ndi.distance_transform_edt(~up(self.Cc | self.J)) / K
        rt, letras_en, vis = LC.VE.en_info(en, ff, info)
        self.EN = {k: ndi.zoom(np.where(ndi.binary_dilation(m, iterations=1), rt.cw, 0), K, order=3) >= 0.5 for k, m in letras_en.items()}

    def folgas(self, m):
        return dict(caveira=round(float(self.dc[m].min()), 2), personagem=round(float(self.dp[m].min()), 2),
                    copia_EN=round(float(self.dce[m].min()), 2), borda_dir=round(128 - (np.nonzero(m.any(0))[0].max() + 1) / K, 2),
                    topo=round(np.nonzero(m.any(1))[0].min() / K, 2))


def compoe(spec, LO, P, RS):
    L = {"P": P}; info = {}
    for k in "ODRE":
        sp = spec[k]; c = centro8(LO[k]) / K
        M = coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), c[0], c[1])
        M = np.roll(M, int(round((sp["base"] - base_y(M)) * K)), 0)
        prev = L[ANTERIOR[k]]; viz = ndi.binary_dilation(prev, iterations=4)

        def nota(dx):
            Mi = np.roll(M, dx, 1)
            if Mi[:, :K].any() or Mi[:, int((128 - MARGEM) * K):].any() or (viz & Mi).any():
                return None
            p = par(prev, Mi)
            return None if p["vao_medio"] is None else abs(p["vao_medio"] - ALVO) + (10 if p["menor"] < PISO else 0)
        grossa = [(n, dx) for dx in range(-200, 201, 8) if (n := nota(dx)) is not None]
        d0 = min(grossa)[1]
        _, dx = min((n, dx) for dx in range(d0 - 8, d0 + 9) if (n := nota(dx)) is not None)
        cyx = centro8(np.roll(M, dx, 1))   # posição final: UMA reamostragem no lugar certo
        L[k] = coloca(LO[k], sp.get("s", 1), sp.get("asp", 1), sp.get("th", 0), (cyx[0] + 0.5) / K - 0.5, (cyx[1] + 0.5) / K - 0.5)
        info[k] = dict(spec=sp, kern=par(prev, L[k]), folgas=RS.folgas(L[k]))
    return L, info


def render(L0, L1, base, RS):
    comps, pers, cranH = LE.com_vermelho(lambda: A24.composicoes(L0, L1))
    A_, N = comps["antes"], comps["novo"]; velho, novo = RC.de_pm(A_["x"]), RC.de_pm(N["x"]); pmi = A22.pmf
    reg = (np.abs(novo.astype(int) - velho.astype(int)).max(-1) > 0) & ~(pers | cranH) & ~RS.regPe & ~RS.regF22 & ~RS.Cc & ~RS.J
    pal = dict(cores_fixas=None, vagas_usadas=0, erro_medio=None, erro_max=None, trocas_por_alfa=0)
    if not reg.any():
        return base.copy(), reg, comps, pers, cranH, pal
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
    eP = np.abs(pmi(o) - pmi(alvo)).max(-1)[reg]
    pal.update(cores_fixas=int(len(fixas)), vagas_usadas=int(vagas), erro_medio=round(float(eP.mean()), 2), erro_max=round(float(eP.max()), 1),
               trocas_por_alfa=trocas)
    return o, reg, comps, pers, cranH, pal


def salva(p, im):
    Image.fromarray(im, "RGBA").save(p); p.chmod(0o444)


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = ld(BASE); z25, z23 = np.load(L25), np.load(L23)
    LA = {k: z25[f"novo_{k}"] for k in "PODRE"}; LO = {k: z23[f"antes_{k}"] for k in "PODRE"}
    RS = Restricoes(); OUT.mkdir(exist_ok=False); pmi = A22.pmf
    Y, Xg = np.mgrid[0:128, 0:128]; Yr = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    canon = ld(REC / "podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png")
    geral = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, parametros=dict(CAP=CAP, alvo_vao_medio=ALVO, piso_menor=PISO, margem_dir=MARGEM),
                 EN=dict(geometria={k: geo(m) for k, m in RS.EN.items()}, vaos={f"{a}–{b}": par(RS.EN[a], RS.EN[b]) for a, b in (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}),
                 propostas={})
    for n in "ABCD":
        d = OUT / n; d.mkdir()
        if n == "A":
            L, info = LA, {k: dict(spec="intacta (anexo 25)", kern=par(LA[ANTERIOR[k]], LA[k]), folgas=RS.folgas(LA[k])) for k in "ODRE"}
            o, reg, comps, pers, cranH, pal = render(LA, LA, base, RS)
            assert (o == base).all(); p = d / "ORN149_ornament_A.png"; shutil.copyfile(BASE, p); p.chmod(0o444)
        else:
            L, info = compoe(SPEC[n], LO, LA["P"], RS)
            o, reg, comps, pers, cranH, pal = render(LA, L, base, RS)
            p = d / f"ORN149_ornament_{n}.png"; salva(p, o)
        alt = (o != base).any(-1)
        C_ = comps["novo"]; hv = C_["h"] * (1 - C_["cl"])
        salva(d / "lettering_letras_brancas.png", RC.de_pm(np.concatenate([np.full(3, 255.) * C_["cl"][..., None], C_["cl"][..., None] * 255], -1)))
        salva(d / "contorno_fumaca.png", RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)))
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[alt] = (255, 170, 0, 255); salva(d / "px_alterados_vs_A.png", mp)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[reg] = 255; salva(d / "mascara_regiao.png", mp)
        _, _, pq, _, _, _ = DA.pequeno(o); salva(d / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", pq)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        letras = np.logical_or.reduce([PP.desce(m) > 0 for m in list(LA.values()) + list(L.values())])
        dist = ndi.distance_transform_edt(~letras); paleta = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
        res = dict(proposta=DESCR[n], spec=SPEC.get(n, "intacta"), letras={k: dict(geo(L[k]), **({} if k == "P" else dict(vao_com_anterior=info[k]["kern"],
                   folgas=info[k]["folgas"]))) for k in "PODRE"}, vaos=kern(L), P_intacta_8x=bool(np.array_equal(L["P"], LA["P"])),
                   px_regiao=int(reg.sum()), px_alterados_vs_A=int(alt.sum()), alterados_a_mais_de_6px_das_letras=int((alt & (dist > 6)).sum()),
                   fora_da_regiao_identico=bool((o[~reg] == base[~reg]).all()),
                   regioes_protegidas_intactas=dict(personagem=bool((o[pers] == base[pers]).all()), caveira=bool((o[cranH] == base[cranH]).all()),
                                                    copia_EN=bool((o[RS.Cc] == base[RS.Cc]).all()), juncao=bool((o[RS.J] == base[RS.J]).all()),
                                                    pe_do_P=bool((o[RS.regPe] == base[RS.regPe]).all()), fumaca_P_anexo22=bool((o[RS.regF22] == base[RS.regF22]).all())),
                   brilho_vermelho_forte_r36=[int((verm(base) & (Yr < 36)).sum()), int((verm(o) & (Yr < 36)).sum())],
                   vermelho_239=dict(base=int((base[..., :3] == (239, 0, 0)).all(-1).sum()), proposta=int((o[..., :3] == (239, 0, 0)).all(-1).sum())),
                   paleta=dict(pal, cores=int(len(paleta)), ate_256=bool(len(paleta) <= 256)), dimensoes=list(o.shape[:2]),
                   transparentes=int((o[..., 3] == 0).sum()), mesmos_transparentes_da_matriz_anexo24=bool(((o[..., 3] == 0) == (canon[..., 3] == 0)).all()),
                   cor_transparente=[list(map(int, c)) for c in np.unique(o[o[..., 3] == 0].reshape(-1, 4), axis=0)],
                   ciclo_gim=EP.BE.ciclo_gim(p), hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        geral["propostas"][n] = res
        print(n, json.dumps({k: res[k] for k in ("vaos", "px_alterados_vs_A", "fora_da_regiao_identico", "regioes_protegidas_intactas",
                                                  "brilho_vermelho_forte_r36", "paleta", "ciclo_gim", "hashes")}, ensure_ascii=False), flush=True)
    (OUT / "medidas.json").write_text(json.dumps(geral, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)


if __name__ == "__main__":
    main()
