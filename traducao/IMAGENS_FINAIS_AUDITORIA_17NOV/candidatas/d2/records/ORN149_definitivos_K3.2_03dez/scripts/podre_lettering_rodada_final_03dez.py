#!/usr/bin/env python3
"""ORN149 PODRE — rodada final de refinamento artístico do lettering (03/12). Só o ícone; derivados NÃO gerados; nada formalizado.

REDESENHO DAS LETRAS (complemento do Mike, 03/12: liberdade para substituir/aperfeiçoar o desenho). Medidas das máscaras cc4b
(espessura do traço = 2 × distância ao contorno nas cristas; p10/p50/p90 em px do ícone):
  P 3,75/4,75/7,25, contraforma 53 px²  ·  O 2,00/3,01/4,54, contraforma 68,6 px²  ·  D 3,51/4,28/4,60, 47,8 px²
  R 3,25/3,81/4,01, contraforma 12,5 px² (larg. 2,9)  ·  E 2,00/4,25/4,69 (braços de 2 px)
  O O destoava: traço 30 % mais fino que D/E e a maior contraforma do conjunto (letra "clara", parece de outra família).
  * O: contraforma reduzida no próprio eixo (0,84 na largura, 0,94 no comprimento) + contorno externo +0,35 px → traço 4,25,
       ênfase oblíqua (laterais grossas, alto/baixo finos, contraste 1,9 como o P), contraforma ≈ 53 px² (= a do P);
  * R: +0,25 px só por fora (contraforma preservada e ampliada 1,12×) → traço 4,0, contraforma 15,7 px² (legível a 128 e 64×48);
  * E: só os trechos finos (que somem numa abertura de 2,5 px) ganham +0,25 px → braços ≥ 2,5 px, haste intacta;
  * P (âncora: junção da cabeça, pé, fumaça do anexo 22) e D: anatomia mantida; o D ganha só escala/rotação da proposta.
  Operações em máscara binária 8× (suavização σ 1/8 px); depois, uma única transformação de colocação.
LETRAS DA REFERÊNCIA TIPOGRÁFICA (anexo 26 do Mike: PODRE serifado condensado, versões limpa e desgastada). Matéria-prima = a
versão LIMPA (142×51; letras ≈ 35 px de altura, mais resolução que o alvo de ≈ 19–24 px); o desgaste da outra viraria ruído a 128.
Cada letra: máscara a 16×/px (bicúbica + suavização) → cisalhamento itálico + rotação própria + escala para a altura alvo →
deformação orgânica suave (campo de deslocamento de baixa frequência, 0,22 px, comprimento ≈ 6 px; dá a mão do ROTTEN sem ruído) →
ajuste do traço ao peso alvo (offset por distância). Uma única transformação para a grade 8×; depois a colocação (uma reamostragem).
O ROTTEN é ele mesmo um serifado condensado desgastado (T e E com serifas): a referência fala a mesma língua do EN; a P cc4b
(âncora, ≈ R do ROTTEN) continua.
Propostas (P intacta em todas):
  A  controle: candidata atual (podre_lettering_anexo25_03dez, sha256 2ecd399e…), cópia byte a byte;
  B  refinamento da atual: mesma disposição em escada, letras cc4b com o peso corrigido (O, R, E), R um pouco maior, E mais leve;
  C  melhor combinação: "POD" na linha de base do P (1ª versão / arte do Mike 18/11 / ROTTEN, em que ROT divide a base ≈ 41)
     + RE descendo; O, R, E cc4b com o peso corrigido + D NOVO da referência (bojo harmonioso, contraforma proporcional, serifas discretas);
  D  adaptação autoral pelo ritmo do ROTTEN: P↔R (grande), O↔O (pequeno, oval), D↔T1 (alto, pilar), R↔T2 (pequeno, quase em pé),
     E↔N (médio, inclinado); O, D, R, E da referência. Alturas alternadas, sem redução progressiva;
  E  (extra) a disposição da C com O, D, R, E da referência: isola o efeito da família de letras do efeito da disposição.

Vão óptico (par): além da menor distância entre as máscaras, o vão médio por linha (limitado a CAP = 5 px, ignora o espaço
"aberto" sob a barriga do P e do R). Alvo 3,55 px = média do ROTTEN (R–O 3,44; O–T 3,50; T–T 3,74; T–E 2,36; E–N 3,74).
Piso da menor distância 1,3 px (o ROTTEN vai de 0,79 a 2,02). Para cada letra (O, D, R, E, nesta ordem) a posição x é a que deixa o
vão médio mais perto do alvo, sem tocar a anterior (folga ≥ 4/8 px) e a ≥ MARGEM (3,5) px da borda direita; y pela linha de base pedida.

Efeitos, contorno, fumaça e paleta: o mesmo compositor do anexo 24/25 (podre_lettering_anexo24_03dez.composicoes): delta
pré-multiplicado só onde a composição muda, fora da personagem, da caveira, da cópia EN, da junção, do pé do P e da fumaça do anexo 22;
fundo descoberto = o fundo limpo já existente (nada redesenhado); paleta_refinada com as cores da base fixas fora da região.
Saída: candidatas/d2/records/podre_lettering_rodada_final_03dez/{A,B,C,D,E}/  (não sobrescreve nada)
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
CAP, ALVO, PISO, MARGEM = 5.0, 3.55, 1.3, 3.5   # margem direita: o N do ROTTEN chega a ≈ 1,4 px da borda; o pequeno recorta x 50–128
ANTERIOR = {"O": "P", "D": "O", "R": "D", "E": "R"}
# s = escala, th = rotação (° anti-horário; + inclina para a esquerda, − para a direita), base = linha de base (px do ícone)
SPEC = {
    "B": dict(O=dict(base=43.0), D=dict(s=1.049, th=5.22, base=44.0), R=dict(s=1.03, th=5.43, base=56.0), E=dict(s=0.95, th=-2, base=63.5)),
    "C": dict(O=dict(base=41.0), D=dict(base=42.5), R=dict(s=1.02, th=5.43, base=56.5), E=dict(s=0.96, base=64.0)),
    "D": dict(O=dict(s=0.97, base=41.5), D=dict(s=1.1, th=2, base=44.0), R=dict(s=0.93, th=3, base=54.5), E=dict(base=62.5)),
    "E": dict(O=dict(base=41.0), D=dict(base=42.5), R=dict(base=56.5), E=dict(base=64.0)),
}
DESCR = {"A": "controle — candidata atual (anexo 25), intacta", "B": "refinamento profundo da atual (escada, letras redesenhadas, vãos ópticos, R maior, E mais leve)",
         "C": "melhor combinação — POD na base do P, RE descendo, D novo da referência",
         "D": "adaptação autoral pelo ritmo do ROTTEN (D alto, R pequeno e em pé), O D R E da referência",
         "E": "extra — disposição da C com O D R E da referência"}
LETRAS = {"B": "cc4b corrigidas", "C": "cc4b corrigidas + D da referência", "D": "referência", "E": "referência"}


REF_LIMPA = IF / "referencias_mike/ORN149_ref_tipografica_limpa_anexo26_03dez.png"
SHA_REF = "38f3b4a7c99b9c1d42e803a2d95b574dd5b1d19293cb04bf570b3c3bc9e491b0"
# letra: (altura px, itálico °, rotação °, traço alvo px); centro inicial = o da letra cc4b (a posição final vem da busca)
REF_PARAM = dict(O=(19, 14, -6, 4.1), D=(23.5, 12, -4, 4.3), R=(22, 10, -3, 4.1), E=(23.5, 12, -6, 4.0)); ONDA, SEMENTE, ZR = 0.22, 3, 16
DESENHO = dict(O=dict(contraforma_largura=0.84, contraforma_comprimento=0.94, externo_px=0.35),
               R=dict(externo_px=0.25, contraforma_escala=1.12), E=dict(piso_braco_px=2.5, acrescimo_px=0.25))


def o_redesenho(O, a, b, g):
    F = ndi.binary_fill_holes(O); C = F & ~O; ys, xs = np.nonzero(C); c = np.array([ys.mean(), xs.mean()])
    ev, evec = np.linalg.eigh(np.cov(np.vstack([ys - c[0], xs - c[1]]))); u = evec[:, 1]; v = np.array([-u[1], u[0]])
    R = np.stack([u, v], 1); Si = np.linalg.inv(R @ np.diag([b, a]) @ R.T)
    Cs = ndi.affine_transform(ndi.gaussian_filter(C.astype(np.float32), 1.0), Si, offset=c - Si @ c, order=1) >= 0.5
    Fs = ndi.gaussian_filter((ndi.distance_transform_edt(~F) <= g * K).astype(np.float32), 1.5) >= 0.5
    return Fs & ~Cs


def cresce_fora(M, g, esc_cont=1.0):
    F = ndi.binary_fill_holes(M); C = F & ~M
    if esc_cont != 1.0 and C.any():
        ys, xs = np.nonzero(C); c = np.array([ys.mean(), xs.mean()]); Si = np.eye(2) / esc_cont
        C = ndi.affine_transform(ndi.gaussian_filter(C.astype(np.float32), 1.0), Si, offset=c - Si @ c, order=1) >= 0.5
    return (ndi.gaussian_filter((ndi.distance_transform_edt(~M) <= g * K).astype(np.float32), 1.0) >= 0.5) & ~C


def bracos(M, piso, g):
    r = piso * K / 2; yy, xx = np.mgrid[-int(r) - 1:int(r) + 2, -int(r) - 1:int(r) + 2]
    fino = M & ~ndi.binary_opening(M, yy ** 2 + xx ** 2 <= r * r)
    G = (ndi.distance_transform_edt(~M) <= g * K) & (ndi.distance_transform_edt(~fino) <= 1.2 * K)
    return ndi.gaussian_filter((M | G).astype(np.float32), 1.0) >= 0.5


def redesenho(LO):
    d = dict(LO); o, r, e = DESENHO["O"], DESENHO["R"], DESENHO["E"]
    d["O"] = o_redesenho(LO["O"], o["contraforma_largura"], o["contraforma_comprimento"], o["externo_px"])
    d["R"] = cresce_fora(LO["R"], r["externo_px"], r["contraforma_escala"]); d["E"] = bracos(LO["E"], e["piso_braco_px"], e["acrescimo_px"])
    return d


def traco(m):
    dt = ndi.distance_transform_edt(m); sk = (dt == ndi.maximum_filter(dt, 5)) & (dt > 2); return 2 * float(np.median(dt[sk])) / K


def letras_referencia():
    a = np.array(Image.open(REF_LIMPA).convert("RGBA")).astype(float) / 255
    d = np.clip((1 - a[..., :3].mean(-1)) * a[..., 3], 0, 1); m = d > 0.5
    lab, n = ndi.label(ndi.binary_closing(m, iterations=1)); sz = ndi.sum(m, lab, range(1, n + 1))
    ids = sorted([i + 1 for i in range(n) if sz[i] > 40], key=lambda i: np.nonzero(lab == i)[1].min()); assert len(ids) == 5
    out = {}
    for k, i in zip("PODRE", ids):
        ys, xs = np.nonzero(lab == i); y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
        sub = np.where(ndi.binary_dilation(lab == i, iterations=2)[y0:y1, x0:x1], d[y0:y1, x0:x1], 0)
        out[k] = ndi.gaussian_filter(ndi.zoom(sub, ZR, order=3), ZR * 0.35) >= 0.5
    return out


def adapta(M16, alt, inc, th, peso, centro):
    ys, xs = np.nonzero(M16); s = alt * K / (ys.max() - ys.min() + 1); c = np.array([ys.mean(), xs.mean()])
    t = np.radians(th); Sh = np.array([[1, 0], [-np.tan(np.radians(inc)), 1]]); Rt = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    Ai = np.linalg.inv(s * Rt @ Sh); tgt = np.array([(centro[0] + 0.5) * K - 0.5, (centro[1] + 0.5) * K - 0.5])
    out = ndi.affine_transform(ndi.gaussian_filter(M16.astype(np.float32), ZR / 8), Ai, offset=c - Ai @ tgt, output_shape=(1024, 1024), order=1)
    rng = np.random.default_rng(SEMENTE); dy, dx = [ndi.gaussian_filter(rng.standard_normal((1024, 1024)), 6 * K) for _ in range(2)]
    dy *= ONDA * K / dy.std(); dx *= ONDA * K / dx.std(); Y, Xg = np.mgrid[0:1024, 0:1024]
    M = ndi.map_coordinates(out, [Y + dy, Xg + dx], order=1) >= 0.5
    for _ in range(3):
        g = (peso - traco(M)) / 2
        if abs(g) < 0.05:
            break
        M = (ndi.distance_transform_edt(~M) <= g * K) if g > 0 else (ndi.distance_transform_edt(M) > -g * K)
        M = ndi.gaussian_filter(M.astype(np.float32), 1.0) >= 0.5
    return M


def anatomia(m):
    dt = ndi.distance_transform_edt(m); sk = (dt == ndi.maximum_filter(dt, 5)) & (dt > 2); t = 2 * dt[sk] / K
    C = ndi.binary_fill_holes(m) & ~m; lab, n = ndi.label(C); cont = []
    for i in range(1, n + 1):
        c = lab == i
        if c.sum() >= K * K / 2:
            cont.append(dict(area=round(float(c.sum()) / K ** 2, 1), larg_max=round(2 * float(ndi.distance_transform_edt(c).max()) / K, 2)))
    p10, p50, p90 = (float(np.percentile(t, q)) for q in (10, 50, 90))
    return dict(traco_p10=round(p10, 2), traco_p50=round(p50, 2), traco_p90=round(p90, 2), contraste=round(p90 / p10, 2),
                mancha=round(float(m.sum()) / K ** 2 / ((m.any(1).sum() / K) * (m.any(0).sum() / K)), 3), contraformas=cont)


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
        assert grossa, f"{k}: nenhuma posição cabe (margem/folga)"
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
    LA = {k: z25[f"novo_{k}"] for k in "PODRE"}; LC0 = {k: z23[f"antes_{k}"] for k in "PODRE"}; LO = redesenho(LC0)
    assert hashlib.sha256(REF_LIMPA.read_bytes()).hexdigest() == SHA_REF
    LR16 = letras_referencia(); LREF = {k: adapta(LR16[k], *REF_PARAM[k], centro8(LO[k]) / K) for k in "ODRE"}
    CONJ = {"cc4b corrigidas": LO, "cc4b corrigidas + D da referência": dict(LO, D=LREF["D"]), "referência": dict(LO, **LREF)}
    RS = Restricoes(); OUT.mkdir(exist_ok=False); pmi = A22.pmf
    Y, Xg = np.mgrid[0:128, 0:128]; Yr = np.hypot(Y - X.CENTRO[0], Xg - X.CENTRO[1])
    verm = lambda I: (I[..., 0] > 180) & (I[..., 1] < 60) & (I[..., 3] == 255)
    canon = ld(REC / "podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png")
    geral = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, parametros=dict(CAP=CAP, alvo_vao_medio=ALVO, piso_menor=PISO, margem_dir=MARGEM),
                 EN=dict(geometria={k: geo(m) for k, m in RS.EN.items()}, vaos={f"{a}–{b}": par(RS.EN[a], RS.EN[b]) for a, b in (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}),
                 desenho=dict(parametros=DESENHO, referencia=dict(arquivo=str(REF_LIMPA.relative_to(IF)), sha256=SHA_REF, parametros=REF_PARAM, onda_px=ONDA,
                                                                semente=SEMENTE, zoom=ZR),
                              cc4b={k: anatomia(LC0[k]) for k in "PODRE"}, redesenho={k: anatomia(LO[k]) for k in "PODRE"},
                              referencia_adaptada={k: anatomia(LREF[k]) for k in "ODRE"},
                              EN={k: anatomia(m) for k, m in RS.EN.items()}), propostas={})
    for n in "ABCDE":
        d = OUT / n; d.mkdir()
        if n == "A":
            L, info = LA, {k: dict(spec="intacta (anexo 25)", kern=par(LA[ANTERIOR[k]], LA[k]), folgas=RS.folgas(LA[k])) for k in "ODRE"}
            o, reg, comps, pers, cranH, pal = render(LA, LA, base, RS)
            assert (o == base).all(); p = d / "ORN149_ornament_A.png"; shutil.copyfile(BASE, p); p.chmod(0o444)
        else:
            L, info = compoe(SPEC[n], CONJ[LETRAS[n]], LA["P"], RS)
            o, reg, comps, pers, cranH, pal = render(LA, L, base, RS)
            p = d / f"ORN149_ornament_{n}.png"; salva(p, o)
        alt = (o != base).any(-1)
        C_ = comps["novo"]; hv = C_["h"] * (1 - C_["cl"])
        salva(d / "lettering_letras_brancas.png", RC.de_pm(np.concatenate([np.full(3, 255.) * C_["cl"][..., None], C_["cl"][..., None] * 255], -1)))
        salva(d / "contorno_fumaca.png", RC.de_pm(np.concatenate([FD.VERM * hv[..., None], hv[..., None] * 255], -1)))
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[alt] = (255, 170, 0, 255); salva(d / "px_alterados_vs_A.png", mp)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[reg] = 255; salva(d / "mascara_regiao.png", mp)
        _, _, pq, _, _, _ = DA.pequeno(o); salva(d / "SIMULACAO_pequeno_64x48_nao_e_derivado.png", pq)
        if n == "B":
            np.savez_compressed(OUT / "letras_redesenho_8x.npz", **{f"cc4b_{k}": v for k, v in LC0.items()}, **{f"redesenho_{k}": v for k, v in LO.items()},
                                **{f"referencia_{k}": v for k, v in LREF.items()})
            (OUT / "letras_redesenho_8x.npz").chmod(0o444)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        letras = np.logical_or.reduce([PP.desce(m) > 0 for m in list(LA.values()) + list(L.values())])
        dist = ndi.distance_transform_edt(~letras); paleta = np.unique(o.reshape(-1, 4), axis=0); b = p.read_bytes()
        res = dict(proposta=DESCR[n], letras_origem=LETRAS.get(n, "anexo 25"), spec=SPEC.get(n, "intacta"), letras={k: dict(geo(L[k]), **anatomia(L[k]), **({} if k == "P" else dict(vao_com_anterior=info[k]["kern"],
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
