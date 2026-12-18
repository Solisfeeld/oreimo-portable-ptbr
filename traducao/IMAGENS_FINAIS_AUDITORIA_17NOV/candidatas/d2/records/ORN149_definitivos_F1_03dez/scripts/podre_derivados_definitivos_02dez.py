#!/usr/bin/env python3
"""ORN149 PODRE — derivados DEFINITIVOS da matriz aprovada pelo Mike (02/12): podre_R_retoque_02dez/ORN149_ornament_R_retoque.png.
Nada formalizado. Os derivados da variante E ficaram em _HISTORICO_podre_derivados_variante_E_02dez/ (só histórico).

Ícone 128×128  = CÓPIA byte a byte da matriz (sem regerar, requantizar nem filtrar); conferido por sha256 e pixel a pixel.
Pequeno 64×48  = método dos Records (records_pequenos.pequeno + na_paleta; o mesmo do ORN102/103 aprovados). Conferido como o original
                 foi feito: o pequeno JP é a redução cúbica do ícone inteiro para 48×48 em x 0 (colunas 48–63 transparentes; LANCZOS e
                 BICUBIC dão erro médio 3,5 contra ele); o pequeno EN foi retocado à mão (7,8 contra a própria redução). Base EN: onde a
                 redução PT ≈ EN (dif. < 2) ficam os px do pequeno EN (personagem desenhada à mão), de 2 a 8 soma-se a diferença, ≥ 8
                 entra a redução PT; cores na paleta do pequeno EN.
Cut-in 128×128 = o "Pegou!" do cut-in APROVADO (lote_final_c_30nov/D2/CUT_ORN149.png) recomposto ("sobre") na matriz pelo método já
                 depurado em podre_derivados_final_02dez.cutin: alfa exato do Pegou onde o ícone antigo é translúcido (A < 0,9); dentro
                 da forma (camadas polidas ≥ 0,999) o Pegou é opaco → px do cut-in aprovado byte a byte; sob o ícone antigo opaco o
                 alfa sai do modelo do gerador (sombra = amp·blur(forma deslocada)·(1 − forma), parâmetros ajustados nos px exatos)
                 com o limite físico por canal — sem trazer o fundo antigo. O limite tolera o ruído de quantização do próprio cut
                 aprovado (TOL_RUIDO = 20, máximo medido longe do Pegou). Nos px parciais (contorno/sombra) o Pegou segue o modelo do
                 gerador (modelo_gerador=True): contorno branco (255,254,254) sobre sombra cinza (129,127,126), só a intensidade da
                 sombra estimada por px — o Pegou não carrega cor do fundo antigo (rascunhos _residuo_fundo_antigo e _tol20_sem_modelo). Paleta: cores dos px mantidos + vagas por ganho + trocas
                 de vagas (paleta_refinada) para cortar o erro máximo.
Também grava o "Pegou!" isolado (camada pré-multiplicada recuperada) e mapas para a folha.
Saída: candidatas/d2/records/podre_derivados_definitivos_02dez/
  build/venv/bin/python podre_derivados_definitivos_02dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402

M, RP, pm, ld = DF.M, DF.RP, DF.pm, DF.ld
REC = DF.REC; OUT = REC / "podre_derivados_definitivos_02dez"
MATRIZ = REC / "podre_R_retoque_02dez/ORN149_ornament_R_retoque.png"
SHA_MATRIZ = hashlib.sha256(MATRIZ.read_bytes()).hexdigest()
B = DF.B
PD = DF.PD
# ruído de quantização do cut aprovado em relação ao ícone sob ele, LONGE do Pegou (fora da forma dilatada 5/8/12 px): por canal p99 9, máx 20.
# No limite físico do alfa (px opacos) diferenças até esse ruído não provam Pegou: sem a tolerância, R 252 × 248 dava alfa 0,57 e trazia
# o vermelho do vórtice ANTIGO sobre o escuro da matriz (17 px; rascunho _RASCUNHO_podre_derivados_definitivos_02dez_residuo_fundo_antigo).
TOL_RUIDO = 20.0


def paleta_refinada(fixas, px, vagas):
    """paleta gulosa (PD.paleta_gulosa) + trocas de vagas: a cor-alvo de maior erro entra no lugar da vaga cuja troca mais reduz
    Σ n·erro² (cores da paleta continuam sendo cores-alvo exatas; fixas intocadas). Corta o erro máximo de quantização (43,5 → ~22)."""
    cores, inv, cnt = np.unique(px, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); P = PD.pre(cores)
    dist = lambda pl: np.abs(P[:, None] - PD.pre(pl)[None]).max(-1)
    pal = fixas.copy()
    for _ in range(vagas):
        d = dist(pal).min(1)
        if d.max() <= 2:
            break
        ganho = [(cnt * np.maximum(d - np.abs(P - P[i]).max(-1), 0)).sum() for i in range(len(cores))]
        pal = np.vstack([pal, cores[int(np.argmax(ganho))]])
    nf = len(fixas); custo = lambda pl: (lambda D: ((cnt * D ** 2).sum(), D))(dist(pl).min(1))
    c, Dm = custo(pal)
    while Dm.max() > 8:
        i = int(np.argmax(Dm)); melhor = None
        for k in range(nf, len(pal)):
            pl = pal.copy(); pl[k] = cores[i]; cc, _ = custo(pl)
            if melhor is None or cc < melhor[0]:
                melhor = (cc, k)
        if melhor is None or melhor[0] >= c:
            break
        pal[melhor[1]] = cores[i]; c, Dm = custo(pal)
    D = dist(pal)
    return pal[D.argmin(1)][inv], D.min(1)[inv], len(pal) - nf


def main():
    OUT.mkdir(exist_ok=False); res = dict(matriz=str(MATRIZ.relative_to(M.OUT)), matriz_sha256=SHA_MATRIZ)
    # ---- ícone: cópia byte a byte
    p_ic = OUT / "ORN149_ornament.png"; shutil.copyfile(MATRIZ, p_ic); p_ic.chmod(0o444)
    ic = np.array(Image.open(p_ic).convert("RGBA")); mz = np.array(Image.open(MATRIZ).convert("RGBA"))
    res["ORN149_ornament"] = dict(sha256_igual_a_matriz=hashlib.sha256(p_ic.read_bytes()).hexdigest() == SHA_MATRIZ,
                                  pixel_a_pixel_igual=bool((ic == mz).all()), dimensoes=[ic.shape[1], ic.shape[0]],
                                  cores=int(len(np.unique(ic.reshape(-1, 4), axis=0))), transparentes=int((ic[..., 3] == 0).sum()),
                                  cor_transparente=np.unique(ic[ic[..., 3] == 0], axis=0).tolist(),
                                  modo_png=Image.open(p_ic).mode, ciclo_gim=DF.ciclo_gim(p_ic, "image_ornament/ORN149.gim"))
    # ---- pequeno
    b128 = Image.open(B / "en/image_ornament__ORN149.gim.png").convert("RGBA"); bpq = Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA")
    bruto = RP.pequeno(b128, bpq, Image.fromarray(ic, "RGBA")); pq = RP.na_paleta(bruto, bpq)
    p_pq = OUT / "ORN149_main.png"; pq.save(p_pq); p_pq.chmod(0o444)
    Image.fromarray(np.array(bruto), "RGBA").save(OUT / "pequeno_antes_da_paleta.png")
    a = np.array(pq).astype(float); eq = np.abs(pm(a) - pm(np.array(bruto).astype(float))).max(-1)
    r48 = np.array(Image.fromarray(ic, "RGBA").convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    e48 = np.array(b128.convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float); dd = np.abs(r48 - e48).max(-1)
    res["ORN149_main"] = dict(dimensoes=[pq.size[0], pq.size[1]], cores=int(len(np.unique(a.reshape(-1, 4), axis=0))),
                              colunas_48_63_transparentes=bool((a[:, 48:, 3] == 0).all()), transparentes=int((a[..., 3] == 0).sum()),
                              cor_transparente=np.unique(a[a[..., 3] == 0], axis=0).astype(int).tolist(),
                              px_pequeno_EN_mantidos=int((dd < 2).sum()), px_EN_mais_diferenca=int(((dd >= 2) & (dd < 8)).sum()), px_reducao_PT=int((dd >= 8).sum()),
                              erro_paleta_EN=dict(medio=round(float(eq.mean()), 2), p99=round(float(np.percentile(eq, 99)), 1), max=round(float(eq.max()), 1)),
                              ciclo_gim=DF.ciclo_gim(p_pq, "image_main/ORN149.gim"))
    # ---- cut-in
    nc, med, dbg = DF.cutin(ic, tol=TOL_RUIDO, paleta=paleta_refinada, modelo_gerador=True)
    med['tolerancia_ruido_limite'] = TOL_RUIDO; med['paleta']['metodo'] = 'gulosa + trocas (paleta_refinada)'
    p_ct = OUT / "CUT_ORN149.png"; Image.fromarray(nc, "RGBA").save(p_ct); p_ct.chmod(0o444)
    med.update(dimensoes=[nc.shape[1], nc.shape[0]], ciclo_gim=DF.ciclo_gim(p_ct, "image_cutin/CUT_ORN149.gim")); res["CUT_ORN149"] = med
    cut = ld(DF.CUT_APROVADO); old = ld(DF.ANTIGO); ap = dbg["ap"]
    Pp = dbg["Pp"].copy(); Pp[~dbg["zona"]] = 0
    rgb = np.where(Pp[..., 3:] > 0, Pp[..., :3] * 255 / np.maximum(Pp[..., 3:], 1e-6), 0)
    peg = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(Pp[..., 3]), 0, 255)]).astype(np.uint8)
    Image.fromarray(peg, "RGBA").save(OUT / "pegou_isolado.png")
    np.savez_compressed(OUT / "cutin_depuracao.npz", **dbg)
    # resíduo do fundo antigo: fora da zona o cut-in tem de ser o ícone; nos px de Pegou parcial, o que sobra além do Pegou = ícone novo
    ncf = nc.astype(float); fora = ~dbg["zona"]
    d_ic = np.abs(pm(ncf) - pm(ic.astype(float))).max(-1); d_old = np.abs(pm(ncf) - pm(old)).max(-1)
    sobra = pm(ncf) - Pp; par = dbg["parc"]
    res["CUT_ORN149"]["residuo_fundo_antigo"] = dict(
        fora_da_zona_mais_perto_do_icone_antigo_que_do_novo=int((fora & (d_old + 2 < d_ic)).sum()),
        pegou_parcial_mais_perto_do_fundo_antigo=int((par & (np.abs(sobra - (1 - ap[..., None]) * pm(old)).max(-1) + 2 <
                                                          np.abs(sobra - (1 - ap[..., None]) * pm(ic.astype(float))).max(-1))).sum()))
    z = np.load(DF.CAMADAS); ff = (z["forma"] < 0.05) & (z["letra"] < 0.05)
    red = lambda a: (lambda q: q[..., 0] - q[..., 1:3].mean(-1))(pm(a.astype(float)))
    rv = ff & (red(nc) - red(ic) > 30) & (red(old) - red(ic) > 60)
    res["CUT_ORN149"]["residuo_fundo_antigo"]["vermelho_antigo_fora_da_forma"] = dict(px=int(rv.sum()), posicoes_yx=np.argwhere(rv).tolist())
    linhas = []
    for p in (p_ic, p_pq, p_ct):
        h = hashlib.sha256(p.read_bytes()).hexdigest(); linhas.append(f"{h}  {p.name}")
        res.setdefault("hashes", {})[p.name] = dict(sha256=h, md5=hashlib.md5(p.read_bytes()).hexdigest(), bytes=p.stat().st_size)
    (OUT / "SHA256SUMS").write_text("\n".join(linhas) + "\n")
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
