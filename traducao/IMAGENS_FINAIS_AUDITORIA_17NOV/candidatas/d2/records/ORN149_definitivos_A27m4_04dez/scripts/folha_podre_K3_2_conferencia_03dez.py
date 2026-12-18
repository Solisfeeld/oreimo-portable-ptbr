#!/usr/bin/env python3
"""ORN149 PODRE — conferência final da K3.2 (03/12). SÓ LEITURA: nenhum PNG de candidata é escrito; nada formalizado.
Pasta nova: candidatas/d2/records/podre_lettering_K3.2_conferencia_03dez/
  1 ícone (JP × EN × J × K3.1.1 × K3.2; 1×, 2×, 3× nos quatro fundos; 6×)   2 pequeno   3 cut-in   4 hierarquia P × D
  5 espaçamentos no ícone 24×   6 vãos no pequeno: perfil completo de cada vão (D–R em destaque)   7 correções dos canais, px a px
  perfis.json: perfil de brancura ao longo do menor segmento de cada par, no pequeno (não só o ponto médio)
  build/venv/bin/python folha_podre_K3_2_conferencia_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, cel, folha  # noqa: E402
import folha_podre_lettering_desenho_03dez as FD  # noqa: E402
import folha_podre_K3_1_03dez as F31  # noqa: E402
import folha_podre_K3_2_03dez as F32  # noqa: E402
import podre_lettering_rodada_final_03dez as RF  # noqa: E402

K = 8; D32 = F32.D; OUT = F32.K32.REC / "podre_lettering_K3.2_conferencia_03dez"; FOLHAS = []
SHA = {"K3.2": "ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855", "K3.1.1": "60d389d9850ac5ae11d08bed34b03da867d01d28ee12d2e3da4296c894d2f3a7"}
IC = {"JP": F31.IC["JP"], "EN": F31.IC["EN"], "J (aprovada)": F31.JD / "ORN149_ornament.png",
      "K3.1.1": D32 / "K3.1.1/ORN149_ornament_K3.1.1.png", "K3.2": D32 / "K3.2/ORN149_ornament_K3.2.png"}
PQ = {"JP": F31.PQ["JP"], "EN": F31.PQ["EN"], "J (main aprovado)": F31.JD / "ORN149_main.png",
      "K3.1.1 (sim.)": D32 / "K3.1.1/SIMULACAO_pequeno_64x48_K3.1.1_nao_e_derivado.png", "K3.2 (sim.)": D32 / "K3.2/SIMULACAO_pequeno_64x48_K3.2_nao_e_derivado.png"}
CT = {"JP": F31.CT["JP"], "EN": F31.CT["EN"], "J (CUT aprovado)": F31.JD / "CUT_ORN149.png",
      "K3.1.1 (sim.)": D32 / "K3.1.1/SIMULACAO_cutin_pegou_limpo_K3.1.1_nao_e_derivado.png", "K3.2 (sim.)": D32 / "K3.2/SIMULACAO_cutin_pegou_limpo_K3.2_nao_e_derivado.png"}
FUNDOS = F31.FUNDOS; LET = F31.LET
PARES = {"PODRE": (("P", "O"), ("O", "D"), ("D", "R"), ("R", "E")), "ROTTEN": (("R", "O"), ("O", "T1"), ("T1", "T2"), ("T2", "E"), ("E", "N"))}


def F(nome):
    p = OUT / f"ORN149_PODRE_K3.2_conferencia_{nome}_03dez.png"; FOLHAS.append(p); return p


def ld(p):
    return np.array(Image.open(p).convert("RGBA"))


def perfil(L8, a, b, pq, n=41):
    """brancura G·α/255 do pequeno ao longo do menor segmento a→b, prolongado 1,5 px (do ícone) para dentro de cada letra.
    Devolve: ponto médio (= métrica 'brancura no vão'), mínimo ao longo do segmento, brancura das letras nas pontas, profundidade
    (letras − mínimo) e largura do vão no pequeno (trecho abaixo da meia altura entre o mínimo e as letras, em px do pequeno)."""
    dist, ind = ndi.distance_transform_edt(~L8[a], return_indices=True); dd = np.where(L8[b], dist, np.inf)
    by, bx = np.unravel_index(np.argmin(dd), dd.shape); ay, ax = ind[0][by, bx], ind[1][by, bx]
    A = np.array([(ay + 0.5) / K - 0.5, (ax + 0.5) / K - 0.5]); Bp = np.array([(by + 0.5) / K - 0.5, (bx + 0.5) / K - 0.5])
    u = (Bp - A) / max(np.linalg.norm(Bp - A), 1e-6); P0, P1 = A - 1.5 * u, Bp + 1.5 * u
    t = np.linspace(0, 1, n); pts = P0[None] + t[:, None] * (P1 - P0)[None]; s = 48 / 128
    g = pq[..., 1].astype(float) * pq[..., 3] / 255; q = (pts + 0.5) * s - 0.5
    v = ndi.map_coordinates(g, [q[:, 0], q[:, 1]], order=1)
    meio = float(ndi.map_coordinates(g, [[((A + Bp) / 2 + 0.5)[0] * s - 0.5], [((A + Bp) / 2 + 0.5)[1] * s - 0.5]], order=1)[0])
    pontas = float((v[:3].mean() + v[-3:].mean()) / 2); mn = float(v.min()); meia = (pontas + mn) / 2
    passo = np.linalg.norm(P1 - P0) * s / (n - 1); larg = float((v < meia).sum() * passo)
    return dict(ponto_medio=round(meio, 1), minimo=round(mn, 1), letras_nas_pontas=round(pontas, 1), profundidade=round(pontas - mn, 1),
                largura_do_vao_px_pequeno=round(larg, 2), distancia_no_icone_px=round(float(np.linalg.norm(Bp - A)), 2),
                distancia_no_pequeno_px=round(float(np.linalg.norm(Bp - A)) * s, 2), perfil=[round(float(x), 1) for x in v],
                segmento_icone=[[round(float(x), 2) for x in A], [round(float(x), 2) for x in Bp]])


def grafico(perfis, titulo, W=520, H=200):
    """curvas de brancura ao longo de cada vão (eixo x = do interior da 1ª letra ao interior da 2ª)"""
    im = Image.new("RGB", (W, H + 40), (25, 25, 25)); d = ImageDraw.Draw(im); d.text((8, 4), titulo, fill=(255, 230, 120))
    cores = [(0, 255, 255), (255, 255, 0), (0, 255, 0), (255, 0, 255), (0, 140, 255)]
    for yv in (0, 64, 128, 192, 255):
        y = 30 + H - yv / 255 * H; d.line((30, y, W - 10, y), fill=(60, 60, 60)); d.text((2, y - 6), str(yv), fill=(150, 150, 150))
    for i, (nome, p) in enumerate(perfis.items()):
        v = p["perfil"]; xs = np.linspace(30, W - 10, len(v)); pts = [(float(x), 30 + H - y / 255 * H) for x, y in zip(xs, v)]
        d.line(pts, fill=cores[i % 5], width=2); d.text((W - 140, 30 + 14 * i), f"{nome}", fill=cores[i % 5])
    return im


def recorte_par(pq, p, esc=16):
    """recorte do pequeno em volta do menor segmento do par, ampliado, com o segmento marcado"""
    (ay, ax), (by, bx) = p["segmento_icone"]; s = 48 / 128; cy, cx = (ay + by) / 2 * s, (ax + bx) / 2 * s
    x0, y0 = int(max(cx - 5, 0)), int(max(cy - 5, 0)); cx_ = (x0, y0, min(x0 + 11, 64), min(y0 + 11, 48))
    im = cel(pq, esc, cx_, fundo=(0, 0, 0)); d = ImageDraw.Draw(im)
    f = lambda y, x: (((x + 0.5) * s - x0) * esc, ((y + 0.5) * s - y0) * esc)
    d.line((*f(ay, ax), *f(by, bx)), fill=(0, 255, 255), width=2)
    return im


def main():
    for n, h in SHA.items():
        assert hashlib.sha256(IC[n].read_bytes()).hexdigest() == h, n
    OUT.mkdir(exist_ok=False)
    # ---- folhas 1–3
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [("2× preto", [cel(p, 2, fundo=(0, 0, 0)) for p in IC.values()])]
    lin += [(f"3× {f}", [cel(p, 3, fundo=v) for p in IC.values()]) for f, v in FUNDOS.items()]
    lin += [("6× preto\n(lettering)", [cel(p, 6, LET, fundo=(0, 0, 0)) for p in IC.values()])]
    folha(list(IC), lin, "ORN149 PODRE — conferência final: ícone (K3.1.1 e K3.2 experimentais)", F("1_icone"), ["Nada formalizado; a J continua vigente."])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in PQ.values()]) for f, v in FUNDOS.items()]
    lin += [("2× preto", [cel(p, 2, fundo=(0, 0, 0)) for p in PQ.values()]), ("3× preto", [cel(p, 3, fundo=(0, 0, 0)) for p in PQ.values()]),
            ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in PQ.values()]), ("6× xadrez", [cel(p, 6) for p in PQ.values()]),
            ("letras 12× preto\ny 0–36, x 16–48", [cel(p, 12, (16, 0, 48, 36), fundo=(0, 0, 0)) for p in PQ.values()])]
    folha(list(PQ), lin, "ORN149 PODRE — conferência final: pequeno 64×48 (refino localizado aprovado)", F("2_pequeno"), [])
    lin = [(f"1× {f}", [cel(p, 1, fundo=v) for p in CT.values()]) for f, v in FUNDOS.items()]
    lin += [("2× preto", [cel(p, 2, fundo=(0, 0, 0)) for p in CT.values()]), ("3× xadrez", [cel(p, 3) for p in CT.values()]),
            ("6× preto", [cel(p, 6, fundo=(0, 0, 0)) for p in CT.values()])]
    folha(list(CT), lin, "ORN149 PODRE — conferência final: cut-in com o \"Pegou!\" limpo (cut-in A)", F("3_cutin"), [])
    # ---- 4 hierarquia, 5 espaçamentos
    F32.LETRAS["K3.1.1"] = F32.LETRAS["K3.1"]; cols = ("J (aprovada)", "K3.1.1", "K3.2"); icx = {"J (aprovada)": IC["J (aprovada)"], "K3.1.1": IC["K3.1.1"], "K3.2": IC["K3.2"]}
    mm = {n: json.loads((D32 / n / "medidas.json").read_text(encoding="utf-8")) for n in ("K3.1.1", "K3.2")}
    folha(list(cols), [("máscaras 5×\nP ciano, D verde\nlinhas = topo/base", [F32.hierarquia(n) for n in cols]),
                       ("ícone 8× preto", [cel(icx[n], 8, (48, 2, 104, 54), fundo=(0, 0, 0)) for n in cols]),
                       ("ícone 3× preto", [cel(icx[n], 3, fundo=(0, 0, 0)) for n in cols])],
          "ORN149 PODRE — hierarquia P × D", F("4_hierarquia_P_D"),
          [f"D/P altura J 0,85 · K3.1.1 {mm['K3.1.1']['hierarquia_P_D']['alt_D_sobre_P']:.2f} · K3.2 {mm['K3.2']['hierarquia_P_D']['alt_D_sobre_P']:.2f} (ROTTEN 0,77) · "
           f"traço D/P K3.1.1 {mm['K3.1.1']['hierarquia_P_D']['traco_D_sobre_P']:.2f} · K3.2 {mm['K3.2']['hierarquia_P_D']['traco_D_sobre_P']:.2f}"])
    lin = [(f"{par}\n24× preto", [cel(icx[n], 24, c, fundo=(0, 0, 0)) for n in cols]) for par, c in F31.PARES.items()]
    lin += [("máscaras + menor\nsegmento de cada par", [F31.segmentos(n, F32.LETRAS[n], LET) for n in cols])]
    folha(list(cols), lin, "ORN149 PODRE — espaçamentos no ícone", F("5_espacamentos_icone"),
          ["Menor/médio (px): " + " · ".join(f"{n} " + " ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in v.items())
                                            for n, v in (("J", F32.M31["vaos"]["J"]), ("K3.1.1", mm["K3.1.1"]["vaos"]), ("K3.2", mm["K3.2"]["vaos"]))),
           "ROTTEN " + " ".join(f"{p} {x['menor']:.2f}/{x['vao_medio']:.2f}" for p, x in F32.M31["vaos"]["EN_ROTTEN"].items())])
    # ---- 6 vãos no pequeno: perfis
    RS = RF.Restricoes(); fontes = {"J": (F32.LETRAS["J (aprovada)"], ld(PQ["J (main aprovado)"]), "PODRE"),
                                    "K3.1.1": (F32.LETRAS["K3.1.1"], ld(PQ["K3.1.1 (sim.)"]), "PODRE"),
                                    "K3.2": (F32.LETRAS["K3.2"], ld(PQ["K3.2 (sim.)"]), "PODRE"),
                                    "EN (ROTTEN)": (RS.EN, ld(PQ["EN"]), "ROTTEN")}
    perfis = {n: {f"{a}–{b}": perfil(L, a, b, pq) for a, b in PARES[t]} for n, (L, pq, t) in fontes.items()}
    (OUT / "perfis.json").write_text(json.dumps(dict(
        definicao=perfil.__doc__, leitura="ponto_medio = a métrica 'brancura no vão' das rodadas anteriores (maior = mais fechado). "
        "profundidade = quanto o vão escurece em relação às letras; largura_do_vao = extensão do escurecimento no pequeno, em px.",
        perfis=perfis), ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "perfis.json").chmod(0o444)
    lin = [("perfis (brancura ao longo\ndo menor segmento)", [grafico(perfis[n], n) for n in ("J", "K3.1.1", "K3.2", "EN (ROTTEN)")])]
    for i in range(4):
        lin.append((f"par {i + 1}: pequeno 16×\n(segmento ciano)", [recorte_par(fontes[n][1], list(perfis[n].values())[i]) for n in ("J", "K3.1.1", "K3.2", "EN (ROTTEN)")]))
    tab = ["par        ponto médio   mínimo   letras   profundidade   largura do vão (px do pequeno)   distância no pequeno"]
    for n in ("J", "K3.1.1", "K3.2", "EN (ROTTEN)"):
        tab.append(n)
        for k, p in perfis[n].items():
            tab.append(f"  {k:<6}  {p['ponto_medio']:8.1f}  {p['minimo']:8.1f}  {p['letras_nas_pontas']:7.1f}  {p['profundidade']:10.1f}  "
                       f"{p['largura_do_vao_px_pequeno']:14.2f}                     {p['distancia_no_pequeno_px']:5.2f}")
    folha(["J (main)", "K3.1.1", "K3.2", "EN (ROTTEN)"], lin, "ORN149 PODRE — vãos no pequeno 64×48: perfil completo (D–R = par 3)", F("6_vaos_pequeno"),
          ["Cada curva vai do interior da 1ª letra (esquerda) ao interior da 2ª (direita); o vale é o vão. A métrica antiga lia só o ponto médio."])
    folha(["tabela"], [("perfis", [FD.texto(tab)])], "ORN149 PODRE — vãos no pequeno: números", F("6b_vaos_pequeno_tabela"), [])
    # ---- 7 correções dos canais px a px
    for n, pa in (("K3.1.1", F31.IC["K3.1"]), ("K3.2", D32 / "K3.2/ORN149_ornament_K3.2_antes_dos_canais.png")):
        c = mm[n]["canais"]; itens = {(i["y"], i["x"]): i for i in c["itens_antes"]}
        tx = [f"{n}: {len(c['correcoes'])} px corrigidos; preservados: " + ", ".join(f"{k} {v}" for k, v in c["resumo_depois"].items()), "",
              "px        classe            alfa antes → depois   largura do canal   filete   mínimo do ROTTEN p/ a largura   cor depois"]
        for f_ in c["correcoes"]:
            i = itens[(f_["y"], f_["x"])]
            tx.append(f"({f_['y']:2d},{f_['x']:3d})  {f_['classe']:<16}  {f_['antes'][3]:4d} -> {f_['depois'][3]:4d}        {i['largura_px']:5.2f} px         "
                      f"{i['filete_h']:.2f}       {i['minimo_rotten_para_a_largura']:4d}                       {tuple(f_['depois'])}")
        folha(["antes | depois (16×)"], [("tabela", [FD.texto(tx)])] + [(f, [F32.antes_depois(pa, IC[n], c["correcoes"], fv)]) for f, fv in FUNDOS.items()]
              + [("12× preto, classes", [F32.marca(pa, c["itens_antes"])])],
              f"ORN149 PODRE — {n}: correções dos canais, px a px", F(f"7_canais_{n}"),
              ["Ciano grosso = corrigido. Preservados: amarelo = boca do canal (fio do vórtice), laranja = fio em canal largo, verde = transição de contorno, roxo = antisserrilhado."])
    for p in FOLHAS:
        b = IF / "folhas" / p.name
        if not b.exists():
            shutil.copy2(p, b)
    shutil.copy2(Path(__file__), OUT / (Path(__file__).name + ".txt"))
    for n, p in perfis.items():
        print(n, {k: (v["ponto_medio"], v["minimo"], v["letras_nas_pontas"], v["profundidade"], v["largura_do_vao_px_pequeno"], v["distancia_no_pequeno_px"]) for k, v in p.items()})


if __name__ == "__main__":
    main()
