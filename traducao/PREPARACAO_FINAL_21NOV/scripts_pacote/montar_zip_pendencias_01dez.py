#!/usr/bin/env python3
"""ZIP consolidado das pendências gráficas VIGENTES em 01/12/2026 (manifesto vigente 22NOV_aa).

Só o que falta. Recursos encerrados não entram, nem versões rejeitadas.
Índice = PF/INDICE_PENDENCIAS_01DEZ.md. Os ZIPs de 22/11 e 30/11 ficam como histórico. Recusa sobrescrever.

  python3 montar_zip_pendencias_01dez.py"""
import json, zipfile
from pathlib import Path

T = Path(__file__).resolve().parents[2]; R = T.parent
IF = T / "IMAGENS_FINAIS_AUDITORIA_17NOV"; F = IF / "folhas"; PF = T / "PREPARACAO_FINAL_21NOV"; EG = T / "ETAPA_GRAFICA_CONJUNTA_13NOV"
OUT = PF / "OREIMO_PENDENCIAS_GRAFICAS_01DEZ.zip"
L1 = EG / "PREVIAS_PARA_AVALIACAO/LOTE_01"; FON = EG / "RECURSOS_CORRIGIDOS/fonte"
BAL = IF / "candidatas/d2/baloes_reservados_29nov/final"; CONT = IF / "candidatas/contorno_baloes_30nov"
RES = ["CKUR_0016TA", "CKUR_0016TB", "CKUR_0016TC", "CKUR_0020TB", "CKUR_0020TC", "FAYA_0005TC", "GSEN_0001TC", "GSEN_0005TA", "KIFK_0030TA"]
med = json.loads((CONT / "medidas.json").read_text())
corrigidos = [n for n in RES if f"2/{n}" in med]

GRUPOS = [
 ("1_PRIMEIRO_glifo_A_D1_e_D2", """GLIFO Á DA FONTE.PGF (D1 e D2) — PRIMEIRO ITEM DA PRÓXIMA SESSÃO. NADA APROVADO.
Problema: o agudo do Á se lê como grave (À); aparece no cabeçalho "Álbum", em 2 falas do D1 e em 6 do D2.

Variantes:
* original — fonte_aprovada.pgf (FONTE.PGF da ISO D1 entregue e da F14); md5 225271460b9bff835200612d9a090871
* agudo deslocado 2 px — FONTE_A_agudo_v1_desl2.pgf; md5 fabd736574b674828ae6b9a71c3b2e3e; candidata provisória do manifesto
* agudo deslocado 3 px — FONTE_A_agudo_v1_desl3.pgf; md5 6a8871be75eed3867d17d84f323a1063; alternativa guardada, SEM folha e SEM captura no jogo

Folhas de 13/11:
* 01a — matriz: Á atual × corrigido (2 px) × À × Ó
* 01b e 01c — "Álbum" no cabeçalho, D2 e D1, no PPSSPP, antes × depois
* 01d — fala do D2

Gerador das variantes: EG/scripts/corrigir_glifo_A_agudo.py --deslocar N.""",
  [L1 / "01a_G01_glifo_A_matriz.png", L1 / "01b_G01_Album_cabecalho_DISCO2_PPSSPP.png", L1 / "01c_G01_Album_cabecalho_DISCO1_PPSSPP.png",
   L1 / "01d_G01_dialogo_DISCO2_PPSSPP.png", ("fonte_original_fonte_aprovada.pgf", R / "build/fonte/fonte_aprovada.pgf"),
   FON / "FONTE_A_agudo_v1_desl2.pgf", FON / "FONTE_A_agudo_v1_desl3.pgf"]),
 ("2_D2_nove_baloes_reservados", f"""9 BALÕES RESERVADOS (D2) — aguardam aprovação visual: {', '.join(RES)}.
* Candidatas de 29/11: baloes_29nov_v1/.
* Versões com o contorno corrigido em 30/11 (USAR ESTAS onde existirem): contorno_corrigido_30nov/ ({', '.join(corrigidos)}).
  Os outros 4 balões não tinham falha de contorno.
* Folha geral: BALOES_RESERVADOS_D2_29nov.png. Trechos corrigidos: CONTORNO_BALOES_D2_localizadas_30nov_*.png.""",
  [F / "BALOES_RESERVADOS_D2_29nov.png", F / "CONTORNO_BALOES_D2_localizadas_30nov_01.png", F / "CONTORNO_BALOES_D2_localizadas_30nov_02.png"]
  + [("baloes_29nov_v1/" + p.name, p) for p in sorted(BAL.glob("*_v1.png"))]
  + [(f"contorno_corrigido_30nov/{n}.png", CONT / f"d2/{n}.png") for n in corrigidos]),
 ("3_D2_formalizacao_8_derivados_Records", """8 DERIVADOS dos Records ORN102/103/120/149 (D2): os pequenos image_main (64×48) e os cut-ins CUT_ORN.
Os ícones grandes estão aprovados e o "Pegou!" está aprovado. A conferência de 30/11 não achou defeito
(conferencia_derivados_102_103_120_149_30nov.txt). Falta só a confirmação do Mike.""",
  [F / "RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png", IF / "candidatas/d2/records/conferencia_derivados_102_103_120_149_30nov.txt"]),
 ("4_decisoes_ORN126_e_bd_thelp01", """DECISÕES DO MIKE:
* ORN126 (D2; ícone, pequeno e cut-in): recuo da linha. As variantes com o recuo do EN cortam o "!".
* bd_thelp01 (D1 e D2): PT atual (construtor) × PT corrigida de 20/11 (md5 2349a899…). Depois da escolha, 2 linhas no manifesto.""",
  [F / "ORN126_decisao_pegou_final_30nov.png", F / "ORN126_recuo.png", T / "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png"]),
 ("5_SEM_AUTORIZACAO_contorno_D1_119", """119 CORREÇÕES DE CONTORNO DOS BALÕES DO D1 — documentadas e separadas, SEM autorização, NÃO integrar.
Os arquivos estão em IF/candidatas/contorno_baloes_30nov/d1/.
RISCO: ferramentas/tukkomi.py faz a correção por padrão. Um build do D1 sem OREIMO_ANEL_LEGADO=1 a aplicaria automaticamente.""",
  [F / f"CONTORNO_BALOES_D1_localizadas_30nov_{i:02d}.png" for i in range(1, 8)]),
 ("6_REGISTRO_bd_tbg_D1_x_D2", """INCONSISTÊNCIA REGISTRADA (só registro; o D1 entregue não muda sem autorização):
o subtítulo do bd_tbg do D2 tem a V3 aprovada (Jost, peso do JP, sem restos do romaji); o do D1 entregue continua o antigo
(M PLUS Rounded, mais fino, com restos). A folha mostra JP × V1 × V2 × V3 do D2.""",
  [F / "D2_bd_tbg_subtitulo_JP_v1_v2_v3_01dez.png"]),
]


def main():
    assert not OUT.exists(), OUT
    n = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(PF / "INDICE_PENDENCIAS_01DEZ.md", "INDICE_PENDENCIAS_01DEZ.md")
        for pasta, leia, arqs in GRUPOS:
            z.writestr(f"{pasta}/LEIA.txt", leia + "\n")
            for a in arqs:
                nome, src = (a if isinstance(a, tuple) else (a.name, a)); assert Path(src).exists(), src
                z.write(src, f"{pasta}/{nome}"); n += 1
    OUT.chmod(0o444); print(OUT, n, "arquivos", OUT.stat().st_size)


if __name__ == "__main__":
    main()
