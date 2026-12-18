#!/usr/bin/env python3
"""Anel contínuo (01/12, pedido do Mike) — balões do D2 em que o anel colorido do texto PT, fora do balão, escurecia em degradê
(o anel verde composto sobre a sombra virou laranja escuro na conversão verde→laranja).
Recompõe SÓ a zona onde o texto sai do balão (JP transparente ou sombra ali; pixel ≠ JP), na ordem do JP:
  sombra do JP → anel na cor do núcleo da borda do JP (percentil 5 do núcleo opaco, D2 d79902), α = clip(R − d + 0,5) com R = 1,6
  (mesmo raio e distância de tukkomi.anel_verde): núcleo OPACO (α 255) e antisserrilhado só na borda externa → texto intacto.
Pixels de texto (acromáticos, α ≥ 192), corpo do balão JP (fundo, borda, □) e tudo fora da zona ficam intactos.
Uso: build/venv/bin/python anel_continuo_baloes_01dez.py NOME [...]   (base = arquivo do manifesto 22NOV_ab se aprovado; senão contorno 30/11 / reservado v1)
Saída: candidatas/d2/anel_continuo_01dez/<NOME>_v2.png (reservado) ou <NOME>_anel_01dez.png (aprovado) (0444; recusa sobrescrever) + medidas.json"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_anel_escurecido_01dez as Q  # noqa: E402
A = Q.A
IF = Q.IF; OUT = IF / "candidatas/d2/anel_continuo_01dez"; R_VERDE = 1.6


MAN = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ab.tsv"
B91 = Path("/home/mike/Documentos/Oreimo/traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/BALOES_91.tsv")


def no_manifesto(nome):
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if c[0] == "2" and c[1] == f"{nome}.gim":
            return Path(c[5])


def base_de(nome):
    """Aprovado: arquivo vigente no manifesto 22NOV_ab. Reservado: contorno 30/11 se existir, senão v1 de 29/11."""
    m = no_manifesto(nome)
    if m:
        return m
    for p in (IF / f"candidatas/contorno_baloes_30nov/d2/{nome}.png", IF / f"candidatas/d2/baloes_reservados_29nov/final/{nome}_v1.png"):
        if p.exists():
            return p


# texto aprovado depois da F14 (ETAPA_GRAFICA_CONJUNTA_13NOV/ALTERACOES_LINGUISTICAS.tsv, orientação do Mike de 14/11)
TEXTO_POSTERIOR = {"DSAO_0003TB": "Era só vir como Bajeena"}


def texto_de(nome):
    import baloes_reservados_d2_29nov as BR
    if nome in TEXTO_POSTERIOR:
        return TEXTO_POSTERIOR[nome]
    if nome in BR.TEXTOS:
        return BR.TEXTOS[nome]
    import csv
    for r in csv.DictReader(B91.open(encoding="utf-8"), delimiter="\t"):
        if r["imagem"] == nome:
            return r["pt_final"]


def saida_de(nome):
    return OUT / (f"{nome}_anel_01dez.png" if no_manifesto(nome) else f"{nome}_v2.png")


def corrigir(nome):
    pb = base_de(nome); j = np.array(Image.open(Q.jp_de("2", nome)).convert("RGBA")).astype(int)
    a = np.array(Image.open(pb).convert("RGBA")).astype(int)
    hb = A.cor_borda(j); _, _, col, croma = A.classes(j)
    nucleo = col & (j[..., 3] >= 250) & (croma >= 120) & (np.abs((A.hue(j) - hb + 180) % 360 - 180) <= 30)
    vs = j[nucleo][:, :3]; cor = vs[np.argsort(vs.max(-1))[: max(1, len(vs) // 20)]]          # 5 % mais escuros do núcleo
    cor = np.array([int(np.median(cor[:, k])) for k in range(3)])
    jcroma = j[..., :3].max(-1) - j[..., :3].min(-1)
    jsombra = (jcroma < 24) & (j[..., 3] < 236) & (j[..., 3] > 0)
    from scipy import ndimage as ndi
    corpo = ndi.binary_fill_holes((j[..., 3] >= 128) & ~jsombra)      # forma do balão JP com o miolo (a metade de baixo é translúcida)
    fora = ~corpo & ((j[..., 3] < 128) | jsombra)
    T = camada_texto(nome)                                         # camada EXATA do texto (contorno branco + letra), sem brilho
    op = T[..., 3] == 255; ach = (a[..., :3].max(-1) - a[..., :3].min(-1)) < 30
    alinh = int((op & ach).sum()) / max(int(op.sum()), 1)
    if alinh < 1:                                                  # trava: a camada recalculada tem de coincidir com o PT
        raise SystemExit(f"{nome}: camada de texto não coincide com o PT ({alinh:.4f}); nada gravado")
    ta = T[..., 3] / 255.0
    cheio = T[..., 3] > 128                                        # = tukkomi.anel_verde
    if not (cheio & fora).any():
        return None
    d = cv2.distanceTransform((~cheio).astype(np.uint8), cv2.DIST_L2, 5)
    al = np.clip(R_VERDE - d + 0.5, 0, 1)
    zona = fora & ((al > 0) | (ta > 0)) & (T[..., 3] < 255)        # texto opaco fica como está
    # ordem do JP: sombra (JP) → anel (núcleo opaco) → texto; "over" em float, como Image.alpha_composite
    def over(fc, fa, bc, ba):
        oa = fa + ba * (1 - fa)
        oc = (fc * fa[..., None] + bc * (ba * (1 - fa))[..., None]) / np.maximum(oa, 1e-6)[..., None]
        return oc, oa
    c1, a1 = over(np.broadcast_to(cor / 255.0, j[..., :3].shape), al, j[..., :3] / 255.0, np.where(jsombra, j[..., 3], 0) / 255.0)
    c2, a2 = over(T[..., :3] / 255.0, ta, c1, a1)
    novo = np.concatenate([np.round(c2 * 255), np.round(a2 * 255)[..., None]], -1).astype(int)
    out = a.copy(); out[zona] = novo[zona]
    if len(np.unique(out.reshape(-1, 4), axis=0)) > 256:          # P8: sem cores novas além do limite → cor mais próxima da paleta da base
        pal = np.unique(a.reshape(-1, 4), axis=0)
        z = out[zona]; dist = ((z[:, None, :] - pal[None, :, :]) ** 2 * np.array([1, 1, 1, 2])).sum(-1)
        out[zona] = pal[dist.argmin(1)]
    return pb, a, out, zona, cor


def camada_texto(nome):
    """Mesma geometria de tukkomi.desenhar_linha (raiz F14, via baloes_reservados_d2_29nov): contorno branco + letra, sombra=None."""
    import baloes_reservados_d2_29nov as BR
    from dataclasses import replace
    tk = BR.tukkomi; import arte_texto as at
    jp = tk.png_jp(nome); base, _ = tk.limpar(jp); txt = texto_de(nome)
    est = at.Estilo("jp_black", tk.TAM_PADRAO, tam_min=tk.TAM_PADRAO, cor=tk.PRETO, contornos=[(3, tk.BRANCO)],
                    sombra=(0, 0, 1.2, (255, 255, 255, 200)))
    f = at._fonte("jp_black", tk.TAM_PADRAO); h = f.getbbox("H", anchor="ls"); linha_base = tk.CY_TEXTO - (h[1] + h[3]) / 2
    t = f.getbbox(txt, anchor="ls"); cy = linha_base + (t[1] + t[3]) / 2; cx = tk.centro_botao(jp)
    m = np.array(at._bloco_mask(txt, est, tk.TAM_PADRAO)); colunas = np.where((m > 128).any(0))[0]
    px = int(round(cx - (colunas.min() + colunas.max()) / 2)); caixa = (px, cy - 60, px + m.shape[1], cy + 60)
    cam = Image.new("RGBA", base.size, (0, 0, 0, 0)); at.escrever(cam, caixa, txt, replace(est, sombra=None), tam=tk.TAM_PADRAO)
    return np.array(cam).astype(int)


def main():
    OUT.mkdir(exist_ok=True); mf = OUT / "medidas.json"; med = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    for nome in sys.argv[1:]:
        r = corrigir(nome)
        if r is None:
            print(nome, "sem texto fora do balão"); continue
        pb, a, out, zona, cor = r
        dst = saida_de(nome); assert not dst.exists(), dst
        Image.fromarray(out.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
        mud = (out != a).any(-1)
        cores = len(np.unique(out.reshape(-1, 4), axis=0))
        med[nome] = dict(base=str(pb), cor_anel="%02x%02x%02x" % tuple(cor), zona_px=int(zona.sum()), alterados_px=int(mud.sum()), cores=cores)
        print(nome, med[nome])
    mf.write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
