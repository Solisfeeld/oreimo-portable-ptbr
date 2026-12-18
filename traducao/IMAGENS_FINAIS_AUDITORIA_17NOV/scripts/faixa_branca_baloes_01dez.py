#!/usr/bin/env python3
"""Faixa branca sob o texto (01/12, pedido do Mike) — balão reservado do D2.
Causa (composição): a cadeia final (baloes_reservados_d2_final_29nov.py) quantiza para P8 ANTES do ajuste do degradê; o branco do contorno
e do brilho do texto vira dois níveis (ff ou f8) e o ajuste do degradê leva o f8 à opacidade do miolo nas linhas de cima (contorno some no
fundo) e o deixa opaco nas linhas 72–74 → faixa horizontal com degrau duro. No JP o contorno branco é opaco em volta da letra, com transição curta.
Correção: o MESMO ajuste do degradê (corrigir_degrade_baloes: modelos da forma, disco 2) aplicado ao alfa NÃO quantizado da saída do tukkomi
(candidatas/d2/baloes_reservados_29nov/<NOME>.gim.png), SÓ nos pixels brancos (RGB ≥ 245) da área do texto (pixels em que o tukkomi difere do
balão limpo, dilatados 1 px, dentro do miolo). RGB = o do arquivo atual; letra, contorno amarelo, sombra, □ e fundo intactos.
Base = arquivo atual do balão (aprovado: manifesto vigente; reservado: anel 01/12 > contorno 30/11 > v1). Sem P8: reservado 29/11 ou F14. Paleta P8 respeitada (cor mais próxima se > 256).
Uso: build/venv/bin/python faixa_branca_baloes_01dez.py NOME → candidatas/d2/faixa_branca_01dez/<NOME>_v2.png (reservado) ou <NOME>_faixa_01dez.png (aprovado) (0444; recusa sobrescrever)"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; EG = R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(IF / "scripts")); sys.path.insert(0, str(EG / "scripts"))
import baloes_reservados_d2_29nov as BR  # noqa: E402
import corrigir_degrade_baloes as DG  # noqa: E402
OUT = IF / "candidatas/d2/faixa_branca_01dez"; RES = IF / "candidatas/d2/baloes_reservados_29nov"
FORMA = {"oval": 0, "espinho": 1}


F14 = R / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES"
MAN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ad.tsv"


def no_manifesto(nome):
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and c[1] == f"{nome}.gim":
            return Path(c[5])


def base_de(nome):
    """Aprovado: arquivo vigente no manifesto (com anel já corrigido). Reservado: anel 01/12 > contorno 30/11 > v1."""
    m = no_manifesto(nome)
    if m:
        return m
    for p in (IF / f"candidatas/d2/anel_continuo_01dez/{nome}_v2.png", IF / f"candidatas/contorno_baloes_30nov/d2/{nome}.png", RES / f"final/{nome}_v1.png"):
        if p.exists():
            return p


def inter_de(nome):
    """Saída do tukkomi SEM a quantização P8: reservado (29/11) ou F14 (CANDIDATA_RECURSOS/baloes)."""
    for p in (RES / f"{nome}.gim.png", OUT / f"_sem_p8/{nome}.gim.png", F14 / f"CANDIDATA_RECURSOS/baloes/{nome}.gim.png"):
        if p.exists():
            return p


# texto aprovado depois da F14 (ALTERACOES_LINGUISTICAS.tsv, 14/11): a saída sem P8 da F14 tem o texto antigo → regenerada aqui (tukkomi legado = F14)
TEXTO_POSTERIOR = {"DSAO_0003TB": "Era só vir como Bajeena"}


def gerar_sem_p8(nome):
    tk = BR.tukkomi; jp = tk.png_jp(nome); base, _ = tk.limpar(jp)
    d = OUT / "_sem_p8"; d.mkdir(parents=True, exist_ok=True); p = d / f"{nome}.gim.png"; assert not p.exists(), p
    tk.desenhar_linha(base, TEXTO_POSTERIOR[nome], jp).save(p); p.chmod(0o444); return p


def forma_de(nome):
    import csv
    m = json.loads((RES / "medidas.json").read_text(encoding="utf-8"))
    if nome in m:
        return m[nome]["forma"]
    for r in csv.DictReader((F14 / "BALOES_91.tsv").open(encoding="utf-8"), delimiter="\t"):
        if r["imagem"] == nome:
            return r["forma"]


def saida_de(nome):
    return OUT / (f"{nome}_faixa_01dez.png" if no_manifesto(nome) else f"{nome}_v2.png")


def corrigir(nome):
    pb = base_de(nome); a = np.array(Image.open(pb).convert("RGBA")).astype(int)
    inter = np.array(Image.open(inter_de(nome)).convert("RGBA")).astype(int)                     # saída do tukkomi, sem P8
    out, zona = aplicar(nome, a, inter)
    return pb, a, out, zona


def aplicar(nome, a, inter):
    """a = balão atual (pós-P8 e ajuste do degradê); inter = saída do tukkomi sem P8 → (saída, zona). Usado também pela cadeia final."""
    tinta = lambda x: (x[..., 3] >= 240) & (x[..., :3].max(-1) < 60)
    if (tinta(inter) != tinta(a)).sum() > 0.02 * max(tinta(a).sum(), 1):                       # trava: mesma letra (texto/posição)
        raise ValueError(f"{nome}: a saída sem P8 não corresponde ao lettering atual")
    tk = BR.tukkomi; limpo = np.array(tk.limpar(tk.png_jp(nome))[0]).astype(int)
    f = FORMA[forma_de(nome)]
    mj = np.array(Image.open(EG / f"_trabalho/modelos_balao/forma_{f:02d}_disco2.png").convert("RGBA")).astype(int)
    mp = np.array(Image.open(EG / f"_trabalho/modelos_balao/forma_{f:02d}_disco2_PT.png").convert("RGBA")).astype(int)
    aj, rj = DG.completo(mj); ap, rp = DG.completo(mp); reg = rj & rp
    al = inter[..., 3].astype(float)
    cov = np.clip((al - ap) / np.maximum(255 - ap, 1), 0, 1); novo = np.clip(aj + cov * (255 - aj), 0, 255).round().astype(int)
    texto = ndi.binary_dilation((inter != limpo).any(-1), np.ones((3, 3), bool))
    zona = texto & reg & (a[..., :3].min(-1) >= 245) & (inter[..., :3].min(-1) >= 245) & (a[..., 3] >= 100)
    out = a.copy(); out[zona, 3] = novo[zona]
    if len(np.unique(out.reshape(-1, 4), axis=0)) > 256:
        pal = np.unique(a.reshape(-1, 4), axis=0); z = out[zona]
        out[zona] = pal[(((z[:, None, :] - pal[None]) ** 2) * np.array([1, 1, 1, 2])).sum(-1).argmin(1)]
    return out, zona


def main():
    OUT.mkdir(exist_ok=True)
    for nome in sys.argv[1:]:
        pb, a, out, zona = corrigir(nome)
        dst = saida_de(nome); assert not dst.exists(), dst
        Image.fromarray(out.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
        print(nome, dict(base=str(pb), zona_px=int(zona.sum()), alterados_px=int((out != a).any(-1).sum()),
                         cores=len(np.unique(out.reshape(-1, 4), axis=0))))


if __name__ == "__main__":
    main()
