#!/usr/bin/env python3
"""AUDITORIA RETROSPECTIVA DO ESPAÇAMENTO E DO ACABAMENTO — CG302A–CG308A aprovados (+ CG309A candidata V3, só como controle) (21/11).
SÓ LEITURA dos aprovados (versões vigentes: v2 de sombra no CG302A–CG307A, CG308A aprovada). Nada é alterado.

Por PAR de letras adjacentes (letras PT exatas = glifo usado × posição gravada na composição; referências EN/JP extraídas das imagens
originais, letra a letra por componentes conexos):
  folga_nucleo   menor distância horizontal, linha a linha, entre os núcleos brancos (w > 0,5)
  folga_borda    idem com o antisserrilhado (w > 0,15)
  folga8         menor folga considerando também as linhas vizinhas (±1): 0 = os núcleos se tocam na diagonal (8-vizinhança)
  sobrepos_borda pixels em que o antisserrilhado das duas letras se sobrepõe (w > 0,15 nas duas)
  folga_clara    folga entre (letra da esquerda + sua sombra visível) e a letra da direita: ≤ 0 = a sombra encosta na letra seguinte
  vao_nucleo     média da folga dos núcleos (w > 0,5) nas linhas em que as duas letras têm tinta (limitada a 6 px)
  vao_optico     vão EFETIVO: fundo real entre os núcleos, somando (1 − w) dos pixels parciais, média das linhas (limitado a 6) =
                 espaço percebido; é a medida principal (PT e referências medidos da imagem do mesmo jeito, descontada a sombra)
  ritmo          vao_optico − mediana da palavra
Referência de cada par: o mesmo par no EN/JP (EN do próprio arquivo primeiro) ou, se não existir, par com a MESMA GEOMETRIA de borda
(haste / curva / diagonal) nas palavras originais.
Também: pixels anômalos (sujeira, resto de letra, dente) nas zonas reconstruídas fora do texto PT.
Saídas: candidatas/_testes_CG30x/auditoria_espacamento/<CG>_pares.tsv, resumo.json; folhas/AUDITORIA_ESPACAMENTO_<CG>.png
  build/venv/bin/python auditoria_espacamento_cg30x.py [CG302A ...]
"""
import json, sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402

DEST = C.TST / "auditoria_espacamento"
APROV = {n: f"{n}_pt_APROVADA_v2_sombra_20nov.png" for n in ("CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A")}
APROV["CG308A"] = "CG308A_pt_APROVADA_20nov.png"
# versões VIGENTES após os ajustes manuais aprovados em 21/11 (i-r, S-a, l-ú)
APROV.update(CG308A="CG308A_pt_APROVADA_esp_v2b_21nov.png", CG305A="CG305A_pt_APROVADA_esp_v2c_21nov.png", CG303A="CG303A_pt_APROVADA_esp_v1_21nov.png", CG302A="CG302A_pt_APROVADA_esp_v1_21nov.png", CG304A="CG304A_pt_APROVADA_esp_v2_21nov.png", CG306A="CG306A_pt_APROVADA_esp_v2_21nov.png", CG307A="CG307A_pt_APROVADA_kern_lu-1_21nov.png")
APROV["CG309A"] = "CG309A_pt_manual.png"                    # (histórico) candidata V3
APROV["CG310A"] = "CG310A_pt_manual.png"                    # candidata (não aprovada)
# 21/11 (fim): faixa superior u-d −1 + d-e +1 aprovada nos sete — vigentes = sup_ud_de; a faixa inferior continua vindo das variantes anteriores
APROV.update({n: f"{n}_pt_APROVADA_sup_ud_de_21nov.png" for n in ("CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A", "CG308A")})
APROV["CG309A"] = "CG309A_pt_APROVADA_v5_21nov.png"        # v5 aprovada (21/11)
APROV["CG310A"] = "CG310A_pt_APROVADA_p2_21nov.png"        # P2 aprovada (21/11)
APROV["CG311A"] = "CG311A_pt_APROVADA_p3_21nov.png"        # P3 aprovada (21/11)
APROV["CG302A"] = "CG302A_pt_APROVADA_maiusculas_V1_21nov.png"   # capitalização V1 aprovada (21/11): "Mudança de Perspectiva" / "História Alternativa"
APROV["CG303A"] = "CG303A_pt_APROVADA_maiusculas_21nov.png"      # capitalização da faixa superior aprovada (21/11)
APROV.update({n: f"{n}_pt_APROVADA_maiusculas_21nov.png" for n in ("CG304A", "CG305A", "CG306A", "CG307A", "CG308A", "CG309A", "CG310A", "CG311A")})   # idem (21/11)
SOMBRA = {"CG302A": (0.50, 0.50), "CG303A": (0.50, 0.50), "CG304A": (0.50, 0.50), "CG305A": (0.50, 0.50), "CG306A": (0.50, 0.50),
          "CG307A": (0.34, 0.34), "CG308A": (0.495, 0.501), "CG309A": (0.497, 0.498), "CG310A": (0.496, 0.499), "CG311A": (0.504, 0.503)}
