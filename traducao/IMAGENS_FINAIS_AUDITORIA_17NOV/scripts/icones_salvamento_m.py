#!/usr/bin/env python3
"""AJUSTE DO M de "SALVAMENTO" (22/11, pedido do Mike) — SÓ o M muda; o V corrigido (x 86) e todas as outras letras ficam pixel a pixel.
Diagnóstico (medido): o M atual (referência do Mike pela cadeia da legenda aprovada) está ~0,5 px ACIMA das outras maiúsculas
(linha 64 = 0,96 · linha 74 = 0, contra ≈ 0,52 / ≈ 0,30 de D A O S E N T L): o "+1 px" por repetição de linha copiou a linha 6x e
subiu meio pixel de fase. Correção: o M COMPLETO da referência (componente conectado), escala horizontal = a uniforme já medida
(0,8834, mesma largura), altura → 10 linhas por reamostragem CONTÍNUA (sem repetir linha), fase vertical = a das maiúsculas de topo
reto (mesmo alvo usado no V), fase horizontal = a que mais se parece com o M atual (mesmo desenho e posição). Peso: duas leituras —
SEM afinamento (como o V) e COM o MESMO afinamento já aplicado ao M atual (0,10/0,45 px, nada adicional); fica a de peso mais próximo
das hastes aprovadas e do M atual (registrado no JSON). Nada de fragmentos de outras letras.
Saídas: candidatas/_ICONES_SISTEMA/*_Mcorrigido_22nov.png, glifo_M_corrigido.npy, m_corrigido.json
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import icones_salvamento_ref as S  # noqa: E402
import icones_sistema_pt as I  # noqa: E402
import icones_salvamento_v as V  # noqa: E402

HR = S.HR; Y0 = V.Y0; SAI = S.SAI; IM = 12          # índice do M nos 17 componentes (D A D O S D E S A L V A M E N T O)


def m_corrigido(hi, m, topo0, base0, f, Mold, afinar):
    mv = m[IM]; cols = np.where(mv.any(0))[0]; g = (hi * mv)[:, cols.min():cols.max() + 1]
    fy = (10 * HR) / (base0 - topo0 + 1)
    gz = cv2.resize(g, (int(round(g.shape[1] * f)), int(round(g.shape[0] * fy))), interpolation=cv2.INTER_AREA)
    out = np.zeros((g.shape[0], gz.shape[1]), np.float32); off = (64 - Y0) * HR - int(round(topo0 * fy))
    a, b = max(0, off), min(g.shape[0], off + gz.shape[0]); out[a:b] = gz[a - off:b - off]
    if afinar:   # o MESMO afinamento da cadeia aprovada (já presente no M atual), no corpo de 10 linhas
        topo = (64 - Y0) * HR; out = S.afinar(out, topo, topo + 10 * HR - 1)
    G = I.glifos(I.cobertura()); alvo = float(np.mean([G[c][0][64 - 62].max() for c in "NATLDE"]))
    perfil_old = Mold[2:13].sum(0)
    melhor = None
    for ph in range(HR):
        for dy in range(HR):
            o2 = np.zeros_like(out); o2[dy:] = out[:out.shape[0] - dy]
            n = V.nativo(o2, ph)[62 - Y0:78 - Y0]; t = float(n[64 - 62].max())
            if abs(t - alvo) > 0.06:
                continue
            p = n[2:13].sum(0); L = max(len(p), len(perfil_old)); A = np.pad(p, (0, L - len(p))); B = np.pad(perfil_old, (0, L - len(perfil_old)))
            best_s = max(float(np.corrcoef(np.roll(A, k), B)[0, 1]) for k in range(-2, 3))
            cand = (round(abs(t - alvo), 3) > 0.03, -best_s, abs(t - alvo))
            if melhor is None or cand < melhor[0]:
                melhor = (cand, ph, dy, n, t, best_s)
    _, ph, dy, n, t, s = melhor
    return n, dict(fase_h=ph, desloc_v_subpx=dy, topo_linha64=round(t, 3), alvo=round(alvo, 3), correl_perfil_com_M_atual=round(s, 4), fy=round(fy, 4))


def medidas(g):
    lin = [round(float(g[r - 62].max()), 2) for r in range(63, 76)]
    soma = [round(float(g[r - 62].sum()), 2) for r in range(64, 75)]
    nucleo = int(((g[2:12] >= 0.5).any(0)).sum())
    return dict(max_por_linha_63_75=lin, soma_por_linha_64_74=soma, largura_nucleo=nucleo, tinta_total=round(float(g.sum()), 2))


def hastes(g):
    """peso das hastes verticais: soma da cobertura das 2 colunas mais fortes de cada metade, média nas linhas 66–72"""
    h = g[66 - 62:73 - 62]; c = h.mean(0); meio = len(c) // 2
    return round(float(np.sort(c[:meio])[-2:].sum()), 2), round(float(np.sort(c[meio:])[-2:].sum()), 2)


def main():
    hi, m, topo0, base0, R = V.captura(); f = R["altura"]["fator_uniforme"]
    G = I.glifos(I.cobertura()); Vn = np.load(SAI / "glifo_V_corrigido.npy"); Mold = np.load(SAI / "glifo_M_ref_mike.npy")
    letras = R["composicao"]["letras"]; Rv = json.load(open(SAI / "v_corrigido.json")); XV = Rv["posicao_escolhida"]

    def compor(Mg, xm=None):
        W = np.zeros((16, 144)); cam = {}
        for i, (c, x) in enumerate(letras):
            g = Vn if c == "V" else (Mg if c == "M" else G[c][0]); xx = XV if c == "V" else (xm if (c == "M" and xm is not None) else x)
            L = V.camada_letra(g, xx); cam[i] = L; W = 1 - (1 - W) * (1 - L)
        return W, cam

    def pintar(jp, W, cor):
        o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
        return np.clip(np.round(o), 0, 255).astype(np.uint8)
    # prova: recompor a candidata do V corrigido (M atual) = 0 px
    W0, cam0 = compor(Mold)
    jp1 = np.array(Image.open(I.PX / f"{I.JP['D1_save_ICON0']}.png").convert("RGB")).astype(float)
    vc = np.array(Image.open(SAI / "D1_save_ICON0_DADOS_DE_SALVAMENTO_Vcorrigido_22nov.png").convert("RGB")).astype(int)
    prova = int((pintar(jp1, W0, I.COR_D1).astype(int) != vc).any(-1).sum())
    ref_h = {c: hastes(G[c][0]) for c in "NDELT" if c in G}
    leit = {}
    for nome, af in (("sem_afinamento", False), ("afinamento_original", True)):
        g, info = m_corrigido(hi, m, topo0, base0, f, Mold, af); leit[nome] = (g, info, medidas(g), hastes(g))
    peso_old = medidas(Mold)["tinta_total"]; h_old = hastes(Mold)
    # escolha: hastes mais próximas das aprovadas (N, D, E, L) e do M atual
    alvo_h = np.mean([np.mean(v) for v in ref_h.values()])
    esc = min(leit, key=lambda k: abs(np.mean(leit[k][3]) - alvo_h) + abs(np.mean(leit[k][3]) - np.mean(h_old)))
    Mn, info = leit[esc][0], leit[esc][1]
    iA = [i for i, (c, _) in enumerate(letras) if c == "M"][0] - 1; iM = iA + 1; iE = iA + 2
    xm0 = letras[iM][1]; opcoes = []
    _, camo = compor(Mold); antes = dict(AM=V.medir_par(camo[iA], camo[iM]), ME=V.medir_par(camo[iM], camo[iE]))
    for xm in range(xm0 - 1, xm0 + 2):
        _, cam = compor(Mn, xm); am = V.medir_par(cam[iA], cam[iM]); me = V.medir_par(cam[iM], cam[iE])
        desvio = abs(am["medio"] - antes["AM"]["medio"]) + abs(me["medio"] - antes["ME"]["medio"])
        opcoes.append(dict(x=xm, AM=am, ME=me, desvio_dos_vaos_atuais=round(desvio, 2), ok=am["pontes"] == 0 and me["pontes"] == 0 and am["min_por_linha"] >= 1 and me["min_por_linha"] >= 1))
    boas = [o for o in opcoes if o["ok"]] or opcoes; xe = min(boas, key=lambda o: (o["desvio_dos_vaos_atuais"], abs(o["x"] - xm0)))["x"]
    W1, cam1 = compor(Mn, xe)
    Rm = dict(prova_recomposicao_candidata_Vcorrigido_px_diferentes=prova, leitura_escolhida=esc, fase=info,
              medidas_M_atual=medidas(Mold), hastes_M_atual=h_old, hastes_aprovadas=ref_h,
              leituras={k: dict(fase=v[1], medidas=v[2], hastes=v[3]) for k, v in leit.items()},
              vaos_antes=antes, opcoes_posicao=opcoes, posicao_escolhida=xe, posicao_antiga=xm0,
              outras_letras_inalteradas_px=int(sum(int((cam1[i] != cam0[i]).any()) for i in cam1 if i != iM)))
    np.save(SAI / "glifo_M_corrigido.npy", Mn)
    for k, v in leit.items():
        np.save(SAI / f"glifo_M_corrigido_{k}.npy", v[0])
    for nome, base, cor in (("D1_save_ICON0_DADOS_DE_SALVAMENTO", "D1_save_ICON0", I.COR_D1), ("D2_save_ICON0_DADOS_DE_SALVAMENTO", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float); o = pintar(jp, W1, cor)
        pth = SAI / f"{nome}_Mcorrigido_22nov.png"; Image.fromarray(o, "RGB").save(pth)
        old = np.array(Image.open(SAI / f"{nome}_Vcorrigido_22nov.png").convert("RGB")).astype(int); d = (o.astype(int) != old).any(-1); ys, xs = np.where(d)
        Rm[nome] = dict(arquivo=pth.name, md5=hashlib.md5(pth.read_bytes()).hexdigest(), px_diferentes_da_candidata_Vcorrigido=int(d.sum()),
                        colunas_alteradas=[int(xs.min()), int(xs.max())] if d.any() else None, linhas_alteradas=[int(ys.min()), int(ys.max())] if d.any() else None,
                        fora_da_faixa_JP=int((o.astype(int) != jp.astype(int)).any(-1)[:I.Y0].sum() + (o.astype(int) != jp.astype(int)).any(-1)[I.Y1:].sum()))
    json.dump(Rm, open(SAI / "m_corrigido.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(Rm, ensure_ascii=False, indent=1, default=float))
    print("M corrigido (linhas 63–75):")
    for r in range(63, 76):
        print("  " + " ".join("." if v < 0.05 else str(min(9, int(v * 10))) for v in Mn[r - 62]))


if __name__ == "__main__":
    main()
