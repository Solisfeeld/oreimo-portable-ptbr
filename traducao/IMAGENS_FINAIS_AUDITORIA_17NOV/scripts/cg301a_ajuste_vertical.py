#!/usr/bin/env python3
"""CG301A — AJUSTE ÓPTICO VERTICAL pedido pelo Mike (21/11): sobem 1 px SÓ estas cinco letras (desenho, largura, AA, acento e posições
horizontais inalterados; kerning não recalculado; A-l, i-v e v-a intactos):
  "História": t (nº 4) e ó (nº 5, com o acento)  ·  "Alternativa": t (nº 11), e (nº 12) e o t de "nativa" (nº 16)
Variante de ESTUDO (não promovida). Compara com a candidata vigente (CG301A_pt_CANDIDATA_21nov.png) e mede contatos dos pares afetados.
Saídas: candidatas/_testes_CG30x/cg301a_glifos/CG301A_pt_VARIANTE_vertical_21nov.png + ajuste_vertical.json + folhas/CG301A_ajuste_vertical.png
  build/venv/bin/python cg301a_ajuste_vertical.py
"""
import hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import folha_cg301a_s_bicos as SBF  # noqa: E402
import folha_cg301a_base_va as FB  # noqa: E402
import cg301a_base_va as B  # noqa: E402
import cg301a_auditoria_final as AF  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 3000
SOBE = {3: -1, 4: -1, 10: -1, 11: -1, 15: -1}          # índice na lista de posições → deslocamento vertical (negativo = para cima)
CAND = C.OUT / "candidatas/_pt_CG30x/CG301A_pt_CANDIDATA_21nov.png"


def mover(m, dy):
    out = np.zeros_like(m)
    if dy < 0:
        assert not (m[:-dy] > 0).any(), "o glifo perderia linhas no topo"
        out[:dy] = m[-dy:]
    else:
        out[dy:] = m[:len(m) - dy]
    return out


def compor(g, pos, dys):
    W = np.zeros((26, 560))
    for k, (c, xn, _) in enumerate(pos):
        m = mover(g[c], dys.get(k, 0)) if dys.get(k, 0) else g[c]
        n0 = int(np.where((g[c] > 0.5).any(0))[0].min()); x0 = xn - n0
        W[:, x0:x0 + m.shape[1]] = 1 - (1 - W[:, x0:x0 + m.shape[1]]) * (1 - m)
    return W


def camada(m, xn, dy=0):
    return AF.camada(mover(m, dy) if dy else m, xn)


def main():
    pal = FG.paleta(); g = B.glifos(); pos = [tuple(p) for p in CR.posicoes_congeladas()[0]]
    assert [pos[k][0] for k in sorted(SOBE)] == ["t", "ó", "t", "e", "t"]
    W0c = compor(g, pos, {}); Wv = compor(g, pos, SOBE)
    _, o, cand = AF.textura_estudo(W0c, pal); assert (cand == np.array(Image.open(CAND).convert("RGBA"))).all(), "a vigente não reproduz a candidata"
    _, _, var = AF.textura_estudo(Wv, pal)
    p_var = G.DEST / "CG301A_pt_VARIANTE_vertical_21nov.png"; Image.fromarray(var.astype(np.uint8), "RGBA").save(p_var); b = p_var.read_bytes()
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {"CG301A.gim"})
    gim, aviso = encode_to_gim(b, fmt["CG301A.gim"])
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    # pares afetados: antes × depois
    pares = []
    for k in range(1, len(pos)):
        if (k - 1) in SOBE or k in SOBE:
            a, bq = pos[k - 1], pos[k]
            antes = AF.medir_par(camada(g[a[0]], a[1]), camada(g[bq[0]], bq[1]))
            depois = AF.medir_par(camada(g[a[0]], a[1], SOBE.get(k - 1, 0)), camada(g[bq[0]], bq[1], SOBE.get(k, 0)))
            pares.append(dict(par=a[0] + ("␣" if k == 8 else "") + bq[0], antes=antes, depois=depois))
    dif = (var != cand).any(-1); ys, xs = np.where(dif); fora = np.ones_like(dif); fora[112:144, 86:480] = False
    base = {}
    for k in sorted(SOBE):
        c = pos[k][0]; bb = B.borda_inf(g[c]); base[f"{k + 1} {c}"] = dict(base_antes=round(float(max(bb)), 2), base_depois=round(float(max(bb)) - 1, 2),
                                                                         topo_antes=115 + int(np.where((g[c] > 0.02).any(1))[0].min()), topo_depois=114 + int(np.where((g[c] > 0.02).any(1))[0].min()))
    info = dict(deslocamentos={f"{k + 1} {pos[k][0]} (x {pos[k][1]})": SOBE[k] for k in sorted(SOBE)}, base_e_topo=base, pares_afetados=pares,
                px_alterados_vs_candidata=int(dif.sum()), regiao=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                fora_do_texto_identico=bool((var[fora] == o[fora]).all()), alfa_identico=bool((var[..., 3] == o[..., 3]).all()),
                cores_novas=len({tuple(c) for c in var.reshape(-1, 4)} - {tuple(c) for c in o.reshape(-1, 4)}), ciclo_gim_px=int((dd != var.astype(int)).any(-1).sum()),
                aviso_gim=bool(aviso), md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest())
    json.dump(info, open(G.DEST / "ajuste_vertical.json", "w"), indent=1, ensure_ascii=False, default=float)
    for p in pares:
        print(p["par"], "antes", p["antes"], "| depois", p["depois"])
    print({k: v for k, v in info.items() if k not in ("pares_afetados",)})
    folha(W0c, Wv, cand, var, pos, pal, info)


