# E13 — Disco 1: problemas conhecidos, candidatas e plano de correção experimental (07/12/2026)

Pedido do Mike (item 13 de `PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt`): o D1 entregue ainda tem problemas. Está autorizado
investigar, preparar candidatas e planejar correções experimentais. A entrega atual, as ISOs e os recursos vigentes ficam
preservados. **Nada aplicado, nenhum build do D1.** A entrega `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298…) continua intocada.

## 1. Inventário dos problemas do D1 entregue (com a evidência de cada um)
| id | problema | origem | evidência | candidata / estado |
|---|---|---|---|---|
| AG04 / P02 | os_icon com acabamento antigo (o D1 foi construído antes do v6 de 17/11): placa clareada, letras borradas; USAR? 6 px × 7 | tradução (D1) | `P03_P02_lettering_os_icon/LEIA-ME.md` §1 | o **v6 do D1 já está no manifesto 22NOV_ap (l.347)**; falta só um build do D1. Alternativa: CAND3 N1/N2/N4 do D1 (`candidatas_v21_06dez/d1_os_icon_CAND3_*`) |
| AG03 / P11 | indicadores de modo (Auto/Pular): base do texto 1 px fora do ■ | tradução (herdada) | `P11_modo_pular/DIAGNOSTICO_P11.md` | `d1_sg_auto_skip_CANDIDATA_P11_recomposta_JP_texto_dy+1-1+1.png` (recomendada) |
| AG14 | 4 cenas com bloco 1301 (BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A): 7 erros de sentido + 4 "Initial start"; 11 unidades A1 | tradução / extrator | `P07_falas_tipo104/` (R5); `RETOMADA_13NOV/CORRECOES_DISCO1.tsv` | correções textuais já levantadas; aplicar exige um build do D1 |
| anel | 119 correções do contorno dos balões (`tukkomi.py` corrige por padrão desde 30/11) | pipeline | REPASSE_04DEZ | um build do D1 hoje precisa de `OREIMO_ANEL_LEGADO=1` enquanto as 119 não forem autorizadas |
| P04 | Sim/Não do EBOOT em japonês (はい／いいえ) | executável | `P04_sim_nao/DIAGNOSTICO_P04.md` §6 | `build/e3_eboot/D1_EBOOT_SimNao_EXPERIMENTAL.BIN` (cópia isolada, 12 bytes) |
| AG06 | 6 títulos longos das Dicas que podem encostar no ícone | tradução | `AG06_dicas_sobre_icone/revisao_E4/LEIA-ME.md` | `envpsp_D1_PROPOSTA.tsv` (proposta) |
| P01 | traço abaixo de "pressione start" (mesma textura do D2) | motor + filtragem (existe no JP) | `P01_P06_borda_inferior/` | E6: nenhuma solução totalmente segura; remap parcial só para o D2 até medir o heap do D1 |
| AG16 / E5 | transparentes com RGB fora da política do JP (franja escura em OpenGL 2×): cut-ins "Pegou!" do D1, balões TK*, bd_pmenu, bd_smenu, sg_new, sg_page, CUT_PCUT03/05, sg_title_select | pipeline | `E5_TRANSPARENCIAS_07DEZ/RESUMO_E5.md` (Disco 1) | candidatas A/B por textura em `E5_TRANSPARENCIAS_07DEZ/candidatas/D1__*` (simulação) |
| Records D1 | registrados nas auditorias anteriores | — | AG14 | — |

## 2. Plano experimental (cada passo só com autorização do Mike)
1. **Decidir o escopo** (D-D1): quais itens do §1 entram. Sugestão por risco/benefício:
   - (a) só gráficos já aprovados que não entraram na entrega: os_icon v6 e o P11;
   - (b) + correções textuais AG14/A1;
   - (c) + E5, que depende do resultado da ISO de teste do D2 (a mesma técnica é conferida primeiro no D2);
   - (d) + P04 (EBOOT);
   - (e) anel (119).
2. **Build de teste do D1** em pasta própria, sem tocar em `build/saida` nem em `entrega/`. Base = mesmo pipeline da entrega
   (`construir.py`, com `OREIMO_ANEL_LEGADO=1` se o anel não for autorizado) + A3 do D1 com o manifesto escolhido. ISO de teste em
   `build/iso_teste/Oreimo_D1_teste_<data>.iso`.
3. **Validação:**
   - comparação de OBJ e texturas com a entrega: só podem mudar os itens escolhidos;
   - `testes/verificar_recursos_finais.py` (refs do D1);
   - `teste_roundtrip_disco1.py`;
   - PPSSPP em software 1× e OpenGL 2× nas telas de cada item.
4. **Substituição da entrega**, só com aprovação final do Mike. Antes, backup da ISO entregue e registro do md5 antigo e do novo.

## 3. O que já pode ser feito sem autorização nova
- Medir o heap do D1 na tela de título, com uma sessão de leitura de RAM igual à s10/s11 da etapa D, para avaliar o P01 no D1.
- Manter as candidatas do D1 junto com as do D2: E5 (`D1__*`), P11, CAND3 do D1.
- Espaço: 20,95 GiB livres. Um build de teste do D1 e um do D2 cabem juntos.
