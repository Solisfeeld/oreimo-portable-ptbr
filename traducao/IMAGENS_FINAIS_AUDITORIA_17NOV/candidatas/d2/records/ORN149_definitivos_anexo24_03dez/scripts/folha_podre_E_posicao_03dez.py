#!/usr/bin/env python3
"""Folhas (03/12): ORN149 PODRE — reposicionamento do E (anexo 20 do Mike). Só leitura.
  H  EN (ROTTEN) × PT atual × retoque do Mike × PT com o E reposicionado: 1×, 3×, 6× (ícone inteiro) e 12×, 24× (região R–E)
  I  mapa dos px alterados, diferença, E 8× (antes/depois), contorno+fumaça antes/depois, lettering
  build/venv/bin/python folha_podre_E_posicao_03dez.py"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_derivados_definitivos_02dez import IF, C, B, cel, folha, rgba, pm  # noqa: E402

D = C / "podre_E_posicao_03dez"; DEF = C / "ORN149_definitivos_03dez"
ANEXO = IF / "referencias_mike/ORN149_ref_E_posicao_anexo20_03dez.png"; OX, OY = 38, 7
RE12 = (86, 26, 128, 68)          # (x0, y0, x1, y1) região R–E a 12×
RE24 = (96, 32, 128, 66)          # região do E a 24×


def anexo_cel(esc, caixa=None):
    """anexo na resolução nativa (3×) posicionado na grade do ícone; fora do anexo = cinza escuro"""
    a = np.array(Image.open(ANEXO).convert("RGB")).astype(float); cv = np.full((384, 384, 3), 70.0)
    cv[OY:OY + a.shape[0], OX:OX + a.shape[1]] = a[: 384 - OY, : 384 - OX]
    x0, y0, x1, y1 = caixa or (0, 0, 128, 128); cv = cv[3 * y0:3 * y1, 3 * x0:3 * x1]
    if esc == 1:
        h, w = cv.shape[:2]; cv = cv.reshape(h // 3, 3, w // 3, 3, 3).mean((1, 3))
    elif esc % 3 == 0:
        cv = np.kron(cv, np.ones((esc // 3, esc // 3, 1)))
    if esc >= 12:
        g = esc; cv[::g] *= 0.86; cv[:, ::g] *= 0.86
    return Image.fromarray(np.clip(np.round(cv), 0, 255).astype(np.uint8))


def main():
    med = json.loads((D / "medidas.json").read_text(encoding="utf-8"))
    en = B / "en/image_ornament__ORN149.gim.png"; atual = DEF / "ORN149_ornament.png"; novo = D / "ORN149_ornament_E_posicao.png"
    lin = [(f"ícone 128×128\n{e}×", [cel(en, e), cel(atual, e), anexo_cel(e), cel(novo, e)]) for e in (1, 3, 6)]
    lin.append(("região R–E\n12×\ny 26–67, x 86–127", [cel(en, 12, RE12), cel(atual, 12, RE12), anexo_cel(12, RE12), cel(novo, 12, RE12)]))
    lin.append(("E\n24×\ny 32–65, x 96–127", [cel(en, 24, RE24), cel(atual, 24, RE24), anexo_cel(24, RE24), cel(novo, 24, RE24)]))
    a, e = med["aplicado"], med["espaco_R_E"]
    folha(["EN (ROTTEN)", "PT atual (definitivo 03/12)", "retoque do Mike (anexo 20, 3× nativo)", "PT — E reposicionado (candidata)"], lin,
          "ORN149 PODRE — reposicionamento do E pelo retoque do Mike (03/12) — candidata, não formalizada",
          D / "ORN149_PODRE_E_posicao_H_03dez.png",
          [f"Medido no anexo (só o desenho do E; guias brancas do Paint fora): dx {med['medida_no_anexo']['dx']:+.2f} px, dy {med['medida_no_anexo']['dy']:+.2f} px, "
           f"rotação {med['medida_no_anexo']['theta_graus']:+.2f}° (escala livre {med['medida_no_anexo']['escala_livre']}: tamanho igual).",
           f"Aplicado: dx {a['dx_px']:+.3f} px, dy {a['dy_px']:+.3f} px, rotação 0° — a máscara 8× do E deslocada inteira (desenho, tamanho e peso idênticos; "
           f"eixo {med['E']['antes']['eixo_principal_graus']}° → {med['E']['depois']['eixo_principal_graus']}°).",
           f"Espaço R–E: menor distância {e['antes']['menor_distancia_px']} → {e['depois']['menor_distancia_px']} px; folga horizontal mín. "
           f"{e['antes']['folga_horizontal_px']['min']} → {e['depois']['folga_horizontal_px']['min']} px, mediana {e['antes']['folga_horizontal_px']['mediana']} → "
           f"{e['depois']['folga_horizontal_px']['mediana']} px.",
           f"{med['px_alterados']} px alterados (y {med['caixa_alterada'][0]}–{med['caixa_alterada'][1]}, x {med['caixa_alterada'][2]}–{med['caixa_alterada'][3]}); "
           f"P, O, D, R, personagem e caveira idênticos. Coluna 3: anexo na resolução dele (cinza escuro = fora do anexo); traços brancos = guias."])
    # ---- I: mapas e camadas
    b_, n_ = rgba(atual), rgba(novo); d = np.abs(pm(b_) - pm(n_)).max(-1)
    alt = rgba(D / "px_alterados_E_posicao.png")
    t = np.clip(d / 128, 0, 1); calor = np.dstack([np.where(d > 0, 255, 30 + 0.18 * pm(b_)[..., 0]), np.where(d > 0, 255 * t, 30 + 0.18 * pm(b_)[..., 1]),
                                                     np.where(d > 0, 0, 30 + 0.18 * pm(b_)[..., 2]), np.full(d.shape, 255.0)])
    E8 = rgba(D / "E_8x_posicao.png")
    c0, c1 = rgba(D / "contorno_fumaca_base.png"), rgba(D / "contorno_fumaca_E_posicao.png")
    l1 = rgba(D / "lettering_E_posicao.png")
    lin2 = [("ícone 3×", [cel(alt, 3, fundo=(0, 0, 0)), cel(calor, 3), cel(c0, 3, fundo=(0, 0, 0)), cel(c1, 3, fundo=(0, 0, 0))]),
            ("região R–E 12×", [cel(alt, 12, RE12, fundo=(0, 0, 0)), cel(calor, 12, RE12), cel(c0, 12, RE12, fundo=(0, 0, 0)), cel(c1, 12, RE12, fundo=(0, 0, 0))]),
            ("E 8× (máscara)\ncinza = R\nvermelho = só antes\nazul = só depois", [Image.fromarray(E8[..., :3].astype(np.uint8)), cel(l1, 3, fundo=(0, 0, 0)),
                                                                             cel(b_, 6, RE24, fundo=(255, 255, 255)), cel(n_, 6, RE24, fundo=(255, 255, 255))])]
    folha(["px alterados (laranja)", "|diferença| pré-mult. (amarelo = maior)", "contorno + fumaça ANTES", "contorno + fumaça DEPOIS"], lin2,
          "ORN149 — E reposicionado: mapa dos px alterados, diferença e efeitos (contorno vermelho e cabinho de fumaça)",
          D / "ORN149_PODRE_E_posicao_I_mapas_03dez.png",
          ["Linha 3: máscara 8× do E (y 30–65, x 86–127); lettering novo 3×; antes × depois 6× sobre branco.",
           f"Fumaça (massa) {med['efeitos']['contorno_fumaca']['fumaca_massa'][0]} → {med['efeitos']['contorno_fumaca']['fumaca_massa'][1]}; "
           f"contorno {med['efeitos']['contorno_fumaca']['contorno_massa'][0]} → {med['efeitos']['contorno_fumaca']['contorno_massa'][1]}; "
           f"brilho vermelho forte r<36: {med['efeitos']['brilho_vermelho_forte']['r_menor_36']}; fundo alterado {med['efeitos']['fundo']['px_diferentes']} px (só frestas)."])
    for n in ("ORN149_PODRE_E_posicao_H_03dez.png", "ORN149_PODRE_E_posicao_I_mapas_03dez.png"):
        dst = IF / "folhas" / n
        if not dst.exists():
            shutil.copy2(D / n, dst)


if __name__ == "__main__":
    main()
