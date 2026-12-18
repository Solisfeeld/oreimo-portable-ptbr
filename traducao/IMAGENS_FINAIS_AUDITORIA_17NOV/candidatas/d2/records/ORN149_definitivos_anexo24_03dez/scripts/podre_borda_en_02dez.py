#!/usr/bin/env python3
"""ORN149 PODRE — PT REFINADA (02/12, pedido do Mike): base = PT aprovada em 18/11 (candidatas/d2/records/ORN149_ornament.png, a "primeira
proposta" escolhida); desenho, inclinação, proporções, posição e espaçamento das letras INTACTOS. Só duas mudanças:
  1. Escorrido do P removido (filete sob a barriga, x 60–66, linhas 27–34): o filete vira o vermelho opaco vizinho do bloco do vórtice; a linha 27
     recebe o antisserrilhado da borda vizinha (x 59), como o resto da barriga.
  2. Borda vermelha do lettering pela referência do ROTTEN (EN): a 18/11 é decomposta por px em branco (cobertura c = G/255, pré-mult.) + camada
     vermelha Q; só Q muda, o branco (inclusive o antisserrilhado e os pontos de desgaste) fica igual. A auréola de 18/11 é RECUADA 1,5 px em
     direção às letras ao longo da normal (fonte = px mais afastado da letra; recuo pleno até 6 px, some aos 9 px), o que mantém a forma
     irregular da própria auréola; piso = perfil mediano do ROTTEN (nenhum px fica abaixo do contorno do EN, nenhum acima da 18/11).
     Medida nos anéis sobre fundo escuro (onde a borda aparece): EN 0,88/0,39/0,15; 18/11 0,96/0,86/0,49; refinada ≈ EN.
     Cor: a auréola da 18/11 é (250, 0, 0), a do EN (243, 0, 0) — mesma cor (Δ 7/255, imperceptível); mantida a da 18/11 para não criar emenda
     com o bloco do vórtice (248–250).
  Intactos: contraformas (P/O/D/R), personagem, caveira, bloco vermelho do vórtice (alfa ≈ 255 não muda), tudo a mais de 9 px das letras.
  Descartados (scratchpad): auréola sintética sobre o fundo limpo do JP (fundo da 18/11 não está alinhado ao do JP: emenda); registro afim do
  fundo (buraco escuro sob o P, px ciano); erosão do alfa (espalhava falhas do vórtice perto da mão).
P8 parcial: px alterados requantizados (paleta fixa = cores dos px inalterados; vagas refinadas). Pequeno e cut-in NÃO gerados (pedido).
Saída: candidatas/d2/records/podre_borda_en_02dez/ORN149_ornament_borda_en.png + medidas.json
  build/venv/bin/python podre_borda_en_02dez.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_reconstrucao_02dez as RC  # noqa: E402
import podre_composicao_02dez as PC  # noqa: E402
import podre_referencia_mike_02dez as PR  # noqa: E402
import podre_contorno_02dez as CT  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import sobrepor_manifesto as SM  # noqa: E402

IF = Path(__file__).resolve().parents[1]; OUT = IF / "candidatas/d2/records/podre_borda_en_02dez"; BASE = IF / "candidatas/d2/records/ORN149_ornament.png"
SHA_BASE = "eee3b64bd946ea330316c417b3a45d6f8c4b10e108cf0794887ebdc46eefca1b"
RECUO, D_IN, D_OUT, LIM_LETRA = 1.5, 6.0, 9.0, 0.15
YY, XX = np.mgrid[0:128, 0:128]; ORD = "PODRE"


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def camadas(ap, b):
    A = ap[..., 3] / 255; reg = np.zeros((128, 128), bool); reg[0:70, 48:128] = True; reg[42:68, 58:88] = False
    c18 = (np.clip(np.minimum(ap[..., 1], ap[..., 2]) / 255 * A, 0, 1) * reg).astype(np.float32)
    W = c18 >= 0.5; lab, n = ndi.label(W, np.ones((3, 3))); sz = ndi.sum(W, lab, range(1, n + 1))
    ids = dict(zip(ORD, sorted([i + 1 for i in range(n) if sz[i] >= 25], key=lambda i: np.where(lab == i)[1].min())))
    _, ind = ndi.distance_transform_edt(lab == 0, return_indices=True); cel = lab[ind[0], ind[1]]
    esc = (XX >= 60) & (XX <= 66) & (YY >= 27) & (YY <= 34) & (cel == ids["P"])
    letraP = lab == ids["P"]; dl = ndi.distance_transform_edt(~letraP)
    cP = np.where((cel == ids["P"]) & (dl <= 1.0), c18, 0).astype(np.float32); cP[esc] = 0; cP[27, 60:67] = np.minimum(c18[27, 60:67], c18[27, 59])
    c_novo = np.where(cel == ids["P"], cP, c18)
    return c18, c_novo, esc, ids


def piso_en(en, fundo, c_novo):
    rt = PC.Rotten(en, fundo); D0 = rt.D.copy()
    rt.D = np.concatenate([[0.0], np.maximum(D0[1:] * 0.75 - 0.15, 1e-3) + np.arange(1, len(D0)) * 1e-4])   # anéis = os do ROTTEN (calibrado)
    U = np.kron(c_novo.astype(np.float32), np.ones((PC.S, PC.S), np.float32))
    piso, _, _ = PC.aureola(rt, U, 7); return PC.reduz(np.where(U >= 0.5, 1.0, piso))


def refina(ap, en, fundo, info):
    a = ap.astype(np.float64); P = pm(a); c18, cn, esc, _ = camadas(ap, fundo[..., 3] / 255)
    prot = info["personagem"] | ndi.binary_dilation(info["caveira"], iterations=1)
    # decomposição: P = c·branco + (1 − c)·Q   (Q = camada vermelha; c pela menor das componentes G/B pré-mult.)
    c = np.where(prot, 0, np.clip(np.minimum(P[..., 1], P[..., 2]) / 255, 0, 1))
    Q = np.where((c < 0.9)[..., None], (P - c[..., None] * 255) / np.maximum(1 - c[..., None], 1e-3), np.array([250., 0, 0, 255]))
    Q = np.clip(Q, 0, 255); Q[..., :3] = np.minimum(Q[..., :3], Q[..., 3:])
    # 1) escorrido: Q = vermelho opaco vizinho; branco = P sem escorrido
    fil = (ndi.binary_dilation(esc & (c18 > 0.02), iterations=1) & (cn < 0.02) & ~(c18 > 0.02)) | esc | ((YY == 27) & (XX >= 60) & (XX <= 66))
    ok = ~fil & ~prot & (c < 0.05) & (Q[..., 3] >= 240) & (Q[..., 1] <= 12); ws = ndi.gaussian_filter(ok.astype(float), 1.2)
    for k in range(4):
        Q[..., k] = np.where(fil, ndi.gaussian_filter(Q[..., k] * ok, 1.2) / np.maximum(ws, 1e-6), Q[..., k])
    c = np.where(fil, cn, c)
    # 2) recuo da auréola ao longo da normal
    letra = cn >= 0.5; dL = ndi.distance_transform_edt(~letra); furos = ndi.binary_fill_holes(letra) & ~letra
    ds = ndi.gaussian_filter(dL, 1.0); gy, gx = np.gradient(ds); nn = np.hypot(gx, gy) + 1e-6
    sh = RECUO * np.clip((D_OUT - dL) / (D_OUT - D_IN), 0, 1); mx = (XX + gx / nn * sh).astype(np.float32); my = (YY + gy / nn * sh).astype(np.float32)
    rm = lambda Z: cv2.remap(Z.astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Qs = np.dstack([rm(Q[..., k]) for k in range(4)]); fonte_ruim = rm(ndi.binary_dilation(prot, iterations=1).astype(np.float32)) > 0.01
    verm = lambda Z: (Z[..., 0] >= 0.55 * Z[..., 3]) & (Z[..., 1] <= 0.25 * Z[..., 3] + 2)
    alvo = (dL <= D_OUT) & (cn <= LIM_LETRA) & ~prot & ~furos & ~fonte_ruim & verm(Q) & verm(Qs)
    fl = piso_en(en, fundo, cn); Aq = Q[..., 3] / 255; As = Qs[..., 3] / 255
    An = np.where(alvo, np.minimum(Aq, np.maximum(As, fl)), Aq)
    cor = np.where(Qs[..., 3:] > 0, Qs[..., :3] / np.maximum(Qs[..., 3:], 1e-6), 0); cor0 = np.where(Q[..., 3:] > 0, Q[..., :3] / np.maximum(Q[..., 3:], 1e-6), 0)
    cor = np.where((Qs[..., 3:] < 1e-3) | ~alvo[..., None], cor0, cor)
    Qn = np.concatenate([cor * An[..., None] * 255, An[..., None] * 255], -1)
    out = c[..., None] * 255 + (1 - c[..., None]) * Qn
    mud = alvo | fil
    return np.where(mud[..., None], RC.de_pm(out), ap.astype(np.uint8)), dict(c18=c18, cn=cn, fil=fil, alvo=alvo, prot=prot)


def aneis_escuro(img, c, fundo, info):
    a = img.astype(float); W = c >= 0.5; d = ndi.distance_transform_edt(~W); blo = ndi.binary_dilation(fundo[..., 3] / 255 >= 0.35, iterations=2)
    ok = ~blo & ~W & ~info["personagem"] & ~ndi.binary_dilation(info["caveira"], iterations=2) & (YY < 72) & (XX >= 48) & ~ndi.binary_fill_holes(W)
    return [round(float((a[..., 3] / 255)[ok & (d > i - .5) & (d <= i + .5)].mean()), 2) for i in range(1, 6)]


def ciclo_gim(p):
    fo = SM.folhas((IF.parents[1] / "build/extraido/disco2_jp/RES.DAT").read_bytes())
    g, aviso = SM.encode_to_gim(p.read_bytes(), SM.peek_format(SM.bruto(fo["image_ornament/ORN149.gim"]))); d = np.asarray(SM.gim_rgba(g))
    o = np.array(Image.open(p).convert("RGBA")); vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
    return dict(aviso=aviso or None, identico=bool((vis(d) == vis(o)).all()), formato=str(SM.peek_format(SM.bruto(fo["image_ornament/ORN149.gim"]))))


def main():
    import hashlib
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE, "base 18/11 mudou"
    OUT.mkdir(exist_ok=False)
    jp = RC.ler(RC.B / "jp/image_ornament__ORN149.gim.png"); en = RC.ler(RC.B / "en/image_ornament__ORN149.gim.png"); fundo, info = RC.fundo_limpo(jp, en)
    fundo = fundo.astype(np.float32); ap = RC.ler(BASE); ap8 = ap.astype(np.uint8)
    bruto, dbg = refina(ap, en, fundo, info)
    mud = (bruto != ap8).any(-1); fixas = np.unique(ap8[~mud].reshape(-1, 4), axis=0)
    q, err = PR.refina(fixas, bruto[mud], 256 - len(fixas)); o = ap8.copy(); o[mud] = q; tc = np.unique(ap8[ap8[..., 3] == 0], axis=0); assert len(tc) == 1; o[o[..., 3] == 0] = tc[0]
    p = OUT / "ORN149_ornament_borda_en.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    enreg = np.zeros((128, 128), bool); enreg[0:72, 55:128] = True; enreg[42:70, 58:90] = False
    cw_en = np.clip(np.minimum(en[..., 1], en[..., 2]) / 255 * en[..., 3] / 255, 0, 1) * enreg
    vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int)); dif = (vis(o) != vis(ap8)).any(-1)
    dL = ndi.distance_transform_edt(~(dbg["cn"] >= 0.5)); letra = dbg["cn"] >= 0.5
    branco = lambda x, m: np.clip(np.minimum(x[..., 1], x[..., 2]).astype(float) / 255 * x[..., 3] / 255, 0, 1)[m]
    res = dict(base=str(BASE.relative_to(IF)), base_sha256=SHA_BASE, recuo_px=RECUO, faixa_px=[D_IN, D_OUT],
               aneis_sobre_escuro=dict(EN=aneis_escuro(en, cw_en, fundo, info), PT_18_11=aneis_escuro(ap, dbg["c18"], fundo, info), refinada=aneis_escuro(o, dbg["cn"], fundo, info)),
               aureola_distancia_ao_escuro_p10_p25_p50_p75=dict(EN=CT.medidas(en, enreg)["aureola_p10_p25_p50_p75"], PT_18_11=CT.medidas(ap8, CT.regiao())["aureola_p10_p25_p50_p75"],
                                                                 refinada=CT.medidas(o, CT.regiao())["aureola_p10_p25_p50_p75"]),
               traco=dict(EN=CT.medidas(en, enreg)["traco"], PT_18_11=CT.medidas(ap8, CT.regiao())["traco"], refinada=CT.medidas(o, CT.regiao())["traco"]),
               contraformas=dict(PT_18_11=CT.medidas(ap8, CT.regiao())["contraformas"], refinada=CT.medidas(o, CT.regiao())["contraformas"]),
               escorrido_px=int(dbg["fil"].sum()), px_alterados=int(dif.sum()), px_alterados_alem_de_9px=int((dif & (dL > D_OUT)).sum()),
               branco_das_letras_fora_do_escorrido_max_dif=round(float(np.abs(branco(o.astype(float), letra & ~dbg["fil"]) - branco(ap, letra & ~dbg["fil"])).max()), 3),
               personagem_intacta=bool((vis(o)[info["personagem"]] == vis(ap8)[info["personagem"]]).all()),
               caveira_intacta=bool((o[info["caveira"]] == ap8[info["caveira"]]).all()),
               transparentes=dict(PT_18_11=int((ap8[..., 3] == 0).sum()), refinada=int((o[..., 3] == 0).sum())),
               cores=int(len(np.unique(o.reshape(-1, 4), axis=0))), erro_p8=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1)),
               ciclo_gim=ciclo_gim(p))
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
