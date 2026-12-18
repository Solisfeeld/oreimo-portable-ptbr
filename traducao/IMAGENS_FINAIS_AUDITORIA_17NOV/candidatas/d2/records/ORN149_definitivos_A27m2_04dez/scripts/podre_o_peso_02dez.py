#!/usr/bin/env python3
"""ORN149 PODRE — candidatas A e B (02/12, pedido do Mike), base = PT refinada (podre_borda_en_02dez/ORN149_ornament_borda_en.png; P, D, R, E,
escorrido removido, borda pelo ROTTEN — tudo preservado).
  A: só o O sobe 3 px (anexo 5 = referencias_mike/ORN149_ref_O_altura_anexo5_02dez.png: O em y 22–38 em vez de 25–41, mesma coluna; o
     ajuste fino medido no anexo é ~2,7 px para cima e ~0,3 px à direita — usado deslocamento inteiro de 3 px para cima e 1 px à direita, para
     não reamostrar o O; com 0 px na horizontal o topo do O encostava na barriga do P (as duas letras viravam uma peça só); com +1 a folga
     O–D fica 3,0 px, praticamente a da refinada, 2,8).
     O traço preto sob o O no anexo é anotação (não reproduzido). A imagem é decomposta por px em branco (c = min(G, B)/255, pré-mult.) +
     camada vermelha Q; o branco do O e a auréola dele (célula do O até 7 px) sobem juntos; onde o O antigo saiu (base da letra, topo antigo
     que vira miolo) Q = vermelho opaco vizinho do bloco do vórtice; a auréola nova nunca apaga a das outras letras (máximo do alfa).
  B: A + branco mais encorpado. O branco cresce PESO px para fora (dilatação a 4× com antisserrilhado, como em podre_contorno_02dez; miolos,
     concavidades (vãos do E etc.) e vãos entre letras protegidos; interior e pontos de desgaste intactos) e a camada vermelha é empurrada o mesmo PESO para fora ao longo da
     normal (o mesmo recuo da refinada, ao contrário), para a faixa vermelha visível continuar com a espessura do ROTTEN.
  Intactos: personagem, caveira, vórtice/fundo e transparência fora da vizinhança das letras.
P8 parcial: px alterados requantizados (paleta fixa = cores dos px inalterados; vagas refinadas). Pequeno e cut-in NÃO gerados.
Saída: candidatas/d2/records/podre_o_peso_02dez/{A,B}/ORN149_ornament_{A,B}.png + medidas.json
  build/venv/bin/python podre_o_peso_02dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_contorno_02dez as CT  # noqa: E402
import podre_borda_en_02dez as BE  # noqa: E402

IF = Path(__file__).resolve().parents[1]; C = IF / "candidatas/d2/records"; OUT = Path(os.environ.get("OREIMO_SAIDA_PREVIA", C / "podre_o_peso_02dez"))
BASE = C / "podre_borda_en_02dez/ORN149_ornament_borda_en.png"; DESLOC_O = (-3, 1); PESO = float(os.environ.get("OREIMO_PESO", "0.75")); S = 4
YY, XX = np.mgrid[0:128, 0:128]; ORD = "PODRE"; VERM = np.array([250., 0, 0, 255])


def regiao():
    z = np.zeros((128, 128), bool); z[0:70, 48:128] = True; z[42:68, 58:88] = False; return z


def decompoe(a, prot):
    P = BE.pm(a.astype(np.float64)); c = np.where(prot, 0, np.clip(np.minimum(P[..., 1], P[..., 2]) / 255, 0, 1))
    Q = np.where((c < 0.9)[..., None], (P - c[..., None] * 255) / np.maximum(1 - c[..., None], 1e-3), VERM)
    Q = np.clip(Q, 0, 255); Q[..., :3] = np.minimum(Q[..., :3], Q[..., 3:]); return c, Q


def letras(c):
    W = (c >= 0.5) & regiao(); lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1))
    ids = dict(zip(ORD, sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min())))
    _, ind = ndi.distance_transform_edt(lab == 0, return_indices=True); return lab, ids, lab[ind[0], ind[1]]


def preenche_vermelho(Q, fil, prot):
    ok = ~fil & ~prot & (Q[..., 3] >= 240) & (Q[..., 1] <= 12) & (Q[..., 0] >= 0.9 * Q[..., 3]); ws = ndi.gaussian_filter(ok.astype(float), 1.2); Q = Q.copy()
    for k in range(4):
        Q[..., k] = np.where(fil, ndi.gaussian_filter(Q[..., k] * ok, 1.2) / np.maximum(ws, 1e-6), Q[..., k])
    return Q


def move_o(c, Q, prot, longe):
    lab, ids, cel = letras(c); O = lab == ids["O"]; dO = ndi.distance_transform_edt(~O)
    peca = (cel == ids["O"]) & (dO <= 1.0) & (c > 0.02); zona = (cel == ids["O"]) & (dO <= 7) & ~prot & longe
    dy, dx = DESLOC_O; sh = lambda Z: np.roll(np.roll(Z, dy, 0), dx, 1)
    cO = np.where(peca, c, 0); c2 = np.where(peca, 0, c); c2 = np.maximum(c2, sh(cO))
    Q2 = preenche_vermelho(Q, peca & (c > 0.3), prot)                                  # onde o O antigo cobria: vermelho do bloco
    Qh = np.where((peca & (c > 0.3))[..., None], VERM, np.where(zona[..., None], Q, 0))      # sob o branco do O: vermelho pleno (como em toda letra)
    Qh = np.stack([sh(Qh[..., k]) for k in range(4)], -1); zn = sh(zona | peca) & ~prot
    verm = (Qh[..., 0] >= 0.9 * Qh[..., 3]) & (Qh[..., 1] <= 0.1 * Qh[..., 3] + 2); usa = zn & longe & verm & (Qh[..., 3] > Q2[..., 3]); Q2 = np.where(usa[..., None], Qh, Q2)
    return c2, Q2, (ndi.binary_dilation(zona | zn | peca | sh(peca), iterations=1))


def engrossa(c, Q, prot, sel=None):
    """branco + PESO px para fora (miolos/vãos protegidos); Q empurrado PESO px para fora ao longo da normal.
    sel (opcional, ex. "POR"): só as células dessas letras crescem (as demais ficam como estão); sem sel = todas (candidata B)"""
    lab, ids, cel = letras(c); W = (c >= 0.5) & regiao(); Z = regiao() & ~prot
    so = np.isin(cel, [ids[k] for k in sel]) if sel else np.ones((128, 128), bool); Z = Z & so
    up = lambda m: cv2.resize(m.astype(np.float32), (128 * S, 128 * S), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    upn = lambda m: np.kron(m, np.ones((S, S))).astype(bool)
    furos = np.zeros((128, 128), bool); cheio = np.zeros((128, 128), bool); dls = []
    for i in ids.values():
        m = lab == i; f = ndi.binary_fill_holes(m); furos |= f & ~m; cheio |= f; dls.append(ndi.distance_transform_edt(~upn(m)) / S)
        yy0, xx0 = np.mgrid[-2:3, -2:3]; conc = ndi.binary_closing(np.pad(m, 3), structure=(xx0 ** 2 + yy0 ** 2) <= 5)[3:-3, 3:-3] & ~f
        furos |= conc                                                                     # concavidades (vãos do E, pernas do R): protegidas
    dls = np.sort(np.stack(dls), 0); ws = up(np.where(Z, c, 0))
    r = int(round(PESO * S)); yy, xx = np.mgrid[-r:r + 1, -r:r + 1]; wd = ndi.grey_dilation(ws, footprint=(xx ** 2 + yy ** 2) <= r * r)
    pv = np.clip((PESO + 1.0 + 0.5 - dls[1]) / 1.0, 0, 1); pf = np.clip(ndi.gaussian_filter(upn(furos).astype(float), S * 0.4) * 2, 0, 1)
    interior = ndi.gaussian_filter(upn(ndi.binary_erosion(cheio, iterations=1) & ~ndi.binary_dilation(furos, iterations=1)).astype(float), S * 0.4)
    peso = ndi.gaussian_filter(upn(Z).astype(float), S * 0.5) * (1 - np.maximum.reduce([pv, pf, np.clip(interior * 1.5, 0, 1)]))
    novo = ws + (np.maximum(wd, ws) - ws) * peso
    cn = np.array(Image.fromarray((novo * 255).clip(0, 255).astype(np.uint8)).resize((128, 128), Image.BOX)).astype(float) / 255
    cn = np.where(Z, np.maximum(c, cn), c)
    # camada vermelha para fora (fonte = px mais perto da letra), plena até 6 px, some aos 9 px
    dL = ndi.distance_transform_edt(~W); ds = ndi.gaussian_filter(dL, 1.0); gy, gx = np.gradient(ds); nn = np.hypot(gx, gy) + 1e-6
    shv = PESO * np.clip((9.0 - dL) / 3.0, 0, 1); mx = (XX - gx / nn * shv).astype(np.float32); my = (YY - gy / nn * shv).astype(np.float32)
    rm = lambda Zz: cv2.remap(Zz.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Qs = np.dstack([rm(Q[..., k]) for k in range(4)]); ruim = rm(ndi.binary_dilation(prot, iterations=1).astype(np.float32)) > 0.01
    verm = lambda Zz: (Zz[..., 0] >= 0.55 * Zz[..., 3]) & (Zz[..., 1] <= 0.25 * Zz[..., 3] + 2)
    alvo = (dL > 0) & (dL <= 9) & ~prot & ~furos & ~ruim & verm(Q) & verm(Qs) & regiao() & so
    Q2 = np.where((alvo & (Qs[..., 3] > Q[..., 3]))[..., None], Qs, Q)                  # só cresce (o vermelho anda para fora)
    return cn, Q2, ndi.binary_dilation(alvo | (cn != c), iterations=1)


def quantiza(bruto, base8, longe):
    """a paleta da refinada está cheia (256 cores, todas em px inalterados). Requantizados: px alterados + px da região das letras (longe da
    caveira e da personagem); paleta fixa = cores de TODOS os demais px (intocados); vagas refinadas sobre os requantizados — px requantizados
    cuja cor está nas fixas ficam iguais"""
    reg = ndi.binary_dilation(regiao(), iterations=2); mud = (bruto != base8).any(-1); alvo = (reg & longe) | mud
    fixas = np.unique(base8[~alvo].reshape(-1, 4), axis=0)
    q, err = PR.refina(fixas, bruto[alvo], 256 - len(fixas)); o = base8.copy(); o[alvo] = q
    tc = np.unique(base8[base8[..., 3] == 0], axis=0); assert len(tc) == 1; o[o[..., 3] == 0] = tc[0]; return o, err


def folgas(c):
    lab, ids, _ = letras(c); m = {k: lab == ids[k] for k in ORD}; d = lambda a, b: round(float(ndi.distance_transform_edt(~m[a])[m[b]].min()), 2)
    caixa = lambda k: [int(np.where(m[k].any(0))[0].min()), int(np.where(m[k].any(0))[0].max()), int(np.where(m[k].any(1))[0].min()), int(np.where(m[k].any(1))[0].max())]
    return dict(P_O=d("P", "O"), O_D=d("O", "D"), D_R=d("D", "R"), R_E=d("R", "E"), O_caveira=None, caixas={k: caixa(k) for k in ORD})


def main():
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); fundo, info = RC.fundo_limpo(jp, en)
    fundo = fundo.astype(np.float32); base = RC.ler(BASE); b8 = base.astype(np.uint8)
    prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
    c, Q = decompoe(base, prot)
    longe = ~ndi.binary_dilation(info["caveira"], iterations=3) & ~ndi.binary_dilation(info["personagem"], iterations=2)
    cA, QA, zA = move_o(c, Q, prot, longe)
    cB, QB, zB = engrossa(cA, QA, prot)
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); res = dict(base=str(BASE.relative_to(IF)), base_sha256=hashlib.sha256(BASE.read_bytes()).hexdigest(),
                                                                             deslocamento_O_px=DESLOC_O, peso_B_px=PESO)
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    res["EN"] = dict(aneis_sobre_escuro=BE.aneis_escuro(en, cw_en, fundo, info), traco=CT.medidas(en, enreg)["traco"], branco_px=CT.medidas(en, enreg)["branco_px"])
    res["refinada"] = dict(aneis_sobre_escuro=BE.aneis_escuro(base, c, fundo, info), traco=CT.medidas(b8, CT.regiao())["traco"],
                           branco_px=CT.medidas(b8, CT.regiao())["branco_px"], contraformas=CT.medidas(b8, CT.regiao())["contraformas"], folgas=folgas(c))
    for nome, (cc, QQ, zz) in {"A": (cA, QA, zA), "B": (cB, QB, zA | zB)}.items():
        out = cc[..., None] * 255 + (1 - cc[..., None]) * QQ
        bruto = np.where((zz & ~prot & longe)[..., None], RC.de_pm(out), b8); o, err = quantiza(bruto, b8, longe); d = OUT / nome; d.mkdir()
        p = d / f"ORN149_ornament_{nome}.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
        dif = (vis(o) != vis(b8)).any(-1); m = CT.medidas(o, CT.regiao())
        res[nome] = dict(aneis_sobre_escuro=BE.aneis_escuro(o, cc, fundo, info), traco=m["traco"], branco_px=m["branco_px"], contraformas=m["contraformas"],
                         folgas=folgas(cc), px_alterados=int(dif.sum()), px_alterados_fora_da_regiao_das_letras=int((dif & ~regiao()).sum()),
                         personagem_intacta=bool((vis(o)[info["personagem"]] == vis(b8)[info["personagem"]]).all()),
                         caveira_intacta=bool((o[info["caveira"]] == b8[info["caveira"]]).all()),
                         transparentes=int((o[..., 3] == 0).sum()), cores=int(len(np.unique(o.reshape(-1, 4), axis=0))),
                         erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)), ciclo_gim=BE.ciclo_gim(p))
    res["refinada"]["transparentes"] = int((b8[..., 3] == 0).sum())
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
