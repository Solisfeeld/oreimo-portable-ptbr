#!/usr/bin/env python3
"""ORN149 PODRE — derivados do ícone FINAL (02/12, pedido do Mike: variante E = C + D escolhida; nada formalizado).
Ícone final = candidatas/d2/records/podre_experimental_02dez/ORN149_ornament_E.png. A auditoria não achou defeito comprovado, então ele é
COPIADO byte a byte (sem regerar nem requantizar).

Pequeno 64×48 (image_main) = o método dos Records (records_pequenos.pequeno + na_paleta, o mesmo do ORN102/103 aprovados em 02/12): redução
LANCZOS 128→48 pré-multiplicada, colada em x 0 do quadro 64×48 (enquadramento dos originais: JP e EN são a redução 48×48 em x 0; colunas
48–63 transparentes), base EN (o ícone PT parte do EN) e cores na paleta do pequeno EN.

Cut-in 128×128 = o "Pegou!" do cut-in APROVADO (lote_final_c_30nov/D2/CUT_ORN149.png, manifesto 22NOV_an) recomposto pelo operador "sobre"
em cima do ícone final, pelo método do ORN102/103 (records_102_103_final_02dez.cutin), com UMA extensão necessária aqui:
  * o cut-in aprovado foi composto sobre records/ORN149_ornament.png (conferido: fora da zona do "Pegou!" difere só pela paleta, p50 0,4);
  * onde esse ícone antigo é translúcido, o alfa do "Pegou!" sai exato do canal alfa (ap = (A_cut − A_ant)/(1 − A_ant)), como no ORN102;
  * onde ele é OPACO (corpo da personagem e brilho sob o "Pe"), o ORN102 mantinha o pixel do cut-in aprovado — aqui isso deixaria o
    fundo ANTIGO (a personagem e o vórtice do ícone anterior, diferentes dos da E) na borda do contorno e na sombra. Nesses pixels o alfa
    do "Pegou!" vem do modelo do próprio gerador (_compor_get_d2: sombra = amp·blur(forma deslocada)·(1 − forma); ap = 1 − (1 − s)(1 − forma)),
    com a forma polida do lote (camadas_polidas_149) e os parâmetros da sombra ajustados nos pixels translúcidos (onde o alfa é exato),
    limitado ao mínimo fisicamente possível (Pegou pré-mult. ≥ 0 e ≤ alfa).
  * "Pegou!" opaco (ap ≥ 0,999) ou ícone igual → pixel do cut-in aprovado byte a byte; ap < 0,02 ou fora da zona → ícone final.
Paleta do cut-in: cores dos px mantidos fixas + vagas por ganho (podre_derivados_alfa_letras.paleta_gulosa).
Saída: candidatas/d2/records/podre_derivados_final_02dez/ (ORN149_ornament.png, ORN149_main.png, CUT_ORN149.png, medidas.json, SHA256SUMS)
  build/venv/bin/python podre_derivados_final_02dez.py"""
import hashlib, json, shutil, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import podre_derivados_alfa_letras as PD  # noqa: E402
import records_pequenos as RP  # noqa: E402
import podre_borda_en_02dez as PB  # noqa: E402

SM = PB.SM
REC = M.OUT / "candidatas/d2/records"; OUT = REC / "podre_derivados_final_02dez"
ICONE = REC / "podre_experimental_02dez/ORN149_ornament_E.png"
SHA_ICONE = hashlib.sha256(ICONE.read_bytes()).hexdigest()
ANTIGO = REC / "ORN149_ornament.png"                                  # ícone sob o cut-in aprovado (manifesto)
LOTE = M.ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
CUT_APROVADO = LOTE / "lote_final_c_30nov/D2/CUT_ORN149.png"
CAMADAS = LOTE / "lote_final_30nov/camadas_d2/camadas_polidas_149.npz"
B = M.ROOT / "build/imagens/disco2"
LAMBDA = 100.0   # peso do prior (modelo da sombra) na estimativa por px; só pesa onde o fundo antigo ≈ cor da sombra (sem informação)


def pm(a):
    return np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)


