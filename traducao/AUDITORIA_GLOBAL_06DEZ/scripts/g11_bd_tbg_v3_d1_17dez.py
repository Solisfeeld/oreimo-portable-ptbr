#!/usr/bin/env python3
"""G-11 (17/12/2026) — bd_tbg V3 para o D1: o MESMO método da V3 aprovada do D2 (IF/scripts/bd_tbg_subtitulo_01dez.py → _cor_01dez.py →
_v3_01dez.py), generalizado só na cor: o núcleo e o canal de cobertura vêm do ■ do próprio JP (D2: núcleo 255,100,169, canal G, ÷155,
exatamente as constantes originais). Fonte, corpo, peso, entreletra, base, início, faixa, ■, limpeza, equalização e 75/25: idênticos.
Única etapa a mais, só quando a textura passaria de 256 cores (GIM P8; no D2 não ocorre, 240 cores): cada cor NOVA da faixa é trocada
pela cor opaca não branca mais próxima da paleta do próprio JP (erro ≤ 2 níveis por canal no D1) → a paleta final é a do JP.
Prova: aplicado ao JP do D2, tem de reproduzir pixel a pixel a V3 aprovada (c776e390…). Só então gera a do D1.
Saída: AG/G11_BD_TBG_V3_D1_17DEZ/candidata/D1_bd_tbg_subtitulo_v3_17dez.png (+ V1/V2 intermediárias e medidas; 0444)."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts")
import bd_tbg_subtitulo_01dez as B  # noqa: E402  (texto(), FAIXA, QUAD: reaproveitados sem alteração)

ROOT = Path("/home/mike/Documentos/Oreimo")
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/candidata"
V3_D2 = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png"
nw = lambda a: (a[..., :3] != 255).any(-1)  # noqa: E731


def nucleo_jp(a):
    q = a[B.QUAD][..., :3].reshape(-1, 3).astype(float)
    dist = (255 - q).max(1)
    return np.median(q[dist >= 0.97 * dist.max()], 0).round()


def ferramentas_cor(nuc):
    k = int(np.argmax(255 - nuc)); den = 255 - nuc[k]
    cob = lambda a: np.clip((255 - a[..., k].astype(float)) / den, 0, 1)  # noqa: E731
    return k, den, cob


def mascaras(a, k):
    tinta = (255 - a[..., k].astype(int)) > 8
    lab, _ = ndi.label(tinta, np.ones((3, 3), bool))
    f = np.zeros(tinta.shape, bool); f[B.FAIXA] = True
    romaji = np.zeros_like(f); calig = np.zeros_like(f)
    for i in np.unique(lab[f]):
        if i:
            comp = lab == i
            (romaji if not (comp & ~f).any() else calig)[...] |= comp
    return romaji, calig


def v1(a, nuc, k, cob):
    assert (a[85:115, 200:370, 3] == 255).all()
    romaji, calig = mascaras(a, k)
    protege = ndi.binary_dilation(calig, np.ones((3, 3), bool))
    q = np.zeros(romaji.shape, bool); q[B.QUAD] = True
    limpar = np.zeros(romaji.shape, bool); limpar[B.FAIXA] = True; limpar &= ~protege & ~q
    cov = B.texto(a.shape[:2])
    assert not ((cov > 0.02) & protege).any(), "texto encosta na caligrafia"
    out = a.astype(float).copy(); out[limpar, :3] = 255
    base_c = np.where(q, cob(a), 0.0); c = 1 - (1 - base_c) * (1 - cov)
    alvo = limpar | (q & (cov > 0))
    out[alvo, :3] = 255 * (1 - c[alvo, None]) + nuc * c[alvo, None]
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    fora = (out != a).any(-1); fora[B.FAIXA] = False; assert not fora.any()
    assert (out[calig] == a[calig]).all()
    return out, cov


def v2(j, a1, cov, k, cob):
    romaji, _ = mascaras(j, k); q = np.zeros(romaji.shape, bool); q[B.QUAD] = True
    tj = romaji & ~q & nw(j); tv = (cov > 0) & nw(a1) & ~q; tq = (cov > 0) & q
    cv = cob(a1)[tv]; ordem = np.lexsort((cov[tv], cv)); qv = np.empty(len(cv)); qv[ordem] = (np.arange(len(cv)) + 0.5) / len(cv)
    cj = np.sort(cob(j)[tj]); novo_c = np.interp(qv, (np.arange(len(cj)) + 0.5) / len(cj), cj)
    pal = np.unique(j[tj][:, :3], axis=0); pc = cob(pal[None, :, :])[0]
    escolha = lambda c: pal[np.abs(pc[None, :] - c[:, None]).argmin(1)]  # noqa: E731
    out = a1.copy(); out[np.where(tv)] = np.c_[escolha(novo_c), np.full(len(novo_c), 255)]
    if tq.any():
        ct = np.interp(cov[tq], np.sort(cov[tv]), np.sort(novo_c)); cb = cob(j)[tq]; c = 1 - (1 - cb) * (1 - ct)
        out[np.where(tq)] = np.c_[escolha(c), np.full(len(c), 255)]
    out = out.astype(np.uint8)
    assert not ((out != a1).any(-1) & ~(tv | tq)).any() and (nw(out) == nw(a1)).all()
    return out, len(pal)


def v3(a1, a2):
    alvo = (a1 != a2).any(-1); out = a1.copy()
    out[alvo, :3] = np.round(0.75 * a1[alvo, :3].astype(float) + 0.25 * a2[alvo, :3].astype(float)).astype(np.uint8)
    assert (nw(out) == nw(a1)).all()
    return out


def ajustar_paleta(j, a):
    """troca cada cor nova (fora da paleta do JP) pela cor opaca NÃO branca mais próxima da paleta do JP (norma do máximo)"""
    pal = np.unique(j.reshape(-1, 4), axis=0); pal = pal[(pal[:, 3] == 255) & (pal[:, :3] != 255).any(1)][:, :3].astype(int)
    conj = set(map(tuple, np.unique(j.reshape(-1, 4), axis=0)))
    out = a.copy(); m = np.array([tuple(p) not in conj for p in a.reshape(-1, 4)]).reshape(a.shape[:2])
    c = a[m][:, :3].astype(int); d = np.abs(c[:, None, :] - pal[None]).max(2)
    out[np.where(m)] = np.c_[pal[d.argmin(1)], np.full(len(c), 255)]
    assert (nw(out) == nw(a)).all()
    return out, dict(px_ajustados=int(m.sum()), cores_novas_antes=int(len(np.unique(a[m], axis=0))),
                     erro_max_canal=int(d.min(1).max()), erro_medio_canal=round(float(d.min(1).mean()), 3))


def gerar(jp_png):
    j = np.array(Image.open(jp_png).convert("RGBA")); nuc = nucleo_jp(j); k, den, cob = ferramentas_cor(nuc)
    a1, cov = v1(j, nuc, k, cob); a2, npal = v2(j, a1, cov, k, cob); a3 = v3(a1, a2)
    cores = len(np.unique(a3.reshape(-1, 4), axis=0)); ajuste = None
    if cores > 256:
        a3, ajuste = ajustar_paleta(j, a3); ajuste["cores_antes_do_ajuste"] = cores
        cores = len(np.unique(a3.reshape(-1, 4), axis=0))
    assert cores <= 256
    fora = (a3 != j).any(-1); fora[B.FAIXA] = False; assert not fora.any()
    return j, a1, a2, a3, dict(nucleo=[int(x) for x in nuc], canal="RGB"[k], divisor=float(den), paleta_romaji=npal, cores=cores, ajuste_paleta=ajuste,
                               px_alterados_vs_JP=int((a3 != j).any(-1).sum()))


def main():
    # 1) prova: o método generalizado reproduz a V3 aprovada do D2
    _, _, _, a3, m2 = gerar(B.JP)
    ref = np.array(Image.open(V3_D2).convert("RGBA"))
    assert m2["nucleo"] == [255, 100, 169] and m2["canal"] == "G" and m2["divisor"] == 155.0 and m2["ajuste_paleta"] is None, m2
    iguais = bool((a3 == ref).all()); print("prova D2: V3 reproduzida pixel a pixel:", iguais, m2)
    assert iguais
    # 2) D1
    jp1 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/texturas/D1_JP_bd_tbg.png"
    j, a1, a2, a3, m1 = gerar(jp1)
    OUT.mkdir(parents=True, exist_ok=True)
    for nome, arr in (("D1_bd_tbg_subtitulo_v1_17dez.png", a1), ("D1_bd_tbg_subtitulo_v2_17dez.png", a2), ("D1_bd_tbg_subtitulo_v3_17dez.png", a3)):
        p = OUT / nome; assert not p.exists(), p
        Image.fromarray(arr, "RGBA").save(p); p.chmod(0o444)
    m1.update(prova_D2_reproduz_V3_aprovada=True, base=str(jp1),
              md5_v3=hashlib.md5((OUT / "D1_bd_tbg_subtitulo_v3_17dez.png").read_bytes()).hexdigest(),
              sha256_v3=hashlib.sha256((OUT / "D1_bd_tbg_subtitulo_v3_17dez.png").read_bytes()).hexdigest())
    (OUT / "medidas_D1_v3_17dez.json").write_text(json.dumps(m1, ensure_ascii=False, indent=1)); (OUT / "medidas_D1_v3_17dez.json").chmod(0o444)
    print("D1:", json.dumps(m1, ensure_ascii=False))


if __name__ == "__main__":
    main()
