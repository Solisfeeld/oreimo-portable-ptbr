#!/usr/bin/env python3
"""Monta CONFERENCIA_MIKE_07DEZ/itens/NN_*/ copiando (sem alterar) as folhas e evidências existentes de cada decisão pendente.
Uso: montar_conferencia_07dez.py"""
import shutil
from pathlib import Path
R = Path(__file__).resolve().parents[3]
AG = R / "traducao/AUDITORIA_GLOBAL_06DEZ"; C = AG / "CONFERENCIA_MIKE_07DEZ"; FP = C / "folhas_padronizadas"; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
EXP = AG / "ISO_EXP_D2_07DEZ"; E5 = AG / "E5_TRANSPARENCIAS_07DEZ"; V = R / "testes/visuais/etapaE_07dez"
S32 = V / "s32_d2EXP_sw1x_ramoB_tipo104/capturas"
IT = {
 "01_transparencias_D1_D2": [EXP / "LEIA-ME.md", EXP / "CORRESPONDENCIA_57_53.tsv", E5 / "RESUMO_E5.md", E5 / "ACOES_E5.tsv", E5 / "LEIA-ME.md",
    EXP / "jogo_USOU/COMPARACAO_VIDEO_USOU_x6.png", EXP / "jogo_extras/FOLHA_TELAS_JP_ANT_EXP.png", EXP / "jogo_extras/ZOOM_ET_ICON_extras_video_x3.png",
    EXP / "jogo_extras/ZOOM_ICONE_SIM_dica01_video_x3.png", EXP / "jogo_cutins/ZOOM_CUTINS_JP_ANT_EXP_video_x3.png",
    E5 / "folhas/D2__image_cutin__CUT_ORN113.gim.png", E5 / "folhas/D2__image_block__game_sharing__bd_pmenu.gim.png",
    E5 / "folhas/D1__image_cutin__CUT_ORN09.gim.png", AG / "CANDIDATAS_D1_07DEZ/LEIA-ME.md"],
 "02_NOVO_x_NEW": [FP / "02_NOVO_sg_new_D2.png", FP / "02_NOVO_sg_new_D1.png", EXP / "jogo_extras/ZOOM_NOVO_JP_ANT_EXP_video_opengl2x_x10.png",
    E5 / "folhas/D2__image_main__sg_new.gim.png", V / "s24_d2EXP_sw1x_Extras_NOVO/capturas/lista_a.png"],
 "03_ESCOLHER_USAR_N1_N2_N4": [FP / "03_ESCOLHER_USAR_D2_cel0-3.png", FP / "03_ESCOLHER_USAR_D1_cel0-3.png",
    AG / "P03_P02_lettering_os_icon/candidatas_v21_06dez/LEIA-ME.md"] + sorted((AG / "P03_P02_lettering_os_icon/folhas_v21_06dez").glob("*")) +
    [S32 / "usou_sim_a.png"],
 "04_USOU_pequeno_grande": [FP / "04_USOU_D2_cel4-5.png", FP / "04_USOU_D1_cel4-5.png", AG / "E7_USOU_07DEZ/LEIA-ME.md", AG / "E7_USOU_07DEZ/FOLHA_E7_USOU_SET.png",
    AG / "E7_USOU_07DEZ/acabamento_07dez/LEIA-ME.md", AG / "E7_USOU_07DEZ/acabamento_07dez/PULSACAO_250ms_JP_PT_tentativa_sim2x.gif",
    EXP / "jogo_USOU/COMPARACAO_VIDEO_USOU_x6.png"],
 "05_indicadores_de_modo": [FP / "05_indicadores_modo_D2.png", FP / "05_indicadores_modo_D1.png", AG / "P11_modo_pular/DIAGNOSTICO_P11.md",
    AG / "P11_modo_pular/FOLHA_P11_D2_EN_vigente_candidata_v2_6x.png", AG / "P11_modo_pular/FOLHA_P11_D1_EN_entregue_candidatas_6x.png"],
 "06_ORN120": [FP / "06_ORN120_icone.png", FP / "06_ORN120_pequeno.png", FP / "06_ORN120_cutin.png",
    IF / "folhas/RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png", IF / "candidatas/d2/records/conferencia_derivados_102_103_120_149_30nov.txt"],
 "07_ORN126": [FP / "07_ORN126_icone.png", FP / "07_ORN126_pequeno.png", FP / "07_ORN126_cutin.png", IF / "folhas/ORN126_decisao_pegou_final_30nov.png", IF / "folhas/ORN126_recuo.png"],
 "08_ORN149_avaliacao": [FP / "08_ORN149_cutin.png", FP / "08_ORN149_icone.png", FP / "08_ORN149_pequeno.png",
    AG / "ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md", AG / "ORN149_PPSSPP_06dez/RELATORIO_ORN149_PPSSPP.md"] + sorted((AG / "ORN149_PPSSPP_06dez").glob("FOLHA_*.png")),
 "09_bd_thelp01": [FP / "09_bd_thelp01_D2.png", FP / "09_bd_thelp01_D1.png", R / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png"],
 "10_14_degraus": [IF / "folhas/DEGRAUS_PONTUAIS_D2_14_01dez.png"],
 "11_Extras_e_letreiros": [FP / "11_Extras_et_icon_D2.png", FP / "11_Extras_et_icon2_D2.png", EXP / "jogo_extras/ZOOM_ET_ICON_extras_video_x3.png",
    V / "s24_d2EXP_sw1x_Extras_NOVO/capturas/extras_a.png", IF / "folhas/D2_bd_tbg_subtitulo_JP_v1_v2_v3_01dez.png"],
 "12_18_falas_tipo104": [AG / "CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md", EXP / "OBJ_AKYO_0000A_diferencas.txt",
    AG / "P07_falas_tipo104/PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv"] + [S32 / f"ramo_{i:02d}_a.png" for i in range(1, 8)] + [S32 / f"hist_{i}_a.png" for i in (9, 11, 13)],
 "13_2_falas_depuracao": [AG / "CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md", EXP / "JP_REMANESCENTE_OBJ.txt"],
 "14_Dicas_ORE": [AG / "CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md", AG / "AG06_dicas_sobre_icone/revisao_E4/LEIA-ME.md",
    AG / "AG06_dicas_sobre_icone/revisao_E4/REVISAO_DICAS_D1_D2.tsv"] + sorted((AG / "AG06_dicas_sobre_icone/revisao_E4/simulacao").glob("*.png"))[:40],
 "15_P08_Historico": [AG / "P08_faixa_historico/DIAGNOSTICO_P08.md", AG / "P08_faixa_historico/PROPOSTA_P08_envpsp_D2.tsv"] + sorted((AG / "P08_faixa_historico/evidencias_jogo").glob("*.png")) + [S32 / "hist_9_a.png"],
 "16_Album_13_titulos": [AG / "CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md"],
 "17_AG19_linhas_largas": [AG / "AG19_linhas_largas_07dez/LEIA-ME.md", AG / "AG19_linhas_largas_07dez/FOLHA_AG19_KIFK0015A_108_jogo_sw1x_x2.png",
    AG / "AG19_linhas_largas_07dez/LINHAS_ACIMA_480.tsv"],
 "18_outras_pendencias": [AG / "TESTE_AUDITORIA_D2_DIAG_07DEZ/LEIA-ME.md", AG / "E13_PLANO_D1_07DEZ.md", AG / "CANDIDATAS_D1_07DEZ/LEIA-ME.md",
    AG / "P04_sim_nao/DIAGNOSTICO_P04.md", AG / "INVESTIGACAO_43_SEM_ST_07DEZ.md", AG / "COBERTURA_SESSOES_07DEZ.md"],
}
faltam = []
for item, arqs in IT.items():
    d = C / "itens" / item; d.mkdir(parents=True, exist_ok=True)
    for a in arqs:
        a = Path(a)
        if not a.exists():
            faltam.append(str(a)); continue
        nome = a.name
        if (d / nome).exists() and nome in ("LEIA-ME.md",):
            nome = a.parent.name + "__" + nome
        if a.name == "LEIA-ME.md":
            nome = a.parent.name + "__LEIA-ME.md"
        if a.parent.name == "capturas":
            nome = a.parent.parent.name.split("_")[0] + "__" + a.name
        shutil.copy2(a, d / nome)
print("itens:", len(IT), "faltam:", faltam)
