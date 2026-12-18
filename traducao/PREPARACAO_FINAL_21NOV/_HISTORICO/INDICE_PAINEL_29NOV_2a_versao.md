# Pendências gráficas — reclassificação após as decisões do Mike (29/11/2026, 3ª rodada)

Este índice **substitui** a 1ª versão de 29/11 (guardada em `PF/_HISTORICO/INDICE_PAINEL_29NOV_1a_versao.md`). Ele também prevalece
sobre as pastas A/B/C do ZIP de 22/11.
O `PAINEL_1_SEM_TRADUCAO_29nov.png` continua útil só como visualização: a classificação dele está superada (vários itens foram decididos "manter").

## 1. Resolvidos / aprovados (decisões de 29/11)
| Item | Disco | Situação |
|---|---|---|
| ORN100 / ORN101 (はい/いいえ → SIM / NÃO; image_ornament + image_main) | D2 | **APROVADO pelo Mike (29/11)**, depois do ajuste feito por ele no Figma |

Histórico do ORN100/101:
* A PT "Sim/Não" do construtor (Kaushan Script) foi reprovada em 04/11.
* O Mike ajustou no Figma para SIM / NÃO em maiúsculas. O ponto observado era o M de "SIM", porque no EN o S de "YES" é menor que "YE".
* **Os PNGs finais do Figma não estão no projeto**: nenhum arquivo SIM/NÃO foi encontrado. Para integrar, o Mike precisa entregá-los
  (128×128 e 64×48 de cada).

Os demais aprovados estão no manifesto vigente 22NOV_g. Entre eles estão os 7 arquivos da lista de 22/11 e o et_bg do D1.

## 2. Mantidos em EN/JP por decisão (não são "sem tradução")
| Item | Disco | Decisão |
|---|---|---|
| bd_item1 "1up" | D1, D2 | manter como está |
| START/SELECT (sg_psp_button + first.dat sg_button) | D1, D2 | manter em inglês |
| BG90A (palco 「きりりん＆くろにゃん 劇場」) | D2 | o EN não traduziu → manter o original |
| CUT_PCUT06–10 (cartão de pontos 田村屋) | D2 | o EN não traduziu → manter o original |
| Círculo "Disc 1/2" dos 6 ícones 144×80 | D1, D2 | manter em inglês (22/11) |

Os ícones 144×80 contam como resolvidos, porque as legendas são PT aprovadas.

## 3. Precisam realmente de tradução nova
| Item | Disco | O que falta exatamente |
|---|---|---|
| 9 balões de réplica reservados: CKUR_0016TA/TB/TC, CKUR_0020TB/TC, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA | D2 | ver abaixo |

Situação dos 9 balões (fonte: `traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/BALOES_91.tsv`):
* **Já existe:** a PT da fala que cada balão cita (tradução externa), a referência EN e a forma do balão.
* **Falta:**
  * (1) o **texto PT do balão**: coluna `pt_final` vazia, estado "RESERVADO — derivar da tradução externa da fala; aprovação humana";
  * (2) a composição;
  * (3) a aprovação visual.
* **Por que ficaram reservados:** a fala citada é de escopo "OBJETIVA" (critério de conteúdo da Fase 14), e isso levou a pedir revisão humana.
* **Não estava "praticamente encaminhado":** nenhum dos 9 tem texto ou candidata. Os balões em si são frases curtas e neutras; o
  KIFK_0006TB "Lolicon", do mesmo grupo, já foi resolvido na F14.

## 4. Precisam de correção gráfica
| Item | Disco | Problema |
|---|---|---|
| et_bg (Extras) | D2 | versão de 17/11 fora do padrão aprovado em 20/11; refazer só com autorização específica |
| CUT_ORN100 / CUT_ORN101 (cut-ins "Pegou!") | D2 | aprovados no manifesto (17/11) **com o "Sim/Não" antigo**, reprovado em 04/11. Têm de ser recompostos com o SIM/NÃO aprovado (mesmo método dos CUT_ORN102/103/120/149: ícone 128 aprovado + "Pegou!" aprovado). Dependem dos PNGs do Figma |

## 5. Aguardam só aprovação visual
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
| ORN199 image_main ("WARNING!") | D2 | reuso do "CUIDADO!" aprovado do D1 (ver ORN199 abaixo) |

## 6. Aguardam só formalização / ajuste administrativo
* Derivados de ORN102/103/120/149 (pequenos 64×48 + cut-ins), D2 — folha `IF/folhas/FORMALIZACOES_22nov.png`.
* ORN100/101: receber os PNGs do Figma e registrar no próximo manifesto. Já contam como aprovados.

## 7. Dependem de decisão do Mike
| Item | Disco | Decisão pedida |
|---|---|---|
| ORN199 image_ornament (cartão amarelo 「槇島沙織」, 128×128) | D2 | **o EN NÃO traduziu** (EN = JP pixel a pixel; não há outro cartão desse tipo no jogo, logo não há lettering EN a seguir). Pela regra "se o EN traduziu, o PT traduz", ficaria mantido; o Mike tinha indicado tratamento → confirmar: manter × traduzir (romanização "Saori Makishima" com estilo derivado do JP e encaixe do kanji) |
| ORN126 "Garotas otaku, unidas!" (3 arquivos) | D2 | escolher o recuo (texto aprovado em 18/11) — `IF/folhas/ORN126_recuo.png` |
| bd_thelp01 | D1, D2 | escolher a versão: PT atual × PT corrigida em 20/11 — `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png` |
| Vídeos: D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA | D1, D2 | manter × legendar (reencodar); não incluídos nas decisões de 29/11 |

## ORN199 — dois elementos diferentes
1. **Ícone "WARNING!" (image_main/ORN199, 64×48)**
   * É **idêntico pixel a pixel** ao ícone JP do D1 `image_main/ORN99` (ícone da Fuga de emergência; EN = JP nos dois discos).
   * O D1 já tem a solução **APROVADA**: "CUIDADO!".
     * Registro: `traducao/disco1/sistema/imagens_qa.tsv`, linha 29 — aprovado no PPSSPP em 26/10 e mantido no encerramento de 30/10.
     * Arquivo: `build/imagens/pt_ui/image_main@ORN99.gim.png`, md5 9223fc2a93ce744d5f83d672ec0fa81a = o da raiz oficial do build final do D1.
   * Como a base é a mesma, **a solução do D1 resolve o D2 diretamente**: basta reusar o mesmo arquivo. Não é tradução nova, nem
     redesenho, nem harmonização.
   * Falta: o Mike confirmar o reuso e registrar no manifesto.
2. **Cartão amarelo 「槇島沙織」 (image_ornament/ORN199, 128×128)**
   * É outro recurso. O EN manteve o kanji.
   * Decisão pendente: ver o grupo 7.
   * Se for traduzido: estilo/lettering próprio (não há EN) e ocupação/proporção do kanji original.
