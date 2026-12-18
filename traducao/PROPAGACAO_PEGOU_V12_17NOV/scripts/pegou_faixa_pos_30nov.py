#!/usr/bin/env python3
"""'Pegou!' — matriz corrigida "faixa" (30/11): monta a imagem FINAL a partir da imagem APROVADA (manifesto), trocando só a faixa.

Regiões (camadas do gerador: cl = cobertura da letra, cf = cobertura da forma letra+contorno):
* PREENCHIMENTO (máscara CONGELADA) = cl ≥ 0,99, mais os pixels de borda (cl ≥ 0,5) que na imagem aprovada já são preenchimento
  (cor a ≤ 20 níveis da cor do preenchimento da mesma linha). Nenhum desses pixels muda.
* FAIXA INTERMEDIÁRIA = 0 < cl e fora da máscara: o resíduo do fundo (salmão/vermelho) é trocado pela transição do GET! JP
  (fração do preenchimento ≤ 0,38, resto contorno branco; o fundo só aparece onde a forma não cobre o pixel — cf < 1 —, como antes).
* CONTORNO BRANCO, sombra, fundo e arte = imagem aprovada, intocados.
Sem requantização: as cores fora da faixa ficam exatas; os pixels da faixa vão para a cor mais próxima da paleta (+ vagas livres).

Uso: pegou_faixa_pos_30nov.py SAIDA_GERADOR DISCO K[,K…] [--aprovados DIR]  → SAIDA_GERADOR/final/D{n}/CUT_ORNk.png (0444) + medidas.
"""
import argparse, hashlib, json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
MANIF = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_k.tsv"
T_GET = 0.38


def aprovado(disco, k):
    rec = f"CUT_ORN{k:02d}.gim"
    for l in MANIF.read_text(encoding="utf-8").split("\n"):
        c = l.split("\t")
        if len(c) > 7 and c[0] == disco and c[1] == rec:
            p = ROOT / c[4]; b = p.read_bytes(); assert hashlib.md5(b).hexdigest() == c[6], p
            return p, c[8][:40]
    raise SystemExit(f"sem linha no manifesto: D{disco} {rec}")


def pm(a):
    a = a.astype(float); return np.concatenate([a[..., :3] * a[..., 3:4] / 255, a[..., 3:4]], -1)


def regioes(ap, cl, cf):
    """máscara congelada do preenchimento, faixa e contorno (a partir das camadas e da imagem aprovada)"""
    cheio = cl >= 0.99
    fill_lin = np.zeros(ap.shape[:2] + (4,)); P = pm(ap)
    for y in range(ap.shape[0]):
        xs = np.where(cheio[y])[0]
        if len(xs):
            for x in range(ap.shape[1]):
                viz = xs[np.abs(xs - x) <= 6]
                fill_lin[y, x] = np.median(P[y, viz], 0) if len(viz) else np.median(P[y, xs], 0)
    perto = np.abs(P - fill_lin).max(-1) <= 20
    F = cheio | ((cl >= 0.5) & perto)
    B = (cl > 0.005) & ~F
    W = (cf >= 0.5) & ~F & ~B
    return F, B, W, fill_lin


def fracao(P, fill, branco=np.array([255, 254, 253, 255.0])):
    """fração do preenchimento de cada pixel na reta branco→preenchimento (canal de maior contraste) e distância à reta (resíduo)"""
    d = fill[..., :3] - branco[:3]; c = np.argmax(np.abs(d), -1)
    t = np.take_along_axis((P[..., :3] - branco[:3]) / np.where(np.abs(d) < 1, 1, d), c[..., None], -1)[..., 0]
    proj = branco[:3] + np.clip(t, 0, 1)[..., None] * d
    return t, np.abs(P[..., :3] - proj).max(-1)


