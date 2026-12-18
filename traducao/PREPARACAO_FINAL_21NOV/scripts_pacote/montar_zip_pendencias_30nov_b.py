#!/usr/bin/env python3
"""ZIP de pendências — 2ª versão de 30/11 (depois da rejeição da candidata 'area' do 'Pegou!' e da decisão sobre os vídeos).
= montar_zip_pendencias_30nov.py com: pasta 2 trazendo a MATRIZ CORRIGIDA 'faixa' (a 'area' sai: REJEITADA, expandia o preenchimento);
pasta 5 sem os vídeos (decisão do Mike 30/11: manter originais). Recusa sobrescrever."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import montar_zip_pendencias_30nov as Z  # noqa: E402

Z.OUT = Z.PF / "OREIMO_PENDENCIAS_GRAFICAS_30NOV_b.zip"
PEG = Z.T / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
g = {nome: [nome, leia, arqs] for nome, leia, arqs in Z.GRUPOS}
g["2_PRECISA_CORRECAO"][1] = """'PEGOU!' — 117 texturas únicas a corrigir: D1 63 (129 entradas no RES.DAT) + D2 54 = 45 da propagação (90 entradas) + 9 dos Records
(102, 103, 120, 123, 124, 126, 146, 149, 155; 18 entradas). Os 9 Records NÃO estão dentro das 45. Fora: D1 CUT_ORN47 (edição do Mike; decisão dele)
e D2 CUT_ORN100/101 (dependem do SIM/NÃO do Figma).
Defeito: resíduo do fundo (salmão/vermelho) na faixa entre o preenchimento e o contorno branco.
Correção de 29/11 REJEITADA; candidata 'area' de 30/11 REJEITADA (dava à faixa a cobertura inteira da letra → laranja na faixa, letras mais cheias).
MATRIZ CORRIGIDA VIGENTE: 'faixa' (30/11) — máscara do preenchimento congelada (0 px alterados), faixa = transição do GET! JP (≤ 0,38 da cor do
preenchimento), contorno/sombra/fundo/arte intocados, sem requantização. Folha PEGOU_matriz_faixa_30nov.png (GET! | aprovado | area rejeitada | nova).
Próxima ação: Mike aprova a matriz → lote nos 117 → folha de contato do lote para conferência."""
g["2_PRECISA_CORRECAO"][2] = [(PEG / "PEGOU_matriz_faixa_30nov.png", None)]
g["5_DEPENDE_DO_MIKE"][1] = g["5_DEPENDE_DO_MIKE"][1].split("* Vídeos com texto JP")[0] + \
    "Vídeos (D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA): DECIDIDO 30/11 — permanecem originais (o EN não traduziu nem legendou)."
Z.GRUPOS = [tuple(g[n]) for n, _, _ in Z.GRUPOS]
Z.INDICE = Z.INDICE.replace("Pendências gráficas — 30/11/2026 (depois do manifesto 22NOV_k)", "Pendências gráficas — 30/11/2026, 2ª versão (matriz 'faixa' do 'Pegou!')") \
    .replace("2_PRECISA_CORRECAO — 'Pegou!' (D1 63 + D2 45 + 9 dos Records; candidata da matriz por área aguarda aprovação)",
             "2_PRECISA_CORRECAO — 'Pegou!' (117 texturas: D1 63 + D2 45 + 9 Records; matriz corrigida 'faixa' aguarda aprovação; 'area' REJEITADA)") \
    .replace("decisões ORN126, bd_thelp01, vídeos.", "decisões ORN126, bd_thelp01 (vídeos: decidido manter originais).")
Z.main()