EN_TXT = {"CG302A": "Another Story if route", "CG303A": "Kyousuke View", "CG304A": "Kirino View", "CG305A": "Kuroneko View",
          "CG306A": "Saori View", "CG307A": "an intermission", "CG308A": "Manami View", "CG309A": "Ayase View", "CG310A": "Kanako View", "CG311A": "Sena View"}
BANDA = {"superior": (211, 236, 70, 266, 227), "inferior": (228, 254, 312, 470, 244)}   # y0, y1, x0, x1, linha de base
BASE = {"ã": "a", "ó": "o", "ú": "u", "ç": "c"}
# grupos tipográficos do LADO que fica voltado para o vizinho (para achar par equivalente quando o par exato não existe no original)
LADO_DIR = {**{c: "haste" for c in "nmhuadilHMNIq"}, **{c: "curva" for c in "oecpbsS"}, **{c: "diagonal" for c in "vwykxAVK"},
            "r": "r", "t": "t", "f": "t"}
LADO_ESQ = {**{c: "haste" for c in "nmhuilrpbkKHMNIPRDL"}, **{c: "curva" for c in "oecadqgsSC"}, **{c: "diagonal" for c in "vwyxAV"},
            "t": "t"}


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def fundo(n):
    v2 = C.SAI / f"{n}_fundo_limpo_v2.png"
    return rgba(v2 if v2.exists() else C.SAI / f"{n}_fundo_limpo.png")


# ---------- letras PT exatas ----------
# versão vigente que é uma variante de espaçamento: posições das letras vêm de variantes.json (não da composição original)
VIGENTE_VAR = {"CG302A": "CG302A_esp_v1", "CG303A": "CG303A_esp_v1", "CG304A": "CG304A_esp_v2", "CG305A": "CG305A_esp_v2c", "CG308A": "CG308A_esp_v2b", "CG309A": "CG309A_v5_passo1_inf", "CG310A": "CG310A_p2_passo1_inf", "CG311A": "CG311A_p3_passo1_inf", "CG306A": "CG306A_esp_v2",
               "CG307A": "CG307A_kern_lu-1"}


VIGENTE_SUP = {n: f"{n}_sup_ud_de" for n in ("CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A", "CG308A")}
VIGENTE_SUP["CG309A"] = "CG309A_v5"
VIGENTE_SUP["CG310A"] = "CG310A_p2"
VIGENTE_SUP["CG311A"] = "CG311A_p3"


VIGENTE_CAP = {"CG302A": "CG302A_maiusculas_V1"}          # capitalização aprovada (21/11): posições das duas faixas
VIGENTE_CAP_SUP = {n: f"{n}_maiusculas_sup" for n in ("CG303A", "CG304A", "CG305A", "CG306A", "CG307A", "CG308A", "CG309A", "CG310A", "CG311A")}   # capitalização aprovada só da faixa superior (21/11)


