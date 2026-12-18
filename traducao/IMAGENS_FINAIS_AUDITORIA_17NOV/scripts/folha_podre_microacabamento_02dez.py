#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (R final) × PT microacabamento × PT microacabamento + teste P–O (O −0,5 px).
Ícone 1×/3×/6×; lettering, fundo, contorno e cabinhos isolados; detalhes das regiões corrigidas 12×/24×; regiões conferidas e mantidas;
mapa dos px alterados (azul = contraste do vórtice nas contraformas/frestas; laranja = deslocamento do O).
  build/venv/bin/python folha_podre_microacabamento_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_microacabamento_02dez"; A = C / "podre_R_final_02dez"; PPd = C / "podre_P_polimento_02dez"; LCd = C / "podre_letras_cabinhos_02dez"
FD = C / "podre_fundo_definitivo_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
JP = B / "jp/image_ornament__ORN149.gim.png"; EN = B / "en/image_ornament__ORN149.gim.png"
cols = [("JP", {"o": JP, "l": V, "f": V, "h": V, "c": V, "m": V}),
        ("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "f": V, "h": LCd / "plumas_en_origem.png", "c": LCd / "plumas_en_origem.png", "m": V}),
        ("PT atual (R final)", {"o": A / "ORN149_ornament_final.png", "l": A / "lettering_isolado.png", "f": PPd / "fundo_limpo.png",
                                "h": A / "contorno_fumaca_visivel.png", "c": A / "cabinhos_isolados.png", "m": V}),
        ("PT microacabamento", {"o": X / "ORN149_ornament_micro.png", "l": X / "lettering_micro.png", "f": X / "fundo_micro.png",
                                "h": X / "contorno_fumaca_micro.png", "c": X / "cabinhos_micro.png", "m": X / "px_alterados_micro.png"}),
        ("PT micro + teste P–O (O −0,5 px)", {"o": X / "ORN149_ornament_micro_PO.png", "l": X / "lettering_micro_PO.png", "f": X / "fundo_micro_PO.png",
                                              "h": X / "contorno_fumaca_micro_PO.png", "c": X / "cabinhos_micro_PO.png", "m": X / "px_alterados_micro_PO.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("letras 12×", "o", 12, (48, 0, 128, 66)),
       ("CORRIGIDO: P–O sob o bojo 24×", "o", 24, (54, 22, 76, 42)), ("CORRIGIDO: miolo do O 24×", "o", 24, (64, 22, 84, 44)),
       ("CORRIGIDO: miolo do P 24×", "o", 24, (54, 8, 70, 26)), ("CORRIGIDO: miolos D/R 24×", "o", 24, (80, 22, 106, 50)),
       ("conferido, mantido: perna do R 24×", "o", 24, (92, 46, 104, 62)), ("conferido, mantido: E 24×", "o", 24, (100, 36, 124, 62)),
       ("conferido, mantido: vórtice inf. dir. 12×", "o", 12, (84, 74, 128, 112)),
       ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)), ("fundo isolado 3×", "f", 3, None),
       ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)), ("cabinhos isolados 6× (EN: camada vermelha)", "c", 6, (44, 0, 128, 68)),
       ("px alterados 4× (azul: contraste; laranja: O)", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × PT microacabamento × PT micro + teste P–O", IF / "folhas/ORN149_PODRE_microacabamento_02dez.png")
