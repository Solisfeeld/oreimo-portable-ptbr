#!/usr/bin/env python3
"""ZIP CONSOLIDADO das pendências gráficas VIGENTES (30/11, depois do encerramento do 'Pegou!' e do manifesto 22NOV_l).
Só o que falta; separado por disco e situação; comparações já existentes reaproveitadas quando atualizadas; Records com o 'Pegou!' DEFINITIVO
(folhas novas de 30/11). Nada de recursos encerrados nem de versões rejeitadas. Recusa sobrescrever."""
import zipfile
from pathlib import Path

T = Path(__file__).resolve().parents[2]; IF = T / "IMAGENS_FINAIS_AUDITORIA_17NOV"; F = IF / "folhas"; PF = T / "PREPARACAO_FINAL_21NOV"
R = T.parent; JP2 = R / "build/imagens/disco2/jp"
OUT = PF / "OREIMO_PENDENCIAS_GRAFICAS_FINAIS_30NOV.zip"
BAL = IF / "candidatas/d2/baloes_reservados_29nov/final"

SIMNAO = """ARQUIVOS DO SIM/NÃO QUE O MIKE PRECISA FORNECER (D2) — exatamente 4 PNGs, 1× (sem ampliação), RGBA com transparência:
1. ORN100 — ícone GRANDE "SIM"   → destino RES.DAT image_ornament/ORN100.gim → PNG 128 × 128 px   (nome sugerido: ORN100_ornament_SIM.png)
2. ORN100 — ícone PEQUENO "SIM"  → destino RES.DAT image_main/ORN100.gim     → PNG  64 ×  48 px   (nome sugerido: ORN100_main_SIM.png)
3. ORN101 — ícone GRANDE "NÃO"   → destino RES.DAT image_ornament/ORN101.gim → PNG 128 × 128 px   (nome sugerido: ORN101_ornament_NAO.png)
4. ORN101 — ícone PEQUENO "NÃO"  → destino RES.DAT image_main/ORN101.gim     → PNG  64 ×  48 px   (nome sugerido: ORN101_main_NAO.png)
Referências de tamanho/posição: os 4 originais JP nesta pasta (JP_*.png). Desenho do Figma em MAIÚSCULAS: o "NÃO" já está aprovado; no "SIM" só o M
muda, na proporção do S final de "YES" (≈ 0,76 da altura de "YE"); as demais letras não mudam. As versões antigas "Sim/Não" e a tentativa de 29/11
(Kaushan) continuam REJEITADAS. Ideal: até 256 cores (o formato do jogo é paleta de 8 bits; a A3 não quantiza sozinha).
Depois do envio: preparo dos tamanhos, recomposição dos cut-ins CUT_ORN100 / CUT_ORN101 com o "Pegou!" final, folha para conferência."""

