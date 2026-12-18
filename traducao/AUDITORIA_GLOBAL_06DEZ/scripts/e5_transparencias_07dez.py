#!/usr/bin/env python3
"""E5 (07/12/2026) — classificação das texturas marcadas ESCURECEU na auditoria de bordas transparentes (etapa D) e candidatas
experimentais. Só leitura dos arquivos do jogo; grava apenas na pasta de saída. Nada é aplicado.

Para cada textura PT única (cópias idênticas agrupadas por sha256 dos bytes GIM):
  * origem: compara o PT com o EN (patch inglês) — se for igual, o escurecimento veio do EN;
  * estrutura: formato (P8…), entradas de paleta com alfa 0 e seu RGB; política do JP (RGB dominante dos transparentes vizinhos da arte);
  * SIMULAÇÃO (não é captura): amostragem bilinear 2× (resolução interna 2× do PPSSPP em OpenGL) sobre RGBA NÃO pré-multiplicado,
    comparada com a mesma amostragem pré-multiplicada (sem sangramento). ΔL < 0 = franja escura; ΔL > 0 = franja clara.
    Fundos claros (branco, bege da parede do quarto, cinza) e escuros (preto, azul-noite, vermelho da explosão do Record), porque
    uma correção não pode trocar a linha escura por uma linha branca indevida sobre fundo escuro (pedido do Mike, item 6);
  * candidatas (verificadas: texels visíveis e alfa idênticos; o PNG passa pelo codificador da A3 — encode_to_gim P8 — e decodifica
    idêntico, sem quantização):
      A "paleta": troca só o RGB das entradas de paleta com alfa 0 pela cor dominante do JP (mínima; índices intactos);
      B "sangramento": cada texel transparente vizinho da arte recebe a cor média (ponderada pelo alfa) dos texels visíveis vizinhos,
        dentro das entradas livres da paleta (texels invisíveis apontam para novas entradas de alfa 0). Elimina a franja nos dois
        sentidos;
    recomendada = a de menor EXCESSO de franja sobre o original (escura acima da do JP + clara acima da do JP/PT), preferindo A em
    empate (alteração menor).

Uso: e5_transparencias_07dez.py AUDITORIA.tsv[,VARREDURA.tsv] SAIDA_DIR  D2_RES=jp,en,pt D2_first=jp,en,pt D1_RES=jp,en,pt D1_first=jp,en,pt
"""
import csv
import hashlib
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from imagens import percorrer  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
from oreimo_core.scene_images import encode_to_gim, FORMAT_P8  # noqa: E402
from gim_estrutura import analisar  # noqa: E402
from rotulos import fonte  # noqa: E402

FUNDOS = {"branco": (255, 255, 255), "bege": (196, 158, 112), "cinza": (128, 128, 128),
          "preto": (0, 0, 0), "noite": (24, 28, 48), "vermelho": (190, 30, 30)}
LIMIAR = 16  # |ΔL| acima disto conta como franja perceptível (simulada)
FMT = {0: "RGB565", 1: "RGBA5551", 2: "RGBA4444", 3: "RGBA8888", 4: "P4", 5: "P8"}
USO = [("CUT_PCUT04", "cut-in 'Fim da Conversa a Dois'"), ("CUT_ORN", "cut-in 'Pegou!' do Record"),
       ("image_ornament/ORN", "ícone grande do Record (lista O.R.E./álbum)"), ("image_main/ORN", "ícone pequeno do Record"),
       ("os_icon", "ESCOLHER/USAR?/USOU!! (aplicação do Record)"), ("sg_new", "etiqueta NOVO"), ("sg_page", "balão 'página'"),
       ("et_icon", "ícones da tela Extras"), ("bd_pmenu", "minijogo: menu de personagens"), ("bd_tmenu", "minijogo: título"),
       ("bd_smenu", "minijogo: seleção"), ("TKD0026", "balão de réplica (cena DSAO_0026T)")]
