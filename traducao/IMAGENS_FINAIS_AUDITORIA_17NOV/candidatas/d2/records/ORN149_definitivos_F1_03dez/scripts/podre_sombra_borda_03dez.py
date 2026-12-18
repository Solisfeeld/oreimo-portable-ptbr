#!/usr/bin/env python3
"""ORN149 — correção LOCALIZADA da sombra do "Pegou!" em 6 px de sombra pura junto às bordas (03/12, autorizada pelo Mike;
RELATORIO_TECNICO.md §4 de ORN149_definitivos_03dez). Candidata SEPARADA; nada formalizado; ORN149_definitivos_03dez/ intocada.

  * Camada isolada: só os 6 px mudam de alfa para o valor de consenso dos cut-ins aprovados do D2; a cor reta (cinza da sombra)
    é preservada e o pré-multiplicado é reescalado para o alfa novo. Nada mais na camada muda (sem reconstrução, sem parâmetro novo).
  * Recomposição: cut_pm = Pegou_pm + (1 − alfa) · ícone_pm (nos 6 px o ícone é transparente, então cut = camada).
  * Quantização LOCAL: todos os outros px mantêm os bytes do cut definitivo; a paleta não muda. Cada um dos 6 px recebe a cor
    cinza-sombra (129,127,126,α) da paleta ATUAL mais próxima do valor recomposto (máx. |Δ| pré-mult.); empate → mantém o valor atual.
    O consenso exato (58/110/19) não existe na paleta; exigiria fundir cores e mudar outros px — só medido (opcao_consenso_exato),
    não aplicado, para decisão do Mike.
  build/venv/bin/python podre_sombra_borda_03dez.py"""
import hashlib, json, shutil, sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402

pm, ld = DF.pm, DF.ld; REC = DF.REC
DEF = REC / "ORN149_definitivos_03dez"; OUT = REC / "ORN149_sombra_borda_03dez"
SHA = {"ORN149_ornament.png": "7bb141d7b10439ab521dc7452e10b001a69c1f45860500bba1c52f4ae037d85d",
       "ORN149_main.png": "6a9c939868b763f710d84b268442f0ed4fabb9cd378213a0a9567fb233010bbc",
       "CUT_ORN149.png": "43fcc70bcd183bd267f59ec0e4cd7d29bc0dd716aba97e3e49915bfe75de6035"}
# (y, x): alfa da camada no relatório (arredondado), alfa de consenso — RELATORIO_TECNICO.md §4 / pedido do Mike 03/12
SEIS = [((127, 57), 81, 58), ((119, 125), 127, 110), ((117, 126), 125, 110), ((127, 67), 69, 58), ((127, 68), 31, 19), ((87, 127), 30, 19)]
CINZA = (129, 127, 126)
TC = np.array([221, 0, 0, 0], np.uint8)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def consenso(A):
    """mínimo de alfa entre os 56 cut-ins aprovados do D2 (+3) → valor mais frequente nesse grupo (o Pegou sobre fundo vazio)."""
    out = {}
    for (y, x), _, _ in SEIS:
        a = A[:, y, x]; g = a[a[:, 3] <= a[:, 3].min() + 3]
        c = Counter(tuple(int(v) for v in r) for r in g).most_common()
        out[(y, x)] = dict(valor=list(c[0][0]), concordam=c[0][1], de=len(g), demais=[[list(k), n] for k, n in c[1:]])
    return out


