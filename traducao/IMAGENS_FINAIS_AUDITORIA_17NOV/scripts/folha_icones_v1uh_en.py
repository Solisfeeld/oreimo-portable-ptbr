#!/usr/bin/env python3
"""Folha final (22/11, 4ª rodada): V1U × V1UH (retoque horizontal) × EN original ('Disc' restaurado) — 6 ícones a 1× e círculos a 12×."""
import json, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import icones_disco_v1_unificado as U  # noqa: E402
from folha_icones_disco_v1u import txt, pilha, lado, rot, z, grade, FB, FT  # noqa: E402

OUT = U.OUT; FOLHA = OUT / "folhas/ICONES_V1U_V1UH_EN_22nov.png"
r = json.load(open(OUT / "candidatas/_ICONES_DISCO_V1UH/v1uh_e_en.json")); v1u = json.load(open(OUT / "candidatas/_ICONES_DISCO_V1U/v1u.json"))["icones"]
nomes = ["V1U (referência)", "V1UH (retoque horizontal)", "EN original (alternativa)"]; ks = list(U.ocorrencias())
V = {k: [Image.open(OUT / v1u[k]["arquivo"]).convert("RGB"), Image.open(OUT / r["V1UH"][k]["arquivo"]).convert("RGB"), Image.open(OUT / r["EN"][k]["arquivo"]).convert("RGB")] for k in ks}
bl = [txt(["Círculos pequenos 144×80 — V1U × V1UH × 'Disc' EN original — última tentativa, 22/11"], FB),
      txt(["V1UH = V1U com 1 único pixel a menos: o canto superior esquerdo do D (cobertura 0,90) vira cor do círculo; mesmo retoque nos 6 (matriz única).",
           "Posição, linha de base e separação do número = V1U (não sobe nem desce). EN = círculo original (JP, 'Disc 1/2') restaurado pixel a pixel",
           "sobre o ícone PT aprovado; legendas 'DADOS DE INSTALAÇÃO/SALVAMENTO' e o resto do ícone intactos. Nenhuma das duas está aprovada."]),
      txt(["A — 1×"], FB), pilha([lado([txt([k], FT, larg=170)] + [rot(V[k][i], nomes[i]) for i in range(3)], 24) for k in ks], 6), txt(["B — círculos a 12× (sem interpolação)"], FB)]
lin = []
for k in ks:
    y = v1u[k]["palavra"]["y"][0]; box = (125, y - 4, 144, y + 15); h = r["V1UH"][k]
    nota = txt([k, "", "V1UH:", "D → borda esq. (px livres, por linha):", "  " + ", ".join(f"y{a}: {b}" for a, b in h["px_livres_D_a_borda_esq_por_linha"].items()),
                "'o' → borda dir.:", "  " + ", ".join(f"y{a}: {b}" for a, b in h["px_livres_o_a_borda_dir_por_linha"].items()) + " (= V1U)",
                f"linhas livres até o número: {h['linhas_livres_ate_numero']} (= V1U)", f"px ≠ V1U: {h['px_alterados_vs_V1U']}",
                f"EN: {r['EN'][k]['px_restaurados']} px restaurados; círculo = original: {'sim' if r['EN'][k]['circulo_igual_ao_original'] else 'NÃO'}"], FT, larg=360)
    lin.append(lado([nota] + [rot(grade(z(V[k][i], box, 12), 12), nomes[i]) for i in range(3)], 14))
bl.append(pilha(lin, 8)); f = pilha(bl, 12); f.save(FOLHA); print(FOLHA, f.size)