EVIDENCIA = {  # evidência no jogo já registrada (P05_P09_P10_bordas_transparentes/DIAGNOSTICO_P05_P09_P10.md)
    ("2", "image_main/os_icon.gim"): "P10 CONFIRMADO no jogo D2 OpenGL 2× (sessão s16): linha escura de 1 px à direita do USOU!! pequeno, ΔL medido −36",
    ("2", "image_main/sg_new.gim"): "P05 compatível no jogo D2 OpenGL 2× (sessão s13): NOVO com bordas mais escuras que o NEW do JP",
    ("2", "image_title/image_title/sg_new.gim.gz"): "P05 (mesma textura do image_main/sg_new)",
}


def rgba(g):
    with gim2png(g, SimpleNamespace(verbose=False)) as im:
        return np.array(im.convert("RGBA")).astype(np.uint8)


def viz(m):
    v = np.zeros_like(m)
    v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]
    return v


def viz8(m):
    v = viz(m)
    v[1:, 1:] |= m[:-1, :-1]; v[:-1, :-1] |= m[1:, 1:]; v[1:, :-1] |= m[:-1, 1:]; v[:-1, 1:] |= m[1:, :-1]
    return v


def lum(rgb):
    return rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114


def bilinear(t, s=2.0):
    h, w = t.shape[:2]
    H, W = int(round(h * s)), int(round(w * s))
    v = (np.arange(H) + 0.5) / s - 0.5
    u = (np.arange(W) + 0.5) / s - 0.5
    v0 = np.clip(np.floor(v).astype(int), 0, h - 1); v1 = np.clip(v0 + 1, 0, h - 1); fv = np.clip(v - np.floor(v), 0, 1)
    u0 = np.clip(np.floor(u).astype(int), 0, w - 1); u1 = np.clip(u0 + 1, 0, w - 1); fu = np.clip(u - np.floor(u), 0, 1)
    a = t[v0][:, u0] * (1 - fu)[None, :, None] + t[v0][:, u1] * fu[None, :, None]
    b = t[v1][:, u0] * (1 - fu)[None, :, None] + t[v1][:, u1] * fu[None, :, None]
    return a * (1 - fv)[:, None, None] + b * fv[:, None, None]


def simular(A, fundo, s=2.0):
    """-> (composição não pré-multiplicada [como a GPU], ΔL em relação à pré-multiplicada [sem sangramento])"""
    t = A.astype(float)
    f = bilinear(t, s)
    al = f[..., 3:4] / 255.0
    bg = np.array(fundo, float)[None, None]
    np_ = f[..., :3] * al + bg * (1 - al)
    pm = t.copy(); pm[..., :3] *= t[..., 3:4] / 255.0
    fp = bilinear(pm, s)
    ideal = fp[..., :3] + bg * (1 - fp[..., 3:4] / 255.0)
    return np.clip(np_ + 0.5, 0, 255).astype(np.uint8), lum(np_) - lum(ideal)


def metricas(A):
    """-> {fundo: (ΔL mín, nº px escuros, ΔL máx, nº px claros)} e um resumo (esc, cla, mín, máx) = pior caso entre os fundos."""
    out = {}
    for nome, cor in FUNDOS.items():
        _, d = simular(A, cor)
        out[nome] = (round(float(d.min()), 1), int((d < -LIMIAR).sum()), round(float(d.max()), 1), int((d > LIMIAR).sum()))
    res = (max(v[1] for v in out.values()), max(v[3] for v in out.values()),
           min(v[0] for v in out.values()), max(v[2] for v in out.values()))
    return out, res


def cor_jp(A):
    vis, tr = A[..., 3] > 0, A[..., 3] == 0
    b = tr & viz(vis)
    c = Counter(map(tuple, A[b][:, :3].tolist()))
    tot = sum(c.values()) or 1
    return [(k, round(v / tot, 2)) for k, v in c.most_common(2)]


def paleta_trocada(g, cor):
    g = bytearray(g)
    p = analisar(bytes(g)).get("pal")
    if p is None or p["fmt"] != 3:
        return None, 0
    n = 0
    for i in range(p["w"] * p["h"]):
        o = p["px_ini"] + 4 * i
        if o + 4 > p["px_fim"]:
            break
        if g[o + 3] == 0 and tuple(g[o:o + 3]) != tuple(cor):
            g[o:o + 3] = bytes(cor); n += 1
    return bytes(g), n


