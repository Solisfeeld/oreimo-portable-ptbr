# Etapa gráfica dos Discos 1 e 2 — índice único para a avaliação

Tudo o que está aqui é **candidata provisória em cópia isolada**. Nada foi integrado; as ISOs japonesas, a ISO de
entrega do Disco 1, as candidatas das fases anteriores, as cenas e os construtores oficiais não foram alterados.
Nenhuma imagem está marcada como aprovada por você.

Os caminhos são relativos a esta pasta (`traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/`). `P/` abrevia
`PREVIAS_PARA_AVALIACAO/` e `R/` abrevia `RECURSOS_CORRIGIDOS/imagens/`.

## Atualização de 15/11 (retomada)

Extras do Disco 2, HUD, CG312A, botões ESCOLHA/USAR?/USOU!!, "Pegou!" e o emblema LUTAR/DEFENDER têm versões novas em
`RETOMADA_CORRECOES_15NOV/` (veja o `LEIA-ME.md` de lá). O manifesto já aponta para elas; nas linhas abaixo, essas
candidatas foram substituídas.

## Como avaliar

1. Percorra os grupos A–K abaixo, na ordem. Cada linha diz o disco, o recurso, onde está a candidata e quais
   prévias abrir.
2. Onde existe mais de uma solução, a tabela de `ALTERNATIVAS_PARA_ESCOLHA.md` mostra a candidata e as opções guardadas.
3. A coluna "No jogo" diz o que foi visto de verdade no PPSSPP. O resto foi conferido em imagem e por codificação.
4. As prévias dos lotes antigos continuam válidas, com uma exceção: as folhas `B1–B3` do lote 7 (letreiros de
   missão) foram substituídas pelas `M1–M3` do lote 8.

## Grupos de recursos

| Grupo | Disco | Recurso (id) | Candidata | Prévias | No jogo |
|---|---|---|---|---|---|
| A. Fonte | 1 e 2 | `FONTE.PGF`, glifo Á (G01) | `RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf` | `P/LOTE_01/01a–01d` | visto: cabeçalho "Álbum" nos dois discos, diálogo no Disco 2 |
| B. Aviso de ficção | 1 | `CG200A` (G03) | `R/d1_CG200A_v1.png` | `P/LOTE_01/10` | não exibido nos percursos |
| B. Aviso de ficção | 2 | `CG300A` (G04) | `R/d2_CG300A_v1.png` | `P/LOTE_01/11` | não exibido nos percursos |
| C. Interface | 1 e 2 | `sg_page` (G05) | `R/d1d2_sg_page_v1.png` | `P/LOTE_01/12` | não exibido nos percursos |
| C. Interface | 2 | `sg_auto_skip` (G17) | `R/d2_sg_auto_skip_v1.png` | `P/LOTE_04/F1`, `P/LOTE_05/G1–G2` | visto: três estados |
| C. Interface | 1 e 2 | `os_icon` — ESCOLHA / USAR? / USOU!! (G20) | `R/d1_os_icon_v2.png`, `R/d2_os_icon_v2.png` | `P/LOTE_06/C1–C3`, `P/LOTE_07/C1` | Disco 2 visto; Disco 1 não |
| D. Carimbos dourados | 1 e 2 | `s2_t001`–`s2_t007` (G06–G10, G12, G15, G16) | `R/d1d2_s2_t00K_v11M_p3.png` | `P/LOTE_04/A1–A4` (histórico: lotes 1–3) | uso no jogo não localizado |
| E. Balões de réplica | 2 | 81 balões `*_T[ABC]` (G13, G14) | `R/baloes_degrade/d2/` | `P/LOTE_02/06–08`, `P/LOTE_03/B1, C1`, `P/LOTE_04/B1` | 9 vistos |
| E. Balões de réplica | 2 | `DSAO_0003TB` — "Era só vir como Bajeena" | `R/baloes_texto_proposto/DSAO_0003TB_como_v1.png` | `P/LOTE_03/B2`, `P/LOTE_04/B1` | balão visto; a fala da cena não |
| E. Balões de réplica | 1 | 242 balões `TK*` (G13) | `R/baloes_degrade/d1/` | `P/LOTE_01/13`, `P/LOTE_04/B2` | 4 vistos |
| F. Minijogo | 1 | `bd_smenu` — nomes (G22) | `R/d1_bd_smenu_v3_P1_mincho18.png` | `P/LOTE_06/A1–A5`, `P/LOTE_07/A4` | não testável (minijogo do Disco 1 sem acesso) |
| F. Minijogo | 2 | `bd_smenu` — nomes (G19) | `R/d2_bd_smenu_v3B.png` | `P/LOTE_05/F1–F3`, `P/LOTE_06/B1–B2`, `P/LOTE_07/A1–A3` | visto: os 7 nomes |
| F. Minijogo | 1 e 2 | `bd_tmenu`, `bd_pmenu` — botões (G18) | `R/d1_bd_tmenu_v1.png`, `R/d1_bd_pmenu_v1.png`, `R/d2_bd_tmenu_v1.png`, `R/d2_bd_pmenu_v1.png` | `P/LOTE_08/B1` (duas folhas) | Disco 2 visto, menos "Próximo"; Disco 1 não testável |
| F. Minijogo | 2 | `bd_mstart`, `bd_mclear`, `bd_mlost`, `bd_mcomp` — letreiros (G21) | `R/d2_bd_m*_v5.png` | `P/LOTE_08/M1–M3`, `T1` | "Iniciada!" e "Fracassada!" vistos; "Cumprida!" e "Completa!" não |
| F. Minijogo | 1 | `bd_mstart`, `bd_mclear`, `bd_mlost`, `bd_mcomp` — só formatação (G29) | `R/d1_bd_m*_v1.png` | `P/LOTE_08/N1–N3` | não testável |
| F. Minijogo | 2 | `bd_gbg`, `bd_sbg` — HUD "bloco" / "vidas" (G25) | `R/d2_bd_gbg_v2.png`, `R/d2_bd_sbg_v2.png` | `P/LOTE_08/H1–H2`, `T1` | visto, ao lado dos números reais |
| F. Minijogo | 2 | percurso completo no PPSSPP | — | `P/LOTE_08/T1` | título, Ajuda, seleção, fase, pausa, partida, derrota |
| G. Extras | 2 | `et_icon`, `et_icon2` — rótulos (G24) | `R/d2_et_icon_v1.png`, `R/d2_et_icon2_v1.png` | `P/LOTE_08/X1` | `et_icon` visto; `et_icon2` não |
| H. Cut-ins "Pegou!" | 1 | `CUT_ORN01`–`64`, menos o 47 (G23) | `R/pegou_v2/d1/` | `P/LOTE_08/P1–P3` | 1 visto |
| H. Cut-ins "Pegou!" | 2 | `CUT_ORN100`–`155` (G23) | `R/pegou_v2/d2/` | `P/LOTE_08/P1–P3` | 2 vistos |
| I. CGs com texto | 2 | `CG226B` — "Love" (G27) | `R/d2_CG226B_v3_love_en.png` | `P/LOTE_08/C1, C1b, C1c` | não alcançado |
| I. CGs com texto | 2 | `CG312A` — título do Daisuke (G26) | `R/d2_CG312A_v1.png` | `P/LOTE_08/C2` | não alcançado |
| J. Cartões dos Cenários extras | 2 | `os01`–`os07` — nomes do EN (G28) | `R/os_cartoes_d2_en/` | `P/LOTE_08/O1–O2` | não alcançado |
| K. Decisão já encerrada | 2 | número "100" em "AKAGI SOFREU 100 DE DANO!" (G02) | sem alteração (sua decisão: manter a renderização anterior) | — | — |