GRUPOS = [
 ("D1_e_D2/1_AGUARDA_APROVACAO_VISUAL", """Recursos comuns aos dois discos — arquivo final pronto, falta só a aprovação visual:
* PIC1 "Disco" V2 (3 destinos por disco) — PIC1_Disco_V2_22nov.png
* Selo "Disco" V5b (sg_title_disc) — SELOS_Disco_V5b_avaliacao_29nov.png
* tt_cesa (first.dat logo) — RESTANTES_A_tt_cesa_D1_D2_22nov.png
* Minijogo: bd_mstart / bd_mclear / bd_mlost / bd_mcomp (D1 e D2), bd_tbg (só D2) e o glifo Á da FONTE.PGF (D1 e D2) — RESTANTES_C_minijogo_22nov.png""",
  [F / "PIC1_Disco_V2_22nov.png", F / "SELOS_Disco_V5b_avaliacao_29nov.png", F / "RESTANTES_A_tt_cesa_D1_D2_22nov.png", F / "RESTANTES_C_minijogo_22nov.png"]),
 ("D1_e_D2/4_DECISAO_DO_MIKE", "bd_thelp01 (D1 e D2): escolher a versão — BD_THELP01_escolha.png", [T / "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png"]),
 ("D2/1_AGUARDA_APROVACAO_VISUAL", """Só do Disco 2 — arquivo final pronto, falta só a aprovação visual:
* Records ORN123, ORN124, ORN146, ORN155 (ícone + pequeno + cut-in) — RECORDS_LOTE1_..._pegou_final_30nov.png (cut-ins com o 'Pegou!' DEFINITIVO;
  substitui a folha antiga de 22/11)
* CG201C e KIFK_0028TD — LOTE1_CG201C_KIFK_0028TD_22nov.png
* fl_info2 (halo) e fl_info — RESTANTES_B_fluxograma_D2_halo_22nov.png
* 9 balões reservados (CKUR_0016TA/TB/TC, CKUR_0020TB/TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA) — BALOES_RESERVADOS_D2_29nov.png
  + os 9 PNG finais em baloes_final/""",
  [F / "RECORDS_LOTE1_123_124_146_155_pegou_final_30nov.png", F / "LOTE1_CG201C_KIFK_0028TD_22nov.png", F / "RESTANTES_B_fluxograma_D2_halo_22nov.png",
   F / "BALOES_RESERVADOS_D2_29nov.png"] + [("baloes_final/" + p.name, p) for p in sorted(BAL.glob("*_v1.png"))]),
 ("D2/2_AGUARDA_FORMALIZACAO", """8 derivações dos Records (ícones grandes JÁ aprovados em 18/11): image_main/ORN102, 103, 120, 149 (64×48) e CUT_ORN102, 103, 120, 149
(cut-ins; o lettering do 'Pegou!' já está aprovado no lote final) — RECORDS_DERIVADOS_..._pegou_final_30nov.png""",
  [F / "RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png"]),
 ("D2/3_DEPENDE_DE_ARQUIVOS_DO_MIKE", SIMNAO + "\n\nCorreção bloqueada por estes arquivos: CUT_ORN100 / CUT_ORN101 (no manifesto 22NOV_l estão PENDENTES; o 'Sim/Não' antigo não é aplicado).",
  [("JP_image_ornament_ORN100_SIM_128x128.png", JP2 / "image_ornament__ORN100.gim.png"), ("JP_image_main_ORN100_SIM_64x48.png", JP2 / "image_main__ORN100.gim.png"),
   ("JP_image_ornament_ORN101_NAO_128x128.png", JP2 / "image_ornament__ORN101.gim.png"), ("JP_image_main_ORN101_NAO_64x48.png", JP2 / "image_main__ORN101.gim.png")]),
 ("D2/4_DECISAO_DO_MIKE", """ORN126 (ícone + pequeno + cut-in): texto 'Garotas otaku, unidas!' aprovado; decidir o RECUO da linha — ORN126_decisao_pegou_final_30nov.png
(com o 'Pegou!' definitivo no cut-in e as variantes de recuo) e ORN126_recuo.png (comparação de 18/11, ainda válida).""",
  [F / "ORN126_decisao_pegou_final_30nov.png", F / "ORN126_recuo.png"]),
]

INDICE = """# Pendências gráficas VIGENTES — 30/11/2026 (depois do encerramento do 'Pegou!'; manifesto vigente 22NOV_l)
Só o que falta para encerrar a etapa gráfica. Encerrados (não reabrir): lettering dos Extras, 'CUIDADO!', ícones/círculo 'Disc', CGs aprovadas, 'Pegou!' (lote final).
Nenhuma tradução faltando.

| Disco | Situação | Itens |
|---|---|---|
| D1 e D2 | aguarda aprovação visual | PIC1 V2 (3 destinos/disco), selo V5b, tt_cesa, bd_mstart/mclear/mlost/mcomp, glifo Á |
| D2 | aguarda aprovação visual | bd_tbg; Records ORN123/124/146/155 (12 arquivos); CG201C; KIFK_0028TD; fl_info2; fl_info; 9 balões |
| D2 | aguarda formalização | image_main/ORN102, 103, 120, 149 + CUT_ORN102, 103, 120, 149 (8) |
| D2 | depende de arquivos do Mike | 4 PNGs do SIM/NÃO (ORN100/101 grande 128×128 e pequeno 64×48) → depois CUT_ORN100/101 (correção) |
| D1 e D2 | decisão do Mike | bd_thelp01 |
| D2 | decisão do Mike | ORN126 (recuo; 3 arquivos) |

Contagem (critério do §9 do handoff): D1 — 10 aprovações, 1 decisão; D2 — 36 aprovações, 8 formalizações, 4 envios, 2 correções (100/101), 4 decisões.
"""


def main():
    assert not OUT.exists(), OUT
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_STORED) as z:
        z.writestr("INDICE_PENDENCIAS_VIGENTES_30NOV.md", INDICE)
        z.writestr("D2/3_DEPENDE_DE_ARQUIVOS_DO_MIKE/SIM_NAO_4_ARQUIVOS_NECESSARIOS.txt", SIMNAO + "\n")
        n = 0
        for pasta, leia, arqs in GRUPOS:
            z.writestr(f"{pasta}/LEIA.txt", leia + "\n")
            for a in arqs:
                nome, src = (a if isinstance(a, tuple) else (a.name, a))
                assert Path(src).exists(), src
                z.write(src, f"{pasta}/{nome}"); n += 1
    OUT.chmod(0o444); print(OUT, n, "arquivos", OUT.stat().st_size)


if __name__ == "__main__":
    main()
