#!/usr/bin/env python3
"""Correção das interrupções do contorno colorido dos balões (30/11, pedido do Mike) — CANDIDATAS; nada integrado; aprovados intactos.

Causa (comum ao D1 e ao D2): tukkomi.anel_verde() mantém intacto todo pixel do balão com α ≥ 128 — inclusive a SOMBRA escura
semitransparente dos espinhos. Onde o texto PT sai do balão e o seu contorno branco encosta nessa sombra, o anel colorido (verde no
D1, laranja no D2) não é desenhado: o branco toca direto a sombra cinza (ou a transparência). No JP é sempre branco → anel → sombra.

Correção (só nos pixels comprovados pela auditoria — auditar_contorno_baloes_30nov.auditar):
  1) cada pixel da interrupção (sombra escura/transparência colada ao branco, ausente no JP, em trecho que encosta no contorno colorido) recebe a
     cor do anel ADJACENTE (RGBA mais frequente, num raio de 6 px, entre os pixels do anel que ficam entre o branco e o lado de fora, α ≥ 240) — mesma cor,
     opacidade e espessura (1 px cheio) do anel adjacente;
  2) pixels de anel ESCURECIDOS pela sombra (mesma matiz, valor < 85 % do anel cheio), colados ao branco e contíguos (8-viz.) a
     uma interrupção, são a transição da mesma falha: recebem a mesma cor cheia. A franja clara (anel misturado ao branco,
     antisserrilhado legítimo) não é tocada.
Nenhuma cor nova: a cor usada já existe na textura (paleta P8 preservada). Texto, fonte, sombras, forma e todo o resto: byte a byte.
Uso: build/venv/bin/python corrigir_contorno_baloes_30nov.py   → candidatas/contorno_baloes_30nov/d{1,2}/<RECURSO>.png (0444) + medidas.json"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_contorno_baloes_30nov as A  # noqa: E402

OUT = A.IF / "candidatas/contorno_baloes_30nov"
K4 = ndi.generate_binary_structure(2, 1); K8 = np.ones((3, 3), bool)


def mascaras(d, nome, p_path):
    r = A.auditar(d, nome, p_path)
    p = np.array(Image.open(p_path).convert("RGBA")).astype(int)
    jpp = next(q / f"image_tukkomi__{nome}.gim.png" for q in A.JP[d] if (q / f"image_tukkomi__{nome}.gim.png").exists())
    j = np.array(Image.open(jpp).convert("RGBA")).astype(int)
    h0 = r["matiz_borda_jp"]
    bj, lj, cj, _ = A.classes(j); bp, lp, cp, crp = A.classes(p)
    hp = A.hue(p); anel_p = cp & (A.dist_h(hp, h0) <= 30)
    def fora(a):
        cr = a[..., :3].max(-1) - a[..., :3].min(-1)
        return (a[..., 3] < 40) | ((cr < 24) & (a[..., :3].mean(-1) < 170) & (a[..., 3] < 236))
    branco = bp & (p[..., 3] >= 200); junto_branco = ndi.binary_dilation(branco, K4)
    fp = fora(p) & junto_branco
    fj = fora(j) & ndi.binary_dilation(bj & (j[..., 3] >= 200), K4)
    cand = fp & ~(fj & (np.abs(p - j).max(-1) <= 8))
    # componentes (8-viz.) da interrupção que encostam no contorno colorido (até 2 px): o trecho inteiro entra, mesmo o miolo
    lab, n = ndi.label(cand, K8); perto = ndi.binary_dilation(anel_p, iterations=2)
    ok = np.zeros(n + 1, bool); ok[np.unique(lab[cand & perto])] = True; ok[0] = False
    gap = ok[lab]
    # cor do anel: a do anel ADJACENTE ao trecho, na mesma posição estrutural (entre o branco e o lado de fora), α ≥ 240
    cheio = anel_p & (p[..., 3] >= 240) & (crp >= 120) & junto_branco
    estrut = cheio & ndi.binary_dilation(fora(p), K8)
    moda = lambda m: (lambda c, k: c[k.argmax()])(*np.unique(p[m].reshape(-1, 4), axis=0, return_counts=True))
    glob = moda(estrut) if estrut.any() else moda(cheio)
    cmap = np.zeros(p.shape, int); escuro = np.zeros(gap.shape, bool); cores = []
    lab2, n2 = ndi.label(gap, K8)
    for i in range(1, n2 + 1):
        ys, xs = np.where(lab2 == i); win = np.zeros_like(gap); win[max(ys.min() - 6, 0):ys.max() + 7, max(xs.min() - 6, 0):xs.max() + 7] = True
        cor = moda(estrut & win) if (estrut & win).any() else moda(cheio & win) if (cheio & win).any() else glob
        comp = lab2 == i; cmap[comp] = cor; cores.append(cor.tolist())
        esc_c = anel_p & junto_branco & (p[..., :3].max(-1) < 0.85 * cor[:3].max()) & ~gap     # anel escurecido pela sombra
        le, _ = ndi.label(esc_c | comp, K8); esc = (le == le[ys[0], xs[0]]) & esc_c                 # a corrida contígua ao trecho
        cmap[esc] = cor; escuro |= esc
    return p, gap, escuro, cmap, r, cores


def main():
    res = {}
    for d, nome, path, origem in A.universo():
        p, gap, escuro, cmap, r, cores = mascaras(d, nome, path)
        if not gap.any():
            continue
        alvo = gap | escuro; q = p.copy(); q[alvo] = cmap[alvo]
        assert {tuple(c) for c in q[alvo]} <= {tuple(c) for c in p.reshape(-1, 4)}       # nenhuma cor nova
        assert len(np.unique(q.reshape(-1, 4), axis=0)) <= 256
        o = OUT / f"d{d}" / f"{nome}.png"; o.parent.mkdir(parents=True, exist_ok=True); assert not o.exists(), o
        Image.fromarray(q.astype(np.uint8), "RGBA").save(o); o.chmod(0o444)
        np.save(OUT / f"d{d}" / f"mapa_{nome}.npy", alvo)
        res[f"{d}/{nome}"] = dict(origem=origem, base=str(path), saida=str(o), cores_anel=sorted({tuple(c) for c in cores}), px_interrupcao=int(gap.sum()),
                                  px_anel_escurecido=int(escuro.sum()), px_alterados=int((q != p).any(-1).sum()))
    j = OUT / "medidas.json"; assert not j.exists(); j.write_text(json.dumps(res, ensure_ascii=False, indent=1)); j.chmod(0o444)
    for d in ("1", "2"):
        rs = [v for k, v in res.items() if k.startswith(d + "/")]
        print(f"D{d}: {len(rs)} balões corrigidos; px alterados {sum(v['px_alterados'] for v in rs)} "
              f"(interrupção {sum(v['px_interrupcao'] for v in rs)}, anel escurecido {sum(v['px_anel_escurecido'] for v in rs)})")


if __name__ == "__main__":
    main()
