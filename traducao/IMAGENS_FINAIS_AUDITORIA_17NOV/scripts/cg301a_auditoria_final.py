#!/usr/bin/env python3
"""CG301A — AUDITORIA FINAL de "História Alternativa" (21/11): 17 pares + espaço, inspeção de todos os glifos e integridade da textura.
Composição vigente = H1, S2, A2, ó V1, t-ó 2, ó-r 3, v-a 1 (VA-1), demais = cópias do inglês / referência sem edição; posições congeladas
(espacamentos_APROVADOS_21nov_VA1.json). Nada é alterado; só medições, uma textura de ESTUDO e a folha.
Pares: vão de núcleo (cobertura > 0,5), mínimo por linha, vão efetivo (fundo real médio entre núcleos), pixels com tinta dos dois glifos,
pixels claros encostados (8 vizinhos), pontes de AA (composto > 0,5 entre núcleos), par inglês equivalente medido NA TEXTURA ORIGINAL
pelo mesmo critério, e ritmo (diferença do efetivo para a média dos vizinhos na palavra).
Glifos: furos de 1 px (pixel < 0,4 com ≥ 7 vizinhos > 0,6), pixels isolados, colunas de borda com tinta (resíduo de vizinha), base.
Integridade: textura de estudo RGBA 512×272 = original + texto PT; fora do retângulo do texto idêntica byte a byte; alfa idêntico;
cores ⊂ paleta original; ciclo PNG→GIM→PNG.
  build/venv/bin/python cg301a_composicao_ref.py && build/venv/bin/python cg301a_auditoria_final.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402
import folha_cg301a_composicao as FC  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import folha_cg301a_s_bicos as SBF  # noqa: E402
import cg301a_base_va as B  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 3100
PARES_EN = FC.PAR_ORIG    # par inglês → núcleos na textura


def camada(m, xn):
    W = np.zeros((26, 560)); n0 = int(np.where((m > 0.5).any(0))[0].min()); W[:, xn - n0:xn - n0 + m.shape[1]] = m; return W


def medir_par(A, Bm):
    na, nb = np.where((A > 0.5).any(0))[0].max(), np.where((Bm > 0.5).any(0))[0].min(); comp = 1 - (1 - A) * (1 - Bm)
    linhas = []; pontes = 0; ef = []
    for y in range(26):
        ra, rb = np.where(A[y] > 0.5)[0], np.where(Bm[y] > 0.5)[0]
        if len(ra) and len(rb):
            xa, xb = ra.max(), rb.min(); linhas.append(int(xb - xa - 1)); pontes += int((comp[y, xa + 1:xb] > 0.5).sum())
            ef.append(float((1 - comp[y, xa + 1:xb]).sum()) if xb > xa + 1 else 0.0)
    ta, tb = A > 0.02, Bm > 0.02; viz = np.zeros_like(ta)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            viz |= np.roll(np.roll(ta, dy, 0), dx, 1)
    return dict(vao_nucleo=int(nb - na - 1), min_por_linha=min(linhas), efetivo=round(float(np.mean(np.minimum(ef, 8))), 2),
                compartilhados=int((ta & tb).sum()), encostados=int((viz & tb).sum()), pontes=pontes)


def furos(m):
    out = []
    for y in range(1, m.shape[0] - 1):
        for x in range(1, m.shape[1] - 1):
            if m[y, x] < 0.4 and (m[y - 1:y + 2, x - 1:x + 2] > 0.6).sum() >= 7:
                out.append((115 + y, x, round(float(m[y, x]), 2)))
    return out


def isolados(m):
    out = []
    for y, x in zip(*np.where(m > 0.02)):
        viz = m[max(0, y - 1):y + 2, max(0, x - 1):x + 2]
        if (viz > 0.3).sum() == 0:
            out.append((115 + int(y), int(x), round(float(m[y, x]), 2)))
    return out


def textura_estudo(W, pal):
    orig = Image.open(C.JP2 / "image_event__CG301A.gim.png"); o = np.array(orig.convert("RGBA")); rgb = FC.faixa_pt(W, pal)
    out = o.copy(); out[..., :3] = rgb[..., :3]
    return orig, o, out


def main():
    pal = FG.paleta(); g = B.glifos(); comp = json.load(open(G.DEST / "composicao_ref.json")); pos = [tuple(p) for p in comp["posicoes"]]
    assert comp["posicoes_congeladas_de"] == "espacamentos_APROVADOS_21nov_VA1.json"
    W = SBF.compor(g, pos); assert np.allclose(W[:, :560], np.load(G.DEST / "composicao_ref_maiuscula.npy")[:, :560])
    # pares
    REF_PAR = {**{k: v[0] for k, v in K.REF.items()}, "a␣A": "r S"}
    pares = []
    for k in range(1, len(pos)):
        a, b = pos[k - 1], pos[k]; nome = a[0] + ("␣" if k == 8 else "") + b[0]
        m = medir_par(camada(g[a[0]], a[1]), camada(g[b[0]], b[1])); en = REF_PAR[nome]
        me = medir_par(*_par_en_camadas(en)) if en in PARES_EN else None
        pares.append(dict(par=nome, **m, par_ingles=en, ingles=me))
    for i, p in enumerate(pares):
        if p["par"] == "a␣A":
            continue
        viz = [q["efetivo"] for q in pares[max(0, i - 1):i + 2] if q is not p and q["par"] != "a␣A"]
        p["ritmo_vs_vizinhos"] = round(p["efetivo"] - float(np.mean(viz)), 2)
        p["dif_ingles"] = round(p["efetivo"] - p["ingles"]["efetivo"], 2) if p["ingles"] else None
    # glifos
    base = {r["letra"] + str(r["n"]): r for r in json.load(open(G.DEST / "base_va.json"))["tabela"]}
    glif = {}
    for c in sorted(set(p[0] for p in pos), key=lambda c: [p[0] for p in pos].index(c)):
        m = g[c]; bordas = {"col0": round(float(m[:, 0].sum()), 2), "colN": round(float(m[:, -1].sum()), 2)}
        glif[c] = dict(furos_1px=furos(m), isolados=isolados(m), tinta_nas_colunas_de_borda=bordas,
                       ocorrencias=[p[1] for p in pos if p[0] == c])
    # integridade
    orig, o, est = textura_estudo(W, pal)
    p_est = G.DEST / "CG301A_pt_ESTUDO_auditoria_final_21nov.png"; Image.fromarray(est.astype(np.uint8), "RGBA").save(p_est)
    dif = (est != o).any(-1); ys, xs = np.where(dif)
    caixa = (86, 112, 480, 144)                      # retângulo do texto (dentro da faixa verde, depois do ícone)
    fora = np.ones_like(dif); fora[caixa[1]:caixa[3], caixa[0]:caixa[2]] = False
    cores_o = {tuple(c) for c in o.reshape(-1, 4)}; cores_e = {tuple(c) for c in est.reshape(-1, 4)}
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {"CG301A.gim"})
    gim, aviso = encode_to_gim(p_est.read_bytes(), fmt["CG301A.gim"])
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    integ = dict(dimensoes=list(est.shape[:2][::-1]), dimensoes_original=list(o.shape[:2][::-1]), modo_original=orig.mode,
                 px_alterados=int(dif.sum()), regiao_alterada=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                 fora_do_retangulo_do_texto_identico=bool((est[fora] == o[fora]).all()),
                 icone_x50_86_identico=bool((est[100:160, 50:86] == o[100:160, 50:86]).all()),
                 linhas_inferiores_y144_151_identicas=bool((est[144:152] == o[144:152]).all()),
                 fundo_e_logotipo_fora_da_faixa_identicos=bool((est[:112] == o[:112]).all() and (est[152:] == o[152:]).all()),
                 alfa_identico=bool((est[..., 3] == o[..., 3]).all()), cores_original=len(cores_o), cores_estudo=len(cores_e),
                 cores_novas=len(cores_e - cores_o), ciclo_gim_px=int((dd != est.astype(int)).any(-1).sum()), aviso_gim=bool(aviso),
                 md5_estudo=hashlib.md5(p_est.read_bytes()).hexdigest())
    out = dict(pares=pares, glifos=glif, integridade=integ, largura=pos[-1][2] - pos[0][1] + 1, x=[pos[0][1], pos[-1][2]])
    json.dump(out, open(G.DEST / "auditoria_final.json", "w"), indent=1, ensure_ascii=False, default=float)
    for p in pares:
        e = p["ingles"]
        print(f"{p['par']:4s} núcleo {p['vao_nucleo']} min {p['min_por_linha']} ef {p['efetivo']:.2f} comp {p['compartilhados']} enc {p['encostados']} pontes {p['pontes']} · "
              f"EN {p['par_ingles']}: " + (f"núcleo {e['vao_nucleo']} ef {e['efetivo']:.2f} enc {e['encostados']}" if e else "—") +
              f" · ritmo {p.get('ritmo_vs_vizinhos')} · dif EN {p.get('dif_ingles')}")
    for c, d in glif.items():
        print(c, d)
    print(integ)
    folha(g, pos, W, est, o, pares, glif, integ, pal)


def _par_en_camadas(nome):
    W0 = G.original_w()[115:141]; (a0, a1), (b0, b1) = PARES_EN[nome]
    A = np.zeros((26, 560)); Bm = np.zeros((26, 560))
    fa = min(a1 + 1, b0 - 1); ib = max(b0 - 1, a1 + 1)        # cada letra = seu núcleo + antisserrilhado; só a coluna ENTRE os núcleos pode ser dos dois
    A[:, a0 - 1:fa + 1] = W0[:, a0 - 1:fa + 1]; Bm[:, ib:b1 + 2] = W0[:, ib:b1 + 2]
    return A, Bm


def folha(g, pos, W, est, o, pares, glif, integ, pal):
    W0 = G.original_w(); ref1 = FE.ref_1x()
    ant = np.array(Image.open(G.DEST.parent.parent / "_pt_CG30x/CG301A_glifos_aprovados/previa_banner_H_H1_APROVADO_glifo_21nov.png").convert("RGB"))
    P = [rot("CG301A — AUDITORIA FINAL de “História Alternativa” (estudo; NÃO é a versão definitiva) · H1 · S2 · A2 · ó V1 · t-ó 2 · ó-r 3 · v-a 1 (VA-1) · demais = inglês original / referência", LARG, FL.FB, 28)]
    P.append(rot("1. BANNER — inglês original · referência PT · PT atualizada — 1×, 2×, 4×", LARG, FL.FB, 22))
    tri = [("inglês original", o[..., :3]), ("referência PT (integrada a 1×)", ref1), ("PT atualizada", est[..., :3])]
    P.append(lado([pilha([rot(t, 480), Image.fromarray(a[104:157, :480].astype(np.uint8))], 0) for t, a in tri], 20))
    for esc in (2, 4):
        for t, a in tri:
            im = FE.ref_escala(esc) if t.startswith("referência") else Image.fromarray(a[104:157, :480].astype(np.uint8)).resize((480 * esc, 53 * esc), Image.NEAREST)
            P.append(pilha([rot(f"{t} {esc}×", LARG), im], 0))
    P.append(rot("textura inteira 1× (480×272 visíveis): original · PT atualizada", LARG, FL.FB, 18))
    P.append(lado([Image.fromarray(o[:, :480, :3]), Image.fromarray(est[:, :480, :3].astype(np.uint8))], 20))
    P.append(rot("2. FRASE COMPLETA 12× (guias: azul 118 · verde 123 · magenta base 139,0 · laranja 139,5)", LARG, FL.FB, 22))
    import folha_cg301a_base_va as FB
    P.append(FB.guias12(W, pos[0][1] - 3, pos[7][2] + 4, pal)); P.append(FB.guias12(W, pos[8][1] - 3, pos[-1][2] + 5, pal))
    P.append(rot("3. OS 17 PARES + ESPAÇO a 24× — à esquerda o par PT, à direita o par inglês equivalente recortado da textura original (os dois a 24×)", LARG, FL.FB, 22))
    cel = []
    for k in range(1, len(pos)):
        a, b = pos[k - 1], pos[k]; p = pares[k - 1]; x0, x1 = a[1] - 2, b[2] + 3
        en = p["par_ingles"]; (ea0, _), (_, eb1) = FC.PAR_ORIG[en]
        e = p["ingles"]
        cel.append(pilha([rot(f"{p['par']}: núcleo {p['vao_nucleo']} · ef {p['efetivo']} · enc {p['encostados']}  |  {en}: núcleo {e['vao_nucleo']} · ef {e['efetivo']} · enc {e['encostados']}", 1500, FL.FB, 16),
                          lado([FA.com_guias(W[:, x0:x1], pal, 24), FA.com_guias(W0[115:141, ea0 - 2:eb1 + 3], pal, 24)], 16)], 0))
    for i in range(0, len(cel), 2):
        P.append(lado(cel[i:i + 2], 30))
    P.append(rot("4. TABELA DAS MÉTRICAS (vão de núcleo · mínimo por linha · efetivo · pixels compartilhados · encostados · pontes de AA · par inglês equivalente medido na textura · ritmo = efetivo − média dos vizinhos)", LARG, FL.FB, 20))
    for p in pares:
        e = p["ingles"]
        P.append(rot(f"   {p['par']:4s}  núcleo {p['vao_nucleo']} · mín./linha {p['min_por_linha']} · efetivo {p['efetivo']:.2f} · compart. {p['compartilhados']} · encost. {p['encostados']} · pontes {p['pontes']}   |   "
                     f"inglês “{p['par_ingles']}”: núcleo {e['vao_nucleo']} · efetivo {e['efetivo']:.2f} · encost. {e['encostados']}   |   PT − inglês {p.get('dif_ingles')} · ritmo {p.get('ritmo_vs_vizinhos')}", LARG))
    P.append(rot("5. GLIFOS — furos de 1 px · pixels isolados · tinta nas colunas de borda (resíduo de vizinha)", LARG, FL.FB, 20))
    for c, d in glif.items():
        P.append(rot(f"   “{c}” ×{len(d['ocorrencias'])}: furos {d['furos_1px'] or 'nenhum'} · isolados {d['isolados'] or 'nenhum'} · borda {d['tinta_nas_colunas_de_borda']}", LARG))
    P.append(rot("5b. PROPOSTAS ISOLADAS (NÃO aplicadas) — os dois pares PT mais justos que o par inglês equivalente: A-l (1 px compartilhado + 7 encostados × “An” sem contato) e i-v (3 encostados × “if” sem contato)", LARG, FL.FB, 20))
    for nome, k in (("Al", 9), ("iv", 17)):
        a, b = pos[k - 1], pos[k]; x0, x1 = a[1] - 2, b[2] + 5; lin = []
        for d in (0, 1):
            pp = [list(q) for q in pos]
            for j in range(k, len(pp)):
                pp[j][1] += d; pp[j][2] += d
            Wd = SBF.compor(g, [tuple(q) for q in pp]); m = medir_par(camada(g[a[0]], a[1]), camada(g[b[0]], b[1] + d))
            lin.append(pilha([rot(f"{nome} {'atual' if d == 0 else '+1 px (resto da palavra desliza +1)'}: núcleo {m['vao_nucleo']} · efetivo {m['efetivo']} · compart. {m['compartilhados']} · encost. {m['encostados']}", 900, FL.FB, 16),
                              FA.com_guias(Wd[:, x0:x1], pal, 24), Image.fromarray(FC.faixa_pt(Wd, pal)[104:157, :480])], 4))
        P.append(lado(lin, 40))
    P.append(rot("   leitura: abrir 1 px tira o contato, mas deixa os pares mais abertos que os ingleses equivalentes (Al 5,40 × An 4,68; iv 4,58 × if 3,40). "
                 "No original, “to”, “ro” e “ry” têm contato muito maior (coluna compartilhada ≥ 0,5: 11–21 px encostados) — contatos leves de antisserrilhado fazem parte desta tipografia.", LARG))
    P.append(rot("6. INTEGRIDADE DA TEXTURA DE ESTUDO", LARG, FL.FB, 20))
    itens = [f"{k}: {v}" for k, v in integ.items()]
    for i in range(0, len(itens), 5):
        P.append(rot("   " + " · ".join(itens[i:i + 5]), LARG))
    da = (est[:, :480, :3] != ant[:, :480]).any(-1); do = (est[:, :480] != o[:, :480]).any(-1)
    for t, dmask in (("mapa: PT atualizada × prévia anterior (antes do VA-1)", da), ("mapa: PT atualizada × original inglês (todo o texto)", do)):
        ys, xs = np.where(dmask); mp = np.full((272, 480, 3), 255, np.uint8); mp[est[:, :480, :3].sum(-1) < 600] = (200, 200, 200); mp[dmask] = (230, 0, 0)
        P.append(rot(f"{t}: {int(dmask.sum())} px, x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}", LARG, FL.FB, 18))
        P.append(Image.fromarray(mp[100:160]).resize((1440, 180), Image.NEAREST))
    out = FL.F / "CG301A_auditoria_final.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
