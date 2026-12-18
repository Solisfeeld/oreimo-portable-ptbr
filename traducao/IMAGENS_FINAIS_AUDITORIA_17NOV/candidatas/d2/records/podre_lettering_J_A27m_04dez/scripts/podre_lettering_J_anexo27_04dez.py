#!/usr/bin/env python3
"""ORN149 PODRE — J reposicionada pela referência do Mike (anexo 27, ajuste no Paint, 04/12). EXPERIMENTAL; nada formalizado.

Pedido: a imagem anexada é a referência exata. Partir da J sem mudar o lettering (desenho, ângulo, tamanho, peso, espaçamento); descer o
PODRE e a caveira como no anexo; P limpo, com junção bonita com a cabeça/cabelo e borda vermelha contínua; caveira mais bem posicionada.

Medida da referência (referencias_mike/ORN149_ref_J_posicao_anexo27_04dez.png, sha256 582bc256…; ícone a 3× exato, origem (8, 7) na
captura; alinhado pela personagem):
  lettering: 2,90 px para baixo e 0,94 px para a direita, escala 1,00 (as 5 letras com o mesmo deslocamento) → (3, 1) inteiros;
  caveira:   0,97 px para baixo e 1,4 px para a esquerda, escala 1,00 → (1, −1) é a posição inteira mais próxima (erro 14,7 × 18,6 de (1, −2)).
Geração: a mesma de podre_lettering_J_refino_04dez.gera (lettering transladado; caveira movida na cena do compositor; render da J) e
um único acabamento: a ponta do O fica a 1,6 px da caveira, dentro da faixa que o compositor reserva em volta dela; ali (fundo vermelho
uniforme igual na origem e no destino, fora da caveira e de seu 1 px) os px vêm da J transladada (3, 1), para o O ficar idêntico ao da J.
Variantes: A27 = (3, 1 | 1, −1), a da referência; A27b = (3, 1 | 1, −2), a caveira 1 px mais à esquerda (alternativa).
Saída: candidatas/d2/records/podre_lettering_J_anexo27_04dez/  (exige a pasta ausente; OREIMO_SAIDA=<pasta> para ensaio)
  build/venv/bin/python podre_lettering_J_anexo27_04dez.py"""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_lettering_J_refino_04dez as RFN  # noqa: E402
RF, DV = RFN.RF, RFN.DV; K = RFN.K; JD = RFN.JD; JP_ = RFN.JP_; SHA_J = RFN.SHA_J; ld = RFN.ld; move = RFN.move
OUT = Path(os.environ.get("OREIMO_SAIDA", RFN.REC / "podre_lettering_J_anexo27_04dez"))
REF = RF.IF / "referencias_mike/ORN149_ref_J_posicao_anexo27_04dez.png"
SHA_REF = "582bc256c1408d5920fb57d9a249e60f79067afd1e14569d09dd8460d5680297"
VARIANTES = {"A27": (3, 1, 1, -1), "A27b": (3, 1, 1, -2)}
DESCR = {"A27": "posição da referência: lettering 3 px abaixo e 1 px à direita; caveira 1 px abaixo e 1 px à esquerda",
         "A27b": "alternativa: lettering como A27; caveira 1 px abaixo e 2 px à esquerda"}


def ponta_do_O(o, L, cr, v, Jm, cranH):
    dy, dx = v[0], v[1]
    O1 = L["O"].reshape(128, K, 128, K).any((1, 3)); S1 = ndi.binary_dilation(cr, np.ones((3, 3)))
    _, _, bgD, _, _ = RF.LE.com_vermelho(lambda: RF.A24.EP.letras_e_compor()); bgD = np.asarray(bgD, float)
    S0 = ndi.binary_dilation(cranH, np.ones((3, 3)))
    fonte_ok = ~move(S0, dy, dx)                                     # a origem (na J) não é caveira
    mesmo = (np.abs(move(bgD, dy, dx) - bgD).max(-1) < 1e-6) | S0    # fundo igual na origem e no destino (o S0 já é vermelho na cena nova)
    z = ndi.binary_dilation(O1, iterations=2) & ndi.binary_dilation(cr, iterations=4) & ~S1 & fonte_ok & mesmo
    Jt = move(Jm, dy, dx); o2 = o.copy(); o2[z] = Jt[z]; o2, ajuste = RFN.JD_.cabe_na_paleta(o2, z)
    return o2, dict(px_na_zona=int(z.sum()), px_trocados=int((o2 != o).any(-1).sum()), zona=np.argwhere(z).tolist(), ajuste_paleta=ajuste)


