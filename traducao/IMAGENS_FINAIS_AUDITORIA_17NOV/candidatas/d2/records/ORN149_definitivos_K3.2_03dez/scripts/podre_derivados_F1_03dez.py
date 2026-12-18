#!/usr/bin/env python3
"""ORN149 PODRE — derivados da MATRIZ FINAL F1, aprovada definitivamente pelo Mike em 03/12: ícone, pequeno 64×48, cut-in 128×128 (A e B).
Matriz = podre_lettering_F1_03dez/ORN149_ornament_F1.png (sha256 0d41f666…, md5 e063d693…). Nada formalizado; derivados = CANDIDATOS.
Mesmo pipeline de podre_derivados_anexo24_03dez.py; só mudam matriz, máscaras das letras (F1), consolidação anterior e pasta de saída.

Ícone 128×128  = CÓPIA byte a byte da matriz (sem regerar, requantizar nem filtrar).
Pequeno 64×48  = método aprovado (METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md §2), sem nenhum ajuste novo:
                 1) pequeno base = método dos Records (records_pequenos.pequeno + na_paleta; base e paleta do pequeno EN; enquadramento
                    48×48 em x 0, colunas 48–63 transparentes);
                 2) redução em luz linear (pré-mult., sRGB → linear, BICUBIC 128→48, mesma base/paleta EN) — só referência;
                 3) refino LOCALIZADO: no miolo dos traços das letras (cobertura do branco das letras ≥ 0,65; G/255 dos px opacos da
                    matriz em caixa[0:80, 50:128], média de área 128→48) entra o valor da redução linear; o resto = pequeno base.
                 A redução linear integral NÃO é usada (fecha contraformas do O e do D).
Cut-in 128×128 = camada LIMPA do "Pegou!" (podre_pegou_limpo_02dez/camada_pegou.npz, sha256 3ea7cb81…, a mesma da consolidação de
                 03/12) recomposta sobre a matriz: cut_pm = Pegou_pm + (1 − alfa)·matriz_pm; opacos do Pegou = bytes do cut aprovado;
                 quantização paleta_refinada com as cores dos opacos fixas; transparente (221,0,0,0) — idêntico ao método aprovado.
   A = camada limpa sem alteração.
   B = A com SÓ os 6 px de sombra pura no alfa experimental (58/110/110/58/19/19), cor reta cinza preservada; mesma paleta de A
       (cada px recebe o cinza-sombra da paleta de A mais próximo do valor recomposto; nenhum outro px muda) — comparação justa.
Saída: candidatas/d2/records/podre_derivados_F1_03dez/   (não sobrescreve nada)
  build/venv/bin/python podre_derivados_F1_03dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402
import podre_derivados_definitivos_02dez as DD  # noqa: E402
import podre_pequeno_refino_02dez as PQ  # noqa: E402
import podre_pegou_limpo_02dez as PL  # noqa: E402
import podre_sombra_borda_03dez as SB  # noqa: E402

pm, ld, RP = DF.pm, DF.ld, DF.RP; REC = DF.REC; B = DF.B
MATRIZ = REC / "podre_lettering_F1_03dez/ORN149_ornament_F1.png"
SHA_MATRIZ = "0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a"
MD5_MATRIZ = "e063d6939ba237588f2124bb437bb9de"
CAMADA = REC / "podre_pegou_limpo_02dez/camada_pegou.npz"; SHA_CAMADA = "3ea7cb81ddb24ee339352b664a8f591e9ffd5f78acbf368a5379516029a2f1e5"
ANT = REC / "ORN149_definitivos_anexo24_03dez"     # consolidação anterior (matriz do anexo 24)
LETRAS = REC / "podre_lettering_F1_03dez/letras_8x.npz"   # chaves P O D R E
OUT = REC / "podre_derivados_F1_03dez"
TC_CUT = np.array([221, 0, 0, 0], np.uint8)
CAIXA_LETRAS = (slice(0, 80), slice(50, 128)); LIMIAR_MIOLO = PQ.LIMIAR_MIOLO
CINZA = SB.CINZA; SEIS = SB.SEIS


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def hashes(p):
    b = Path(p).read_bytes(); return dict(sha256=hashlib.sha256(b).hexdigest(), md5=hashlib.md5(b).hexdigest(), bytes=len(b))


def transp(a):
    return np.unique(a[a[..., 3] == 0].reshape(-1, 4), axis=0).tolist()


# ---------------- pequeno ----------------
def pequeno(ic):
    b128 = Image.open(B / "en/image_ornament__ORN149.gim.png").convert("RGBA"); bpq = Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA")
    icI = Image.fromarray(ic, "RGBA")
    bruto = RP.pequeno(b128, bpq, icI); base = np.array(RP.na_paleta(bruto, bpq))
    brl, info_l = PQ.pequeno_linear(b128, bpq, icI); lin = np.array(RP.na_paleta(brl, bpq))
    mz = ic.astype(float); w = np.where(mz[..., 3] > 128, mz[..., 1] / 255, 0); caixa = np.zeros((128, 128), bool); caixa[CAIXA_LETRAS] = True
    cob = np.zeros((48, 64)); cob[:, :48] = np.array(Image.fromarray((w * caixa).astype(np.float32), "F").resize((48, 48), Image.BOX))
    miolo = cob >= LIMIAR_MIOLO; ref = base.copy(); ref[miolo] = lin[miolo]
    return base, lin, ref, miolo, cob, info_l


def vale_entre(L8, a, b, pq):
    """brancura (G·α/255) do pequeno no ponto médio do menor segmento entre as letras a e b (máscaras 8× da matriz) e no miolo das duas"""
    dist, ind = ndi.distance_transform_edt(~L8[a], return_indices=True); dd = np.where(L8[b], dist, np.inf)
    by, bx = np.unravel_index(np.argmin(dd), dd.shape); ay, ax = ind[0][by, bx], ind[1][by, bx]
    K = 8; s = 48 / 128; my, mx = ((ay + by) / 2 + 0.5) / K - 0.5, ((ax + bx) / 2 + 0.5) / K - 0.5
    g = pq[..., 1].astype(float) * pq[..., 3] / 255
    py, px = (my + 0.5) * s - 0.5, (mx + 0.5) * s - 0.5
    v = float(ndi.map_coordinates(g, [[py], [px]], order=1)[0])
    return dict(ponto_128=[round(my, 2), round(mx, 2)], ponto_48=[round(py, 2), round(px, 2)], brancura_no_vao=round(v, 1),
                distancia_128_px=round(float(dd.min()) / K, 3), distancia_48_px=round(float(dd.min()) / K * s, 3))


# ---------------- cut-in ----------------
def compoe(L, ic):
    return L + (1 - L[..., 3:] / 255) * pm(ic.astype(float))


def cut_A(L, op, ic):
    cut = ld(DF.CUT_APROVADO).astype(np.uint8); rec = compoe(L, ic)
    rgb = np.where(rec[..., 3:] > 0, rec[..., :3] * 255 / np.maximum(rec[..., 3:], 1e-6), 255)
    alvo = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(rec[..., 3]), 0, 255)]).astype(np.uint8); alvo[op] = cut[op]
    troca = ~op; fixas = np.unique(cut[op].reshape(-1, 4), axis=0)
    q, err, vagas = DD.paleta_refinada(fixas, alvo[troca], 256 - len(fixas))
    nc = alvo.copy(); nc[troca] = q; nc[nc[..., 3] == 0] = TC_CUT
    return nc, rec, dict(cores_fixas_opacos=int(len(fixas)), vagas=int(vagas), erro_medio=round(float(err.mean()), 2), erro_max=round(float(err.max()), 1))


def cut_B(L0, ncA, ic):
    L1 = L0.copy(); tab = []
    z = np.load(DF.CAMADAS); fo, le = z["forma"], z["letra"]
    for (y, x), a_rel, a_exp in SEIS:
        a0 = float(L0[y, x, 3]); reta = L0[y, x, :3] * 255 / a0
        assert fo[y, x] == 0 and le[y, x] == 0 and ic[y, x, 3] == 0, (y, x)
        assert np.allclose(reta, [128.8, 126.6, 126.1], atol=0.06) and abs(a0 - a_rel) <= 1, (y, x, a0, reta)
        L1[y, x, :3] = L0[y, x, :3] * a_exp / a0; L1[y, x, 3] = a_exp
        tab.append(dict(yx=[y, x], alfa_camada_limpa=round(a0, 2), alfa_experimental=a_exp))
    rec1 = compoe(L1, ic)
    pal = np.unique(ncA.reshape(-1, 4), axis=0); cz = pal[(np.abs(pal[:, :3].astype(int) - CINZA) <= 1).all(1) & (pal[:, 3] > 0)]
    czp = pm(cz.astype(float)); nc = ncA.copy()
    for t in tab:
        y, x = t["yx"]; d = np.abs(czp - rec1[y, x]).max(1); m = d.min(); emp = cz[np.isclose(d, m)]
        atual = ncA[y, x]; esc = atual if any((e == atual).all() for e in emp) else emp[0]
        nc[y, x] = esc; t.update(A=atual.tolist(), B=esc.tolist(), cinzas_da_paleta_alfa=sorted(int(v) for v in cz[:, 3]))
    return nc, L1, tab


def comparacao_AB(ncA, ncB, L0):
    """fidelidade dos 6 px: camada limpa; mediana dos 56 cut-ins aprovados do D2 onde o ícone EN do Record é vazio nesse px (o cut-in
    ali é só a sombra do Pegou); cut aprovado do ORN149 (fundo antigo vazio); subgrupo de 12 Records que dá o valor experimental"""
    ps = sorted((DF.LOTE / "lote_final_c_30nov/D2").glob("CUT_*.png")); A = np.stack([ld(p) for p in ps])
    I = np.stack([ld(B / f"en/image_ornament__{p.stem[4:]}.gim.png") for p in ps])
    cut = ld(DF.CUT_APROVADO); old = ld(DF.ANTIGO); rows = []
    for (y, x), _, a_exp in SEIS:
        vaz = I[:, y, x, 3] == 0; al = A[vaz, y, x, 3]
        rows.append(dict(yx=[y, x], camada_limpa=round(float(L0[y, x, 3]), 1), mediana_cutins_fundo_vazio=round(float(np.median(al)), 1),
                         n_fundo_vazio=int(vaz.sum()), subgrupo_no_valor_experimental=[ps[i].stem[4:] for i in np.nonzero(vaz)[0] if A[i, y, x, 3] == a_exp],
                         cut_aprovado_ORN149=int(cut[y, x, 3]), fundo_antigo_vazio=bool(old[y, x, 3] == 0),
                         A=int(ncA[y, x, 3]), B=int(ncB[y, x, 3]), experimental=a_exp))
    for r in rows:
        for k in "AB":
            r[f"dif_{k}_ao_cut_aprovado"] = r[k] - r["cut_aprovado_ORN149"]; r[f"dif_{k}_a_mediana"] = round(r[k] - r["mediana_cutins_fundo_vazio"], 1)
            r[f"dif_{k}_a_camada_limpa"] = round(r[k] - r["camada_limpa"], 1)
    soma = lambda k, c: round(sum(abs(r[f"dif_{k}_{c}"]) for r in rows), 1)
    return rows, {c: dict(A=soma("A", c), B=soma("B", c)) for c in ("ao_cut_aprovado", "a_mediana", "a_camada_limpa")}


def main():
    assert sha(MATRIZ) == SHA_MATRIZ and hashlib.md5(MATRIZ.read_bytes()).hexdigest() == MD5_MATRIZ and sha(CAMADA) == SHA_CAMADA
    OUT.mkdir(exist_ok=False); (OUT / "A").mkdir(); (OUT / "B").mkdir(); (OUT / "camadas").mkdir(); (OUT / "mapas").mkdir()
    res = dict(matriz=str(MATRIZ.relative_to(REC)), matriz_sha256=SHA_MATRIZ, estado="derivados CANDIDATOS — aguardam aprovação do Mike")
    # ---- ícone
    p_ic = OUT / "ORN149_ornament.png"; shutil.copyfile(MATRIZ, p_ic); p_ic.chmod(0o444)
    ic = np.array(Image.open(p_ic).convert("RGBA")); assert p_ic.read_bytes() == MATRIZ.read_bytes()
    res["ORN149_ornament"] = dict(identico_byte_a_byte_a_matriz=True, **hashes(p_ic), dimensoes=[128, 128],
                                  cores=int(len(np.unique(ic.reshape(-1, 4), axis=0))), transparentes=int((ic[..., 3] == 0).sum()),
                                  cor_transparente=transp(ic), modo_png=Image.open(p_ic).mode, ciclo_gim=DF.ciclo_gim(p_ic, "image_ornament/ORN149.gim"))
    # ---- pequeno
    base, lin, ref, miolo, cob, info_l = pequeno(ic)
    for nome, a in (("ORN149_main_base_records.png", base), ("ORN149_main_linear_integral_DESCARTADO.png", lin), ("ORN149_main.png", ref)):
        q = OUT / nome; Image.fromarray(a, "RGBA").save(q); q.chmod(0o444)
    p_pq = OUT / "ORN149_main.png"; ant_pq = ld(ANT / "ORN149_main.png").astype(np.uint8)
    L8 = {k: np.load(LETRAS)[k] for k in "PODRE"}
    vaos = {f"{a}–{b}": dict(novo=vale_entre(L8, a, b, ref), base_sem_refino=vale_entre(L8, a, b, base)) for a, b in ("PO", "OD", "DR", "RE")}
    g = ref[..., 1].astype(float) * ref[..., 3] / 255
    res["ORN149_main"] = dict(**hashes(p_pq), dimensoes=[64, 48], cores=int(len(np.unique(ref.reshape(-1, 4), axis=0))),
                              colunas_48_63_transparentes=bool((ref[:, 48:, 3] == 0).all()), transparentes=int((ref[..., 3] == 0).sum()),
                              cor_transparente=transp(ref), paleta_subconjunto_da_EN=bool(set(map(tuple, np.unique(ref.reshape(-1, 4), axis=0))) <=
                                                                                         set(map(tuple, np.unique(np.array(Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA")).reshape(-1, 4), axis=0))) | {tuple(c) for c in transp(ref)}),
                              px_miolo_refinado=int(miolo.sum()), px_trocados_pelo_refino=int((ref != base).any(-1).sum()), limiar_miolo=LIMIAR_MIOLO,
                              reducao_linear_info=info_l, px_diferentes_do_pequeno_anterior=int((ref != ant_pq).any(-1).sum()),
                              vaos_entre_letras=vaos, ciclo_gim=DF.ciclo_gim(p_pq, "image_main/ORN149.gim"))
    # ---- cut-in A e B
    cam = np.load(CAMADA); L0, op, contra = cam["L"], cam["op"], cam["contra"]
    ncA, recA, infoA = cut_A(L0, op, ic)
    ncB, L1, tab = cut_B(L0, ncA, ic)
    for nome, nc in (("A", ncA), ("B", ncB)):
        q = OUT / nome / "CUT_ORN149.png"; Image.fromarray(nc, "RGBA").save(q); q.chmod(0o444)
    for nome, L in (("A", L0), ("B", L1)):
        a = L[..., 3]; rgb = np.where(a[..., None] > 0, L[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0)
        q = OUT / "camadas" / f"pegou_isolado_{nome}.png"
        Image.fromarray(np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(a), 0, 255)]).astype(np.uint8), "RGBA").save(q); q.chmod(0o444)
    rows, resumo = comparacao_AB(ncA, ncB, L0)
    cut_ant = ld(ANT / "CUT_ORN149.png").astype(np.uint8)
    old = ld(DF.ANTIGO); verm = lambda x: (lambda q_: q_[..., 0] - q_[..., 1:3].mean(-1))(pm(x.astype(float)))
    z = np.load(DF.CAMADAS); fo = z["forma"]; zona = ndi.binary_dilation((fo > 0.002) | (z["letra"] > 0.002), iterations=5)
    for nome, nc in (("A", ncA), ("B", ncB)):
        ncf = nc.astype(float); rec = recA if nome == "A" else compoe(L1, ic)
        rv = (fo < 0.05) & (verm(nc) - verm(ic) > 30) & (verm(old) - verm(ic) > 60)
        pal = np.unique(nc.reshape(-1, 4), axis=0); p_ct = OUT / nome / "CUT_ORN149.png"
        res[f"CUT_ORN149_{nome}"] = dict(**hashes(p_ct), dimensoes=[128, 128], cores=int(len(pal)), transparentes=int((nc[..., 3] == 0).sum()),
                                         cor_transparente=transp(nc), opacos_do_pegou_identicos_ao_cut_aprovado=bool((nc[op] == ld(DF.CUT_APROVADO).astype(np.uint8)[op]).all()),
                                         erro_quant_vs_composicao=dict(medio=round(float(np.abs(pm(ncf) - rec).max(-1)[~op].mean()), 2), max=round(float(np.abs(pm(ncf) - rec).max(-1).max()), 1)),
                                         fora_da_zona_do_pegou_dif_a_matriz_max=round(float(np.abs(pm(ncf) - pm(ic.astype(float))).max(-1)[~zona].max()), 1),
                                         vermelho_do_fundo_antigo_px=int(rv.sum()),
                                         px_diferentes_do_cut_anterior=int((nc != cut_ant).any(-1).sum()),
                                         ciclo_gim=DF.ciclo_gim(p_ct, "image_cutin/CUT_ORN149.gim"))
    res["CUT_ORN149_A"]["paleta"] = infoA
    res["CUT_ORN149_B"].update(mesma_paleta_que_A=bool(set(map(tuple, np.unique(ncB.reshape(-1, 4), axis=0))) <= set(map(tuple, np.unique(ncA.reshape(-1, 4), axis=0)))),
                               px_diferentes_de_A=int((ncB != ncA).any(-1).sum()), seis_px=tab)
    res["comparacao_AB_seis_px"] = dict(linhas=rows, soma_dif_abs_alfa=resumo)
    a = L0[..., 3]; vis = a > 2; lab, nl = ndi.label(vis, np.ones((3, 3)))
    rgbL = np.where(a[..., None] > 0, L0[..., :3] * 255 / np.maximum(a[..., None], 1e-6), 0); parc = (~op) & vis
    res["camada_pegou"] = dict(arquivo=str(CAMADA.relative_to(REC)), sha256=SHA_CAMADA, componentes_visiveis=int(nl),
                               px_soltos_fora_do_componente_principal=int(vis.sum() - np.bincount(lab.ravel())[1:].max()),
                               rosados_ou_vermelhos=int((parc & (rgbL[..., 0] - rgbL[..., 1] > 8)).sum()),
                               tom_R_menos_GB_max=round(float((rgbL[..., 0] - rgbL[..., 1:3].mean(-1))[parc].max()), 2),
                               px_contraformas_neutralizadas=int(contra.sum()))
    # ---- mapas
    def mapa(d, nome, esc=4, ref_img=None):
        base_ = 25 + 0.2 * (pm(ref_img.astype(float))[..., :3] if ref_img is not None else 0); t_ = np.clip(d / 40, 0, 1)
        cor = np.stack([np.full_like(t_, 255), 255 * t_, np.zeros_like(t_)], -1)
        img = np.where((d > 0)[..., None], cor, base_ * np.ones_like(cor)); img = np.kron(img, np.ones((esc, esc, 1)))
        q = OUT / "mapas" / nome; Image.fromarray(np.clip(np.round(img), 0, 255).astype(np.uint8)).save(q); q.chmod(0o444)
    mapa(np.abs(pm(ref.astype(float)) - pm(ant_pq.astype(float))).max(-1), "mapa_pequeno_novo_x_anterior.png", 8, ref)
    mapa(np.abs(pm(ref.astype(float)) - pm(base.astype(float))).max(-1), "mapa_pequeno_refino_x_base.png", 8, ref)
    mapa(np.abs(pm(ncA.astype(float)) - pm(cut_ant.astype(float))).max(-1), "mapa_cut_A_x_anterior.png", 4, ncA)
    mapa(np.abs(pm(ncB.astype(float)) - pm(ncA.astype(float))).max(-1), "mapa_cut_B_x_A.png", 4, ncA)
    mapa(np.abs(pm(ic.astype(float)) - pm(ld(ANT / "ORN149_ornament.png"))).max(-1), "mapa_icone_novo_x_anterior.png", 4, ic)
    linhas = []
    for p in (p_ic, p_pq, OUT / "A/CUT_ORN149.png", OUT / "B/CUT_ORN149.png"):
        linhas.append(f"{sha(p)}  {p.relative_to(OUT)}")
    (OUT / "SHA256SUMS_derivados").write_text("\n".join(linhas) + "\n")
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); (OUT / "medidas.json").chmod(0o444)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
