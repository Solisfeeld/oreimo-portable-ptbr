# D1 — correções preparadas como CANDIDATAS (07/12/2026)

Pedido do Mike (07/12, item 8): o D1 não pode ficar tecnicamente inferior ao D2. Ficam preparadas todas as correções dos defeitos
comprovados. A entrega (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…) **continua protegida e intocada**. Reconstrução definitiva
**NÃO autorizada**; nenhum build do D1 foi feito.

## 1. Transparências (E5): 84 texturas, prontas para a A3
- `MANIFESTO_EXP_E5_D1_07DEZ.tsv` (sha256 c36f6494…) = 22NOV_ap (intacto) com o PNG de **82 linhas** trocado e **2 linhas novas**
  (sg_new e CUT_PCUT03, que vêm do construtor). Conferência por linha: `CONFERENCIA_LINHAS.tsv`.
  Em todas, alfa e RGB visível são idênticos ao PNG aprovado; só mudam os texels com alfa 0.
- Em 82 das 84, o PNG aprovado no manifesto é mais novo que a textura da entrega (por exemplo, os cut-ins "Pegou!" do lote de 30/11 e
  o bd_pmenu v3). A mesma correção recomendada no E5 foi refeita **sobre o PNG do manifesto**, que é o que um build futuro do D1 usa:
  `candidatas_sobre_manifesto/`. Quando a B (sangramento) não coube na paleta, foi usada a A (cor do JP).
- **Simulação da A3 sobre a entrega** (modo simulação, só leitura): `a3_simulacao_sobre_entrega/resumo.json`. Resultado:
  - 343 linhas, todas entram;
  - 346 chaves prontas, 755 entradas RES.DAT + 4 first.dat;
  - **resultado OK, sem divergência**: sem quantização e com ciclo PNG→GIM→PNG sem diferença.
- A mesma técnica já foi validada no jogo no D2 (`../ISO_EXP_D2_07DEZ/LEIA-ME.md` §3).
- Os 61 cut-ins "Pegou!" da entrega do D1 têm os transparentes (71,112,76), o mesmo defeito do D2.

## 2. Demais correções do D1 (já preparadas; referência)
| defeito | candidata | onde |
|---|---|---|
| os_icon com acabamento antigo (AG04/P02) | v6 do D1, já no 22NOV_ap (l.347); ou CAND3 do D1 (N1/N2/N4) | `../P03_P02_lettering_os_icon/candidatas_v21_06dez/d1_os_icon_CAND3_*` |
| USOU!! (E7) | sem defeito de transparência nas células 4/5 do D1; nada a corrigir | `../E7_USOU_07DEZ/LEIA-ME.md` |
| indicadores de modo (AG03/P11) | `d1_sg_auto_skip_CANDIDATA_P11_recomposta_JP_texto_dy+1-1+1.png` | `../P11_modo_pular/` |
| 7 erros de sentido + 4 "Initial start" (AG14) e 11 A1 | correções textuais levantadas | `../P07_falas_tipo104/`, `RETOMADA_13NOV/CORRECOES_DISCO1.tsv` |
| 119 contornos de balões | candidatas | `IF/candidatas/contorno_baloes_30nov/d1/` |
| subtítulo do bd_tbg (D1 entregue antigo) | V3 do D2 como modelo | INDICE §2.4 |
| Sim/Não do EBOOT (P04) | `build/e3_eboot/D1_EBOOT_SimNao_EXPERIMENTAL.BIN` | `../P04_sim_nao/DIAGNOSTICO_P04.md` §6 |
| 6 títulos longos das Dicas (AG06) | `envpsp_D1_PROPOSTA.tsv` | `../AG06_dicas_sobre_icone/revisao_E4/` |
| P01 "pressione start" | decisão do Mike (07/12): manter como no JP | — |

## 3. Para um build de teste do D1 (quando autorizado)
Usar `construir.py` (com `OREIMO_ANEL_LEGADO=1` se os 119 contornos não forem autorizados) e
`AG/scripts/a3_exp_07dez.py EXP_E5_D1_07DEZ=<este manifesto> --disco 1 --hud --iso-base <base> --aplicar --saida build/iso_teste/<novo>.iso`.
Depois, a mesma validação do D2 (`AG/scripts/validar_iso_exp_d2_07dez.py`, adaptada às referências do D1) e o PPSSPP.
