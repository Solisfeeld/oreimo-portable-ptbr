#!/usr/bin/env python3
"""CG301A — AUDITORIA DOS GLIFOS RESTANTES de "História Alternativa" + o PRÓXIMO glifo problemático ("a": bico superior / fenda),
com A1 e A2 lado a lado (nenhuma escolhida). Só estudo; o "s" usado é o APROVADO (S2).
  build/venv/bin/python cg301a_a_bico.py && build/venv/bin/python folha_cg301a_auditoria_glifos.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402
import folha_cg301a_composicao as FC  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import folha_cg301a_s_bicos as SBF  # noqa: E402
import cg301a_glifos_referencia as R  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2700


def soma_corridas(m, y):
    out = []; cur = 0.0
    for v in m[y - 115]:
        if v > 0.02:
            cur += v
        elif cur:
            out.append(float(round(cur, 2))); cur = 0.0
    if cur:
        out.append(float(round(cur, 2)))
    return out


AUDITORIA = [  # (glifo, origem, ocorrências, estado, achados)
    ("H", "referência PT", 1, "SUSPEITO (peso)", "hastes 6,27 / 6,07 px (inglês 5,5); barra com as duas bordas fracionárias (em cima 2–3/9, embaixo 6–7/9); topo 3/9; "
     "base da haste esq. 7–8/9 × dir. 9/9 + 1/9 abaixo (diferença de ~0,2 px vinda da referência)"),
    ("i", "inglês original (“if”)", 3, "CORRETO", "cópia exata, vizinhos limpos — não mexer"),
    ("s", "referência PT", 1, "APROVADO (S2, 21/11)", "bicos com corte suave regular 4/9 / 3/9; pixel solto do t removido"),
    ("t", "inglês original (“Another”)", 3, "CORRETO", "cópia exata (inclui a ponta da barra em x 146) — não mexer"),
    ("ó", "referência PT", 1, "SUSPEITO (peso)", "lados 6,27 px (o inglês: ver medida); acento de 5 linhas, bordas 3–6/9 em cima e 1–2/9 embaixo, 1 linha de folga até o corpo "
     "(como o pingo do i); sem defeito de acabamento visível"),
    ("r", "inglês original (“Another”)", 2, "CORRETO", "cópia exata — não mexer"),
    ("a", "referência PT", 4, "DEFEITO (próximo)", "bico superior + fenda: a fenda de ~1,3 px cai entre as linhas 128 e 129 e vira duas linhas cinza (1 3 4 4 4 4 3 / 1 3 3 3 3) — "
     "abertura borrada; peso ~6,0–6,7 px; miolo e entalhe da base FIÉIS à referência"),
    ("A", "inglês original (“Another”)", 1, "CORRETO", "cópia exata — não mexer"),
    ("l", "referência PT", 1, "SUSPEITO (peso)", "haste 6,03 px (inglês 5,5); topo 3/9; base 7–8/9 (assenta ~0,1 px acima da base das letras inglesas, que têm 9/9); sem defeito de forma"),
    ("e", "inglês original (“Another”)", 1, "CORRETO", "cópia exata — não mexer"),
    ("n", "inglês original (“Another”)", 1, "CORRETO", "cópia exata — não mexer"),
    ("v", "referência PT", 1, "SUSPEITO (peso)", "braços 6,16 / 6,27 px; topo 5–7/9; vértice limpo; sem defeito de forma"),
]


def main():
    pal = FG.paleta(); Z = np.load(G.DEST / "a_bico.npz"); ed = json.load(open(G.DEST / "a_bico.json"))
    js = [d for d in json.load(open(G.DEST / "glifos_referencia_contorno.json")) if d["glifo"] == "a_1"][0]
    L = R.letras_ref("contorno"); d = [x for x in L if x["ch"] == "a"][0]
    w = R.cobertura(); m = w > 0.5; m[:, :470] = False; m[:, 1700:] = False; m[:12] = False; m[140:] = False; lab, _ = R.componentes(m)
    W0 = G.original_w(); e_en = W0[115:141, 175:193]; n_en = W0[115:141, 111:129]; o_en = W0[115:141, 129:146]
    s_apr = np.load(CR.APROVADOS / "s_APROVADO_S2_21nov.npy")
    ver = [("a ATUAL (com defeito)", Z["atual"]), ("A1 — bico nítido", Z["A1"]), ("A2 — bico suave regular (acabamento da S2)", Z["A2"])]
    P = [rot("CG301A — AUDITORIA DOS GLIFOS RESTANTES de “História Alternativa” e o PRÓXIMO GLIFO PROBLEMÁTICO: “a” (estudo; nada aprovado além do “s” S2)", LARG, FL.FB, 28)]
    P.append(rot("1. AUDITORIA", LARG, FL.FB, 22))
    en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); esc = CR.escolher(occ); g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: esc[c]["g"] for c in CR.DA_REFERENCIA}); g["s"] = s_apr
    for c, orig, n, est, ach in AUDITORIA:
        P.append(rot(f"   “{c}” ×{n} · {orig} · {est} — {ach} · y131 (soma da cobertura por traço): {soma_corridas(g[c], 131)}", LARG))
    P.append(rot(f"   referência de peso do inglês: n y131 {soma_corridas(en['n'], 131)} · i {soma_corridas(en['i'], 131)} · r {soma_corridas(en['r'], 131)} · o {soma_corridas(o_en, 131)} · "
                 "→ os 5 glifos vindos da referência (H, ó, a, l, v; e o s aprovado) têm traço ~0,5–0,8 px mais grosso: decisão de peso continua PENDENTE (opções a/b/c da rodada anterior)", LARG))
    P.append(rot("   ORDEM PROPOSTA: 1º “a” (defeito de acabamento real + 4 ocorrências) · depois, se o Mike quiser, o peso de H, ó, a, l, v (uma decisão única) · "
                 "as cópias do inglês (A, i, t, r, e, n) estão corretas e não serão refeitas", LARG, FL.FB, 18))
    # 2. o "a"
    P.append(rot("2. “a” — DIAGNÓSTICO: na referência o bico superior é um corte horizontal (y ≈ 128,25) com uma FENDA de ~1,3 px até o topo do bojo (y ≈ 129,6). "
                 "Em 1× a fenda cai entre duas linhas → linha 128 = 1 3 4 4 4 4 3 e linha 129 = 1 3 3 3 3 (nonos): nenhuma linha aberta, abertura borrada.", LARG, FL.FB, 18))
    P.append(rot(f"A1 = bico nítido (linha 128 col. 1–7 → 0; fenda aberta na linha 128; {ed['px_alterados']['A1']} px) · "
                 f"A2 = bico suave regular 4/9 com pontas 3/9, o acabamento da S2 aprovada (linha 128) + névoa do topo do bojo removida (linha 129 col. 5–9 → 0; fenda aberta na linha 129; "
                 f"{ed['px_alterados']['A2']} px) · núcleo x {ed['nucleo_x']} igual nas três · miolo e entalhe da base intactos", LARG))
    for escala in (1, 6, 12, 24):
        P.append(rot(f"{escala}× — referência PT · a atual · A1 · A2 · complementares: “e” e “n” ingleses, “s” aprovado (S2)", LARG, FL.FB, 20))
        itens = [pilha([rot("REFERÊNCIA PT", max(150, 18 * escala)), SBF.ref_recorte(js, 18, escala)], 0)]
        for t, mm in ver + [("“e” inglês", e_en), ("“n” inglês", n_en), ("“s” APROVADO (S2)", s_apr)]:
            itens.append(pilha([rot(t, max(150, mm.shape[1] * escala)), FA.com_guias(mm, pal, escala) if escala > 1 else FG.img(mm, pal, 1)], 0))
        P.append(lado(itens, 14 if escala > 1 else 40))
    P.append(rot("BICO SUPERIOR E FENDA — 48× (linhas 125–131, colunas 0–11) · referência · atual · A1 · A2 · bico superior do “s” APROVADO (mesmo acabamento da A2)", LARG, FL.FB, 20))
    itens = [pilha([rot("REFERÊNCIA PT", 300), SBF.ref_recorte(js, 12, 48, 125, 132, 0)], 0)]
    itens += [pilha([rot(t, 300), SBF.janela(mm, 125, 131, 0, 12)], 0) for t, mm in ver]
    itens.append(pilha([rot("“s” S2 — bico superior", 300), SBF.janela(s_apr, 125, 131, 6, 18)], 0))
    P.append(lado(itens, 14))
    P.append(rot("MAPA EXATO DOS PIXELS ALTERADOS (contorno vermelho; antes→depois em nonos)", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(f"A1 — {ed['px_alterados']['A1']} px", 720), SBF.mapa_alteracoes(Z["atual"], Z["A1"])], 0),
                   pilha([rot(f"A2 — {ed['px_alterados']['A2']} px", 720), SBF.mapa_alteracoes(Z["atual"], Z["A2"])], 0)], 30))
    for k in ("A1", "A2"):
        P.append(rot(f"{k}: " + " · ".join(f"({e['y']},{e['coluna']}) {e['antes_nonos']}→{e['depois_nonos']}" for e in ed[k]), LARG))
    P.append(rot("CONTORNO — pontos vermelhos = contorno 0,5 do “a” na referência, sobre cada versão (24×)", LARG, FL.FB, 20))
    P.append(lado([pilha([rot(t, 450), FE.contorno_sobre(mm, d, w, lab)], 0) for t, mm in ver], 16))
    # 3. na frase
    comp = json.load(open(G.DEST / "composicao_ref.json")); pos = comp["posicoes"]
    P.append(rot("NA FRASE — os 4 “a” trocados juntos (mesmas posições; “s” = S2 aprovado) · referência PT na mesma escala", LARG, FL.FB, 20))
    for escala in (1, 4):
        rf = FE.ref_escala(escala) if escala > 1 else Image.fromarray(FE.ref_1x()[104:157, :480])
        P.append(pilha([rot(f"REFERÊNCIA PT {escala}×", LARG), rf if escala > 1 else rf], 0))
        for (t, mm), nome in zip(ver, ("atual", "A1", "A2")):
            gg = dict(g); gg["a"] = mm; a = FC.faixa_pt(SBF.compor(gg, pos), pal)
            im = Image.fromarray(a[104:157, :480]); P.append(pilha([rot(f"{t} {escala}×", LARG), im.resize((480 * escala, 53 * escala), Image.NEAREST)], 0))
            if escala == 1:
                Image.fromarray(a[:, :480]).save(G.DEST / f"previa_ref_a_{nome}.png")
    x0, x1 = pos[0][1] - 3, pos[-1][2] + 4
    for (t, mm) in ver:
        gg = dict(g); gg["a"] = mm; Wc = SBF.compor(gg, pos)
        P.append(pilha([rot(f"{t} — frase 12×", LARG), FA.com_guias(Wc[:, x0:x1], pal, 12) if (x1 - x0) * 12 < 4000 else FA.com_guias(Wc[:, x0:x1], pal, 8)], 0))
    out = FL.F / "CG301A_auditoria_glifos_a.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