def folha(Wa, Wv, cand, var, pos, pal, info):
    P = [rot("CG301A — AJUSTE ÓPTICO VERTICAL (variante de estudo; nada promovido): sobem 1 px o t e o ó de “História” e o t, o e e o t de “nativa” — nada mais muda", LARG, FL.FB, 26)]
    P.append(rot("deslocamentos: " + " · ".join(f"{k}: {v:+d} px" for k, v in info["deslocamentos"].items()) +
                 " · borda inferior/topo: " + " · ".join(f"{k} {d['base_antes']}→{d['base_depois']} / y{d['topo_antes']}→{d['topo_depois']}" for k, d in info["base_e_topo"].items()), LARG))
    P.append(rot("pares afetados (antes → depois) — nenhum contato novo:", LARG, FL.FB, 18))
    for p in info["pares_afetados"]:
        a, d = p["antes"], p["depois"]
        P.append(rot(f"   {p['par']}: vão de núcleo {a['vao_nucleo']}→{d['vao_nucleo']} · mín./linha {a['min_por_linha']}→{d['min_por_linha']} · efetivo {a['efetivo']}→{d['efetivo']} · "
                     f"compartilhados {a['compartilhados']}→{d['compartilhados']} · encostados {a['encostados']}→{d['encostados']} · pontes {a['pontes']}→{d['pontes']}", LARG))
    P.append(rot(f"textura: {info['px_alterados_vs_candidata']} px diferentes da candidata (x {info['regiao'][0]}–{info['regiao'][2]}, y {info['regiao'][1]}–{info['regiao'][3]}) · fora do texto idêntico {info['fora_do_texto_identico']} · "
                 f"alfa idêntico {info['alfa_identico']} · cores novas {info['cores_novas']} · ciclo PNG→GIM→PNG {info['ciclo_gim_px']} px · md5 {info['md5']}", LARG))
    o = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")); ref1 = FE.ref_1x()
    itens = [("original inglês", o), ("referência PT", ref1), ("candidata VIGENTE", cand[..., :3]), ("NOVA variante (5 letras +1 px acima)", var[..., :3])]
    P.append(rot("BANNER 1×", LARG, FL.FB, 22))
    P.append(lado([pilha([rot(t, 480), Image.fromarray(a[104:157, :480].astype(np.uint8))], 0) for t, a in itens], 20))
    for esc in (2, 4):
        P.append(rot(f"BANNER {esc}× — vigente × nova (referência PT na mesma escala)", LARG, FL.FB, 22))
        P.append(pilha([rot("referência PT", LARG), FE.ref_escala(esc)], 0))
        for t, a in itens[2:]:
            P.append(pilha([rot(t, LARG), Image.fromarray(a[104:157, :480].astype(np.uint8)).resize((480 * esc, 53 * esc), Image.NEAREST)], 0))
    P.append(rot("“História” e “Alternativa” 12× — guias: azul 118 · verde 123 · magenta 139,0 (base) · laranja 139,5", LARG, FL.FB, 22))
    for t, Wx in (("VIGENTE", Wa), ("NOVA", Wv)):
        P.append(pilha([rot(f"{t} — História", LARG), FB.guias12(Wx, pos[0][1] - 3, pos[7][2] + 4, pal)], 0))
    for t, Wx in (("VIGENTE", Wa), ("NOVA", Wv)):
        P.append(pilha([rot(f"{t} — Alternativa", LARG), FB.guias12(Wx, pos[8][1] - 3, pos[-1][2] + 5, pal)], 0))
    for nome, (x0, x1) in (("tó", (pos[3][1] - 3, pos[4][2] + 4)), ("te", (pos[10][1] - 3, pos[11][2] + 4)), ("nativa", (pos[13][1] - 3, pos[-1][2] + 4))):
        for esc in (12, 24):
            P.append(rot(f"“{nome}” {esc}× — VIGENTE · NOVA", LARG, FL.FB, 18))
            P.append(lado([pilha([rot("VIGENTE", (x1 - x0) * esc), FB.guias12(Wa, x0, x1, pal, esc)], 0), pilha([rot("NOVA", (x1 - x0) * esc), FB.guias12(Wv, x0, x1, pal, esc)], 0)], 30)
                     if (x1 - x0) * esc * 2 + 30 <= 3600 else pilha([pilha([rot("VIGENTE", LARG), FB.guias12(Wa, x0, x1, pal, esc)], 0), pilha([rot("NOVA", LARG), FB.guias12(Wv, x0, x1, pal, esc)], 0)], 6))
    dif = (var[:, :480] != cand[:, :480]).any(-1); ys, xs = np.where(dif)
    mp = np.full((272, 480, 3), 255, np.uint8); mp[var[:, :480, :3].sum(-1) < 600] = (200, 200, 200); mp[dif] = (230, 0, 0)
    P.append(rot(f"MAPA DOS PIXELS MODIFICADOS (vermelho) — vigente → nova: {int(dif.sum())} px, x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} (só t, ó, t, e, t)", LARG, FL.FB, 20))
    P.append(Image.fromarray(mp[100:160]).resize((1440, 180), Image.NEAREST))
    out = FL.F / "CG301A_ajuste_vertical.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)
    Image.fromarray(var[:, :480, :3].astype(np.uint8)).save(G.DEST / "previa_ajuste_vertical.png")


if __name__ == "__main__":
    main()