def pos_vigentes(n, faixa):
    if n in VIGENTE_CAP:
        return json.load(open(C.OUT / f"candidatas/_variantes_CG30x_capitalizacao/{VIGENTE_CAP[n]}.json"))["letras"][faixa]["depois"]
    if faixa == "superior" and n in VIGENTE_CAP_SUP:
        return json.load(open(C.OUT / f"candidatas/_variantes_CG30x_capitalizacao/{VIGENTE_CAP_SUP[n]}.json"))["letras"]["depois"]
    js = json.load(open(C.TST / f"{n}_pt_manual.json")); pos = js[faixa]["letras"]
    if faixa == "superior" and n in VIGENTE_SUP:
        return json.load(open(C.OUT / "candidatas/_variantes_CG30x_espacamento/variantes.json"))[VIGENTE_SUP[n]]["letras_novas"]
    if n in VIGENTE_VAR:
        v = json.load(open(C.OUT / "candidatas/_variantes_CG30x_espacamento/variantes.json"))[VIGENTE_VAR[n]]
        if v["faixa"] == faixa:
            pos = v["letras_novas"]
    return pos


def letras_pt(n, faixa, shape):
    js = json.load(open(C.TST / (f"{n}_pt_manual.json"))); Z = np.load(C.TST / f"{n}_pt_manual_glifos.npz")
    y_base = BANDA[faixa][4]; out = []
    for c, xn in pos_vigentes(n, faixa):
        g = Z[f"c{ord(c)}"]; n0 = int(np.where((g > 0.5).any(0))[0].min()); x0 = xn - n0; oy = y_base - 15
        m = np.zeros(shape); m[oy:oy + g.shape[0], x0:x0 + g.shape[1]] = g; out.append((c, m))
    return out, js[faixa]["texto"]


# ---------- letras das imagens originais (EN / JP) ----------
def k_imagem(img, B, faixa):
    """opacidade da sombra da faixa NA PRÓPRIA IMAGEM (pixel abaixo-à-direita de um branco puro), só o núcleo da sombra (≥ 0,2)"""
    y0, y1, x0, x1, _ = BANDA[faixa]; c, b = img[y0:y1, x0:x1, :3], B[y0:y1, x0:x1, :3]; ks = []
    for i in range(c.shape[0] - 1):
        for j in range(c.shape[1] - 1):
            if (c[i, j] >= 250).all() and (c[i + 1, j + 1] < b[i + 1, j + 1] - 3).all():
                ks.append(float(1 - (c[i + 1, j + 1] / b[i + 1, j + 1]).mean()))
    ks = [k for k in ks if k >= 0.2]
    return float(np.median(ks)) if ks else 0.4


def extrair_w(img, B, faixa):
    """camada branca w a partir da imagem, DESCONTANDO a sombra (C = B(1−s)(1−w) + 255w, s = K·w(x−1, y−1)), em ordem de varredura —
    mesmo procedimento para PT, EN e JP (comparação simétrica)"""
    y0, y1, x0, x1, _ = BANDA[faixa]; w = np.zeros(img.shape[:2]); K = k_imagem(img, B, faixa)
    for y in range(y0, y1):
        s = K * w[y - 1, x0 - 1:x1 - 1]; bs = B[y, x0:x1, :3] * (1 - s)[:, None]
        w[y, x0:x1] = np.clip(((img[y, x0:x1, :3] - bs) / np.maximum(255 - bs, 1)).min(-1), 0, 1)
    return w


def componentes(mask):
    lab = np.zeros(mask.shape, int); k = 0
    for y, x in zip(*np.where(mask)):
        if lab[y, x]:
            continue
        k += 1; q = deque([(y, x)]); lab[y, x] = k
        while q:
            a, b = q.popleft()
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    yy, xx = a + da, b + db
                    if 0 <= yy < mask.shape[0] and 0 <= xx < mask.shape[1] and mask[yy, xx] and not lab[yy, xx]:
                        lab[yy, xx] = k; q.append((yy, xx))
    return lab, k


