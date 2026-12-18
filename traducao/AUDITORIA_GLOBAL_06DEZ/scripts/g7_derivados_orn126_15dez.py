#!/usr/bin/env python3
"""G-7, complemento (15/12/2026): derivados do ORN126 (D2) a partir do ícone APROVADO com o recuo do JP (md5 b54684ea; não é tocado).
* Pequeno (image_main/ORN126.gim, 64×48): o MESMO algoritmo de 18/11 (`IF/scripts/records_pequenos.py`: redução LANCZOS 128→48 do ícone
  PT − redução do ícone JP, somada ao pequeno JP; base JP para o 126; cores → paleta do pequeno JP). Prova: com o ícone anterior (x 17)
  reproduz o pequeno vigente (md5 ace03604) pixel a pixel.
* Cut-in (CUT_ORN126.gim): no JP o cut-in leva o texto do ícone na MESMA posição (início medido igual). O "Pegou!" de 30/11 ocupa as
  linhas 73–127 (zona das camadas polidas, dilatada 5 px) e o ícone só mudou nas linhas 31–66 → o cut-in novo = o de 30/11 com os px em
  que o ícone mudou trocados pelos do ícone novo; o "Pegou!" e todo o resto ficam byte a byte. Depois, E5: A (alfa 0 → cor do JP) e
  B (sangramento), escolhida pela regra do E5 (menor excesso de franja sobre o JP; empate → A).
Grava só em SAIDA. Uso: build/venv/bin/python g7_derivados_orn126_15dez.py SAIDA_DIR"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
AQUI = Path(__file__).resolve().parent; TR = AQUI.parents[1]; IF = TR / "IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(IF / "scripts")); sys.path.insert(0, str(AQUI))
import records_pequenos as RP  # noqa: E402
import medir_recuo_126 as MR  # noqa: E402
import e5_transparencias_07dez as e5  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402

B = TR.parent / "build/imagens/disco2"
REC = IF / "candidatas/d2/records"
NOVO = TR / "AUDITORIA_GLOBAL_06DEZ/G7_ORN126_RECUO_JP_15DEZ/candidata/ORN126_ornament_G7_CAND_recuo_JP_8.7px_x23.4.png"
LOTE = TR / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
CUT30 = LOTE / "lote_final_c_30nov/D2/CUT_ORN126.png"
MD5 = {NOVO: "b54684eac4ca85f12b707ee2aeb4971b", REC / "ORN126_ornament.png": "42c8028a105a3b351c3bccb7cb3e6c70",
       REC / "ORN126_main.png": "ace0360498843974731a8d9b2ca3a63d", CUT30: "bcaa264f4fa9f3a14001c6643bb7db55"}
L = lambda p: np.array(Image.open(p).convert("RGBA"))  # noqa: E731


def h(b):
    return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def salvar(arr, p):
    Image.fromarray(arr, "RGBA").save(p); b = p.read_bytes(); return h(b)


def main(saida):
    saida = Path(saida); (saida / "derivados").mkdir(parents=True, exist_ok=True); R = {}
    for p, m in MD5.items():
        assert h(p.read_bytes())[0] == m, f"entrada mudou: {p}"
    jo = Image.open(B / "jp/image_ornament__ORN126.gim.png").convert("RGBA"); jm = Image.open(B / "jp/image_main__ORN126.gim.png").convert("RGBA")
    old = Image.open(REC / "ORN126_ornament.png").convert("RGBA"); new = Image.open(NOVO).convert("RGBA")
    # ---- pequeno
    rep = np.array(RP.na_paleta(RP.pequeno(jo, jm, old), jm))
    R["pequeno_reproduz_vigente_com_icone_anterior"] = bool(np.array_equal(rep, L(REC / "ORN126_main.png")))
    assert R["pequeno_reproduz_vigente_com_icone_anterior"]
    pq = np.array(RP.na_paleta(RP.pequeno(jo, jm, new), jm))
    R["pequeno"] = dict(arquivo="ORN126_main_G7_recuo_JP.png", md5_sha256=salvar(pq, saida / "derivados/ORN126_main_G7_recuo_JP.png"),
                        px_diferentes_do_vigente=int((pq != L(REC / "ORN126_main.png")).any(-1).sum()),
                        cores=len(np.unique(pq.reshape(-1, 4), axis=0)),
                        cores_fora_da_paleta_JP=int(len({tuple(x) for x in pq.reshape(-1, 4).tolist()} - {tuple(x) for x in np.array(jm).reshape(-1, 4).tolist()})))
    # ---- cut-in
    o, n, c = np.array(old).astype(int), np.array(new).astype(int), L(CUT30)
    z = np.load(LOTE / "lote_final_30nov/camadas_d2/camadas_polidas_126.npz")
    zona = ndi.binary_dilation((z["letra"] > 0.002) | (z["forma"] > 0.002), iterations=5)
    mud = (o != n).any(-1)
    assert not (mud & zona).any()
    vis_m = mud & (o[..., 3] > 0)
    R["cutin_30nov_igual_ao_icone_anterior_nos_px_que_mudam"] = dict(px=int(mud.sum()), max_dif_visiveis=int(np.abs(c[vis_m].astype(int) - o[vis_m]).max()))
    # paleta (método de 02/12, `IF/scripts/records_102_103_cutin_02dez.py`): cores dos px mantidos fixas + vagas por ganho para os trocados
    fixas = np.unique(c[~mud].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
    q, err, usadas = PD.paleta_gulosa(fixas, n[mud].astype(np.uint8), vagas)
    C = c.copy(); C[mud] = q
    alvo_vis = mud & (n[..., 3] > 0)
    R["cutin_sem_E5"] = dict(px_trocados=int(mud.sum()), linhas=[int(np.where(mud)[0].min()), int(np.where(mud)[0].max())],
                             pegou_e_resto_identicos=bool(np.array_equal(C[~mud], c[~mud])), cores=len(np.unique(C.reshape(-1, 4), axis=0)),
                             cores_fixas=int(len(fixas)), vagas=int(vagas), vagas_usadas=int(usadas),
                             erro_paleta_nos_trocados_pre_mult=dict(medio=round(float(err.mean()), 2), max=round(float(err.max()), 1),
                                                                    px_com_erro_maior_que_2=int((err > 2).sum())),
                             px_trocados_identicos_ao_icone_novo=int((C[mud] == n[mud]).all(-1).sum()))
    assert R["cutin_sem_E5"]["cores"] <= 256
    J = L(B / "jp/image_cutin__CUT_ORN126.gim.png")
    cor = e5.cor_jp(J); alvo = cor[0][0]
    A_ = C.copy(); A_[C[..., 3] == 0, :3] = alvo
    B_, info = e5.sangramento(C)
    _, mj = e5.metricas(J); _, m30 = e5.metricas(c); _, mC = e5.metricas(C)
    cands = {"A": A_}
    if B_ is not None:
        cands["B"] = B_
    met = {}
    for x, im in cands.items():
        pb, g3, vis_ok, a3_ok = e5.verificar_a3(im, C)
        met[x] = dict(m=e5.metricas(im)[1], vis_ok=vis_ok, a3_ok=a3_ok, png=pb)
    nota = lambda x: max(0, met[x]["m"][0] - mj[0]) + max(0, met[x]["m"][1] - max(mj[1], mC[1]))  # noqa: E731
    rec = min(met, key=nota)
    if nota("A") <= nota(rec) * 1.1 + 2:
        rec = "A"
    R["E5"] = dict(cor_transparentes_JP=str(cor), sangramento=str(info), regra="menor excesso de franja sobre o JP; empate → A",
                   franjas_esc_cla_pior_fundo=dict(JP=mj[:2], PT_30nov=m30[:2], PT_novo_sem_E5=mC[:2], **{f"cand_{x}": met[x]["m"][:2] for x in met}),
                   dL_min_max=dict(JP=mj[2:], PT_30nov=m30[2:], **{f"cand_{x}": met[x]["m"][2:] for x in met}),
                   escolhida=rec, visiveis_e_alfa_identicos={x: met[x]["vis_ok"] for x in met}, a3_identico={x: met[x]["a3_ok"] for x in met})
    for x in met:
        assert met[x]["vis_ok"] and met[x]["a3_ok"]
        (saida / f"derivados/_alternativa_E5_{x}_CUT_ORN126.png").write_bytes(met[x]["png"]) if x != rec else None
    p = saida / f"derivados/CUT_ORN126_G7_recuo_JP_E5{rec}.png"; p.write_bytes(met[rec]["png"])
    R["cutin"] = dict(arquivo=p.name, md5_sha256=h(p.read_bytes()), cores=len(np.unique(L(p).reshape(-1, 4), axis=0)))
    # posição do texto (recuo medido; JP mantém o do ícone no cut-in)
    R["recuo"] = {k: round(MR.recuo(v)["recuo"], 2) for k, v in (("JP_icone", np.array(jo)), ("JP_cutin", J), ("PT_icone_novo", n.astype(np.uint8)),
                                                                   ("PT_cutin_novo", L(p)), ("PT_cutin_30nov", c))}
    R["pequeno_franjas_esc_cla"] = dict(JP=e5.metricas(np.array(jm))[1][:2], PT_vigente=e5.metricas(L(REC / "ORN126_main.png"))[1][:2], PT_novo=e5.metricas(pq)[1][:2])
    (saida / "medidas_derivados_G7.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str))
    print(json.dumps(R, ensure_ascii=False, indent=1, default=str))


if __name__ == "__main__":
    main(sys.argv[1])
