#!/usr/bin/env python3
"""ÍCONES "DADOS DE SALVAMENTO" (22/11) — letras pela PRIORIDADE do Mike: EN → PT aprovado → referência dele (só o que faltar).
* EN ("SAVE DATA"/"INSTALL DATA"): mesma altura de versal, mas outra família (larga: S 9, A 10, E 9 colunas × 6–7 da aprovada) →
  INCOMPATÍVEL com a tipografia aprovada; nenhuma letra EN entra (medido e mostrado na folha).
* PT aprovado (legenda do ICON0 do D1, md5 fe38ab6b…): D A O S E L N T.
* Referência do Mike (referencias_mike/ICON0_D2_ref_DADOS_DE_SALVAMENTO_22nov.png): V e M — as únicas que faltam.
  A referência é uma captura (≈3,2×) da mesma família da aprovada, porém mais LARGA e sem o tratamento da aprovada. Ela passa pela MESMA
  cadeia que gerou a legenda aprovada (icon0_figma.py + icon0_corpo_mais_1px.py), com parâmetros MEDIDOS:
    1. registro pelo logotipo + traço (escala/deslocamento por mínimo erro de área);
    2. cobertura do texto na captura; levada a uma grade de alta resolução da textura (16× por pixel);
    3. ALTURA: escala UNIFORME f (iguais nos 2 eixos) que leva o corpo da referência ao corpo aprovado (9 linhas antes do +1) — medida, não\n       escolhida; nenhuma alteração só de largura ou só de espessura (a razão de largura aprovada/referência só é registrada);
    4. PESO: o mesmo afinamento da aprovada (0,10 px por lado nas hastes, 0,45 px nas barras; topo/base das versais preservados);
    5. redução por média de área (16×16);
    6. CORPO +1 px: a mesma regra da aprovada (repete a linha só-haste mais baixa do corpo e desce o resto).
  VALIDAÇÃO: as letras comuns da referência, pela mesma cadeia, são comparadas às aprovadas (correlação, diferença); só então V e M entram.
Composição: "DADOS DE " = aprovada (letras e vãos); SALVAMENTO = letras aprovadas + V e M da referência; vãos de núcleo = os da aprovada
(1 px na palavra) e, nos pares com V/M, os da referência após o fator kx; centro = o da legenda aprovada. Cada ícone parte do próprio JP.
  build/venv/bin/python icones_salvamento_ref.py
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).parent))
import icones_sistema_pt as I  # noqa: E402  (cobertura/glifos da aprovada, cores, bases JP)

OUT = Path(__file__).resolve().parent.parent; SAI = OUT / "candidatas/_ICONES_SISTEMA"
REF = OUT / "referencias_mike/ICON0_D2_ref_DADOS_DE_SALVAMENTO_22nov.png"
HR = 16; AFX, AFY = 0.10, 0.45
TXT = "DADOSDESALVAMENTO"


def hires(cap, p, y0=58, y1=80):
    """captura → grade da textura em alta resolução (HR× por pixel), linhas y0..y1"""
    sx, sy, tx, ty = p; H = (y1 - y0) * HR; W = 144 * HR
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    u = (tx + ((X + 0.5) / HR) * sx - 0.5).astype(np.float32); v = (ty + (y0 + (Y + 0.5) / HR) * sy - 0.5).astype(np.float32)
    return cv2.remap(cap, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def registrar(cap, jp):
    def amostra(p, y0, y1):
        h = hires(cap, p, y0, y1); return h.reshape(y1 - y0, HR, 144, HR, 3).mean((1, 3))
    alvo = np.r_[np.arange(0, 61), [78, 79]]
    def erro(p):
        a = amostra(p, 0, 80); return float(np.abs(a[alvo] - jp[alvo]).mean())
    # moldura do visualizador: borda azul em x 7/482–483 e y 7–8/291–292 → início do ícone
    p0 = [(482 - 8 + 1) / 144, (291 - 9 + 1) / 80, 8.0, 9.0]
    r = minimize(erro, p0, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-4, maxiter=600))
    return r.x, float(r.fun)


def letras_cols(m, lim=0.5):
    core = (m >= lim).any(0); s = []; x = 0
    while x < len(core):
        if core[x]:
            a = x
            while x < len(core) and core[x]:
                x += 1
            s.append((a, x - 1))
        else:
            x += 1
    return s


def afinar(hi, topo, base):
    """= icon0_figma (afinamento ao peso dos kanas), em unidades de pixel da textura × HR"""
    dentro = (hi >= 0.5).astype(np.uint8); rx = int(round(AFX * HR)); ry = int(round(AFY * HR))
    ex = cv2.erode(dentro, np.ones((1, 2 * rx + 1), np.uint8)); exy = cv2.erode(ex, np.ones((2 * ry + 1, 1), np.uint8))
    fino = exy.copy(); m_ = ry + int(round(HR / 3.2))            # + 1 px da captura (≈ 1/3,2 px da textura)
    fino[max(0, topo - HR // 3):topo + m_ + 1] = ex[max(0, topo - HR // 3):topo + m_ + 1]
    fino[base - m_:base + HR // 3 + 1] = ex[base - m_:base + HR // 3 + 1]
    return fino.astype(np.float32)


def corpo_mais_1(g, y0):
    """= icon0_corpo_mais_1px: repete a linha só-haste mais baixa (66–70) e desce o resto 1 px (até a linha 77)"""
    seg = g.copy(); difs = {r: max(float(np.abs(seg[r - y0] - seg[r - y0 + 1]).max()), float(np.abs(seg[r - y0] - seg[r - y0 - 1]).max())) for r in range(66, 71)}
    iguais = [r for r, d in difs.items() if d <= 40 / 255 * 1.0 + 0.16]
    r = max(iguais) if iguais else min(difs, key=lambda rr: (difs[rr], -rr))
    novo = seg.copy(); novo[r - y0 + 1:77 - y0 + 1] = seg[r - y0:77 - y0]; return novo, r


def main():
    cap = np.array(Image.open(REF).convert("RGB")).astype(np.float32)
    jp2 = np.array(Image.open(I.PX / f"{I.JP['D2_save_ICON0']}.png").convert("RGB")).astype(np.float32)
    p, err = registrar(cap, jp2); R = dict(registro=dict(sx=round(float(p[0]), 4), sy=round(float(p[1]), 4), tx=round(float(p[2]), 3), ty=round(float(p[3]), 3), erro_medio=round(err, 2)))
    y0 = 58; hi_rgb = hires(cap, p, y0, 80)
    esc = (cap[..., 0] > 100) & (cap[..., 1] < 90) & (cap[..., 2] < 100); cor = np.median(cap[esc], 0); R["cor_texto_ref"] = cor.round().tolist()
    lum = hi_rgb.mean(-1); hi = np.clip((255 - lum) / (255 - cor.mean()), 0, 1)
    hi[:(62 - y0) * HR] = 0; hi[(77 - y0) * HR:] = 0                      # só a faixa do texto (o traço laranja fica de fora)
    # segmentação por COMPONENTES CONECTADOS na grade de alta resolução (L-V-A se sobrepõem na horizontal em linhas diferentes,
    # então cortes verticais não servem): cada letra = sua mancha (≥ 0,35) dilatada 3 sub-px para levar o antisserrilhado
    from scipy.ndimage import label, binary_dilation
    banda = np.zeros_like(hi, bool); banda[(63 - y0) * HR:(75 - y0) * HR] = True
    for lim_c in (0.35, 0.45, 0.55, 0.65, 0.75):
        lab, n = label((hi >= lim_c) & banda)
        comps = [(np.where(lab == k)[1].mean(), k, int((lab == k).sum())) for k in range(1, n + 1)]
        comps = sorted([c for c in comps if c[2] >= HR * HR // 2])      # descarta fiapos
        if len(comps) == len(TXT):
            break
    R["letras_ref_detectadas"] = len(comps); R["limiar_componentes"] = lim_c
    if len(comps) != len(TXT):
        raise SystemExit(f"componentes: {len(comps)} ≠ 17")
    mascaras = []
    for _, k, _ in comps:
        m = binary_dilation(lab == k, iterations=3) & banda; mascaras.append(m)
    sh = []
    for m in mascaras:
        cols = np.where((m & (hi >= 0.5))[(64 - y0) * HR:(73 - y0) * HR].any(0))[0]; sh.append((int(cols.min()), int(cols.max())))
    sr = [(a_ / HR, b_ / HR) for a_, b_ in sh]
    # ---- calibração de largura (letras comuns)
    cov_a = I.cobertura(); NUC = I.NUC
    apr_w = {}
    for c, a, b in NUC:
        apr_w.setdefault(c, []).append(b - a + 1)
    ref_w = {}
    for c, (a, b) in zip(TXT, sr):
        ref_w.setdefault(c, []).append(round(b - a + 1 / HR, 3))
    comuns = [c for c in "DAOSENTL" if c in apr_w and c in ref_w]
    razoes = [np.median(apr_w[c]) / np.median(ref_w[c]) for c in comuns]; kx = 1.0   # NÃO escalar: mudaria a espessura (proibido); só se REGISTRA a razão
    R["largura_razao_mediana_medida"] = round(float(np.median(razoes)), 3)
    R["largura"] = dict(nucleo_aprovado={c: apr_w[c] for c in comuns}, nucleo_ref={c: ref_w[c] for c in comuns}, razoes=dict(zip(comuns, [round(r, 3) for r in razoes])), kx=round(kx, 4))
    # ---- cada letra da referência pela cadeia: largura kx (no próprio centro), afinamento, redução, corpo +1
    corpo_rows = np.where((hi >= 0.5).sum(1) >= 0.15 * (hi >= 0.5).sum(1).max())[0]; topo0, base0 = int(corpo_rows.min()), int(corpo_rows.max())
    # ALTURA DAS MAIÚSCULAS: o corpo da referência (registrada pelo logotipo) é comparado ao corpo da legenda aprovada ANTES do +1 px
    # (= 9 linhas, 64–72); fator UNIFORME f (mesmo nos 2 eixos → proporções e espessura relativa das letras do Mike preservadas)
    alvo_topo = (64 - y0) * HR; alvo_h = 9 * HR; f = alvo_h / (base0 - topo0 + 1)
    R["altura"] = dict(corpo_ref_px=round((base0 - topo0 + 1) / HR, 3), corpo_aprovado_antes_do_mais1=9, fator_uniforme=round(f, 4))
    topo, base = alvo_topo, alvo_topo + alvo_h - 1
    proc = {}
    for i, (c, m) in enumerate(zip(TXT, mascaras)):
        cols = np.where(m.any(0))[0]; e, d = int(cols.min()), int(cols.max())
        g = (hi * m)[:, e:d + 1]
        gz = cv2.resize(g, (max(HR, int(round(g.shape[1] * f))), int(round(g.shape[0] * f))), interpolation=cv2.INTER_AREA)
        gs = np.zeros((g.shape[0], gz.shape[1]), np.float32); off = alvo_topo - int(round(topo0 * f))      # topo do corpo → linha 64
        a0, b0 = max(0, off), min(g.shape[0], off + gz.shape[0]); gs[a0:b0] = gz[a0 - off:b0 - off]
        gf = afinar(gs, topo, base)
        n0 = int(np.where((gf[(64 - y0) * HR:(73 - y0) * HR] >= 0.5).any(0))[0].min()); fase = (-n0) % HR
        gf = np.pad(gf, ((0, 0), (fase, 0))); pad = (-gf.shape[1]) % HR; gf = np.pad(gf, ((0, 0), (0, pad)))
        gn = gf.reshape(80 - y0, HR, gf.shape[1] // HR, HR).mean((1, 3))
        gn, r = corpo_mais_1(gn, y0)
        proc.setdefault(c, (gn, r))
    # ---- validação: letras comuns processadas × aprovadas (alinhadas pelo início do núcleo)
    G = I.glifos(cov_a); val = {}
    for c in comuns:
        ga = G[c][0]; gr = proc[c][0][62 - y0:78 - y0]
        ca_, cr_ = letras_cols(ga[2:12])[0], letras_cols(gr[2:12])
        if not cr_:
            continue
        cr_ = cr_[0]; L = max(ga.shape[1] - ca_[0], gr.shape[1] - cr_[0])
        A = np.zeros((16, L)); Bm = np.zeros((16, L)); A[:, :ga.shape[1] - ca_[0]] = ga[:, ca_[0]:]; Bm[:, :gr.shape[1] - cr_[0]] = gr[:, cr_[0]:]
        val[c] = dict(correlacao=round(float(np.corrcoef(A.ravel(), Bm.ravel())[0, 1]), 3), dif_media=round(float(np.abs(A - Bm).mean()), 3),
                      nucleo_aprov=ca_[1] - ca_[0] + 1, nucleo_ref_proc=cr_[1] - cr_[0] + 1)
    R["validacao_letras_comuns"] = val
    # ---- composição
    extra = {"V": (proc["V"][0][62 - y0:78 - y0], 0), "M": (proc["M"][0][62 - y0:78 - y0], 0)}
    vaos_apr = {i: NUC[i][1] - NUC[i - 1][2] - 1 for i in range(1, len(NUC))}
    def vao_ref(i):                                       # vão de núcleo da referência entre as letras i-1 e i, após kx
        return int(round((sr[i][0] - sr[i - 1][1] - 1 / HR) * kx))
    k = {c: i for i, c in enumerate(TXT)}
    seq = [(NUC[0][0], 0)] + [(NUC[i][0], vaos_apr[i]) for i in range(1, 7)] + [("S", vaos_apr[7])]
    sal = list("ALVAMENTO"); base_i = 8
    for j, c in enumerate(sal):
        i = base_i + j + 1; ant = TXT[i - 1]
        vao = vao_ref(i) if (c in "VM" or ant in "VM") else 1
        seq.append((c, vao))
    Ws, pos = I.compor(seq, G, extra)
    ink = np.where((Ws > 0.08).any(0))[0]; ink_a = np.where((cov_a > 0.08).any(0))[0]
    dx = int(round((ink_a.min() + ink_a.max()) / 2 - (ink.min() + ink.max()) / 2))
    cam = np.zeros_like(cov_a); cam[:, ink.min() + dx:ink.max() + dx + 1] = Ws[:, ink.min():ink.max() + 1]
    R["composicao"] = dict(letras=[(c, int(x) + dx) for c, x in pos], vaos=[v for _, v in seq], tinta_x=[int(ink.min() + dx), int(ink.max() + dx)], tinta_x_aprovada=[int(ink_a.min()), int(ink_a.max())])
    for nome, base_k, cor_t in (("D1_save_ICON0_DADOS_DE_SALVAMENTO", "D1_save_ICON0", I.COR_D1), ("D2_save_ICON0_DADOS_DE_SALVAMENTO", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base_k]}.png").convert("RGB")).astype(float)
        o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx_ = cam > 0; o[I.Y0:I.Y1][tx_] = (255 * (1 - cam[..., None]) + cor_t * cam[..., None])[tx_]
        o = np.clip(np.round(o), 0, 255).astype(np.uint8); pth = SAI / f"{nome}_ref_mike_22nov.png"; Image.fromarray(o, "RGB").save(pth)
        d = (o.astype(int) != jp.astype(int)).any(-1)
        R[nome] = dict(arquivo=pth.name, md5=hashlib.md5(pth.read_bytes()).hexdigest(), px_alterados=int(d.sum()), fora_da_faixa=int(d[:I.Y0].sum() + d[I.Y1:].sum()))
    np.save(SAI / "glifo_V_ref_mike.npy", extra["V"][0]); np.save(SAI / "glifo_M_ref_mike.npy", extra["M"][0])
    json.dump(R, open(SAI / "salvamento_ref_mike.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(R, ensure_ascii=False, indent=1, default=float))
    for n in ("V", "M"):
        print(n)
        for y in range(64 - 62, 76 - 62):
            print("  " + " ".join(f"{int(round(v * 9))}" if v > 0.04 else "." for v in extra[n][0][y]))


if __name__ == "__main__":
    main()
