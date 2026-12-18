#!/usr/bin/env python3
"""ZIP de pendências gráficas ATUALIZADO (30/11, depois da aprovação definitiva do lettering dos Extras e do manifesto 22NOV_k).
Só reúne comparações e arquivos JÁ EXISTENTES (nada é gerado nem refeito), sem redução de resolução, separados pela classificação pedida
pelo Mike. Versões rejeitadas não entram como candidatas vigentes (onde uma folha antiga ainda mostra algo superado, o LEIA.txt avisa).
Recusa sobrescrever o ZIP."""
import zipfile
from pathlib import Path

T = Path(__file__).resolve().parents[2]                     # .../traducao
IF = T / "IMAGENS_FINAIS_AUDITORIA_17NOV"; PF = T / "PREPARACAO_FINAL_21NOV"
OUT = PF / "OREIMO_PENDENCIAS_GRAFICAS_30NOV.zip"
F = IF / "folhas"; CB = IF / "candidatas/d2/baloes_reservados_29nov/final"

GRUPOS = [
 ("1_SEM_TRADUCAO", "Nenhum recurso sem tradução (30/11). Os 9 balões reservados já têm os textos escolhidos pelo Mike e estão compostos → grupo 3.", []),
 ("2_PRECISA_CORRECAO", """'PEGOU!' — D1 63 + D2 45 texturas CUT_ORN (+ os 9 CUT_ORN dos Records do D2, que receberão a mesma correção).
Defeito: resíduo do fundo (linha salmão/vermelha) entre o miolo laranja e o contorno branco. Correção de 29/11 REJEITADA (não incluída).
Candidata VIGENTE da matriz: composição por ÁREA (30/11) — pixels cheios e máscara das letras = aprovado; só a borda letra/contorno muda.
Próxima ação: Mike aprova (ou não) a matriz da folha → aplicação em lote nos dois discos → folha de conferência do lote.
CUT_ORN100 / CUT_ORN101 (D2): dependem dos PNGs do SIM/NÃO (grupo 5); não há candidata (o 'Sim/Não' antigo é REJEITADO).""",
  [(T / "PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_composicao_area_30nov.png", "PEGOU_matriz_composicao_area_30nov.png")]),
 ("3_AGUARDA_APROVACAO_VISUAL", """Arquivo final disponível; falta só a aprovação visual do Mike.
* PIC1 'Disco' V2 (D1, D2; 3 destinos por disco) — PIC1_Disco_V2_22nov.png
* Selo 'Disco' V5b (D1, D2) — SELOS_Disco_V5b_avaliacao_29nov.png
* Records ORN123, ORN124, ORN146, ORN155 (D2; ornament + main + CUT de cada) — LOTE1_records_…png
  ATENÇÃO: os CUT_ORN desses Records mostram o 'Pegou!' ainda sem a correção do grupo 2.
* CG201C, KIFK_0028TD (D2) — LOTE1_CG201C_KIFK_0028TD_22nov.png
* tt_cesa (D1, D2) — RESTANTES_A_tt_cesa_D1_D2_22nov.png
* fl_info2 (halo) e fl_info (D2) — RESTANTES_B_fluxograma_D2_halo_22nov.png
* bd_tbg (D2); bd_mstart/mclear/mlost/mcomp (D1, D2); glifo Á da FONTE.PGF (D1, D2) — RESTANTES_C_minijogo_22nov.png
* 9 balões reservados (D2): CKUR_0016TA/TB/TC, CKUR_0020TB/TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA — BALOES_RESERVADOS_D2_29nov.png
  + os 9 PNG finais em baloes_final/""",
  [(F / "PIC1_Disco_V2_22nov.png", None), (F / "SELOS_Disco_V5b_avaliacao_29nov.png", None), (F / "LOTE1_records_123_124_146_155_22nov.png", None),
   (F / "LOTE1_CG201C_KIFK_0028TD_22nov.png", None), (F / "RESTANTES_A_tt_cesa_D1_D2_22nov.png", None),
   (F / "RESTANTES_B_fluxograma_D2_halo_22nov.png", None), (F / "RESTANTES_C_minijogo_22nov.png", None), (F / "BALOES_RESERVADOS_D2_29nov.png", None)]
  + [(p, "baloes_final/" + p.name) for p in sorted(CB.glob("*_v1.png"))]),
 ("4_AGUARDA_FORMALIZACAO", """Derivados de ORN102/103/120/149 (D2): pequenos 64×48 + cut-ins, gerados da mesma arte já aprovada; falta só registrar no manifesto.
ATENÇÃO: a folha FORMALIZACOES_22nov.png também mostra o et_bg2 de 20/11 — SUPERADO: o et_bg2 foi APROVADO em 30/11 (série acabamentoEN_halo_sombra_aa,
manifesto 22NOV_k). Considerar na folha só os derivados 102/103/120/149.""", [(F / "FORMALIZACOES_22nov.png", None)]),
 ("5_DEPENDE_DO_MIKE", """Arquivos que só o Mike pode enviar:
* ORN100 / ORN101 — SIM / NÃO em maiúsculas (Figma), D2: image_ornament 128×128 + image_main 64×48 de cada (4 arquivos) e, depois, CUT_ORN100/101.
  'NÃO' aprovado visualmente; no 'SIM' só o M muda (proporção do S final de 'YES', ≈ 0,76 de 'YE'). Os PNGs NÃO estão no projeto.
  As versões antigas 'Sim/Não' e a tentativa de 29/11 (Kaushan) são REJEITADAS / não candidatas → não incluídas.
Decisões:
* ORN126 (D2, 3 arquivos) — recuo da linha: ORN126_recuo.png
* bd_thelp01 (D1, D2) — escolher a versão: BD_THELP01_escolha.png
* Vídeos com texto JP (D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA): o EN não traduziu nem legendou (.pmf EN = JP byte a byte).
  Pela regra usada no BG90A e no PCUT (EN não traduziu → manter), seriam mantidos; a decisão é do Mike. (Sem folha.)""",
  [(F / "ORN126_recuo.png", None), (T / "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png", None)]),
 ("6_ENCERRADOS_30NOV_referencia", """APROVADOS DEFINITIVAMENTE pelo Mike em 30/11 (manifesto 22NOV_k) — só referência, NÃO reabrir:
et_bg D1, et_bg D2, et_bg2 D2 — série *_acabamentoEN_halo_sombra_aa_30nov.png.""",
  [(F / "ETBG_acabamento_EN_halo_sombra_aa_30nov.png", None)]
  + [(IF / f"candidatas/{d}_acabamentoEN_halo_sombra_aa_30nov.png", f"{d.replace('/', '_')}_acabamentoEN_halo_sombra_aa_30nov.png")
     for d in ("d1/et_bg", "d2/et_bg", "d2/et_bg2")]),
]

