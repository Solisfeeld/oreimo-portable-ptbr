#!/usr/bin/env python3
"""CG301A — NOVA CANDIDATA VIGENTE com os ajustes ópticos verticais aprovados (21/11) + folha LIMPA (sem guias) para a última aprovação.
Reprodução: SÓ a partir dos registros (glifos *_APROVADO_*.npy, espacamentos_APROVADOS_21nov_VA1.json,
deslocamentos_verticais_APROVADOS_21nov.json) via cg301a_composicao_ref.py; confere byte a byte com a variante aprovada.
A candidata anterior vai para o histórico (cópia protegida); nada é promovido a APROVADA.
  build/venv/bin/python cg301a_composicao_ref.py && build/venv/bin/python cg301a_candidata_v2.py
"""
import hashlib, json, os, shutil, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import folha_cg301a_extracao as FE  # noqa: E402
import cg301a_auditoria_final as AF  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
PT = C.OUT / "candidatas/_pt_CG30x"; APR = PT / "CG301A_glifos_aprovados"; HIST = C.OUT / "candidatas/_HISTORICO_CG30x/CG301A_glifos"
ANT = PT / "CG301A_pt_CANDIDATA_21nov.png"; NOVA = PT / "CG301A_pt_CANDIDATA_v2_vertical_21nov.png"
VAR = G.DEST / "CG301A_pt_VARIANTE_vertical_21nov.png"


