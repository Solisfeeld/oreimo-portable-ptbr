#!/usr/bin/env python3
"""CORREÇÃO DO V de "SALVAMENTO" (22/11, pedido do Mike) — SÓ o V muda; todas as outras letras (inclusive o M) e posições = candidata atual.
Diagnóstico (medido): na candidata atual o V saiu ~35 % mais leve que as diagonais aprovadas (pernas 1,2–1,4 × A aprovado 1,7–2,3 de
cobertura por linha) e com um DEGRAU no meio das pernas — causas: (1) o afinamento da legenda aprovada (calibrado para o traço mais grosso
da captura do Figma do ICON0) comeu as diagonais pelos dois lados; (2) o "+1 px" por repetição de linha duplica uma linha no meio da
diagonal (linhas 67 = 68). Correção: o V COMPLETO da referência do Mike (componente conectado na captura registrada), escala horizontal
= a mesma uniforme já medida (0,8834), altura levada às 10 linhas do corpo final (64–73) por reamostragem CONTÍNUA (no lugar da linha
repetida), SEM afinamento (o peso da referência já é o das diagonais aprovadas), fase sub-pixel horizontal = a de maior simetria; posição
entre o L e o A escolhida pelos vãos L–V e V–A da própria referência (após a escala), sem pontes de antisserrilhado. Nada de partes de
outras letras. Saídas: candidatas/_ICONES_SISTEMA/*_Vcorrigido_22nov.png, glifo_V_corrigido.npy, v_corrigido.json
"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
from scipy.ndimage import label, binary_dilation
sys.path.insert(0, str(Path(__file__).parent))
import icones_salvamento_ref as S  # noqa: E402
import icones_sistema_pt as I  # noqa: E402

HR = S.HR; Y0 = 58; SAI = S.SAI; FASE_V = {}


def captura():
    cap = np.array(Image.open(S.REF).convert("RGB")).astype(np.float32)
    R = json.load(open(SAI / "salvamento_ref_mike.json")); p = [R["registro"][k] for k in ("sx", "sy", "tx", "ty")]
    lum = S.hires(cap, p, Y0, 80).mean(-1); hi = np.clip((255 - lum) / (255 - np.array(R["cor_texto_ref"]).mean()), 0, 1)
    hi[:(62 - Y0) * HR] = 0; hi[(77 - Y0) * HR:] = 0
    banda = np.zeros_like(hi, bool); banda[(63 - Y0) * HR:(75 - Y0) * HR] = True
    lab, n = label((hi >= R.get("limiar_componentes", 0.45)) & banda)
    comps = sorted([(np.where(lab == k)[1].mean(), k) for k in range(1, n + 1) if (lab == k).sum() >= HR * HR // 2])
    assert len(comps) == 17
    m = [binary_dilation(lab == k, iterations=3) & banda for _, k in comps]
    corpo = np.where((hi >= 0.5).sum(1) >= 0.15 * (hi >= 0.5).sum(1).max())[0]
    return hi, m, int(corpo.min()), int(corpo.max()), R


def nativo(g, ph):
    g = np.pad(g, ((0, 0), (ph, 0))); g = np.pad(g, ((0, (-g.shape[0]) % HR), (0, (-g.shape[1]) % HR)))
    return g.reshape(g.shape[0] // HR, HR, g.shape[1] // HR, HR).mean((1, 3))


def v_corrigido(hi, m, topo0, base0, f):
    """V completo da referência: x × f; altura do corpo → 10 linhas (contínuo); topo do corpo → linha 64; fase de maior simetria"""
    mv = m[10]; cols = np.where(mv.any(0))[0]; g = (hi * mv)[:, cols.min():cols.max() + 1]
    fy = (10 * HR) / (base0 - topo0 + 1)
    gz = cv2.resize(g, (int(round(g.shape[1] * f)), int(round(g.shape[0] * fy))), interpolation=cv2.INTER_AREA)
    out = np.zeros((g.shape[0], gz.shape[1]), np.float32); off = (64 - Y0) * HR - int(round(topo0 * fy))
    a, b = max(0, off), min(g.shape[0], off + gz.shape[0]); out[a:b] = gz[a - off:b - off]
    best = None
    for ph in range(HR):
        n = nativo(out, ph); s = float(np.corrcoef(n.ravel(), n[:, ::-1].ravel())[0, 1])
        if best is None or s > best[0]:
            best = (s, ph, n)
    # FASE VERTICAL: o topo das pernas na mesma posição sub-pixel do topo das letras aprovadas de topo reto (N, A, T, L, D, E):
    # alvo = média da cobertura máxima delas na linha 64; desloca o V para baixo de 0…15 sub-px até a linha 64 dele chegar ao alvo
    G = I.glifos(I.cobertura()); alvo = float(np.mean([G[c][0][64 - 62].max() for c in "NATLDE"]))
    melhor = None
    for dy in range(0, HR):
        o2 = np.zeros_like(out); o2[dy:] = out[:out.shape[0] - dy]
        n = nativo(o2, best[1])[62 - Y0:78 - Y0]; t = float(n[64 - 62].max())
        if melhor is None or abs(t - alvo) < melhor[0]:
            melhor = (abs(t - alvo), dy, n, t)
    global FASE_V
    FASE_V = dict(alvo_topo_linha64=round(alvo, 3), deslocamento_subpx=melhor[1], topo_V_linha64=round(melhor[3], 3), topo_antes=round(float(best[2][62 - Y0:78 - Y0][2].max()), 3))
    return melhor[2], best[1], round(best[0], 4), round(fy, 4)


def vaos_ref(hi, m, f):
    """vãos L–V e V–A na REFERÊNCIA, por linha do corpo (núcleo ≥ 0,5), após a escala horizontal f (px da textura)"""
    res = {}
    for nome, (i, j) in (("L-V", (9, 10)), ("V-A", (10, 11))):
        vs = []
        for r in range((64 - Y0) * HR, (74 - Y0) * HR, HR):
            a = np.where((hi * m[i])[r:r + HR].mean(0) >= 0.5)[0]; b = np.where((hi * m[j])[r:r + HR].mean(0) >= 0.5)[0]
            if len(a) and len(b):
                vs.append((b.min() - a.max() - 1) / HR * f)
        res[nome] = dict(min=round(min(vs), 2), medio=round(float(np.mean(vs)), 2))
    return res


def medir_par(A, B):
    """vão de núcleo mínimo por linha (≥ 0,5) e pontes (união > 0,5 entre os núcleos), como na auditoria das CG30x"""
    lin = []; pontes = 0; comp = 1 - (1 - A) * (1 - B)
    for y in range(A.shape[0]):
        ra, rb = np.where(A[y] > 0.5)[0], np.where(B[y] > 0.5)[0]
        if len(ra) and len(rb):
            lin.append(int(rb.min() - ra.max() - 1)); pontes += int((comp[y, ra.max() + 1:rb.min()] > 0.5).sum())
    return dict(min_por_linha=min(lin) if lin else None, medio=round(float(np.mean(lin)), 2) if lin else None, pontes=pontes,
                encostados=int(((A > 0.02) & (np.roll(B > 0.02, 1, 1) | np.roll(B > 0.02, -1, 1) | (B > 0.02))).sum()))


def camada_letra(g, xn, L=144):
    W = np.zeros((g.shape[0], L)); n0 = int(np.where((g[2:12] >= 0.5).any(0))[0].min()); x0 = xn - n0
    a, b = max(0, x0), min(L, x0 + g.shape[1]); W[:, a:b] = g[:, a - x0:b - x0]; return W


def main():
    hi, m, topo0, base0, R = captura(); f = R["altura"]["fator_uniforme"]
    cova = I.cobertura(); G = I.glifos(cova)
    Vold = np.load(SAI / "glifo_V_ref_mike.npy"); Mg = np.load(SAI / "glifo_M_ref_mike.npy")
    letras = R["composicao"]["letras"]

    def compor(Vg, xv=None):
        W = np.zeros((16, 144)); camadas = {}
        for i, (c, x) in enumerate(letras):
            g = Vg if c == "V" else (Mg if c == "M" else G[c][0]); xx = xv if (c == "V" and xv is not None) else x
            Lc = camada_letra(g, xx); camadas[i] = Lc; W = 1 - (1 - W) * (1 - Lc)
        return W, camadas
    # prova: recompor a candidata atual (V antigo) a partir das letras e posições gravadas
    W0, cam0 = compor(Vold)
    cand = np.array(Image.open(SAI / "D1_save_ICON0_DADOS_DE_SALVAMENTO_ref_mike_22nov.png").convert("RGB")).astype(float)
    jp1 = np.array(Image.open(I.PX / f"{I.JP['D1_save_ICON0']}.png").convert("RGB")).astype(float)
    def pintar(jp, W, cor):
        o = jp.copy(); o[I.Y0 + 1:I.Y1] = 255; tx = W > 0; o[I.Y0:I.Y1][tx] = (255 * (1 - W[..., None]) + cor * W[..., None])[tx]
        return np.clip(np.round(o), 0, 255).astype(np.uint8)
    prova = int((pintar(jp1, W0, I.COR_D1).astype(int) != cand.astype(int)).any(-1).sum())
    Vn, ph, sim, fy = v_corrigido(hi, m, topo0, base0, f)
    ref_v = vaos_ref(hi, m, f)
    iL = [i for i, (c, _) in enumerate(letras) if c == "L"][0]; iV = iL + 1; iA = iL + 2
    xv0 = letras[iV][1]; opcoes = []
    for xv in range(xv0 - 2, xv0 + 3):
        _, cam = compor(Vn, xv); lv = medir_par(cam[iL], cam[iV]); va = medir_par(cam[iV], cam[iA])
        desvio = abs(lv["medio"] - ref_v["L-V"]["medio"]) + abs(va["medio"] - ref_v["V-A"]["medio"])
        opcoes.append(dict(x=xv, LV=lv, VA=va, desvio=round(desvio, 2), ok=lv["pontes"] == 0 and va["pontes"] == 0 and lv["min_por_linha"] >= 1 and va["min_por_linha"] >= 1))
    boas = [o for o in opcoes if o["ok"]] or opcoes
    esc = min(boas, key=lambda o: o["desvio"])
    W1, cam1 = compor(Vn, esc["x"])
    _, camv = compor(Vold); antes = dict(LV=medir_par(camv[iL], camv[iV]), VA=medir_par(camv[iV], camv[iA]))
    Rv = dict(prova_recomposicao_candidata_atual_px_diferentes=prova, fase_vertical=FASE_V, fase_subpixel=ph, simetria_V=sim, fator_x=f, fator_y=fy,
              vaos_referencia_apos_escala=ref_v, vaos_antes=antes, opcoes_posicao=opcoes, posicao_escolhida=esc["x"], posicao_antiga=xv0,
              outras_letras_inalteradas_px=int(sum(int((cam1[i] != cam0[i]).any()) for i in cam1 if i != iV)))
    np.save(SAI / "glifo_V_corrigido.npy", Vn)
    for nome, base, cor in (("D1_save_ICON0_DADOS_DE_SALVAMENTO", "D1_save_ICON0", I.COR_D1), ("D2_save_ICON0_DADOS_DE_SALVAMENTO", "D2_save_ICON0", I.COR_D2)):
        jp = np.array(Image.open(I.PX / f"{I.JP[base]}.png").convert("RGB")).astype(float); o = pintar(jp, W1, cor)
        pth = SAI / f"{nome}_Vcorrigido_22nov.png"; Image.fromarray(o, "RGB").save(pth)
        old = np.array(Image.open(SAI / f"{nome}_ref_mike_22nov.png").convert("RGB")).astype(int); d = (o.astype(int) != old).any(-1); ys, xs = np.where(d)
        Rv[nome] = dict(arquivo=pth.name, md5=hashlib.md5(pth.read_bytes()).hexdigest(), px_diferentes_da_candidata_anterior=int(d.sum()),
                        colunas_alteradas=[int(xs.min()), int(xs.max())] if d.any() else None, fora_da_faixa_JP=int((o.astype(int) != jp.astype(int)).any(-1)[:I.Y0].sum() + (o.astype(int) != jp.astype(int)).any(-1)[I.Y1:].sum()))
    json.dump(Rv, open(SAI / "v_corrigido.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(Rv, ensure_ascii=False, indent=1, default=float))
    print("V corrigido (linhas 64–74):")
    for y in range(64 - 62, 75 - 62):
        print("  " + " ".join(f"{int(round(v * 9))}" if v > 0.04 else "." for v in Vn[y]))


if __name__ == "__main__":
    main()