def opcao_exata(nc, L, op):
    """custo de abrir vagas na paleta sem tocar o Pegou: fusão de cada cor (fora do Pegou) na vizinha mais próxima."""
    fl = nc.reshape(-1, 4).astype(int); u, inv, cnt = np.unique(fl, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
    pmu = np.concatenate([u[:, :3] * u[:, 3:] / 255.0, u[:, 3:]], 1); peg = (L[..., 3] > 0.5) | op; rows = []
    for i in range(len(u)):
        if u[i, 3] == 0:
            continue
        ys, xs = np.unravel_index(np.where(inv == i)[0], (128, 128))
        if peg[ys, xs].any():
            continue
        d = np.abs(pmu - pmu[i]).max(1); d[i] = 1e9; j = int(d.argmin())
        rows.append(dict(cor=u[i].tolist(), px=int(cnt[i]), funde_em=u[j].tolist(), dif_max=round(float(d[j]), 1),
                         y=[int(ys.min()), int(ys.max())], x=[int(xs.min()), int(xs.max())]))
    rows.sort(key=lambda r: r["px"] * r["dif_max"] ** 2)
    return rows[:3]


def main():
    for n, h in SHA.items():
        assert sha(DEF / n) == h, n
    assert sha(DEF / "camadas/camada_pegou.npz") == sha(REC / "podre_pegou_limpo_02dez/camada_pegou.npz")
    OUT.mkdir(exist_ok=False); (OUT / "camadas").mkdir(); (OUT / "mapas").mkdir()
    ic = ld(DEF / "ORN149_ornament.png"); cut0 = np.array(Image.open(DEF / "CUT_ORN149.png").convert("RGBA"))
    cam = np.load(DEF / "camadas/camada_pegou.npz"); L0, op, contra = cam["L"], cam["op"], cam["contra"]
    A = np.stack([ld(p) for p in sorted((DF.LOTE / "lote_final_c_30nov/D2").glob("CUT_*.png"))])
    cons = consenso(A); z = np.load(DF.CAMADAS); fo, le = z["forma"], z["letra"]
    # ---- 1. camada: só os 6 px
    L1 = L0.copy(); tab = []
    for (y, x), a_rel, a_ref in SEIS:
        a0 = float(L0[y, x, 3]); reta = L0[y, x, :3] * 255 / a0
        assert fo[y, x] == 0 and le[y, x] == 0 and ic[y, x, 3] == 0, (y, x)          # sombra pura, ícone vazio
        assert np.allclose(reta, [128.8, 126.6, 126.1], atol=0.06), (y, x, reta)        # cinza neutro da sombra
        assert round(a0) in (a_rel - 1, a_rel, a_rel + 1) and cons[(y, x)]["valor"] == list(CINZA) + [a_ref], (y, x, a0, cons[(y, x)])
        L1[y, x, :3] = L0[y, x, :3] * a_ref / a0; L1[y, x, 3] = a_ref
        tab.append(dict(yx=[y, x], alfa_camada_antes=round(a0, 2), alfa_consenso=a_ref, consenso=cons[(y, x)],
                        cor_reta_antes=np.round(reta, 2).tolist(), cor_reta_depois=np.round(L1[y, x, :3] * 255 / a_ref, 2).tolist()))
    # ---- 2. recomposição
    rec0 = L0 + (1 - L0[..., 3:] / 255) * pm(ic); rec1 = L1 + (1 - L1[..., 3:] / 255) * pm(ic)
    # ---- 3. quantização local na paleta atual
    pal = np.unique(cut0.reshape(-1, 4), axis=0); cz = pal[(np.abs(pal[:, :3].astype(int) - CINZA) <= 1).all(1) & (pal[:, 3] > 0)]
    cz_pm = pm(cz.astype(float)); nc = cut0.copy()
    for t in tab:
        y, x = t["yx"]; d = np.abs(cz_pm - rec1[y, x]).max(1); m = d.min(); emp = cz[np.isclose(d, m)]
        atual = cut0[y, x]; esc = atual if any((e == atual).all() for e in emp) else emp[0]
        nc[y, x] = esc
        t.update(cut_antes=atual.tolist(), cut_depois=esc.tolist(), alvo_recomposto_pm=np.round(rec1[y, x], 2).tolist(),
                 dif_ao_consenso_alfa_antes=int(atual[3]) - t["alfa_consenso"], dif_ao_consenso_alfa_depois=int(esc[3]) - t["alfa_consenso"],
                 empate=[e.tolist() for e in emp] if len(emp) > 1 else None,
                 cinzas_da_paleta_alfa=sorted(int(v) for v in cz[:, 3]))
    assert len(np.unique(nc.reshape(-1, 4), axis=0)) <= 256 and set(map(tuple, np.unique(nc.reshape(-1, 4), axis=0))) <= set(map(tuple, pal))
    nc[nc[..., 3] == 0] = TC
    # ---- gravação
    p_ct = OUT / "CUT_ORN149.png"; Image.fromarray(nc, "RGBA").save(p_ct); p_ct.chmod(0o444)
    for n in ("ORN149_ornament.png", "ORN149_main.png"):
        shutil.copyfile(DEF / n, OUT / n); (OUT / n).chmod(0o444); assert sha(OUT / n) == SHA[n]
    a = L1[..., 3]; rgbL = np.where(a[..., None] > 0, L1[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0)
    Image.fromarray(np.dstack([np.clip(np.round(rgbL), 0, 255), np.clip(np.round(a), 0, 255)]).astype(np.uint8), "RGBA").save(OUT / "camadas/pegou_isolado.png")
    np.savez_compressed(OUT / "camadas/camada_pegou.npz", L=L1, op=op, contra=contra, seis_yx=np.array([t["yx"] for t in tab]))
    # ---- mapas de diferença (3, separados) — valores numéricos + imagem 4× (px alterado = calor; resto = cut esmaecido)
    mapas = {}
    for nome, d in (("1_camada_isolada", np.abs(L1 - L0).max(-1)), ("2_cutin_antes_da_quantizacao", np.abs(rec1 - rec0).max(-1)),
                    ("3_cutin_depois_da_quantizacao_final", np.abs(pm(nc.astype(float)) - pm(cut0.astype(float))).max(-1))):
        ys, xs = np.nonzero(d > 1e-9)
        mapas[nome] = dict(px_alterados=int(len(ys)), px=[[int(y), int(x), round(float(d[y, x]), 2)] for y, x in zip(ys, xs)])
        base = 25 + 0.2 * pm(nc.astype(float))[..., :3]; t_ = np.clip(d / 20, 0, 1)
        cor = np.stack([np.full_like(t_, 255), 255 * t_, np.zeros_like(t_)], -1)
        img = np.where((d > 1e-9)[..., None], cor, base); img = np.kron(img, np.ones((4, 4, 1)))
        Image.fromarray(np.clip(np.round(img), 0, 255).astype(np.uint8)).save(OUT / f"mapas/mapa_{nome}.png")
    # ---- medidas
    pal1 = np.unique(nc.reshape(-1, 4), axis=0); ncf = nc.astype(float)
    outros = np.ones((128, 128), bool)
    for t in tab:
        outros[tuple(t["yx"])] = False
    res = dict(descricao="Correção localizada da sombra do Pegou em 6 px (03/12). Candidata; não formalizada.",
               entradas={n: dict(caminho=str((DEF / n).relative_to(REC)), sha256=h) for n, h in SHA.items()},
               seis_px=tab,
               camada=dict(px_alterados=int((np.abs(L1 - L0).max(-1) > 0).sum()), demais_identicos=bool((L1[outros] == L0[outros]).all()),
                           op_e_contra_identicos=True),
               cut=dict(dimensoes=list(nc.shape[1::-1]), cores=int(len(pal1)), paleta_subconjunto_da_atual=bool(set(map(tuple, pal1)) <= set(map(tuple, pal))),
                        cores_antes=int(len(pal)), transparentes=int((nc[..., 3] == 0).sum()), cor_transparente=TC.tolist(),
                        px_alterados=int((nc != cut0).any(-1).sum()), demais_identicos=bool((nc[outros] == cut0[outros]).all()),
                        opacos_do_pegou_identicos=bool((nc[op] == cut0[op]).all()),
                        erro_quant_vs_recomposicao=dict(medio=round(float(np.abs(pm(ncf) - rec1).max(-1)[~op].mean()), 2),
                                                        max=round(float(np.abs(pm(ncf) - rec1).max(-1).max()), 1)),
                        ciclo_gim=DF.ciclo_gim(p_ct, "image_cutin/CUT_ORN149.gim")),
               mapas_de_diferenca=mapas,
               opcao_consenso_exato=dict(nota="NÃO aplicada. Para ter 58/110/19 exatos seriam precisas 3 vagas (ou 2 aceitando 111 no lugar de 110). "
                                              "As fusões mais baratas fora do Pegou mudam ~28–30 px cada no contorno vermelho semitransparente da matriz PODRE (alfa ±4); "
                                              "dentro do Pegou mudariam opacos do lettering (proibido).", fusoes_mais_baratas=opcao_exata(cut0, L0, op)))
    hs = {}
    for n in ("ORN149_ornament.png", "ORN149_main.png", "CUT_ORN149.png"):
        b = (OUT / n).read_bytes(); hs[n] = dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b))
    res["hashes"] = hs
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