def ld(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def ciclo_gim(p, chave):
    fo = SM.folhas((M.ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes()); fmt = SM.peek_format(SM.bruto(fo[chave]))
    g, aviso = SM.encode_to_gim(p.read_bytes(), fmt); d = np.asarray(SM.gim_rgba(g))
    o = np.array(Image.open(p).convert("RGBA")); vis = lambda x: np.where(x[..., 3:] == 0, 0, x.astype(int))
    return dict(aviso=aviso or None, identico=bool((vis(d) == vis(o)).all()), formato=str(fmt))


def ajusta_sombra(fo, ap, ok):
    """parâmetros da sombra do gerador (desloc., σ, intensidade) pelos px onde o alfa do Pegou é exato"""
    melhor = None; t = 1 - (1 - ap) / np.maximum(1 - fo, 1e-3)
    for dx in range(0, 5):
        for dy in range(0, 5):
            base = np.roll(np.roll(fo, dy, 0), dx, 1)
            for sg in (0.4, 0.55, 0.7, 0.85, 1.0, 1.2, 1.4):
                b = cv2.GaussianBlur(base, (0, 0), sg) * (1 - fo)
                v, w = b[ok], t[ok]; amp = float(np.clip((v * w).sum() / max((v * v).sum(), 1e-9), 0, 1))
                e = float(np.abs(1 - (1 - amp * b) * (1 - fo) - ap)[ok].mean())
                if melhor is None or e < melhor[0]:
                    melhor = (e, dx, dy, sg, amp, b)
    return melhor


def cutin(novo, tol=0.0, paleta=None, modelo_gerador=False):
    """tol: ruído de quantização do cut aprovado tolerado no limite físico (0 = comportamento original da variante E);
    paleta: função (fixas, px, vagas) -> (q, err, vagas); padrão PD.paleta_gulosa.
    modelo_gerador: nos px parciais (fo < 0,999) o Pegou = contorno BRANCO (cor opaca do contorno no cut aprovado) sobre SOMBRA CINZA
    (cor da sombra pura sobre fundo transparente), Pp = fo·C + (1 − fo)·s·S; só a intensidade s da sombra é estimada por px (mínimos
    quadrados nos 4 canais pré-mult., prior = modelo da sombra ajustado, peso LAMBDA). Assim o Pegou não carrega cor do fundo antigo.
    Onde o modelo não explica o cut aprovado (resíduo > tol) fica o cálculo anterior."""
    cut = ld(CUT_APROVADO); old = ld(ANTIGO); new = novo.astype(float)
    z = np.load(CAMADAS); le, fo = z["letra"].astype(np.float32), z["forma"].astype(np.float32)
    forma = (le > 0.002) | (fo > 0.002); zona = ndi.binary_dilation(forma, iterations=5)
    # alfa exato só onde o ícone antigo é de fato translúcido (A < 0,9): perto de 1 a fórmula amplifica o arredondamento do alfa do cut-in
    # (rascunho _alfa_quase_opaco: A 248 → ap 0,86 no miolo do 'e' → pontos do corpo novo dentro da letra)
    A = old[..., 3] / 255; Ac = cut[..., 3] / 255; transl = A < 0.9
    ap_exato = np.clip((Ac - A) / np.maximum(1 - A, 1e-3), 0, 1)
    ok = zona & (A < 0.5) & (fo < 0.98)
    e_aj, dx, dy, sg, amp, b = ajusta_sombra(fo, ap_exato, ok)
    ap_mod = 1 - (1 - amp * b) * (1 - fo)
    # limite físico nos opacos: Pp_c = cut_c − (1 − ap)·old_c ≥ 0  e  Pp_c ≤ ap·255
    oc, cc = old[..., :3], cut[..., :3]
    # (canal do ícone antigo ≈ 0 não limita: cut_c ≥ 0 já vale — rascunho _limite_canal_zero: ali o limite ia a 1 e mantinha o fundo antigo)
    lim = np.maximum(np.where(oc >= 16, 1 - (cc + tol) / np.maximum(oc, 1e-3), 0).max(-1), ((cc - tol - oc) / np.maximum(255 - oc, 1e-3)).max(-1))
    ap_op = np.clip(np.maximum(ap_mod, lim), 0, 1)
    ap = np.where(fo >= 0.999, 1.0, np.where(transl, ap_exato, ap_op))   # dentro da forma o Pegou é opaco (medido: ap ≥ 0,984 nos px exatos)
    Pp = np.clip(pm(cut) - (1 - ap[..., None]) * pm(old), 0, None); Pp[..., :3] = np.minimum(Pp[..., :3], Pp[..., 3:])
    usa_modelo = np.zeros(fo.shape, bool)
    if modelo_gerador:
        f = fo.astype(float)[..., None]; cp, op = pm(cut), pm(old)
        Cc = np.median(cut[(fo >= 0.999) & (le < 0.01)], axis=0); Cp = pm(Cc[None, None])[0, 0]      # contorno opaco (255,254,254)
        sp = (A == 0) & (fo < 0.002) & (cut[..., 3] >= 25); Sc = np.median(cut[sp], axis=0); Sc[3] = 255  # sombra pura (129,127,126)
        y = cp - f * Cp - (1 - f) * op; d = (1 - f) * (Sc - op)
        s_ls = np.clip(((y * d).sum(-1) + LAMBDA * amp * b) / ((d * d).sum(-1) + LAMBDA), 0, 1)
        ap_m = fo + (1 - fo) * s_ls; Pp_m = f * Cp + (1 - f) * s_ls[..., None] * Sc
        resid = np.abs(Pp_m + (1 - ap_m[..., None]) * op - cp).max(-1)
        usa_modelo = zona & (fo < 0.999) & (resid <= max(tol, 1.0))
        ap = np.where(usa_modelo, ap_m, ap); Pp = np.where(usa_modelo[..., None], Pp_m, Pp)
        modelo_info = dict(cor_contorno=Cc.astype(int).tolist(), cor_sombra=Sc[:3].astype(int).tolist(), px_modelo=int(usa_modelo.sum()),
                           px_parciais_sem_modelo=int((zona & (fo < 0.999) & ~usa_modelo & (ap >= 0.02)).sum()), lambda_prior=LAMBDA)
    rec_pm = Pp + (1 - ap[..., None]) * pm(new)
    rgb = np.where(rec_pm[..., 3:] > 0, rec_pm[..., :3] * 255 / np.maximum(rec_pm[..., 3:], 1e-6), 255)
    rec = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(rec_pm[..., 3]), 0, 255)]).astype(np.uint8)
    sem_pegou = zona & (ap < 0.02)
    alvo = np.where((zona & ~sem_pegou)[..., None], rec, new.astype(np.uint8))
    manter = zona & ((ap >= 0.999) | ~(new != old).any(-1))
    alvo[manter] = cut[manter].astype(np.uint8)
    troca = (alvo != cut.astype(np.uint8)).any(-1)
    fixas = np.unique(cut[~troca].astype(np.uint8).reshape(-1, 4), axis=0)
    q, err, vagas = (paleta or PD.paleta_gulosa)(fixas, alvo[troca], 256 - len(fixas))
    nc = cut.astype(np.uint8).copy(); nc[troca] = q
    tc = np.unique(cut.astype(np.uint8)[cut[..., 3] == 0], axis=0); nc[nc[..., 3] == 0] = tc[0]
    # ---- conferências
    ncf = nc.astype(float); esperado = np.where((zona & ~sem_pegou & ~manter)[..., None], rec_pm, pm(ncf))
    contrib = pm(ncf) - Pp
    parc = zona & ~sem_pegou & ~manter
    res_novo = np.abs(contrib - (1 - ap[..., None]) * pm(new)).max(-1)[parc]
    res_ant = np.abs(contrib - (1 - ap[..., None]) * pm(old)).max(-1)[parc]
    op_parc = parc & ~transl
    borda_in = zona & ~ndi.binary_erosion(zona, iterations=2) & (ap < 0.02)
    anel = ndi.binary_dilation(forma, iterations=5) & ~ndi.binary_dilation(forma, iterations=1)
    fora = ~zona
    cores_op = np.unique(cut[zona & (ap >= 0.999)].astype(np.uint8).reshape(-1, 4), axis=0); pal = np.unique(nc.reshape(-1, 4), axis=0)
    med = dict(sombra_ajustada=dict(dx=dx, dy=dy, sigma=sg, intensidade=round(amp, 4), erro_medio_alfa_px_exatos=round(e_aj, 4), px=int(ok.sum())),
               px_trocados=int(troca.sum()), px_mantidos_do_cut_aprovado=int((~troca).sum()),
               pegou_opaco_identico=bool((nc[zona & (ap >= 0.999)] == cut[zona & (ap >= 0.999)].astype(np.uint8)).all()),
               px_pegou_parcial=dict(total=int(parc.sum()), sobre_icone_antigo_opaco=int(op_parc.sum())),
               residuo_fundo_anterior=dict(dif_ao_fundo_NOVO_p99=round(float(np.percentile(res_novo, 99)), 2) if res_novo.size else 0,
                                           dif_ao_fundo_ANTIGO_p50=round(float(np.median(res_ant)), 2) if res_ant.size else 0),
               fora_da_zona_dif_ao_icone=dict(p99=round(float(np.percentile(np.abs(pm(ncf) - pm(new)).max(-1)[fora], 99)), 1),
                                              max=round(float(np.abs(pm(ncf) - pm(new)).max(-1)[fora].max()), 1)),
               emenda_borda_zona=dict(p99=round(float(np.percentile(np.abs(pm(ncf) - pm(new)).max(-1)[borda_in], 99)), 1),
                                      max=round(float(np.abs(pm(ncf) - pm(new)).max(-1)[borda_in].max()), 1)),
               halo_anel_1_5px=dict(p99=round(float(np.percentile(np.abs(pm(ncf) - esperado).max(-1)[anel], 99)), 1),
                                    max=round(float(np.abs(pm(ncf) - esperado).max(-1)[anel].max()), 1)),
               transparentes=dict(cut=int((nc[..., 3] == 0).sum()), icone=int((novo[..., 3] == 0).sum()),
                                  canonicos=bool((nc[nc[..., 3] == 0] == tc[0]).all()), cor=tc[0].tolist()),
               paleta=dict(cores=int(len(pal)), vagas_usadas=int(vagas), cores_do_pegou_opaco_presentes=bool(all((pal == c).all(-1).any() for c in cores_op)),
                           erro_quant=dict(medio=round(float(err.mean()), 2), p99=round(float(np.percentile(err, 99)), 1), max=round(float(err.max()), 1))))
    if modelo_gerador:
        med["modelo_gerador"] = modelo_info
    return nc, med, dict(ap=ap, zona=zona, parc=parc, op_parc=op_parc, troca=troca, Pp=Pp, usa_modelo=usa_modelo)


