#!/usr/bin/env python3
"""ORN149 PODRE — candidata EXPERIMENTAL: só o TOM do vermelho de fundo (vórtice, brilho central, auréola) igual ao do JP/EN (03/12).
Base = podre_E_posicao_03dez/ORN149_ornament_E_posicao.png (sha256 9d5f15b5…; E reposicionado, aprovado pelo Mike 03/12).

Auditoria (auditoria_cromatica_ORN149_03dez.py): o vermelho de fundo do PT é UMA cor reta (226–228, 1, 0) em todas as faixas de alfa
— a mediana do vermelho sólido da arte limpa (`cor` de podre_fundo_reconstruido_02dez.vortice = (227, 1, 0)). No JP/EN o vermelho
opaco mais frequente é (239, 0, 0) (JP: mediana 239–241 em todas as faixas de alfa; EN 239–245).
Correção: (1) px da família do fundo (cor reta R 220–232, G ≤ 3, B ≤ 3, α > 0), fora da personagem/caveira: cor reta (239, 0, 0),
ALFA IGUAL (estrutura, diâmetro do brilho, traços, dissipação e transparência idênticos); (2) misturas desse vermelho com contorno,
fumaça, borda das letras e borda da personagem: base + mudança ideal → cor mais próxima da paleta já corrigida (sem cor nova), só se o
erro cair ≥ 2. Sem requantização da imagem. Validação contra a recomposição ideal (o mesmo pipeline da matriz com `cor` = (239, 0, 0)).
Saída: candidatas/d2/records/podre_vermelho_03dez/
  build/venv/bin/python podre_cor_vermelho_03dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_E_posicao_03dez as EP  # noqa: E402

REC = EP.M.C; BASE = REC / "podre_E_posicao_03dez/ORN149_ornament_E_posicao.png"
SHA_BASE = "9d5f15b5245e30cfa5d6e37c75c9f75b620e21f3f8ae25e9ecd32c163531cd61"
OUT = REC / "podre_vermelho_03dez"; ALVO = (239, 0, 0); FAMILIA = dict(R=(220, 232), G_max=3, B_max=3)


def pmi(a):
    a = a.astype(float); return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def recomposicao(cor):
    """matriz pelo pipeline (letras com o E novo) com o vermelho do vórtice = cor; sem quantização"""
    AC = EP.LC.AC; orig = AC.vortice

    def vort(*a, **k):
        alfa, c, info = orig(*a, **k); return alfa, (np.array(cor, float) if cor is not None else c), info
    AC.vortice = vort
    try:
        nR, compor, bgD, pers, cranH = EP.letras_e_compor()
    finally:
        AC.vortice = orig
    nE = dict(nR); nE["E"] = np.roll(np.roll(nR["E"], EP.DESLOC8[0], 0), EP.DESLOC8[1], 1)
    return compor(nE, bgD)["x"], pers, cranH


def main():
    assert hashlib.sha256(BASE.read_bytes()).hexdigest() == SHA_BASE
    base = np.array(Image.open(BASE).convert("RGBA"))
    x0, pers, cranH = recomposicao(None); x1, _, _ = recomposicao(ALVO)
    ideal = x1 - x0                                           # mudança ideal (pré-mult.) ao trocar só o tom do vermelho de fundo
    fam = ((base[..., 0] >= FAMILIA["R"][0]) & (base[..., 0] <= FAMILIA["R"][1]) & (base[..., 1] <= FAMILIA["G_max"])
           & (base[..., 2] <= FAMILIA["B_max"]) & (base[..., 3] > 0)) & ~(pers | cranH)
    o = base.copy(); o[fam, :3] = ALVO                        # 1) vermelho de fundo puro: só a cor reta; alfa igual
    # 2) misturas (contorno/fumaça/borda das letras e borda da personagem sobre o vermelho de fundo): alvo = base + mudança ideal,
    #    cor MAIS PRÓXIMA da paleta já corrigida com o MESMO ALFA (nenhuma cor nova), só se o erro cair ≥ 2; personagem e caveira fora
    pal = np.unique(o.reshape(-1, 4), axis=0); ppm = pmi(pal)
    cand = (np.abs(ideal).max(-1) > 2) & ~fam & ~(pers | cranH)
    alvo = pmi(base) + ideal; e0 = np.abs(pmi(base) - alvo).max(-1)
    ys, xs = np.nonzero(cand); trocou = np.zeros((128, 128), bool)
    for y, x in zip(ys, xs):
        d = np.where(pal[:, 3] == base[y, x, 3], np.abs(ppm - alvo[y, x]).max(-1), np.inf); j = int(d.argmin())        # mesmo alfa
        if d[j] <= e0[y, x] - 2:
            o[y, x] = pal[j]; trocou[y, x] = True
    OUT.mkdir(exist_ok=False)
    p = OUT / "ORN149_ornament_vermelho.png"; Image.fromarray(o, "RGBA").save(p); p.chmod(0o444)
    err = np.abs((pmi(o) - pmi(base)) - ideal).max(-1)
    pal0 = np.unique(base.reshape(-1, 4), axis=0); pal1 = np.unique(o.reshape(-1, 4), axis=0)
    mud = (o != base).any(-1); interior = EP.ndi.binary_erosion(pers, iterations=2)
    b = p.read_bytes()
    res = dict(base=str(BASE.relative_to(REC)), base_sha256=SHA_BASE, alvo_rgb=list(ALVO), familia=FAMILIA,
               vermelho_de_fundo=dict(entradas_da_paleta=int(len(np.unique(base[fam].reshape(-1, 4), axis=0))), px=int(fam.sum()), alfa_igual=True),
               misturas=dict(candidatos=int(cand.sum()), trocados_para_cor_existente=int(trocou.sum()),
                             na_borda_da_personagem=int((trocou & pers).sum()), na_caveira=int((trocou & cranH).sum())),
               px_alterados=int(mud.sum()), alfa_max_dif=int(np.abs(o[..., 3].astype(int) - base[..., 3].astype(int)).max()),
               personagem_interior_intacto=bool((o[interior] == base[interior]).all()), caveira_intacta=bool((o[cranH] == base[cranH]).all()), personagem_intacta=bool((o[pers] == base[pers]).all()),
               cores=[int(len(pal0)), int(len(pal1))], cores_novas_alem_de_239=int(len({tuple(c) for c in pal1} - {tuple(c) for c in pal0}
                                                                                     - {tuple(c) for c in pal1 if tuple(c[:3]) == ALVO})),
               transparentes=[int((base[..., 3] == 0).sum()), int((o[..., 3] == 0).sum())],
               cor_transparente=np.unique(o[o[..., 3] == 0], axis=0).tolist(), ciclo_gim=EP.BE.ciclo_gim(p),
               contra_recomposicao_ideal=dict(nota="|(cand − base) − (pipeline com cor 239 − pipeline com a cor da arte)|, pré-mult., máx. dos canais",
                                              media=round(float(err.mean()), 3), p99=round(float(np.percentile(err, 99)), 2), max=round(float(err.max()), 2),
                                              antes_da_correcao=dict(media=round(float(np.abs(ideal).max(-1).mean()), 3), max=round(float(np.abs(ideal).max(-1).max()), 2))),
               hashes=dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b)))
    (OUT / "medidas_correcao.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