def sangramento(P):
    """Candidata B: RGB dos texels transparentes vizinhos (8-viz.) da arte = média ponderada pelo alfa dos visíveis vizinhos,
    limitada ao nº de entradas livres da paleta P8. -> (RGBA, nº cores de sangramento, quantizado?) ou (None, motivo)."""
    A = P.astype(float)
    vis = P[..., 3] > 0
    alvo = (P[..., 3] == 0) & viz8(vis)
    soma = np.zeros(P.shape[:2] + (3,)); peso = np.zeros(P.shape[:2])
    H, W = P.shape[:2]
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == dx == 0:
                continue
            sh = np.zeros_like(A)
            ys, yd = (slice(max(dy, 0), H + min(dy, 0)), slice(max(-dy, 0), H + min(-dy, 0)))
            xs, xd = (slice(max(dx, 0), W + min(dx, 0)), slice(max(-dx, 0), W + min(-dx, 0)))
            sh[yd, xd] = A[ys, xs]
            w = sh[..., 3] / 255.0 * (1.0 if dy == 0 or dx == 0 else 0.5)
            soma += sh[..., :3] * w[..., None]; peso += w
    cores = np.where(peso[..., None] > 0, soma / np.maximum(peso, 1e-9)[..., None], 0)
    combos_vis = {tuple(x) for x in P[vis].tolist()}
    livre = 256 - len(combos_vis) - 1  # 1 entrada para os transparentes longe da arte
    if livre < 1:
        return None, "paleta cheia (sem entradas livres)"
    B = P.copy()
    c = np.clip(cores[alvo] + 0.5, 0, 255).astype(np.uint8)
    distintas = {tuple(x) for x in c.tolist()}
    quant = False
    if len(distintas) > livre:
        quant = True
        im = Image.fromarray(c.reshape(-1, 1, 3), "RGB").quantize(colors=livre, method=Image.Quantize.MEDIANCUT)
        c = np.array(im.convert("RGB")).reshape(-1, 3)
    B[alvo, :3] = c
    B[alvo, 3] = 0
    longe = (P[..., 3] == 0) & ~alvo
    if longe.any():  # os longe da arte não entram na filtragem: uma só cor (a mais comum do anel) para não gastar entradas
        B[longe, :3] = Counter(map(tuple, c.tolist())).most_common(1)[0][0]
    return B, (len({tuple(x) for x in c.tolist()}), quant)


def info_paleta(g):
    e = analisar(g)
    img, p = e.get("img"), e.get("pal")
    res = {"fmt_img": FMT.get(img["fmt"], img["fmt"]) if img else "?", "entradas_alfa0": 0, "rgb_alfa0": ""}
    if p and p["fmt"] == 3:
        c = Counter()
        for i in range(p["w"] * p["h"]):
            o = p["px_ini"] + 4 * i
            if o + 4 > p["px_fim"]:
                break
            if g[o + 3] == 0:
                c[tuple(g[o:o + 3])] += 1
        res["entradas_alfa0"] = sum(c.values())
        res["rgb_alfa0"] = ";".join(f"{k[0]},{k[1]},{k[2]}×{v}" for k, v in c.most_common(3))
    return res


def verificar_a3(C, P):
    """PNG de C -> encode_to_gim P8 (codificador da A3) -> decodifica. -> (png, gim, visíveis/alfa idênticos ao PT, reencode idêntico)"""
    b = io.BytesIO(); Image.fromarray(C, "RGBA").save(b, format="PNG"); pb = b.getvalue()
    g3, avis = encode_to_gim(pb, FORMAT_P8)
    C3 = rgba(g3)
    vis = P[..., 3] > 0
    vis_ok = bool(np.array_equal(P[..., 3], C[..., 3]) and np.array_equal(P[vis], C[vis]))
    return pb, g3, vis_ok, bool(np.array_equal(C3, C) and not avis)


def mapa(arq):
    d = defaultdict(list)
    for k, g in percorrer(Path(arq).read_bytes()):
        d[k].append(g)
    return d