def main():
    assert RFN.sha(JP_) == SHA_J and RFN.sha(REF) == SHA_REF
    RS = RF.Restricoes(); base = RF.ld(RF.BASE); Jm = ld(JP_)
    z25 = np.load(RF.L25); LA = {k: z25[f"novo_{k}"] for k in "PODRE"}
    LJ = dict(np.load(JD / "camadas/J_letras_8x.npz"))
    _, _, _, _, _, pers, cranH, _ = RF.LC.fundo_e_mascaras()
    cam = np.load(DV.CAMADA); Lp, op = cam["L"], cam["op"]
    o0, _, reg0, _, _ = RFN.gera((0, 0, 0, 0), LA, LJ, base, RS, cranH, pers, Jm); assert (o0 == Jm).all(), "controle: J não reproduzida"
    OUT.mkdir(parents=True, exist_ok=False)
    res = dict(descricao=__doc__.split("\n")[0], J_sha256=SHA_J, referencia=dict(arquivo=str(REF.relative_to(RF.IF)), sha256=SHA_REF),
               medida_da_referencia=dict(lettering_px=dict(dy=2.90, dx=0.94, escala=1.00), caveira_px=dict(dy=0.97, dx=-1.4, escala=1.00)),
               controle_deslocamento_nulo_reproduz_J_byte_a_byte=True, variantes={})
    mJ, _, _ = RFN.medidas(Jm, LJ, (0, 0, 0, 0), RS, pers, cranH, cranH, Jm, reg0, Lp, op); res["J"] = mJ
    for n, v in VARIANTES.items():
        d = OUT / n; d.mkdir()
        o, L, reg, cr, info_g = RFN.gera(v, LA, LJ, base, RS, cranH, pers, Jm)
        o, info_O = ponta_do_O(o, L, cr, v, Jm, cranH); info_g["ponta_do_O"] = info_O
        info_g["caveira"]["identica_a_J_transladada"] = bool((o[cr] == move(Jm, v[2], v[3])[cr]).all())
        assert len(np.unique(o.reshape(-1, 4), axis=0)) <= 256
        p = d / f"ORN149_ornament_J_{n}.png"; RF.salva(p, o)
        m, sp, ct = RFN.medidas(o, L, v, RS, pers, cranH, cr, Jm, reg, Lp, op)
        O1 = L["O"].reshape(128, K, 128, K).any((1, 3)); S1 = ndi.binary_dilation(cr, np.ones((3, 3))); dJ = np.abs(o.astype(int) - move(Jm, v[0], v[1]).astype(int)).max(-1)
        zO = {r: ndi.binary_dilation(O1, iterations=1) & ndi.binary_dilation(cr, iterations=r) & ~S1 for r in (4, 6)}
        m["O_perto_da_caveira_vs_J_transladada"] = dict(ate_4px_dif_max=int(dJ[zO[4]].max()), ate_6px_dif_max=int(dJ[zO[6]].max()),
                                                        nota="até 4 px = faixa reservada pelo compositor (px da J); além = render da J (variação de paleta)")
        pq, cu = d / f"SIMULACAO_pequeno_64x48_J_{n}_nao_e_derivado.png", d / f"SIMULACAO_cutin_pegou_limpo_J_{n}_nao_e_derivado.png"
        RF.salva(pq, sp); RF.salva(cu, ct)
        np.savez_compressed(d / "letras_8x.npz", **L); (d / "letras_8x.npz").chmod(0o444)
        mp = np.zeros((128, 128, 4), np.uint8); mp[..., 3] = 255; mp[(o != Jm).any(-1)] = (255, 170, 0, 255); RF.salva(d / "px_alterados_vs_J.png", mp)
        b = p.read_bytes()
        m.update(descricao=DESCR[n], geracao=info_g, ciclo_gim=RF.EP.BE.ciclo_gim(p), pequeno_ciclo_gim=DV.DF.ciclo_gim(pq, "image_main/ORN149.gim"),
                 cutin_ciclo_gim=DV.DF.ciclo_gim(cu, "image_cutin/CUT_ORN149.gim"),
                 cutin_pegou_opaco_identico_ao_CUT_J=bool((ct[op > 0] == ld(JD / "CUT_ORN149.png")[op > 0]).all()),
                 hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
        (d / "medidas.json").write_text(json.dumps(m, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (d / "medidas.json").chmod(0o444)
        res["variantes"][n] = m
        print(n, v, m["hashes"]["sha256"][:16], "px≠J", m["px_diferentes_da_J"], "P", m["P"], "cav", m["caveira"], "margemE", m["margem_direita_E"],
              "miolo", m["miolo"]["massa_de_letra_px2"], "E–Pegou", m["folga_E_pegou_px"], "pq", m["pequeno_brancura_nos_vaos"],
              "def", {k: x for k, x in m["defeitos"].items() if k != "alfa_parcial_cercado_de_opacos"}, "pal", m["paleta"], m["cor_transparente"],
              "O vs J", m["O_perto_da_caveira_vs_J_transladada"]["ate_4px_dif_max"], m["O_perto_da_caveira_vs_J_transladada"]["ate_6px_dif_max"], "cav=J", info_g["caveira"]["identica_a_J_transladada"], "ponta_O", info_O["px_trocados"],
              "pers/Cc/J", m["personagem_identica_a_J"], m["copia_EN_identica_a_J"], m["juncao_identica_a_J"],
              "gim", m["ciclo_gim"]["identico"], m["pequeno_ciclo_gim"]["identico"], m["cutin_ciclo_gim"]["identico"], flush=True)
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)


if __name__ == "__main__":
    main()