def h(p):
    b = Path(p).read_bytes(); return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def main():
    comp = json.load(open(G.DEST / "composicao_ref.json"))
    assert comp["deslocamentos_verticais_de"] == "deslocamentos_verticais_APROVADOS_21nov.json" and comp["posicoes_congeladas_de"] == "espacamentos_APROVADOS_21nov_VA1.json"
    W = np.load(G.DEST / "composicao_ref_maiuscula.npy"); orig, o, est = AF.textura_estudo(W, FG.paleta())
    var = np.array(Image.open(VAR).convert("RGBA")); assert (est == var).all(), "a reprodução pelos registros não bate com a variante aprovada"
    ant = np.array(Image.open(ANT).convert("RGBA"))
    Image.fromarray(est.astype(np.uint8), "RGBA").save(NOVA)
    import imagens_pt
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = imagens_pt._formatos((C.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes(), {"CG301A.gim"})
    gim, aviso = encode_to_gim(NOVA.read_bytes(), fmt["CG301A.gim"])
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    fora = np.ones(est.shape[:2], bool); fora[112:144, 86:480] = False
    ver = dict(identica_a_variante_aprovada=True, dimensoes=list(est.shape[:2][::-1]), alfa_identico=bool((est[..., 3] == o[..., 3]).all()),
               cores_novas=len({tuple(c) for c in est.reshape(-1, 4)} - {tuple(c) for c in o.reshape(-1, 4)}), fora_do_texto_identico=bool((est[fora] == o[fora]).all()),
               ciclo_png_gim_png_px=int((dd != est.astype(int)).any(-1).sum()), aviso_gim=bool(aviso), px_diferentes_da_anterior=int((est != ant).any(-1).sum()))
    # registro
    for d in (APR, HIST):
        os.chmod(d, 0o755)
    ant_hist = HIST / "CG301A_pt_CANDIDATA_21nov_ANTERIOR_ao_ajuste_vertical.png"
    if not ant_hist.exists():
        shutil.copy2(ANT, ant_hist)
    reg = [("CANDIDATA", NOVA, "CANDIDATA VIGENTE (21/11) para a última aprovação visual do Mike — NÃO aprovada; reproduzida só dos registros: H1, S2, A2, ó V1, "
            "t-ó 2, ó-r 3, v-a 1, A-l/i-v atuais + 5 ajustes ópticos verticais aprovados (t, ó, t, e, t: +1 px acima)"),
           ("CANDIDATA", ant_hist, "ANTERIOR ao ajuste vertical: candidata de 21/11 (sem os 5 deslocamentos verticais)"),
           ("vertical", APR / "deslocamentos_verticais_APROVADOS_21nov.json", "APROVADOS pelo Mike (21/11): 5 ajustes ópticos verticais por ocorrência (t nº4, ó nº5, t nº11, e nº12, t nº16: dy −1); intencionais, não reverter")]
    R = APR / "REGISTRO_GLIFOS_CG301A.tsv"; os.chmod(R, 0o644)
    with open(R, "a") as f:
        for gl, p, obs in reg:
            md5, sha = h(p); f.write(f"2026-11-21\t{gl}\t{p.relative_to(C.OUT.parent)}\t{md5}\t{sha}\t{obs}\n")
    for p in (NOVA, ant_hist, R):
        os.chmod(p, 0o444)
    if ANT.exists():
        os.chmod(ANT, 0o444)                     # a anterior continua no lugar (protegida) e com cópia no histórico
    ver.update(nova=dict(arquivo=str(NOVA.relative_to(C.OUT)), md5=h(NOVA)[0], sha256=h(NOVA)[1]), anterior=dict(arquivo=str(ant_hist.relative_to(C.OUT)), md5=h(ant_hist)[0], sha256=h(ant_hist)[1]))
    json.dump(ver, open(G.DEST / "candidata_v2.json", "w"), indent=1, ensure_ascii=False)
    print(ver)
    folha(o, FE.ref_1x(), ant, est, ver)


def folha(o, ref1, ant, nova, ver):
    LARG = 3500
    itens = [("1. ORIGINAL INGLÊS", o[..., :3]), ("2. REFERÊNCIA PORTUGUESA", None), ("3. CANDIDATA ANTERIOR", ant[..., :3]), ("4. NOVA CANDIDATA (ajustes verticais)", nova[..., :3])]
    P = [rot("CG301A — ÚLTIMA CONFERÊNCIA VISUAL · “⚠ História Alternativa” · folha limpa (sem linhas-guia), sem interpolação · nova candidata NÃO aprovada até o Mike decidir", LARG, FL.FB, 28),
         rot(f"nova candidata: {ver['nova']['arquivo']} · md5 {ver['nova']['md5']} · {ver['dimensoes'][0]}×{ver['dimensoes'][1]} · fora do texto idêntico ao original: {ver['fora_do_texto_identico']} · "
             f"alfa idêntico: {ver['alfa_identico']} · cores novas: {ver['cores_novas']} · PNG→GIM→PNG: {ver['ciclo_png_gim_png_px']} px · {ver['px_diferentes_da_anterior']} px diferentes da anterior", LARG)]

    def img(t, a, esc, x0=0, x1=480, y0=104, y1=157):
        if a is None:                                                        # referência: a própria imagem reduzida (não é textura)
            return FE.ref_escala(esc) if esc > 1 else Image.fromarray(ref1[y0:y1, x0:x1])
        return Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8)).resize(((x1 - x0) * esc, (y1 - y0) * esc), Image.NEAREST)
    P.append(rot("1×", LARG, FL.FB, 22))
    P.append(lado([pilha([rot(t, 480), img(t, a, 1)], 0) for t, a in itens], 24))
    P.append(rot("textura inteira 1× (área visível 480×272) — original · candidata anterior · nova candidata", LARG, FL.FB, 18))
    P.append(lado([Image.fromarray(a[:, :480].astype(np.uint8)) for _, a in (itens[0], itens[2], itens[3])], 24))
    for esc in (2, 4):
        P.append(rot(f"{esc}×", LARG, FL.FB, 22))
        for t, a in itens:
            P.append(pilha([rot(t, LARG), img(t, a, esc)], 0))
    P.append(rot("12× — faixa do texto (x 84–372, y 112–144), sem guias", LARG, FL.FB, 22))
    for t, a in itens:
        if a is None:
            im = ref12(); t = t + " (recortada a partir do início do texto dela: o ícone redesenhado a desloca ~31 px)"
        else:
            im = img(t, a, 12, 84, 372, 112, 144)
        P.append(pilha([rot(t, LARG), im], 0))
    out = FL.F / "CG301A_conferencia_final.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


def ref12():
    """a referência PT na escala 12× da textura, recortada na mesma janela x 84–372, y 112–144 (redução da própria imagem; só visualização)"""
    im = FE.ref_escala(12)                      # janela x 0–480, y 104–157 a 12× (alinhada pelo ícone redesenhado: o texto dela começa ~31 px depois)
    return im.crop((115 * 12, (112 - 104) * 12, min(im.size[0] // 12, 403) * 12, (144 - 104) * 12))


if __name__ == "__main__":
    main()