def folha(dest, titulo, itens):
    """itens: [(rótulo, RGBA)] -> simulação 2× sobre bege, branco e noite + zoom ×4 na janela da pior franja escura do PT
    (fundo bege) e na da pior franja clara entre os itens (fundo noite)."""
    fns = ("bege", "branco", "noite")
    sims = [(rot, [(fn,) + simular(A, FUNDOS[fn]) for fn in fns]) for rot, A in itens]
    H, W = sims[0][1][0][2].shape
    jw, jh = min(96, W), min(64, H)

    def janela(d, pior):
        y, x = np.unravel_index(pior(d), d.shape)
        return int(np.clip(x - jw // 2, 0, W - jw)), int(np.clip(y - jh // 2, 0, H - jh))
    jan_esc = janela(sims[1][1][0][2], np.argmin)
    dcla = np.max(np.stack([s[1][2][2] for s in sims]), 0)
    jan_cla = janela(dcla, np.argmax)
    Z = 4
    redu = min(1.0, 400 / W)
    cw, ch = int(W * redu), int(H * redu)
    col_w = max(cw, jw * Z) + 12
    alt = 48 + 3 * (ch + 16) + 2 * (jh * Z + 16)
    F = Image.new("RGB", (8 + len(sims) * col_w, alt), (40, 40, 40))
    dr = ImageDraw.Draw(F)
    dr.text((8, 2), titulo, fill=(255, 220, 120), font=fonte(11))
    dr.text((8, 16), "SIMULAÇÃO bilinear 2× (não é captura). Zoom ×4: pior franja ESCURA do PT (fundo bege) e pior franja CLARA "
            "entre as colunas (fundo noite).", fill=(200, 200, 200), font=fonte(10))
    for k, (rot, linha) in enumerate(sims):
        x = 8 + k * col_w
        yy = 32
        dr.text((x, yy), rot, fill=(255, 255, 255), font=fonte(11)); yy += 14
        for fn, im, _ in linha:
            I = Image.fromarray(im)
            if redu != 1.0:
                I = I.resize((cw, ch), Image.LANCZOS)
            F.paste(I, (x, yy)); yy += I.height + 2
            dr.text((x, yy), f"fundo {fn}", fill=(160, 160, 160), font=fonte(9)); yy += 14
        for (fn, im, _), (x0, y0), nome in ((linha[0], jan_esc, "franja escura"), (linha[2], jan_cla, "franja clara")):
            J = Image.fromarray(im[y0:y0 + jh, x0:x0 + jw]).resize((jw * Z, jh * Z), Image.NEAREST)
            F.paste(J, (x, yy)); yy += J.height + 2
            dr.text((x, yy), f"zoom ×{Z} ({nome}), fundo {fn}", fill=(160, 160, 160), font=fonte(9)); yy += 14
    dest.parent.mkdir(parents=True, exist_ok=True)
    F.save(dest)


def classificar(disco, k, mj, mp, rec, origem):
    jesc, jcla, jmin, _ = mj
    pesc, pcla, pmin, _ = mp
    exc = pesc - jesc  # excesso de px de franja escura sobre o JP (pior fundo)
    if (disco, k) in EVIDENCIA and exc > 2:
        cl = "ARTEFATO_CONFIRMADO_NO_JOGO"
    elif exc <= max(2, 0.1 * jesc) and pmin >= jmin - 8:
        cl = "CARACTERISTICA_ORIGINAL" if jesc > 8 else "SEM_IMPACTO_VISUAL"
    elif exc <= 30:
        cl = "RISCO_POTENCIAL"
    else:
        cl = "ARTEFATO_CONFIRMADO_EM_SIMULACAO"
    if cl in ("ARTEFATO_CONFIRMADO_NO_JOGO", "ARTEFATO_CONFIRMADO_EM_SIMULACAO", "RISCO_POTENCIAL") and rec is not None:
        resc, rcla = rec[0], rec[1]
        if resc > jesc * 1.1 + 2 or rcla > max(jcla, pcla) * 1.1 + 2:
            cl += "|EXIGE_INVESTIGACAO_ADICIONAL"
    return cl


def main():
    aud, saida = sys.argv[1], Path(sys.argv[2])
    fontes = {}
    for a in sys.argv[3:]:
        rot, arqs = a.split("=", 1)
        fontes[rot] = arqs.split(",")
    linhas = []
    for a in str(aud).split(","):  # aceita vários TSV: auditoria da etapa D (alerta) e/ou varredura (classe)
        for l in csv.DictReader(open(a, encoding="utf-8"), delimiter="\t"):
            if l.get("alerta") == "ESCURECEU" or l.get("classe") in ("ARTEFATO_CONFIRMADO_EM_SIMULACAO", "RISCO_POTENCIAL"):
                linhas.append(l)
    print(len(linhas), "linhas ESCURECEU")
    cache = {}

    def get(rot, i):
        if (rot, i) not in cache:
            cache[(rot, i)] = mapa(fontes[rot][i])
        return cache[(rot, i)]

    grupos = defaultdict(list)
    for l in linhas:
        rot, k, n = l["disco"], l["caminho"], int(l["ocorrencia"])
        gp = get(rot, 2)[k][n]
        grupos[(rot[1], hashlib.sha256(gp).hexdigest())].append((rot, k, n))
    print(len(grupos), "texturas PT únicas")
    res = []
    for sub in ("candidatas", "folhas"):
        (saida / sub).mkdir(parents=True, exist_ok=True)
    for (disco, sha), membros in sorted(grupos.items(), key=lambda kv: (kv[0][0], min(m[1] for m in kv[1]))):
        membros.sort(key=lambda m: (len(m[1]), m[1]))
        rot, k, n = membros[0]
        gp, gj = get(rot, 2)[k][n], get(rot, 0)[k][n]
        en = get(rot, 1).get(k, [])
        ge = en[n] if n < len(en) else None
        P, J = rgba(gp), rgba(gj)
        E = rgba(ge) if ge is not None else None
        vis_p = P[..., 3] > 0
        mesmo = E is not None and E.shape == P.shape
        igual_en_tudo = mesmo and bool(np.array_equal(P, E))
        igual_en_vis = mesmo and bool(np.array_equal(P[..., 3], E[..., 3]) and np.array_equal(P[vis_p], E[vis_p]))
        origem = ("EN (patch inglês), idêntica inclusive nos transparentes" if igual_en_tudo else
                  "EN nos visíveis (transparentes diferentes)" if igual_en_vis else "PT (projeto)")
        ip = info_paleta(gp)
        dj, mj = metricas(J)
        dp, mp = metricas(P)
        mE = metricas(E)[1] if mesmo else None
        cjp = cor_jp(J)
        base = f"D{disco}__{k.replace('/', '__')}"
        cands = {}
        corA = cjp[0][0] if cjp else (255, 255, 255)
        gA, ntroc = paleta_trocada(gp, corA)
        if gA is not None:
            A_ = rgba(gA)
            pb, g3, vis_ok, a3_ok = verificar_a3(A_, P)
            cands["A"] = dict(img=A_, gim=gA, png=pb, vis_ok=vis_ok, a3_ok=a3_ok, m=metricas(A_),
                              desc=f"paleta: {ntroc} entradas alfa 0 → {corA[0]},{corA[1]},{corA[2]} (cor do JP)")
        B_, info = sangramento(P)
        if B_ is not None:
            pb, g3, vis_ok, a3_ok = verificar_a3(B_, P)
            cands["B"] = dict(img=B_, gim=g3, png=pb, vis_ok=vis_ok, a3_ok=a3_ok, m=metricas(B_),
                              desc=f"sangramento: {info[0]} cores nos transparentes vizinhos" + (" (quantizado)" if info[1] else ""))
        rec = None
        if cands:
            def nota(c):  # excesso de franja em relação ao original (o que o JP também tem é característica original)
                return max(0, c["m"][1][0] - mj[0]) + max(0, c["m"][1][1] - max(mj[1], mp[1]))
            rec = min(cands, key=lambda x: nota(cands[x]))
            if "A" in cands and nota(cands["A"]) <= nota(cands[rec]) * 1.1 + 2:
                rec = "A"  # em empate, a alteração menor (só a paleta)
        for x, c in cands.items():
            (saida / "candidatas" / f"{base}__CANDIDATA_{x}.gim").write_bytes(c["gim"])
            (saida / "candidatas" / f"{base}__CANDIDATA_{x}.png").write_bytes(c["png"])
        cl = classificar(disco, k, mj, mp, cands[rec]["m"][1] if rec else None, origem)
        reg = {"disco": disco, "caminho": k, "copias": len(membros), "copias_caminhos": [f"{m[0]}:{m[1]}#{m[2]}" for m in membros],
               "tamanho": f"{P.shape[1]}x{P.shape[0]}", "sha256_pt": sha, "pt_md5": hashlib.md5(gp).hexdigest(), "origem": origem,
               **ip, "uso": next((u for c, u in USO if c in k), "?"),
               "jp_cor_transp_borda": " / ".join(f"{c[0][0]},{c[0][1]},{c[0][2]} ({c[1]:.0%})" for c in cjp),
               "jp": mj, "pt": mp, "en": mE, "jp_fundos": dj, "pt_fundos": dp,
               "evidencia_jogo": EVIDENCIA.get((disco, k), ""), "classe": cl, "recomendada": rec or ""}
        for x, c in cands.items():
            reg[f"cand{x}"] = {"desc": c["desc"], "m": c["m"][1], "fundos": c["m"][0], "visiveis_alfa_identicos": c["vis_ok"],
                               "reencode_a3_identico": c["a3_ok"], "gim_md5": hashlib.md5(c["gim"]).hexdigest(),
                               "png_sha256": hashlib.sha256(c["png"]).hexdigest()}
        itens = [("JP original", J), ("PT atual", P)] + [(f"CAND. {x}{' (recomendada)' if x == rec else ''}", c["img"])
                                                          for x, c in cands.items()]
        folha(saida / "folhas" / f"{base}.png", f"E5 · D{disco} · {k} · {reg['tamanho']} · cópias {len(membros)} · {reg['uso']} · {cl}",
              itens)
        res.append(reg)
        fm = lambda m: f"{m[0]}/{m[1]}"  # noqa: E731
        print(f"D{disco} {k:48s} {cl:46s} esc/cla JP {fm(mj)} PT {fm(mp)} "
              + " ".join(f"{x} {fm(c['m'][1])}{'*' if x == rec else ''}{'' if c['vis_ok'] and c['a3_ok'] else '!ERRO'}"
                         for x, c in cands.items()), flush=True)
    (saida / "CLASSIFICACAO_E5.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    cols = ["disco", "caminho", "copias", "tamanho", "uso", "origem", "classe", "recomendada", "evidencia_jogo",
            "esc_cla_JP", "esc_cla_PT", "esc_cla_EN", "esc_cla_candA", "esc_cla_candB", "minDL_JP", "minDL_PT", "maxDL_JP", "maxDL_PT",
            "candA", "candB", "candA_ok", "candB_ok", "fmt_img", "entradas_alfa0", "rgb_alfa0", "jp_cor_transp_borda",
            "pt_md5", "candA_gim_md5", "candB_gim_md5", "candA_png_sha256", "candB_png_sha256"]
    with open(saida / "CLASSIFICACAO_E5.tsv", "w", encoding="utf-8") as s:
        s.write("\t".join(cols) + "\n")
        for r in res:
            r2 = dict(r)
            r2["esc_cla_JP"], r2["esc_cla_PT"] = f"{r['jp'][0]}/{r['jp'][1]}", f"{r['pt'][0]}/{r['pt'][1]}"
            r2["esc_cla_EN"] = f"{r['en'][0]}/{r['en'][1]}" if r["en"] else ""
            r2["minDL_JP"], r2["minDL_PT"], r2["maxDL_JP"], r2["maxDL_PT"] = r["jp"][2], r["pt"][2], r["jp"][3], r["pt"][3]
            for x in "AB":
                c = r.get(f"cand{x}")
                r2[f"esc_cla_cand{x}"] = f"{c['m'][0]}/{c['m'][1]}" if c else ""
                r2[f"cand{x}"] = c["desc"] if c else "—"
                r2[f"cand{x}_ok"] = (c["visiveis_alfa_identicos"] and c["reencode_a3_identico"]) if c else ""
                r2[f"cand{x}_gim_md5"] = c["gim_md5"] if c else ""
                r2[f"cand{x}_png_sha256"] = c["png_sha256"] if c else ""
            s.write("\t".join(str(r2.get(c, "")) for c in cols) + "\n")
    print("gravado", saida)


if __name__ == "__main__":
    main()
