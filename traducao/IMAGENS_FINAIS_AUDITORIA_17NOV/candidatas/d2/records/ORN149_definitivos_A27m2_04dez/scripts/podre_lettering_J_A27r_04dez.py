#!/usr/bin/env python3
"""ORN149 PODRE — A27r: refino LOCALIZADO sobre a A27/A27_peP (pedido do Mike, 04/12). EXPERIMENTAL; nada formalizado.

Pedido (intervenção mínima): (1) O mais limpo e natural, sem mudar ângulo, tamanho, peso, posição e espaçamento, limpando o trecho afetado
pela caveira; (2) pé do P arredondado como o terminal do R do ROTTEN, sem bico/cunha, transição suave, resto do P preservado; (3) fundo
acima do P sem falhas (buracos, faixas escuras), natural e consistente com a J. Lettering (posição), caveira (posição do Paint), personagem,
mão e vórtice fora da área local: como estão.

O que se faz (posição = A27: lettering (3, 1), caveira (1, −1) na cena):
  1. O: o contorno EXTERNO (máscara 8×) aproxima-se da elipse ajustada a ele mesmo (média das distâncias com sinal: 60 % elipse,
     40 % original), a contraforma idem a 40 %; nível ajustado para manter EXATAMENTE a área (peso) de cada uma; suavização σ = 1 (grade 8×).
     Centro, eixos e ângulo são os da elipse ajustada ao próprio O → posição, tamanho e inclinação ficam. Sai a ponta que escorria
     sobre a caveira, o calombo do alto à esquerda e o afundamento à direita.
  2. Pé do P (só abaixo da cintura, 4 px do fundo; acima é a J): bordas retas da haste, alargamento suave e simétrico como no R
     (0,2 px à esquerda, 0,35 px à direita, máximo a 1,4 px do fundo, rampa em cosseno) e fundo arredondado em "U" (superelipse, expoente
     2,5, altura 1,4 px); fundo na mesma linha. Sem degrau, sem canto vivo, sem esporão.
     O retoque antigo do pé (regPe, anexo 21 — a cunha) deixa de ser protegido; ali a base recebe o composto da cena.
  3. Render: o mesmo da A27 (render da J). A ponta do O NÃO é mais copiada da J (ela foi retirada no desenho). Intervenção mínima:
     o render novo só é aceito na área local do O (até 3 px dos px cujo desenho mudou) e do pé do P (até 3 px do pé e do retoque antigo);
     fora dela os px são os da A27_peP, byte a byte (o render refaz a paleta e mexeria em px distantes). Se a união passar de 256 cores,
     as cores menos usadas que só existem na área local vão para a mais próxima.
  4. Faixa acima do P: o fundo que ficou à mostra quando o lettering desceu (reconstruído sob as letras antigas: buracos de alfa e faixas
     escuras soltas) recebe a própria J transladada (3, 1), que tem ali o brilho vermelho colado ao topo do P e as chamas do vórtice.
     Mistura pré-multiplicada com peso 1 até 2 px do P, caindo linearmente a 0 em 5 px; só acima do topo do P (até 2 linhas abaixo dele),
     fora da personagem, da cópia EN, da junção protegida e das outras letras. Cada px tocado vai para a cor mais próxima da paleta (sem
     cor nova). (Uma 1ª tentativa — touca de vermelho uniforme com o perfil de alfa da J — foi descartada: virava mancha e apagava o vórtice.)
Saída: candidatas/d2/records/podre_lettering_J_A27r_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27r_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi, optimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_anexo27_04dez as A  # noqa: E402
import podre_lettering_J_A27_peP_04dez as PP  # noqa: E402
RFN = A.RFN; RF, DV = A.RF, A.DV; K = A.K; JD = A.JD; JP_ = A.JP_; ld = A.ld; move = A.move
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27r_04dez"))
PEP = RFN.REC / "podre_lettering_J_A27_peP_04dez/A27_peP/ORN149_ornament_J_A27_peP.png"
SHA_PEP = "03e90f80208d0370273e5cf471eb25f9a2ed3517a3250fe7c0156f3157f4bf4c"
V = A.VARIANTES["A27"]
O_EXT, O_CONTRA = 0.6, 0.4
PE = dict(cintura_px=4, alarga_esq=0.2, alarga_dir=0.35, pico_px=1.4, raio_fundo_px=1.4, expoente=2.5)
FAIXA_PX = (2, 5)          # peso da J: 1 até 2 px do P, 0 a partir de 5 px


def sdf(m):
    return ndi.distance_transform_edt(m) - ndi.distance_transform_edt(~m)


def elipse_de(m):
    cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); el = cv2.fitEllipse(max(cs, key=len))
    E = np.zeros(m.shape, np.uint8); cv2.ellipse(E, el, 1, -1); return E.astype(bool), el


def aproxima(m, a):
    E, el = elipse_de(m); s = (1 - a) * sdf(m) + a * sdf(E); alvo = int(m.sum())
    lv = optimize.brentq(lambda t: float((s > t).sum() - alvo), -40, 40)
    return ndi.gaussian_filter((s > lv).astype(np.float32), 1.0) >= 0.5, el


def O_refinado(O):
    F = ndi.binary_fill_holes(O); C = F & ~O
    Fn, elF = aproxima(F, O_EXT); Cn, elC = aproxima(C, O_CONTRA)
    On = Fn & ~Cn
    info = dict(elipse_externa=dict(centro_px=[elF[0][0] / K, elF[0][1] / K], eixos_px=[elF[1][0] / K, elF[1][1] / K], angulo=elF[2]),
                area_externa_px2=[F.sum() / K ** 2, Fn.sum() / K ** 2], area_contraforma_px2=[C.sum() / K ** 2, Cn.sum() / K ** 2],
                area_traco_px2=[O.sum() / K ** 2, On.sum() / K ** 2], px8_mudados=int((On ^ O).sum()))
    _, elN = elipse_de(Fn); info["elipse_externa_depois"] = dict(centro_px=[elN[0][0] / K, elN[0][1] / K], eixos_px=[elN[1][0] / K, elN[1][1] / K], angulo=elN[2])
    return On, info


def pe_redondo(P8):
    yb = int(np.nonzero(P8[:, :PP.XMAX_P * K].any(1))[0].max()); DW = PE["cintura_px"] * K
    lw, rw = PP.borda(P8, PP.XMAX_P, yb - DW); PK, RB = PE["pico_px"] * K, PE["raio_fundo_px"] * K
    esq, dir_ = [], []
    for i in range(DW + 1):
        t = np.clip((DW - i) / (DW - PK), 0, 1); f = 0.5 - 0.5 * np.cos(np.pi * t)
        l, r = lw - PE["alarga_esq"] * K * f, rw + PE["alarga_dir"] * K * f
        if i < RB:
            u = (RB - i) / RB; g = (1 - u ** PE["expoente"]) ** (1 / PE["expoente"]); c = (l + r) / 2; h = (r - l) / 2 * g; l, r = c - h, c + h
        esq.append((l, yb - i + 0.5)); dir_.append((r, yb - i + 0.5))
    pol = np.zeros(P8.shape, np.uint8)
    cv2.fillPoly(pol, [np.round(np.array(dir_ + esq[::-1], np.float32) * 16).astype(np.int32)], 1, lineType=cv2.LINE_AA, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), 1.0) >= 0.5
    zona = np.zeros_like(P8); zona[yb - DW + 1:, :PP.XMAX_P * K] = True
    novo = np.where(zona, pol, P8); perfil = []
    for i in range(0, DW + 1, 2):
        if novo[yb - i, :PP.XMAX_P * K].any():
            l, r = PP.borda(novo, PP.XMAX_P, yb - i); perfil.append(dict(d=i / K, esq=l / K, dir=r / K, largura=(r - l) / K))
    return novo, dict(PE, fundo_8x=yb, perfil=perfil)


def faixa_J(o, L, RS, pers, Jm):
    P1 = L["P"].reshape(128, K, 128, K).mean((1, 3)); d = ndi.distance_transform_edt(L["P"] == 0).reshape(128, K, 128, K).mean((1, 3)) / K
    topo = int(np.nonzero(P1.max(1) > 0.5)[0].min()); D0, D1 = FAIXA_PX
    outras = ndi.binary_dilation(np.logical_or.reduce([L[k].reshape(128, K, 128, K).any((1, 3)) for k in "ODRE"]), iterations=1)
    zona = (d > 0) & (d < D1) & (np.arange(128)[:, None] <= topo + 2) & (np.arange(128)[:, None] >= V[0]) & ~pers & ~RS.Cc & ~RS.J & ~outras & (P1 < 0.5)
    w = np.where(zona, np.clip((D1 - d) / (D1 - D0), 0, 1), 0)[..., None]
    Jt = move(Jm, V[0], V[1]); pm = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
    alvo = pm(Jt.astype(float)) * w + pm(o.astype(float)) * (1 - w)
    pal = np.unique(o.reshape(-1, 4), axis=0).astype(float); pp = pm(pal); o2 = o.copy()
    for y, x in np.argwhere(zona):
        o2[y, x] = pal[int(np.argmin((np.abs(pp - alvo[y, x]) * (1, 1, 1, 1.5)).sum(1)))].astype(np.uint8)
    return o2, zona, dict(peso_J_px=list(FAIXA_PX), zona_px=int(zona.sum()), px_mudados=int((o2 != o).any(-1).sum()), topo_P=topo)


def main():
    assert RFN.sha(JP_) == A.SHA_J and RFN.sha(PEP) == SHA_PEP
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_); oPEP = ld(PEP); oA27 = ld(PP.A27)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz"))
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    On, info_O = O_refinado(LJ["O"]); Pn, info_P = pe_redondo(LJ["P"]); LJr = dict(LJ, O=On, P=Pn)
    RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    Lv = {k: move(m, V[0], V[1]) for k, m in LJr.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv)); velho = RF.RC.de_pm(comps["antes"]["x"])
    zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J
    bp = base.copy(); bp[zpe] = velho[zpe]
    OUT.mkdir(parents=True, exist_ok=False); d = OUT / "A27r"; d.mkdir()
    o_r, L, reg, cr, info_g = RFN.gera(V, LA, LJr, bp, RSp, cranH, pers, Jm)
    letras_d = {k: ndi.binary_dilation((LJr[k] ^ LJ[k]).reshape(128, K, 128, K).any((1, 3)), iterations=3) for k in "OP"}
    z_render = move(letras_d["O"] | letras_d["P"], V[0], V[1]) | ndi.binary_dilation(RS.regPe, iterations=3)
    o = np.where(z_render[..., None], o_r, oPEP); o, ajuste = RFN.JD_.cabe_na_paleta(o, z_render)
    info_g["render_restrito"] = dict(area_local_px=int(z_render.sum()), px_do_render_descartados_fora=int(((o_r != oPEP).any(-1) & ~z_render).sum()), ajuste_paleta=ajuste)
    o_sem_touca = o.copy()
    o, zfaixa, info_t = faixa_J(o, L, RS, pers, Jm)
    info_g["caveira"]["identica_a_J_transladada"] = bool((o[cr] == move(Jm, V[2], V[3])[cr]).all())
    assert len(np.unique(o.reshape(-1, 4), axis=0)) <= 256
    p = d / "ORN149_ornament_J_A27r.png"; RF.salva(p, o); RF.salva(d / "etapa_sem_faixa.png", o_sem_touca)
    m, sp, ct = RFN.medidas(o, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    cov = lambda q: q.reshape(128, K, 128, K).mean((1, 3))
    O1 = L["O"]; dcr = ndi.distance_transform_edt(~np.kron(cr, np.ones((K, K), bool))) / K
    zona_local = z_render | zfaixa
    difP = (o != oPEP).any(-1); difA = (o != oA27).any(-1)
    m.update(O_refino=dict(info_O, folga_a_caveira_px=round(float(dcr[O1].min()), 2)), pe_do_P=dict(info_P, cobertura_sobre_copia_EN_px2=round(float(cov(L["P"])[RS.Cc].sum()), 3)),
             faixa_acima_do_P=info_t, vs_A27_peP=dict(px_diferentes=int(difP.sum()), fora_da_area_local=int((difP & ~zona_local).sum()), onde_fora=np.argwhere(difP & ~zona_local).tolist()),
             vs_A27=dict(px_diferentes=int(difA.sum()), fora_da_area_local=int((difA & ~zona_local).sum())))
    pq, cu = d / "SIMULACAO_pequeno_64x48_J_A27r_nao_e_derivado.png", d / "SIMULACAO_cutin_pegou_limpo_J_A27r_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
    np.savez_compressed(d / "O_P_8x_posicao_J.npz", O_novo=On, O_J=LJ["O"], P_novo=Pn, P_J=LJ["P"], P_A27_peP=PP.pe_do_R(LJ["P"], RS.EN["R"])[0], R_EN=RS.EN["R"])
    (d / "O_P_8x_posicao_J.npz").chmod(0o444)
    for nome, ref_ in (("A27_peP", oPEP), ("A27", oA27)):
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != ref_).any(-1)] = (255, 170, 0, 255); RF.salva(d / f"px_alterados_vs_{nome}.png", mp)
    b = p.read_bytes()
    m.update(descricao="A27r: A27 (lettering 3↓ 1→; caveira 1↓ 1←) com O refinado, pé do P arredondado e faixa acima do P pela J",
             geracao=info_g, ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
    (OUT / "medidas.json").write_text(json.dumps(dict(descricao=__doc__.split("\n")[0], J_sha256=A.SHA_J, A27_peP_sha256=SHA_PEP, variante=m), ensure_ascii=False, indent=1, default=float),
                                      encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print("A27r", m["hashes"]["sha256"][:16], "vs peP", m["vs_A27_peP"]["px_diferentes"], "fora", m["vs_A27_peP"]["fora_da_area_local"], m["vs_A27_peP"]["onde_fora"][:12],
          "vs A27", m["vs_A27"], "O", {k: m["O_refino"][k] for k in ("area_traco_px2", "px8_mudados", "folga_a_caveira_px")},
          "faixa", info_t, "render", info_g["render_restrito"], "P", m["P"],
          "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"}, "pal", m["paleta"], m["cor_transparente"],
          "pers/Cc/J", m["personagem_identica_a_J"], m["copia_EN_identica_a_J"], m["juncao_identica_a_J"], "cav=J", info_g["caveira"]["identica_a_J_transladada"],
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], flush=True)


if __name__ == "__main__":
    main()
