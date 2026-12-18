#!/usr/bin/env python3
"""ORN149 PODRE — A27 com o PÉ DO P refeito pelo pé do R do ROTTEN (EN) (pedido do Mike, 04/12). EXPERIMENTAL; nada formalizado.

Pedido: o terminal da haste do P não pode ser bico/cunha; deve ser arredondado com a mesma lógica do pé do R original do EN (terminal
lateral arredondado, curva suave, sem ponta, transição harmoniosa, espessura proporcional), sem virar bolinha. Só o pé do P muda; o resto
do lettering (desenho, tamanho, ângulo, posição, peso, espaçamento) e a posição da caveira do Paint (A27) ficam.

Análise (máscaras 8×; d = distância ao fundo da haste, em px):
  R do EN : cintura em d≈3,5–4 (2,62 px); alarga até 3,88 px em d≈1,5 (0,5 px para a esquerda, 0,74 para a direita); fundo em "U"
            (3,62 → 3,00 → 1,00 px nas últimas linhas). Sem canto vivo.
  P da J  : cintura também em d≈3,5–4 (3,75 px), letra da mesma altura (32,6 × 34,4 px); lado esquerdo reto (x 54,0); fundo cortado reto;
            degrau à direita terminando em canto vivo (+ retoque protegido do anexo 21, regPe) = a cunha.
Método: abaixo da cintura (d ≤ 4) as bordas do P passam a ser as do R, medidas linha a linha e levadas à haste do P pela razão das
cinturas (s = 3,75 / 2,62 = 1,43 na horizontal; vertical 1:1, porque a cintura está na mesma altura nas duas letras e as letras têm a
mesma altura): esq_P(d) = esq_P(4) + s·(esq_R(d) − esq_R(4)), idem dir. Contorno preenchido em subpixel e suavizado (σ = 1 px da grade 8×,
limiar 0,5, como no pé do anexo 21). O fundo do P fica na mesma linha (y 40,0 na J). Acima da cintura, a máscara é a da J, intocada.
Render: o da A27 (podre_lettering_J_anexo27_04dez: lettering (3, 1), caveira (1, −1) na cena, ponta do O). O retoque protegido do pé
antigo (regPe, anexo 21) deixa de ser protegido; ali e em volta, a base recebe o composto da cena (sem resto da cunha), e o pé novo sai
do compositor com o mesmo brilho e contorno vermelho das letras.
Saída: candidatas/d2/records/podre_lettering_J_A27_peP_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_A27_peP_04dez.py"""
import copy, hashlib, json, os, sys
from pathlib import Path
import cv2
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_anexo27_04dez as A  # noqa: E402
RFN = A.RFN; RF, DV = A.RF, A.DV; K = A.K; JD = A.JD; JP_ = A.JP_; ld = A.ld; move = A.move
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_A27_peP_04dez"))
A27 = RFN.REC / "podre_lettering_J_anexo27_04dez/A27/ORN149_ornament_J_A27.png"
SHA_A27 = "29b63e9027828af28eb848199edff02d8d2e0080cb2df8126dfea7821f2dc7c0"
V = A.VARIANTES["A27"]
CINTURA_PX, SIGMA8, XMAX_R, XMAX_P = 4, 1.0, 61, 62


def borda(m, xmax1, y):
    """bordas [esq, dir) do traço mais à esquerda na linha y da grade 8× (haste)"""
    r = np.nonzero(m[y, :int(xmax1 * K)])[0]; fim = r[0]
    for x in r[1:]:
        if x != fim + 1:
            break
        fim = x
    return int(r[0]), int(fim + 1)


def pe_do_R(P8, R8):
    ybR = int(np.nonzero(R8[:, :XMAX_R * K].any(1))[0].max()); ybP = int(np.nonzero(P8[:, :XMAX_P * K].any(1))[0].max()); DW = CINTURA_PX * K
    lRw, rRw = borda(R8, XMAX_R, ybR - DW); lPw, rPw = borda(P8, XMAX_P, ybP - DW); s = (rPw - lPw) / (rRw - lRw)
    esq, dir_ = [], []
    for i in range(DW + 1):
        lR, rR = borda(R8, XMAX_R, ybR - i)
        esq.append((lPw + s * (lR - lRw), ybP - i + 0.5)); dir_.append((rPw + s * (rR - rRw), ybP - i + 0.5))
    pol = np.zeros(P8.shape, np.uint8)
    cv2.fillPoly(pol, [np.round(np.array(dir_ + esq[::-1], np.float32) * 16).astype(np.int32)], 1, lineType=cv2.LINE_AA, shift=4)
    pol = ndi.gaussian_filter(pol.astype(np.float32), SIGMA8) >= 0.5
    zona = np.zeros_like(P8); zona[ybP - DW + 1:, :XMAX_P * K] = True
    novo = np.where(zona, pol, P8)
    perfil = {"R": [], "P_J": [], "P_novo": []}
    for i in range(0, DW + 1, 2):
        for nome, m, yb, xm in (("R", R8, ybR, XMAX_R), ("P_J", P8, ybP, XMAX_P), ("P_novo", novo, ybP, XMAX_P)):
            if m[yb - i, :xm * K].any():
                l, r = borda(m, xm, yb - i); perfil[nome].append(dict(d=i / K, esq=l / K, dir=r / K, largura=(r - l) / K))
    return novo, dict(escala_horizontal=round(s, 4), cintura_px=CINTURA_PX, cintura_R=(rRw - lRw) / K, cintura_P=(rPw - lPw) / K,
                      fundo_R_8x=ybR, fundo_P_8x=ybP, sigma_8x=SIGMA8, perfis=perfil, zona_linhas_8x=[ybP - DW + 1, ybP])