def letras_img(w, texto, faixa):
    """divide a tinta da faixa em letras: componentes conexos do núcleo atribuídos pelo trecho de colunas do segmentar; antisserrilhado
    atribuído ao núcleo mais próximo"""
    y0, y1, x0, x1, _ = BANDA[faixa]; sub = w[y0:y1, x0:x1]
    seg = P.segmentar(sub, texto); chars = [s[0] for s in seg]
    lab, k = componentes(sub > 0.5); dono = np.full(sub.shape, -1)
    for i in range(1, k + 1):
        ys, xs = np.where(lab == i); cx = xs.mean(); j = min(range(len(seg)), key=lambda t: 0 if seg[t][3][0] - 0.5 <= cx <= seg[t][3][1] + 0.5 else
                                                              min(abs(cx - seg[t][3][0]), abs(cx - seg[t][3][1])))
        if seg[j][4] == -1:                                   # letras coladas no núcleo: corta pela coluna do segmentar
            for yy, xx in zip(ys, xs):
                dono[yy, xx] = next(t for t in range(len(seg)) if seg[t][1] <= xx < seg[t][2]) if any(seg[t][1] <= xx < seg[t][2] for t in range(len(seg))) else j
        else:
            dono[ys, xs] = j
    ny, nx = np.where(dono >= 0)
    for yy, xx in zip(*np.where((sub > 0.05) & (dono < 0))):
        d = np.maximum(np.abs(ny - yy), np.abs(nx - xx)); dono[yy, xx] = dono[ny[d.argmin()], nx[d.argmin()]]
    out = []
    for i, c in enumerate(chars):
        m = np.zeros(w.shape); m[y0:y1, x0:x1] = np.where(dono == i, sub, 0); out.append((c, m))
    return out


# ---------- métricas do par ----------
def perfil(m, t, lado):
    r = {}
    for y in np.where((m > t).any(1))[0]:
        xs = np.where(m[y] > t)[0]; r[int(y)] = int(xs.max() if lado == "dir" else xs.min())
    return r


def classe(p):
    if len(p) < 3:
        return "—"
    v = np.array([p[k] for k in sorted(p)]); d = np.diff(v)
    if np.ptp(v) <= 1:
        return "haste"
    if (d >= 0).all() or (d <= 0).all():
        return "diagonal"
    return "curva"


def par(a, b, K):
    ra5, lb5 = perfil(a, 0.5, "dir"), perfil(b, 0.5, "esq"); ra1, lb1 = perfil(a, 0.15, "dir"), perfil(b, 0.15, "esq")
    comum = sorted(set(ra5) & set(lb5)); comum1 = sorted(set(ra1) & set(lb1))
    if not comum:
        return None
    f5 = [lb5[y] - ra5[y] - 1 for y in comum]; f1 = [lb1[y] - ra1[y] - 1 for y in comum1]
    f8 = min(lb5[y2] - ra5[y] - 1 for y in ra5 for y2 in (y - 1, y, y + 1) if y2 in lb5)
    s = np.zeros_like(a); s[1:, 1:] = K * a[:-1, :-1]; raS = perfil(np.maximum(a, (s > 0.2).astype(float)), 0.15, "dir")
    fc = min(lb1[y] - raS[y] - 1 for y in lb1 if y in raS)
    zona = [y for y in comum]                                  # linhas em que as duas têm núcleo
    # vão EFETIVO: fundo real entre os núcleos, contando pixel parcial (1 − w), por linha, limitado a 6 — é o que o olho percebe
    tinta = np.maximum(a, b); ef = [float(np.sum(1 - tinta[y, ra5[y] + 1:lb5[y]])) if lb5[y] > ra5[y] + 1 else 0.0 for y in zona]
    # PONTE: na imagem final as duas letras se somam (1 − (1−a)(1−b)); pixel entre os dois núcleos que fica claro (> 0,5) só pela
    # soma das bordas une as letras visualmente; folga_composta = menor nº de colunas escuras (< 0,5) entre os núcleos, por linha
    comp = 1 - (1 - a) * (1 - b); pontes = 0; fcomp = []
    for y in zona:
        seg = comp[y, ra5[y] + 1:lb5[y]]; pontes += int((seg > 0.5).sum()); fcomp.append(int((seg <= 0.5).sum()) if (seg <= 0.5).all() else 0)
    return dict(pontes=pontes, folga_composta=min(fcomp) if fcomp else None, folga_nucleo=min(f5), folga_borda=min(f1) if f1 else None, folga8=int(f8), sobrepos_borda=int(((a > 0.15) & (b > 0.15)).sum()),
                folga_clara=int(fc), vao_optico=round(float(np.mean(np.minimum(ef, 6))), 2), vao_nucleo=round(float(np.mean(np.minimum(f5, 6))), 2), linhas=len(zona),
                classe=f"{classe({y: ra5[y] for y in zona})}|{classe({y: lb5[y] for y in zona})}",
                x=int(np.where((a > 0.5).any(0))[0].max()))


