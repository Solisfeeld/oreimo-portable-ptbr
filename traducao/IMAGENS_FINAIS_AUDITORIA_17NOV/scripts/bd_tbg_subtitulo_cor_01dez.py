#!/usr/bin/env python3
"""D2 bd_tbg — subtítulo PT, ACABAMENTO CROMÁTICO (01/12, pedido do Mike). CANDIDATA v2; nada integrado; v1 preservada.

Diagnóstico (v1 = candidatas/d2/bd_tbg_subtitulo_01dez.png): a cor-base já era a do JP, mas a DISTRIBUIÇÃO dos tons não — a Jost
amostrada 8×8 deixa mais pixels de franja quase brancos e menos meios-tons fortes (cobertura média 0,486 contra 0,529 no romaji JP)
→ rosa visualmente menos intenso.

Correção (só cor; geometria intacta):
  * suporte = EXATAMENTE os pixels de texto da v1 (nenhum pixel novo, nenhum removido → letras não engrossam);
  * ordem dos tons preservada: cada pixel recebe, pelo seu quantil de cobertura na v1, a cobertura do MESMO quantil no romaji JP
    (equalização de histograma JP → PT; a forma de cada letra continua a da Jost);
  * a cor final é a do pixel do romaji JP com a cobertura mais próxima (paleta de tons tirada DIRETAMENTE do romaji: 111 cores,
    núcleo 255,100,169 = o do ■) — mesmas cores, saturação e tons intermediários do antisserrilhado do JP;
  * onde o texto toca o antisserrilhado do ■ (coluna 229), as coberturas se somam como na v1;
  * fonte, corpo, espaçamento, posição, ■, logotipo e limpeza: byte a byte a v1 / o JP.
Saída: candidatas/d2/bd_tbg_subtitulo_cor_01dez.png + medidas_bd_tbg_subtitulo_cor_01dez.json (0444; recusa sobrescrever).
  build/venv/bin/python bd_tbg_subtitulo_cor_01dez.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bd_tbg_subtitulo_01dez as B  # noqa: E402

V1 = B.SAI; SAI = B.C / "bd_tbg_subtitulo_cor_01dez.png"; MED = B.C / "medidas_bd_tbg_subtitulo_cor_01dez.json"


def cob(a):
    return np.clip((255 - a[..., 1].astype(float)) / 155, 0, 1)


def stats(a, m):
    c = cob(a)[m]; rgb = a[m][:, :3].astype(float)
    s = (rgb.max(1) - rgb.min(1)) / np.maximum(rgb.max(1), 1)
    return dict(px=int(m.sum()), cobertura_media=round(float(c.mean()), 3), tinta_total=round(float(c.sum()), 1),
                px_c90=int((c >= 0.9).sum()), frac_c90=round(float((c >= 0.9).mean()), 3), px_c50=int((c >= 0.5).sum()),
                frac_franja_c20=round(float((c < 0.2).mean()), 3), saturacao_media=round(float(s.mean()), 3),
                histograma_cobertura_10=[int(v) for v in np.histogram(c, bins=np.r_[np.arange(0, 1, 0.1), 1.01])[0]],
                cor_media=[round(float(v), 1) for v in rgb.mean(0)])


def main():
    assert not SAI.exists() and not MED.exists()
    j = np.array(Image.open(B.JP).convert("RGBA")); v1 = np.array(Image.open(V1).convert("RGBA"))
    romaji, _ = B.mascaras_jp(j); q = np.zeros(romaji.shape, bool); q[B.QUAD] = True
    nw = lambda a: (a[..., :3] != 255).any(-1)
    tj = romaji & ~q & nw(j)                                       # romaji JP sem o ■
    cov = B.texto(j.shape[:2])
    tv = (cov > 0) & nw(v1) & ~q                                   # texto PT da v1 (fora do ■)
    tq = (cov > 0) & q                                             # texto PT sobre o antisserrilhado do ■
    # equalização por quantis (ordem estável pela cobertura da v1; empates desfeitos pela cobertura em alta resolução)
    cv = cob(v1)[tv]; ordem = np.lexsort((cov[tv], cv)); qv = np.empty(len(cv)); qv[ordem] = (np.arange(len(cv)) + 0.5) / len(cv)
    cj = np.sort(cob(j)[tj]); novo_c = np.interp(qv, (np.arange(len(cj)) + 0.5) / len(cj), cj)
    # paleta de tons do romaji JP: cobertura → cor real do JP
    pal = np.unique(j[tj][:, :3], axis=0); pc = np.clip((255 - pal[:, 1].astype(float)) / 155, 0, 1)
    escolha = lambda c: pal[np.abs(pc[None, :] - c[:, None]).argmin(1)]
    out = v1.copy()
    out[np.where(tv)] = np.c_[escolha(novo_c), np.full(len(novo_c), 255)]
    # pixels do texto sobre o antisserrilhado do ■: a cobertura do texto passa pela mesma curva, somada à do ■ (como na v1)
    if tq.any():
        ct = np.interp(cov[tq], np.sort(cov[tv]), np.sort(novo_c))
        cb = cob(j)[tq]; c = 1 - (1 - cb) * (1 - ct)
        out[np.where(tq)] = np.c_[escolha(c), np.full(len(c), 255)]
    out = out.astype(np.uint8)
    mud = (out != v1).any(-1); assert not (mud & ~(tv | tq)).any()                       # só os pixels de texto da v1
    assert (nw(out) == nw(v1)).all()                                                      # suporte idêntico (não engrossa)
    assert len(np.unique(out.reshape(-1, 4), axis=0)) <= 256
    fora = (out != j).any(-1); fora[B.FAIXA] = False; assert not fora.any()
    Image.fromarray(out, "RGBA").save(SAI); SAI.chmod(0o444)
    qc = q & nw(j) & (cob(j) >= 0.97)
    med = dict(base=str(V1), saida=str(SAI), px_alterados_vs_v1=int(mud.sum()), px_fora_do_texto_alterados=0, suporte_identico_v1=True,
               paleta_romaji_jp_cores=int(len(pal)), cores_textura=int(len(np.unique(out.reshape(-1, 4), axis=0))),
               JP=stats(j, tj), v1=stats(v1, tv), v2=stats(out, tv),
               quadrado_nucleo=[int(v) for v in np.median(j[qc][:, :3], 0)],
               nucleo_subtitulo=dict(JP=[int(v) for v in np.median(j[tj & (cob(j) >= 0.97)][:, :3], 0)],
                                     v1=[int(v) for v in np.median(v1[tv & (cob(v1) >= 0.97)][:, :3], 0)] if (tv & (cob(v1) >= 0.97)).any() else None,
                                     v2=[int(v) for v in np.median(out[tv & (cob(out) >= 0.97)][:, :3], 0)]))
    MED.write_text(json.dumps(med, ensure_ascii=False, indent=1)); MED.chmod(0o444)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