INDICE = """# Pendências gráficas — 30/11/2026 (depois do manifesto 22NOV_k)
Manifesto vigente: 22NOV_k (= 22NOV_j + et_bg D1, et_bg D2 e et_bg2 D2 aprovados). Só comparações já existentes; resolução original.
Pastas:
1_SEM_TRADUCAO — nenhum recurso.
2_PRECISA_CORRECAO — 'Pegou!' (D1 63 + D2 45 + 9 dos Records; candidata da matriz por área aguarda aprovação) e CUT_ORN100/101 (dependem do SIM/NÃO).
3_AGUARDA_APROVACAO_VISUAL — PIC1 V2, selos V5b, Records, CG201C/KIFK_0028TD, tt_cesa, fl_info2/fl_info, minijogo + glifo Á, 9 balões.
4_AGUARDA_FORMALIZACAO — derivados de ORN102/103/120/149.
5_DEPENDE_DO_MIKE — PNGs do SIM/NÃO (Figma); decisões ORN126, bd_thelp01, vídeos.
6_ENCERRADOS_30NOV_referencia — lettering dos Extras aprovado (não reabrir).
Ordem sugerida: 2 (matriz do 'Pegou!') → 3 → 4 → 5. Registrar cada decisão em DECISOES_MIKE_22NOV.tsv.
"""


def main():
    assert not OUT.exists(), f"já existe: {OUT}"
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_STORED) as z:
        z.writestr("INDICE_PENDENCIAS_30NOV.md", INDICE)
        n = 0
        for pasta, leia, arqs in GRUPOS:
            z.writestr(f"{pasta}/LEIA.txt", leia + "\n")
            for src, dst in arqs:
                assert src.exists(), src
                z.write(src, f"{pasta}/{dst or src.name}"); n += 1
    OUT.chmod(0o444); print(OUT, n, "arquivos", OUT.stat().st_size)


if __name__ == "__main__":
    main()