Cada pasta de lote tem um `LEIA-ME.md` com o diagnóstico e o que mudou.

## Tabelas

| Arquivo | Conteúdo |
|---|---|
| `INVENTARIO_FINAL.tsv` | Os dois discos, uma linha por recurso: situação ao fim da etapa, candidata, alternativas, teste |
| `MANIFESTO_CANDIDATAS.tsv` | As 491 candidatas atuais, por disco e recurso |
| `ALTERNATIVAS_PARA_ESCOLHA.md` | Os 14 itens em que há mais de uma solução guardada |
| `RECURSOS_AINDA_EM_JAPONES.tsv` | O que permanece em japonês e por quê |
| `ALTERACOES_LINGUISTICAS.tsv` | Textos de imagens que mudaram (JP, EN, PT anterior, PT proposto, justificativa) |
| `REVISAO_TRADUCAO_BALOES.tsv` | Conferência JP × PT dos balões (feita por mim, não é revisão humana) |
| `PROBLEMAS_VISUAIS.tsv` | G01–G29: problema, evidência, causa, proposta, estado |
| `APROVACOES_VISUAIS.tsv` | Suas decisões e orientações, por data; nenhuma aprovação visual registrada |
| `TESTES_PPSSPP.tsv` | Todas as execuções no PPSSPP, com o resultado e a conferência do SAVEDATA |
| `AUDITORIA_CANDIDATAS.tsv` | Verificação técnica de cada candidata contra o JP (dimensões, cores, transparência, borda) |
| `PENDENCIAS.tsv` | O que falta, o que não pôde ser testado e o que depende de você |

## Relatórios e reprodução

- `RELATORIO_GRAFICO_FINAL.md` — relatório consolidado da etapa.
- `RELATORIO_GRAFICO.md` — histórico por lote (lotes 1–7).
- `scripts/` — tudo é reproduzível a partir dos originais; cada script traz no cabeçalho o que mede e o que faz.
- `fontes_experimentais/` — fontes livres baixadas para comparação, com a licença ao lado.
- `PROPOSTAS_TEXTO/` — a fala @100 de `_DSAO_0003T`, que acompanha o balão do Bajeena.
- `_trabalho/` — material intermediário e tentativas rejeitadas (não são candidatas).
