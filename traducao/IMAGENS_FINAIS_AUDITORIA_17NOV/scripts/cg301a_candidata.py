#!/usr/bin/env python3
"""CG301A — CANDIDATA COMPLETA PARA CONFERÊNCIA VISUAL (21/11). NÃO é aprovação: o Mike decide depois de ver.
Montada SÓ com o que está registrado em candidatas/_pt_CG30x/CG301A_glifos_aprovados/:
  glifos  H = H1 · s = S2 · a = A2 · ó = V1 (o inglês + acento −2 px) · A, i, t, r, e, n = cópias exatas do inglês · l, v = referência sem edição
  posições = espacamentos_APROVADOS_21nov_VA1.json (t-ó 2 · ó-r 3 · v-a 1 aprovados; demais vigentes congelados, incl. A-l e i-v atuais)
Textura: original RGBA 512×272; só os pixels do texto inglês voltam ao verde liso e o texto PT é pintado com as 36 cores da faixa.
Saídas: candidatas/_pt_CG30x/CG301A_pt_CANDIDATA_21nov.png + candidatas/_testes_CG30x/cg301a_glifos/candidata.json + folhas/CG301A_candidata.png
  build/venv/bin/python cg301a_composicao_ref.py && build/venv/bin/python cg301a_candidata.py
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
import folha_cg301a_a as FA  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import folha_cg301a_s_bicos as SBF  # noqa: E402
import folha_cg301a_base_va as FB  # noqa: E402
import cg301a_base_va as B  # noqa: E402
import cg301a_auditoria_final as AF  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402
import cg301a_metricas as M  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 3000
SAIDA = C.OUT / "candidatas/_pt_CG30x/CG301A_pt_CANDIDATA_21nov.png"


def main():
    pal = FG.paleta(); g = B.glifos()
    apr = {c: n for c, (_, n) in CR.aprovados().items()}; pos_c, arq = CR.posicoes_congeladas(); pos = [tuple(p) for p in pos_c]
    assert apr == {"H": "H_APROVADO_H1_21nov.npy", "s": "s_APROVADO_S2_21nov.npy", "a": "a_APROVADO_A2_21nov.npy", "ó": "o_agudo_APROVADO_V1_21nov.npy"}, apr
    assert arq == "espacamentos_APROVADOS_21nov_VA1.json"
    W = SBF.compor(g, pos); orig, o, est = AF.textura_estudo(W, pal)
    Image.fromarray(est.astype(np.uint8), "RGBA").save(SAIDA); b = SAIDA.read_bytes()
    md5, sha = hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()
    md5_estudo = hashlib.md5((G.DEST / "CG301A_pt_ESTUDO_auditoria_final_21nov.png").read_bytes()).hexdigest()
    # verificação
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {"CG301A.gim"})
    gim, aviso = encode_to_gim(b, fmt["CG301A.gim"])
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    dif = (est != o).any(-1); ys, xs = np.where(dif); fora = np.ones_like(dif); fora[112:144, 86:480] = False
    glif = {}
    for c in dict.fromkeys(p[0] for p in pos):
        d = M.medir(g[c], c); glif[c] = dict(nucleo=f"{d['largura_nucleo']}×{d['altura_nucleo']}", y=f"{d['topo']}–{d['base']}", hastes_y131=AF_runs(g[c], 131))
    aud = json.load(open(G.DEST / "auditoria_final.json")); base = json.load(open(G.DEST / "base_va.json"))["tabela"]
    ver = dict(arquivo=str(SAIDA.relative_to(C.OUT)), md5=md5, sha256=sha, identica_ao_estudo_da_auditoria=(md5 == md5_estudo),
               dimensoes=list(est.shape[:2][::-1]), modo="RGBA", alfa_identico=bool((est[..., 3] == o[..., 3]).all()),
               cores=len({tuple(c) for c in est.reshape(-1, 4)}), cores_novas=len({tuple(c) for c in est.reshape(-1, 4)} - {tuple(c) for c in o.reshape(-1, 4)}),
               px_alterados=int(dif.sum()), regiao=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
               fora_do_texto_identico=bool((est[fora] == o[fora]).all()), icone_identico=bool((est[100:160, 50:86] == o[100:160, 50:86]).all()),
               faixas_inferiores_identicas=bool((est[144:152] == o[144:152]).all()), verde_liso_identico_fora_das_letras=bool((est[112:144, 86:480][~dif[112:144, 86:480]] == o[112:144, 86:480][~dif[112:144, 86:480]]).all()),
               ciclo_png_gim_png_px=int((dd != est.astype(int)).any(-1).sum()), aviso_gim=bool(aviso), largura_frase=pos[-1][2] - pos[0][1] + 1, x=[pos[0][1], pos[-1][2]],
               glifos=glif, pares=[{k: p[k] for k in ("par", "vao_nucleo", "efetivo", "compartilhados", "encostados", "pontes", "par_ingles")} | {"ingles_efetivo": p["ingles"]["efetivo"]} for p in aud["pares"]],
               linha_de_base=[{k: r[k] for k in ("letra", "base_esperada", "base_encontrada", "diferenca")} for r in base])
    json.dump(ver, open(G.DEST / "candidata.json", "w"), indent=1, ensure_ascii=False, default=float)
    print({k: v for k, v in ver.items() if k not in ("glifos", "pares", "linha_de_base")})
    folha(g, pos, W, o, est, pal, ver)


def AF_runs(m, y):
    out = []; cur = 0.0
    for v in m[y - 115]:
        if v > 0.02:
            cur += v
        elif cur:
            out.append(round(float(cur), 2)); cur = 0.0
    if cur:
        out.append(round(float(cur), 2))
    return out


def folha(g, pos, W, o, est, pal, ver):
    ref1 = FE.ref_1x()
    P = [rot("CG301A — CANDIDATA COMPLETA “⚠ História Alternativa” para CONFERÊNCIA VISUAL (não aprovada) · H1 · S2 · A2 · ó V1 · t-ó 2 · ó-r 3 · v-a 1 · A-l e i-v atuais", LARG, FL.FB, 28),
         rot(f"arquivo: {ver['arquivo']} · md5 {ver['md5']} · {ver['dimensoes'][0]}×{ver['dimensoes'][1]} {ver['modo']} · frase x {ver['x'][0]}–{ver['x'][1]} ({ver['largura_frase']} px)", LARG)]
    tri = [("1. ORIGINAL INGLÊS", o[..., :3]), ("2. REFERÊNCIA PORTUGUESA (integrada a 1×)", ref1), ("3. CANDIDATA PT", est[..., :3])]
    P.append(rot("BANNER 1×", LARG, FL.FB, 22))
    P.append(lado([pilha([rot(t, 480), Image.fromarray(a[104:157, :480].astype(np.uint8))], 0) for t, a in tri], 30))
    for esc in (2, 4):
        P.append(rot(f"BANNER {esc}×", LARG, FL.FB, 22))
        for t, a in tri:
            im = FE.ref_escala(esc) if t.startswith("2.") else Image.fromarray(a[104:157, :480].astype(np.uint8)).resize((480 * esc, 53 * esc), Image.NEAREST)
            P.append(pilha([rot(t, LARG), im], 0))
    P.append(rot("TEXTURA INTEIRA 1× (área visível 480×272): original · candidata", LARG, FL.FB, 22))
    P.append(lado([Image.fromarray(o[:, :480, :3]), Image.fromarray(est[:, :480, :3].astype(np.uint8))], 30))
    P.append(rot("FRASE 12× — guias: azul 118 · verde 123 · magenta 139,0 (base) · laranja 139,5 (ultrapassagem das curvas no original)", LARG, FL.FB, 22))
    P.append(FB.guias12(W, pos[0][1] - 3, pos[7][2] + 4, pal)); P.append(FB.guias12(W, pos[8][1] - 3, pos[-1][2] + 5, pal))
    P.append(rot("ORIGINAL 12× (mesmas guias) — “Another Story” e “if route”", LARG, FL.FB, 18))
    W0 = G.original_w()
    P.append(FB.guias12(W0[115:141], 86, 290, pal)); P.append(FB.guias12(W0[115:141], 326, 430, pal))
    P.append(rot("A-l E i-v — pixels reais da candidata em 1×, 4×, 12×, 24× e a cobertura na junção (48×, nonos)", LARG, FL.FB, 22))
    P.append(rot("A-l: coluna entre as letras (x 230) = 0,07 (verde) nas linhas 118–137 e 0,29 (verde-claro 175,226,106) só na linha de base 138 → NÃO há ponte branca (nada ≥ 0,5 entre os núcleos); "
                 "o pé do A e a base do l continuam separados por uma coluna verde. i-v: nenhum pixel compartilhado; encosto só em diagonal (AA 0,50 do i × canto 0,51 do v, linhas 123–124).", LARG))
    for nome, (x0, x1), (y0, y1, c0, c1) in (("A-l", (pos[8][1] - 2, pos[9][2] + 3), (132, 139, 226, 234)), ("i-v", (pos[16][1] - 2, pos[17][2] + 3), (117, 127, 329, 338))):
        cr = est[112:144, x0:x1, :3].astype(np.uint8); im = Image.fromarray(cr)
        P.append(lado([pilha([rot(f"{nome} {e}×", max(120, (x1 - x0) * e)), im.resize(((x1 - x0) * e, 32 * e), Image.NEAREST)], 0) for e in (1, 4, 12)] +
                      [pilha([rot(f"{nome} junção 48×", 500), SBF.janela(W, y0, y1, c0, c1)], 0)], 20))
        P.append(pilha([rot(f"{nome} 24×", LARG), Image.fromarray(cr).resize(((x1 - x0) * 24, 32 * 24), Image.NEAREST)], 0))
    P.append(rot("VERIFICAÇÃO FINAL", LARG, FL.FB, 22))
    linhas = [
        f"dimensões {ver['dimensoes']} · modo {ver['modo']} · alfa idêntico ao original: {ver['alfa_identico']} · cores {ver['cores']} (novas: {ver['cores_novas']}) · ciclo PNG→GIM→PNG: {ver['ciclo_png_gim_png_px']} px diferentes · aviso GIM: {ver['aviso_gim']}",
        f"pixels alterados {ver['px_alterados']} (x {ver['regiao'][0]}–{ver['regiao'][2]}, y {ver['regiao'][1]}–{ver['regiao'][3]}) · fora do texto idêntico: {ver['fora_do_texto_identico']} · ícone idêntico: {ver['icone_identico']} · "
        f"faixas inferiores idênticas: {ver['faixas_inferiores_identicas']} · verde liso fora das letras idêntico: {ver['verde_liso_identico_fora_das_letras']} · igual à textura de estudo da auditoria: {ver['identica_ao_estudo_da_auditoria']}",
        "glifos (núcleo largura×altura · y · hastes em y131): " + " · ".join(f"{c} {d['nucleo']} y{d['y']} {d['hastes_y131']}" for c, d in ver["glifos"].items()),
        "linha de base (encontrada − esperada): " + " · ".join(f"{r['letra']} {r['diferenca']:+.2f}" for r in ver["linha_de_base"]),
        "pares (vão de núcleo / efetivo · inglês equivalente): " + " · ".join(f"{p['par']} {p['vao_nucleo']}/{p['efetivo']}·{p['par_ingles']} {p['ingles_efetivo']}" for p in ver["pares"][:9]),
        "   … " + " · ".join(f"{p['par']} {p['vao_nucleo']}/{p['efetivo']}·{p['par_ingles']} {p['ingles_efetivo']}" for p in ver["pares"][9:]),
        "acento do ó: linhas 117–121, 1 linha livre até o corpo (como o pingo do i inglês), centro +0,49 px à direita do centro do corpo (referência: +0,76) · terminais: s S2, a A2 (4/9 + pontas 3/9), quinas do H vivas (H1)",
        "peso: glifos da referência (H, s, a, l, v) com hastes ~6,0 px × 5,5 dos ingleses — diferença conhecida e mantida por decisão",
    ]
    for t in linhas:
        P.append(rot("   " + t, LARG))
    out = FL.F / "CG301A_candidata.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
