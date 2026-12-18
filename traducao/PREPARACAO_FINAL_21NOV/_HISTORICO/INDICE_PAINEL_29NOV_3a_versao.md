# Pendências gráficas — estado após as decisões do Mike (29/11/2026, 4ª rodada)

Versões anteriores deste índice: `PF/_HISTORICO/INDICE_PAINEL_29NOV_1a_versao.md` e `..._2a_versao.md`. Este índice prevalece sobre as
pastas A/B/C do ZIP de 22/11.
O `PAINEL_1_SEM_TRADUCAO_29nov.png` é só visualização: a classificação dele está superada.

Manifesto vigente: **22NOV_h** (= g + ORN199 WARNING).

## 1. Resolvidos / aprovados (arquivo final disponível)
* Tudo o que está no manifesto 22NOV_h. Inclui os 7 arquivos da lista de 22/11 e o et_bg do D1.
* **ORN199 image_main (WARNING → "CUIDADO!")**, D2. É reuso direto do recurso aprovado do D1 (ORN99), autorizado pelo Mike em 29/11.
  * Arquivo: `IF/candidatas/d2/ORN199_main_CUIDADO_reuso_D1_ORN99.png`, md5 cd262884…, protegido contra gravação. É a textura decodificada
    do GIM entregue no D1.
  * Simulação da A3 no D2: 1 entrada no RES.DAT; o GIM gerado é **byte a byte igual** ao GIM aprovado do D1 (sha256 fb32813b…).
  * Folha: `IF/folhas/ORN199_WARNING_reuso_D1_29nov.png`.

## 2. Mantidos em EN/JP por decisão definitiva (não são traduções faltantes)
| Item | Disco | Decisão |
|---|---|---|
| bd_item1 "1up" | D1, D2 | manter |
| START/SELECT e demais botões físicos | D1, D2 | manter em inglês |
| BG90A (teatro) | D2 | manter o original (o EN não traduziu) |
| CUT_PCUT06–10 (cartão de corações) | D2 | manter o original (o EN não traduziu) |
| **ORN199 image_ornament — cartão amarelo 「槇島沙織」** | D2 | **manter exatamente como no JP** (o EN não traduziu; decisão definitiva de 29/11). É um recurso distinto do ícone "CUIDADO!" |
| Círculo "Disc 1/2" dos ícones 144×80 | D1, D2 | manter em inglês (os ícones contam como resolvidos) |

## 3. Traduções realmente faltantes
| Item | Disco | Estado |
|---|---|---|
| 9 balões reservados | D2 | **propostas prontas** em `BALOES_RESERVADOS_PROPOSTAS_29nov.tsv` (JP, EN, PT registrada da fala, proposta, alternativa, contexto, pendência editorial) |

Os balões aguardam a escolha dos textos pelo Mike, com a revisão humana mantida. Nada foi importado nem composto. Depois da escolha,
seguem o padrão gráfico dos balões aprovados.

## 4. Correções gráficas necessárias
| Item | Disco | Situação |
|---|---|---|
| et_bg (Extras) | D2 | fora do padrão de 20/11; refazer só com autorização específica |
| CUT_ORN100 / CUT_ORN101 | D2 | o manifesto tem o "Sim/Não" antigo, rejeitado. Recompor com o SIM/NÃO do Figma + "Pegou!" aprovado, preservando o fundo verde e o estilo. **Bloqueado até o envio dos PNGs** |

## 5. Aguardam aprovação visual (arquivo disponível)
| Item | Disco | Folha |
|---|---|---|
| PIC1 "Disco" V2 | D1, D2 | `IF/folhas/PIC1_Disco_V2_22nov.png` |
| Selo "Disco" V5b | D1, D2 | `IF/folhas/SELOS_Disco_V5b_avaliacao_29nov.png` |
| Records ORN123, ORN124, ORN146, ORN155 | D2 | `IF/folhas/LOTE1_records_123_124_146_155_22nov.png` |
| CG201C, KIFK_0028TD | D2 | `IF/folhas/LOTE1_CG201C_KIFK_0028TD_22nov.png` |
| tt_cesa | D1, D2 | `IF/folhas/RESTANTES_A_tt_cesa_D1_D2_22nov.png` |
| fl_info2 (halo) e fl_info | D2 | `IF/folhas/RESTANTES_B_fluxograma_D2_halo_22nov.png` |
| bd_tbg; bd_mstart/mclear/mlost/mcomp; glifo Á | D2; D1, D2; D1, D2 | `IF/folhas/RESTANTES_C_minijogo_22nov.png` |
| et_bg2 | D2 | `IF/folhas/FORMALIZACOES_22nov.png` |

## 6. Aguardam envio do Mike
* **ORN100 / ORN101 — SIM / NÃO em maiúsculas (Figma)**, D2: image_ornament 128×128 + image_main 64×48 de cada.
  * O "NÃO" está aprovado visualmente.
  * No "SIM" falta só ajustar o M, na proporção do S final de "YES" (menor que "YE"); as demais letras não mudam.
* **Os PNGs exportados não estão no projeto.** As versões antigas "Sim/Não" continuam **rejeitadas** e não podem ser usadas como substitutas.
  Os arquivos **não estão prontos para integração**.
* Quando os PNGs chegarem:
  * preparar os tamanhos;
  * recompor CUT_ORN100/101 (grupo 4);
  * apresentar tudo para conferência.

## 7. Formalizações
* Derivados de ORN102/103/120/149 (pequenos 64×48 + cut-ins), D2 — `IF/folhas/FORMALIZACOES_22nov.png`.

## 8. Decisões restantes
| Item | Disco | Decisão |
|---|---|---|
| ORN126 (3 arquivos) | D2 | recuo da linha — `IF/folhas/ORN126_recuo.png` |
| bd_thelp01 | D1, D2 | escolher a versão — `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png` |
| Vídeos: D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA | D1, D2 | ver abaixo |

**Vídeos, conferidos por hash nas ISOs originais (29/11, sem recodificar):** nos 5 vídeos com texto JP, o EN **não traduziu nem
legendou**.
* Os .pmf do EN são **idênticos byte a byte** aos do JP.
* O EN não acrescentou arquivo de legenda; só acrescentou `font.pgf`.
* Os únicos vídeos alterados pelo EN são OIP_GEB01/02 do D1, já tratados e aprovados no Disco 1.
* Pela regra usada no BG90A e no PCUT (o EN não traduziu → manter), seriam mantidos; a decisão é do Mike.
