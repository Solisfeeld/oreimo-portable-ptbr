#!/usr/bin/env python3
"""FOLHA (22/11) — espaçamentos A–M e M–E com a M2A intacta: atual · VA · VB · VC. Vizinho mais próximo. Só leitura."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; C = OUT / "candidatas/_ICONES_SISTEMA"; FO = OUT / "folhas"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
NOMES = {"atual": "M2A ATUAL (M x 99)", "VA": "VA — M x 100, ENTO +1", "VB": "VB — M x 100, ENTO +2", "VC": "VC — VB recentralizada (tudo −1 px; V em x 85)"}


def main():
    R = json.load(open(C / "espacos_M2A.json"))
    ic = {d: {"atual": Image.open(C / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2A_22nov.png").convert("RGB")} for d in ("D1", "D2")}
    for d in ("D1", "D2"):
        for v in ("VA", "VB", "VC"):
            ic[d][v] = Image.open(C / f"{d}_save_ICON0_DADOS_DE_SALVAMENTO_M2A_{v}_22nov.png").convert("RGB")
    apr = Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB")
    def resumo(v):
        p = R[v]["pares"]; return (f"A–M {p['AM']['valor']} (x {p['AM']['coluna']}, vão {p['AM']['vao_nucleos']}) · M–E {p['ME']['valor']} (x {p['ME']['coluna']}, vão {p['ME']['vao_nucleos']}) · "
                                   f"margens {R[v]['margens']['esq']}/{R[v]['margens']['dir']}")
    ap = R["aprovada_DADOS_DE_INSTALACAO"]
    P = [rot("SALVAMENTO — espaçamentos A–M e M–E com a M2A INTACTA (só translações horizontais) · D1 (o D2 tem a mesma cobertura) · candidatas, nada aprovado", 4200, FL.FB, 24),
         rot("coluna de separação = a coluna mais clara entre as 2 letras (máx. da cobertura nas linhas 64–74; 0 = limpa). Legenda APROVADA (DADOS DE INSTALAÇÃO): " +
             " · ".join(f"{k} {v['valor']}" for k, v in ap.items() if v["vao_nucleos"] <= 2), 4200, FL.FT, 17)]
    for v in NOMES:
        P.append(rot(f"{NOMES[v]}: {resumo(v)}", 4200, FL.FT, 18))
    bx = (89, 62, 116, 77)
    for e in (12, 24, 48):
        P.append(rot(f"A–M–E (x 89–115) {e}×", 400, FL.FB, 20))
        q = [pilha([rot(NOMES[v], 500), grade(z(ic["D1"][v], bx, e), e)], 2) for v in NOMES]
        P.append(lado(q, 30) if e == 12 else pilha([lado(q[:2], 30), lado(q[2:], 30)], 20))
    P.append(rot("referência — legenda aprovada, mesmo trecho de tipos 'T-A-L-A' (x 85–112), 12× e 24×", 4200, FL.FB, 20))
    P.append(lado([grade(z(apr, (85, 62, 112, 77), 12), 12), grade(z(apr, (85, 62, 112, 77), 24), 24)], 30))
    for e in (1, 4):
        P.append(rot(f"SALVAMENTO completo {e}× (x 60–144)", 400, FL.FB, 20))
        for d in ("D1", "D2"):
            P.append(lado([pilha([rot(f"{d} {NOMES[v]}", max(340, 84 * e)), z(ic[d][v], (60, 58, 144, 80), e)], 2) for v in NOMES], 30))
    for e in (1, 4):
        P.append(rot(f"ÍCONES COMPLETOS {e}× (com a legenda aprovada DADOS DE INSTALAÇÃO ao lado)", 600, FL.FB, 20))
        for d in ("D1", "D2"):
            ins = apr if d == "D1" else Image.open(C / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png").convert("RGB")
            P.append(lado([pilha([rot(f"{d} {NOMES[v]}", max(340, 144 * e)), z(ic[d][v], (0, 0, 144, 80), e)], 2) for v in NOMES] +
                          [pilha([rot(f"{d} DADOS DE INSTALAÇÃO", max(340, 144 * e)), z(ins, (0, 0, 144, 80), e)], 2)], 30))
    o = FO / "M2A_ESPACOS_variantes_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
