# Pendências gráficas — classificação corrigida (29/11/2026)

Reaproveita o ZIP `PF/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip` (não foi regerado) e as folhas existentes. Os dois painéis abaixo só
**montam** imagens já existentes (script `painel_pendencias_29nov.py`); nada foi traduzido, reconstruído ou aprovado.
Esta classificação **prevalece** sobre as pastas A/B/C do ZIP, que misturavam grupos (pedido do Mike, 29/11).

| Painel | Conteúdo |
|---|---|
| `PAINEL_1_SEM_TRADUCAO_29nov.png` | grupo 1 |
| `PAINEL_2_DEFEITO_REJEITADAS_RECUO_ESCOLHA_29nov.png` | grupos 2 a 5 |

## 1. Sem tradução — dependem da decisão traduzir × manter (nenhuma tem candidata)
| Item | Disco | Pasta no ZIP | Decisão pedida |
|---|---|---|---|
| bd_item1 "1up" | D1, D2 | A/D1/01, A/D2/03 | manter ou trocar (inglês do próprio JP; a ajuda PT já explica) |
| START/SELECT (sg_psp_button + first.dat sg_button) | D1, D2 | A/D1/02, A/D2/04 | confirmar manter (orientação provisória) |
| Vídeos OIP_OP, OIP_ED / OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA | D1 / D2 | A/D1/05, A/D2/06 | manter ou legendar (reencodar) |
| BG90A (palco 「きりりん＆くろにゃん 劇場」) | D2 | A/D2/07 | título de segmento (traduzir) × letreiro diegético (manter) |
| CUT_PCUT06–10 (cartão de pontos 田村屋) | D2 | A/D2/08 | manter ou localizar o título do cartão |
| ORN199 (cartão 槇島沙織) | D2 | A/D2/09 | romanizar ou manter. **Divergência do ZIP**: ele só traz o image_main 64×48, que é um ícone "WARNING!"; o cartão com o nome é o image_ornament 128×128 (no painel, a partir de `build/imagens/disco2/jp/`) |
| 9 balões de réplica reservados (CKUR_0016TA/TB/TC, CKUR_0020TB/TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA) | D2 | A/D2/10 | decidir o conteúdo PT (tukkomi.tsv); só depois compor |

## 2. Defeito real — precisa correção
| Item | Disco | Problema | Ação |
|---|---|---|---|
| et_bg (Extras) | D2 | versão de 17/11 fora do padrão de lettering aprovado em 20/11 | refazer **só com autorização específica** (B/D2/11) |

## 3. Candidatas rejeitadas (não são imagens sem tradução)
| Item | Disco | Situação | Decisão pedida |
|---|---|---|---|
| ORN100 / ORN101 (Records "Sim"/"Não") | D2 | PT do construtor (Fase 14); o Mike discordou em 04/11 | aprovar como estão ou pedir refação (B/D2/12) |

## 4. Problema de recuo
| Item | Disco | Situação | Folha |
|---|---|---|---|
| ORN126 "Garotas otaku, unidas!" (3 arquivos) | D2 | texto aprovado em 18/11; falta escolher o recuo da linha | `IF/folhas/ORN126_recuo.png` (+ `ORN126_recuo_EN_fim_12x.png`; ZIP C/D2/27) |

À parte, no texto do jogo: o nome ainda é "Garotas Otaku, Juntem-se!" (envpsp 2676), com decisão pendente.

## 5. Escolha de versão
| Item | Disco | Situação | Folha |
|---|---|---|---|
| bd_thelp01 (ajuda do minijogo) | D1, D2 | há PT (construtor, na ISO entregue do D1) × PT corrigida em 20/11; escolher | `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png` (ZIP C/D1/18 = C/D2/24) |

## 6. Candidatas que só aguardam aprovação (folhas existentes)
| Item | Disco | Folha |
|---|---|---|
| PIC1 "Disco" V2 | D1, D2 | `IF/folhas/PIC1_Disco_V2_22nov.png` |
| Selo "Disco" V5b | D1, D2 | `IF/folhas/SELOS_Disco_V5b_avaliacao_29nov.png` |
| Records ORN123, ORN124, ORN146, ORN155 (3 tamanhos cada) | D2 | `IF/folhas/LOTE1_records_123_124_146_155_22nov.png` |
| CG201C, KIFK_0028TD | D2 | `IF/folhas/LOTE1_CG201C_KIFK_0028TD_22nov.png` |
| tt_cesa | D1, D2 | `IF/folhas/RESTANTES_A_tt_cesa_D1_D2_22nov.png` |
| fl_info2 (decidir o halo) e fl_info | D2 | `IF/folhas/RESTANTES_B_fluxograma_D2_halo_22nov.png` |
| bd_tbg; bd_mstart/mclear/mlost/mcomp; FONTE.PGF glifo Á | D2; D1, D2; D1, D2 | `IF/folhas/RESTANTES_C_minijogo_22nov.png` |
| et_bg2 (imagem inteira; tipografia aprovada em 20/11) | D2 | `IF/folhas/FORMALIZACOES_22nov.png` |

## 7. Só formalização
Derivados de ORN102/103/120/149 (pequenos 64×48 + cut-ins), D2. Folha: `IF/folhas/FORMALIZACOES_22nov.png` (ZIP D/D2/33).

## Encerrados — não avaliar
* **Os 7 arquivos da lista de 22/11**: tradução resolvida, todos aprovados no manifesto.
  * CG201A (D1);
  * sg_title_disc V4 (D1, D2) — a V5b é só uma correção opcional de posição;
  * os ícones save/ICON0 (D1), INSDIR/ICON0, save/ICON0 e save/ICON1 (D2) — legendas PT; o círculo "Disc" fica no original por decisão definitiva.
* Círculos "Disco" dos ícones 144×80 (ZIP C/D1/13 e C/D2/19 = V3 rejeitada, só histórico).
* et_bg D1: APROVADO; estado corrigido no manifesto 22NOV_g (29/11).