def pares(letras, K):
    out = []
    for i in range(len(letras) - 1):
        (ca, a), (cb, b) = letras[i], letras[i + 1]
        r = par(a, b, K)
        if r:
            ys, xs = np.where((a > 0.15) | (b > 0.15)); out.append(dict(par=ca + cb, bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], **r))
    return out


def palavras(letras, texto):
    """separa as letras por palavra (pares só dentro da palavra)"""
    ws, i = [], 0
    for pal in texto.split(" "):
        ws.append(letras[i:i + len(pal)]); i += len(pal)
    return ws


def main(arqs):
    DEST.mkdir(exist_ok=True)
    # biblioteca de referência: EN (todas as faixas de todos os arquivos) + JP ("Changing Perspective", "Another Story if route",
    # "an intermission", e o "View" das faixas inferiores dos nomes)
    ref = []
    for n in EN_TXT:
        B = fundo(n); en = rgba(C.EN2 / f"image_event__{n}.gim.png"); jp = rgba(C.JP2 / f"image_event__{n}.gim.png")
        for faixa, txt, img, orig in (("superior", "Changing Perspective", en, "EN"), ("inferior", EN_TXT[n], en, "EN"),
                                      ("superior", "Changing Perspective", jp, "JP")) + ((("inferior", EN_TXT[n], jp, "JP"),) if n in ("CG302A", "CG307A") else ()):
            try:
                L = letras_img(extrair_w(img, B, faixa), txt, faixa)
            except AssertionError:
                continue
            for pal in palavras(L, txt):
                for i, p in enumerate(pares(pal, 0.5)):
                    a, b = pal[i][1], pal[i + 1][1]; ys, xs = np.where((a > 0.15) | (b > 0.15))
                    if B[ys.min():ys.max() + 2, xs.min():xs.max() + 2, :3].mean(-1).max() > 200:
                        continue                                    # fundo claro demais: extração pouco confiável
                    ref.append(dict(arquivo=n, origem=orig, texto=txt, faixa=faixa, **p))
    json.dump(ref, open(DEST / "referencias.json", "w"), indent=0, ensure_ascii=False)
    resumo = {}
    for n in arqs:
        img = rgba(C.OUT / "candidatas/_pt_CG30x" / APROV[n]); B = fundo(n); linhas = []
        for faixa, K in zip(("superior", "inferior"), SOMBRA[n]):
            Lc, texto = letras_pt(n, faixa, img.shape[:2])
            # PT: composição exata desenhada sobre fundo UNIFORME com a sombra do arquivo e extraída pelo mesmo procedimento das referências
            # (comparação simétrica sem o ruído de fundos claros, como o cabelo do CG304A; os efeitos do fundo real são vistos na folha)
            W = np.zeros(img.shape[:2])
            for _, m in Lc:
                W = 1 - (1 - W) * (1 - m)
            Bu = np.zeros(img.shape); Bu[..., :3] = (96, 100, 140); Bu[..., 3] = 255; sw = np.zeros_like(W); sw[1:, 1:] = K * W[:-1, :-1]
            sint = Bu.copy(); sint[..., :3] = Bu[..., :3] * ((1 - sw) * (1 - W))[..., None] + 255 * W[..., None]
            L = letras_img(extrair_w(np.round(sint), Bu, faixa), texto, faixa)
            exatos = {}
            for pal in palavras(Lc, texto):                                  # contato/sobreposição exatos, pela composição gravada
                for q in pares(pal, K):
                    exatos.setdefault(q["par"], []).append(q)
            vistos = {}
            for pal in palavras(L, texto):
                ps = pares(pal, K)
                for q in ps:
                    i = vistos.get(q["par"], 0); vistos[q["par"]] = i + 1; e = exatos[q["par"]][i]
                    q.update(folga8_exata=e["folga8"], sobrepos_exata=e["sobrepos_borda"], folga_nucleo_exata=e["folga_nucleo"], pontes_exata=e["pontes"],
                             folga_composta_exata=e["folga_composta"])
                if not ps:
                    continue
                med = float(np.median([p["vao_optico"] for p in ps]))
                for p in ps:
                    chave = "".join(BASE.get(c, c) for c in p["par"])
                    mesmo = [r for r in ref if r["par"] == chave]
                    mesmo.sort(key=lambda r: (r["arquivo"] != n, r["origem"] != "EN"))
                    a_, b_ = chave[0], chave[1]
                    ga, gb = LADO_DIR.get(a_), LADO_ESQ.get(b_)
                    geo = [r for r in ref if LADO_DIR.get(r["par"][0]) == ga and LADO_ESQ.get(r["par"][1]) == gb and ga and gb]
                    geo.sort(key=lambda r: (not (r["par"][0] == a_ or r["par"][1] == b_), r["origem"] != "EN"))
                    if geo and any(r["par"][0] == a_ or r["par"][1] == b_ for r in geo):
                        geo = [r for r in geo if r["par"][0] == a_ or r["par"][1] == b_]
                    alvo = mesmo or geo
                    p["refs"] = [dict(arquivo=r["arquivo"], origem=r["origem"], texto=r["texto"], par=r["par"], bbox=r["bbox"], vao=r["vao_optico"]) for r in alvo[:3]]
                    rv = [r["vao_optico"] for r in alvo]; rf = [r["folga8"] for r in alvo]; rc = [r["folga_clara"] for r in alvo]
                    p.update(faixa=faixa, palavra="".join(c for c, _ in pal), ritmo=round(p["vao_optico"] - med, 2),
                             ref_tipo="mesmo par" if mesmo else (f"equivalente {ga}|{gb}: " + ",".join(sorted({r['par'] for r in alvo})) if alvo else "sem referência"), ref_n=len(alvo),
                             ref_ex=(f"{alvo[0]['origem']} '{alvo[0]['texto']}' ({alvo[0]['arquivo']})" if alvo else "—"),
                             ref_vao_optico=round(float(np.median(rv)), 2) if rv else None, ref_folga8_min=int(min(rf)) if rf else None,
                             ref_folga_clara_min=int(min(rc)) if rc else None,
                             ref_pontes_max=max(r["pontes"] for r in alvo) if alvo else None)
                    alertas = []; dv = None if p["ref_vao_optico"] is None else round(p["vao_optico"] - p["ref_vao_optico"], 2); p["delta_ref"] = dv
                    if p["folga8_exata"] <= 0 and (p["ref_folga8_min"] is None or p["ref_folga8_min"] > 0):
                        alertas.append("núcleos se tocam (o original não)")
                    elif p["folga8_exata"] <= 0:
                        alertas.append("núcleos se tocam na diagonal (o original também)")
                    if p["pontes_exata"] > 0:
                        alertas.append(f"PONTE: {p['pontes_exata']} px claros entre os núcleos (bordas somadas)")
                    if p["sobrepos_exata"] > 0:
                        alertas.append(f"antisserrilhado sobreposto ({p['sobrepos_exata']} px)")
                    if p["ref_folga_clara_min"] is not None and p["folga_clara"] <= p["ref_folga_clara_min"] - 2:
                        alertas.append(f"sombra mais colada que no original ({p['folga_clara']} × {p['ref_folga_clara_min']})")
                    # limites calibrados pelas decisões do Mike no "Ayase" (vão efetivo − EN): V0 A-y −0,81 = defeito; V4 −0,25 = aceitável;
                    # V3 +0,68 = escolhida. Ruído do método nos pares idênticos ao JP: ±0,23
                    if dv is not None and dv <= -0.75:
                        alertas.append(f"APERTADO (nível do A-y revogado): vão efetivo {p['vao_optico']} × {p['ref_vao_optico']} ({dv:+})")
                    elif dv is not None and dv <= -0.45:
                        alertas.append(f"um pouco apertado: vão efetivo {p['vao_optico']} × {p['ref_vao_optico']} ({dv:+})")
                    if dv is not None and dv >= 1.2:
                        alertas.append(f"mais aberto que o original: {p['vao_optico']} × {p['ref_vao_optico']} ({dv:+})")
                    if dv is None:
                        alertas.append("sem referência no original")
                    p["alertas"] = "; ".join(alertas); linhas.append(p)
        cols = ["faixa", "palavra", "par", "x", "classe", "folga_nucleo", "folga_borda", "folga8", "folga8_exata", "sobrepos_exata", "pontes_exata", "folga_composta_exata", "folga_clara", "vao_nucleo", "vao_optico",
                "ritmo", "delta_ref", "ref_tipo", "ref_n", "ref_ex", "ref_vao_optico", "ref_folga8_min", "ref_folga_clara_min", "alertas"]
        with open(DEST / f"{n}_pares.tsv", "w") as f:
            f.write("\t".join(cols) + "\n")
            for p in linhas:
                f.write("\t".join(str(p[c]) for c in cols) + "\n")
        # pixels anômalos nas zonas reconstruídas (onde o fundo difere do JP) fora do texto PT: diferença para a mediana 3×3
        jp = rgba(C.JP2 / f"image_event__{n}.gim.png"); recon = (np.abs(B - jp).max(-1) > 0)
        pegada = np.zeros(img.shape[:2], bool)
        for faixa, K in zip(("superior", "inferior"), SOMBRA[n]):
            for _, m in letras_pt(n, faixa, img.shape[:2])[0]:
                mm = m > 0.002; pegada |= mm; pegada[1:, 1:] |= mm[:-1, :-1]
        g = img[..., :3].mean(-1); pad = np.pad(g, 1, mode="edge")
        viz = np.stack([pad[1 + dy:1 + dy + g.shape[0], 1 + dx:1 + dx + g.shape[1]] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx])
        dev = np.abs(g - np.median(viz, 0)); iso = (np.abs(g[None] - viz).min(0) > 8)     # pixel diferente de TODOS os 8 vizinhos
        anom = recon & ~pegada & (dev > 10) & iso
        json.dump(linhas, open(DEST / f"{n}_pares.json", "w"), indent=0, ensure_ascii=False)
        resumo[n] = dict(pares=len(linhas), com_alerta=[(p["faixa"], p["palavra"], p["par"], p["alertas"]) for p in linhas if p["alertas"]],
                         anomalias_zona_reconstruida=[(int(x), int(y), round(float(dev[y, x]), 1)) for y, x in zip(*np.where(anom))])
        print(n, len(linhas), "pares;", len(resumo[n]["com_alerta"]), "com alerta;", len(resumo[n]["anomalias_zona_reconstruida"]), "anomalias")
        for a in resumo[n]["com_alerta"]:
            print("   ", a)
    json.dump(resumo, open(DEST / "resumo.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1:] or ["CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A", "CG308A", "CG309A"])