def main():
    assert RFN.sha(JP_) == A.SHA_J and RFN.sha(A27) == SHA_A27
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_); oA27 = ld(A27)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz"))
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    Pn, info_pe = pe_do_R(LJ["P"], RS.EN["R"]); LJp = dict(LJ, P=Pn)
    RSp = copy.copy(RS); RSp.regPe = np.zeros_like(RS.regPe)
    # base: no pé antigo (retoque regPe, posição da J) e em volta, o composto da cena (sem a cunha); o pé novo sai do compositor
    Lv = {k: move(m, V[0], V[1]) for k, m in LJp.items()}
    with RFN.Cena(V[2], V[3], pers, RS.Cc):
        comps, _, _ = RF.LE.com_vermelho(lambda: RF.A24.composicoes(LA, Lv)); velho = RF.RC.de_pm(comps["antes"]["x"])
    zpe = ndi.binary_dilation(RS.regPe, iterations=2) & ~pers & ~RS.Cc & ~RS.J
    bp = base.copy(); bp[zpe] = velho[zpe]
    OUT.mkdir(parents=True, exist_ok=False); d = OUT / "A27_peP"; d.mkdir()
    o, L, reg, cr, info_g = RFN.gera(V, LA, LJp, bp, RSp, cranH, pers, Jm)
    o, info_O = A.ponta_do_O(o, L, cr, V, Jm, cranH); info_g["ponta_do_O"] = info_O
    info_g["caveira"]["identica_a_J_transladada"] = bool((o[cr] == move(Jm, V[2], V[3])[cr]).all())
    assert len(np.unique(o.reshape(-1, 4), axis=0)) <= 256
    p = d / "ORN149_ornament_J_A27_peP.png"; RF.salva(p, o)
    m, sp, ct = RFN.medidas(o, L, V, RS, pers, cranH, cr, Jm, reg, Lp, op)
    # onde mudou em relação à A27 (deve ser só em volta do pé do P)
    difA = (o != oA27).any(-1); pe1 = move(ndi.binary_dilation((Pn ^ LJ["P"]).reshape(128, K, 128, K).any((1, 3)), iterations=3), V[0], V[1])
    zona_pe_total = pe1 | ndi.binary_dilation(RS.regPe, iterations=3) | move(ndi.binary_dilation(RS.regPe, iterations=3), V[0], V[1])
    cov = lambda q: q.reshape(128, K, 128, K).mean((1, 3)); Ps = L["P"]
    m.update(pe_do_P=dict(info_pe, cobertura_sobre_copia_EN_px2=round(float(cov(Ps)[RS.Cc].sum()), 3), cobertura_sobre_personagem_px2=round(float(cov(Ps)[pers].sum()), 3),
                          zona_base_recomposta_px=int(zpe.sum())),
             vs_A27=dict(px_diferentes=int(difA.sum()), px_diferentes_fora_da_zona_do_pe=int((difA & ~zona_pe_total).sum()),
                         onde_fora=np.argwhere(difA & ~zona_pe_total).tolist()))
    pq, cu = d / "SIMULACAO_pequeno_64x48_J_A27_peP_nao_e_derivado.png", d / "SIMULACAO_cutin_pegou_limpo_J_A27_peP_nao_e_derivado.png"
    RF.salva(pq, sp); RF.salva(cu, ct)
    np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
    np.savez_compressed(d / "P_pe_novo_8x_posicao_J.npz", P_novo=Pn, P_J=LJ["P"], R_EN=RS.EN["R"]); (d / "P_pe_novo_8x_posicao_J.npz").chmod(0o444)
    mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[difA] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_A27.png", mp)
    b = p.read_bytes()
    m.update(descricao="A27 (lettering 3 px abaixo e 1 px à direita; caveira 1 px abaixo e 1 px à esquerda) com o pé do P refeito pelo pé do R do EN",
             geracao=info_g, ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
             cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
             cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
             hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
    res = dict(descricao=__doc__.split("\n")[0], J_sha256=A.SHA_J, A27_sha256=SHA_A27, variante=m)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print("A27_peP", m["hashes"]["sha256"][:16], "vs A27", m["vs_A27"]["px_diferentes"], "fora do pé", m["vs_A27"]["px_diferentes_fora_da_zona_do_pe"],
          "P", m["P"], "pé", {k: v for k, v in m["pe_do_P"].items() if k in ("escala_horizontal", "cobertura_sobre_copia_EN_px2", "cobertura_sobre_personagem_px2")},
          "cav", m["caveira"], "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"}, "pal", m["paleta"], m["cor_transparente"],
          "pers/Cc/J", m["personagem_identica_a_J"], m["copia_EN_identica_a_J"], m["juncao_identica_a_J"], "cav=J", info_g["caveira"]["identica_a_J_transladada"],
          "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], flush=True)


if __name__ == "__main__":
    main()