def main():
    ap_ = argparse.ArgumentParser(); ap_.add_argument("saida"); ap_.add_argument("disco"); ap_.add_argument("ks")
    a = ap_.parse_args(); S = Path(a.saida); out_dir = S / "final" / f"D{a.disco}"; out_dir.mkdir(parents=True, exist_ok=True)
    med = {}
    for k in (int(v) for v in a.ks.split(",")):
        pa, estado = aprovado(a.disco, k)
        ap = np.array(Image.open(pa).convert("RGBA")).astype(int)
        pq = np.array(Image.open(S / f"camadas_d{a.disco}" / f"pre_quant_{k}.png").convert("RGBA")).astype(int)
        z = np.load(S / f"camadas_d{a.disco}" / f"camadas_{k}.npz"); cl = np.clip(z["letra"], 0, 1); cf = np.clip(z["forma"], 0, 1)
        F, B, W, fill = regioes(ap, cl, cf)
        fora = (cf == 0) & (cl == 0)
        base_ok = float(np.abs(pm(pq)[fora] - pm(ap)[fora]).max())       # mesma base/sombra do aprovado (só ruído de quantização)
        # paleta: cores fora da faixa exatas; vagas → k-médias da faixa; faixa → mais próxima (pré-multiplicado)
        fixas = np.unique(ap[~B].reshape(-1, 4), axis=0); vagas = 256 - len(fixas)
        alvo = pq[B].astype(float); extras = np.zeros((0, 4))
        if vagas > 0 and len(alvo):
            rng = np.random.default_rng(0); kk = min(vagas, len(np.unique(alvo, axis=0)))
            cen = alvo[rng.choice(len(alvo), kk, replace=False)].copy()
            for _ in range(30):
                lab = ((pm(alvo)[:, None] - pm(cen)[None]) ** 2).sum(-1).argmin(1)
                for i in range(kk):
                    if (lab == i).any(): cen[i] = alvo[lab == i].mean(0)
            extras = np.round(cen)
        pal = np.unique(np.vstack([fixas, extras]).astype(int), axis=0)
        idx = ((pm(alvo)[:, None] - pm(pal)[None]) ** 2).sum(-1).argmin(1)
        nova = ap.copy(); nova[B] = pal[idx]
        err = np.abs(pm(nova[B]) - pm(pq[B])).max(-1) if B.any() else np.zeros(1)
        mud = (nova != ap).any(-1)
        assert not (mud & ~B).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
        # conferências: nenhum pixel fora da máscara virou preenchimento; resíduo do fundo na faixa
        t_ap, r_ap = fracao(pm(ap), fill); t_nv, r_nv = fracao(pm(nova), fill)
        semfundo = B & (cf >= 0.99)                                       # pixels da faixa onde a forma cobre tudo (fundo não deveria aparecer)
        arq = out_dir / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        np.savez_compressed(out_dir / f"regioes_{k}.npz", F=F, B=B, W=W)
        med[k] = dict(aprovado=str(pa.relative_to(ROOT)), estado_manifesto=estado, md5=hashlib.md5(arq.read_bytes()).hexdigest(),
                      px_preenchimento=int(F.sum()), px_faixa=int(B.sum()), px_contorno=int(W.sum()), px_mudados=int(mud.sum()),
                      px_mudados_fora_da_faixa=0, px_preenchimento_mudados=int((mud & F).sum()),
                      base_igual_ao_aprovado_dif_max=round(base_ok, 1), vagas=int(vagas), erro_paleta_max=round(float(err.max()), 1),
                      erro_paleta_medio=round(float(err.mean()), 1),
                      fracao_preench_faixa_antes_p50_max=[round(float(np.median(t_ap[B])), 2), round(float(t_ap[B].max()), 2)],
                      fracao_preench_faixa_depois_p50_max=[round(float(np.median(t_nv[B])), 2), round(float(t_nv[B].max()), 2)],
                      px_faixa_que_viraram_preenchimento=int((B & (t_nv > 0.6)).sum()),
                      residuo_fundo_faixa_coberta_antes_medio_max=[round(float(r_ap[semfundo].mean()), 1), round(float(r_ap[semfundo].max()), 1)],
                      residuo_fundo_faixa_coberta_depois_medio_max=[round(float(r_nv[semfundo].mean()), 1), round(float(r_nv[semfundo].max()), 1)])
        print(k, json.dumps(med[k], ensure_ascii=False))
    j = S / "final" / f"medidas_final_d{a.disco}.json"; assert not j.exists()
    j.write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