def main():
    OUT.mkdir(exist_ok=False); res = dict(icone_final=str(ICONE.relative_to(M.OUT)), icone_sha256=SHA_ICONE)
    # ícone: cópia byte a byte
    p_ic = OUT / "ORN149_ornament.png"; shutil.copyfile(ICONE, p_ic); p_ic.chmod(0o444)
    ic = np.array(Image.open(p_ic).convert("RGBA"))
    res["ORN149_ornament"] = dict(copia_byte_a_byte=hashlib.sha256(p_ic.read_bytes()).hexdigest() == SHA_ICONE, dimensoes=list(ic.shape[:2]),
                                  cores=int(len(np.unique(ic.reshape(-1, 4), axis=0))), transparentes=int((ic[..., 3] == 0).sum()),
                                  ciclo_gim=ciclo_gim(p_ic, "image_ornament/ORN149.gim"))
    # pequeno
    b128 = Image.open(B / "en/image_ornament__ORN149.gim.png").convert("RGBA"); bpq = Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA")
    pq_bruto = RP.pequeno(b128, bpq, Image.fromarray(ic, "RGBA")); pq = RP.na_paleta(pq_bruto, bpq)
    p_pq = OUT / "ORN149_main.png"; pq.save(p_pq); p_pq.chmod(0o444)
    a = np.array(pq).astype(float); r48 = np.array(Image.fromarray(ic, "RGBA").convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)
    eq = np.abs(pm(a) - pm(np.array(pq_bruto).astype(float))).max(-1)
    res["ORN149_main"] = dict(dimensoes=[pq.size[1], pq.size[0]], cores=int(len(np.unique(a.reshape(-1, 4), axis=0))),
                              colunas_48_63_transparentes=bool((a[:, 48:, 3] == 0).all()),
                              px_da_reducao_PT_direta=int((np.abs(r48 - np.array(b128.convert("RGBa").resize((48, 48), Image.LANCZOS)).astype(float)).max(-1) >= 8).sum()),
                              erro_paleta_EN=dict(medio=round(float(eq.mean()), 2), p99=round(float(np.percentile(eq, 99)), 1), max=round(float(eq.max()), 1)),
                              transparentes=int((a[..., 3] == 0).sum()), ciclo_gim=ciclo_gim(p_pq, "image_main/ORN149.gim"))
    # cut-in
    nc, med, dbg = cutin(ic)
    p_ct = OUT / "CUT_ORN149.png"; Image.fromarray(nc, "RGBA").save(p_ct); p_ct.chmod(0o444)
    med.update(dimensoes=list(nc.shape[:2]), ciclo_gim=ciclo_gim(p_ct, "image_cutin/CUT_ORN149.gim")); res["CUT_ORN149"] = med
    np.savez_compressed(OUT / "cutin_depuracao.npz", **{k: v for k, v in dbg.items()})
    linhas = []
    for p in (p_ic, p_pq, p_ct):
        linhas.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}")
        res.setdefault("hashes", {})[p.name] = dict(sha256=hashlib.sha256(p.read_bytes()).hexdigest(), md5=hashlib.md5(p.read_bytes()).hexdigest())
    (OUT / "SHA256SUMS").write_text("\n".join(linhas) + "\n")
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
