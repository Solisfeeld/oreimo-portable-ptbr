#!/usr/bin/env python3
"""ZIP de pendências — 3ª versão de 30/11 (lote final do 'Pegou!' aplicado; aguarda aprovação visual). Derivado da 2ª versão de 30/11 (depois da rejeição da candidata 'area' do 'Pegou!' e da decisão sobre os vídeos).
= montar_zip_pendencias_30nov.py com: pasta 2 trazendo a MATRIZ CORRIGIDA 'faixa' (a 'area' sai: REJEITADA, expandia o preenchimento);
pasta 5 sem os vídeos (decisão do Mike 30/11: manter originais). Recusa sobrescrever."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import montar_zip_pendencias_30nov as Z  # noqa: E402

Z.OUT = Z.PF / "OREIMO_PENDENCIAS_GRAFICAS_30NOV_c.zip"
PEG = Z.T / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
g = {nome: [nome, leia, arqs] for nome, leia, arqs in Z.GRUPOS}
g["2_PRECISA_CORRECAO"][1] = """Só CUT_ORN100 / CUT_ORN101 (D2): recompor com o SIM/NÃO do Figma + o 'Pegou!' final — bloqueado até o envio dos PNGs (pasta 5).
O 'Pegou!' saiu daqui: matriz aprovada e lote aplicado (pasta 3b)."""
g["2_PRECISA_CORRECAO"][2] = []
LOTE = Z.T / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov"
g["3b_PEGOU_LOTE_AGUARDA_APROVACAO"] = ["3b_PEGOU_LOTE_AGUARDA_APROVACAO", """'PEGOU!' — LOTE FINAL aplicado (30/11): 117 texturas (D1 63 + D2 45 + 9 Records), matriz aprovada pelo Mike
(polida + 'e' +1 px + miolo do 'u' + olho do 'e' + topo simétrico). Exceções: D1 CUT_ORN47 (edição do Mike), D2 CUT_ORN100/101 (Figma).
Conferência 117/117 (PNG→GIM→PNG 0 px). Falta: aprovação visual do lote completo → manifesto 22NOV_l.
PNGs completos no ZIP do lote: traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov/PEGOU_lote_final_30nov.zip""",
    [(LOTE / "FOLHA_CONTATO_D1_lote_final_30nov.png", None), (LOTE / "FOLHA_CONTATO_D2_lote_final_30nov.png", None)]]
g["5_DEPENDE_DO_MIKE"][1] = g["5_DEPENDE_DO_MIKE"][1].split("* Vídeos com texto JP")[0] + \
    "Vídeos (D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA): DECIDIDO 30/11 — permanecem originais (o EN não traduziu nem legendou)."
ordem = [n for n, _, _ in Z.GRUPOS]; ordem.insert(ordem.index('3_AGUARDA_APROVACAO_VISUAL') + 1, '3b_PEGOU_LOTE_AGUARDA_APROVACAO')
Z.GRUPOS = [tuple(g[n]) for n in ordem]
Z.INDICE = Z.INDICE.replace("Pendências gráficas — 30/11/2026 (depois do manifesto 22NOV_k)", "Pendências gráficas — 30/11/2026, 3ª versão (lote final do 'Pegou!' aplicado)") \
    .replace("2_PRECISA_CORRECAO — 'Pegou!' (D1 63 + D2 45 + 9 dos Records; candidata da matriz por área aguarda aprovação) e CUT_ORN100/101 (dependem do SIM/NÃO).",
             "2_PRECISA_CORRECAO — só CUT_ORN100/101 (dependem do SIM/NÃO).\n3b_PEGOU_LOTE_AGUARDA_APROVACAO — lote final do 'Pegou!' (117 texturas) aplicado; folhas de contato D1/D2; aguarda aprovação visual.") \
    .replace("decisões ORN126, bd_thelp01, vídeos.", "decisões ORN126, bd_thelp01 (vídeos: decidido manter originais).")
Z.main()
