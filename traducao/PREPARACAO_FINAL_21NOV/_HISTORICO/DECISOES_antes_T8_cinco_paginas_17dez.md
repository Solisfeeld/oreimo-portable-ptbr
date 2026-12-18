# Decisões que dependem só de você — índice único (13/12/2026)

Este índice junta tudo o que espera a sua decisão. Pode decidir agora, sem esperar os lotes de cobertura: nenhum item abaixo depende
deles. Nada aqui foi aprovado, promovido ou aplicado.

As imagens já existem e não foram geradas de novo. Cada pasta citada tem:
- as folhas JP × EN × PT × candidata, em 1:1 e ampliadas;
- as capturas reais do jogo;
- o LEIA-ME do item.

Abreviações: `C7` = `AG/CONFERENCIA_MIKE_07DEZ/itens/` (ZIP: `AG/CONFERENCIA_MIKE_07DEZ_v2.zip`); `N3` =
`AG/CONFERENCIA_MIKE_07DEZ_COMPLEMENTO_N3/`; `ED` = `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/`; `AG` = `traducao/AUDITORIA_GLOBAL_06DEZ`.

**Estado em 14/12/2026, 22h34:** a auditoria funcional por fala dos dois discos está encerrada pelos critérios de 13/12.
- D1: 18.472/18.475.
- D2: 18.427/18.681 pela repetição; mais 251 fechadas por captura ou como código morto.
- Restam 6 lacunas registradas abaixo do limite.
- Detalhes: `AG/ROTAS_08DEZ/COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2.

Do lado técnico, não falta nada antes das suas decisões abaixo. São elas que destravam o manifesto 22NOV_aq e os builds finais.

**15/12:** conferência definitiva iniciada. Pacote e índice item → material em `AG/CONFERENCIA_MIKE_15DEZ/INDICE.md`; o T-11 detalhado está em `AG/CONFERENCIA_MIKE_15DEZ/T11_revisao_editorial/`.

**Como responder:** uma linha por item, por exemplo "D2-3: N2", "T-1: A", "X-1: reconstruir com E5+AG21+v6" ou "rejeito". Aplico
só o que você autorizar. Depois vem o manifesto 22NOV_aq, a ISO de teste, a conferência no jogo e as regressões.

---

## 0. Decisão central do D1: D-D1 (destrava vários itens)

> **14/12, 22h46 — DECIDIDO pelo Mike:** reconstruir com E5+AG21+v6, inicialmente como ISO de teste.
> - Feito: `build/iso_teste/Oreimo_D1_TESTE_DD1_E5_AG21_v6_14dez.iso` (md5 1ea0b2ba…), bit a bit igual à EXP do D1.
> - Relatório e promoção preparada: `AG/DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`.
> - **PROMOVIDA em 14/12, às 23h17, com a sua autorização:** entrega D1 = 1ea0b2ba; a anterior está em `backups/disco1/`.
> - Os demais itens abaixo continuam pendentes, sem aprovação automática.

| | |
|---|---|
| **Pergunta** | Reconstruir o D1 (entrega 53eab298) ou mantê-lo como está? Se reconstruir, com qual escopo? |
| **Defeitos comprovados na entrega** | **AG21 (ALTA)**: no `BKIR_0107A`, o O.R.E. 28 salta para `BKIR_0109E` (reproduzido no jogo, s110). **AG16**: franja escura em 84 recursos. **Sem o `--hud`** ("CUIDADO!"). **AG04**: os_icon antigo, com letras borradas. **P11/AG03**: texto e degradê do modo pular. **bd_tbg** com o subtítulo antigo. **AG14**: 119 contornos de balão. Diferenças editoriais (ED 2, 3, 4b). |
| **Já pronto** | ISO EXPERIMENTAL do D1 (`build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`, md5 1ea0b2ba…). Nela, AG21 correto, E5 (84) e `--hud`. Validada no jogo (cut-ins, janela de Record, 34/34 finais, álbum 100 %). |
| **Aprovar** | Monto o escopo que você escolher e faço o build e as regressões do `INDICE_PENDENCIAS` §7. A entrega antiga fica preservada até a troca. |
| **Rejeitar** | A entrega segue com AG21 (uma opção da janela do BKIR_0107A leva à cena errada) e com os defeitos visuais acima. Os itens marcados "D1" abaixo ficam sem efeito. |
| **Material** | `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md`, `AG/ISO_EXP_D1_07DEZ/LEIA-ME.md`, `AG/CANDIDATAS_D1_07DEZ/LEIA-ME.md` §4, `C7/18_outras_pendencias/` |

## 1. Recursos gráficos (entram no manifesto 22NOV_aq do D2 e, se o D1 for reconstruído, no D1)
| id | item | situação comprovada | opções | se aprovar | se rejeitar | material |
|---|---|---|---|---|---|---|
| G-1 | **Transparências E5** — ✅ **APROVADO pelo Mike em 15/12** (D1: as 84 já na entrega ficam; D2: as 53 aprovadas; exclusões documentadas, ORN149 A27m4 e ORN118 LOVE preservados; ORN120/ORN126 seguem nas decisões próprias; demais recursos da conferência do G-1 aprovados; `AG/PROMPT_MIKE_15DEZ_G1_APROVACAO_ET_ICON.md`) | D2: 53 correções na EXP do D2, vistas no jogo; em OpenGL 2× a franja escura some sem halo novo. D1: 84 na EXP do D1, vistas no jogo. | lote todo, em parte ou nenhum | entram no 22NOV_aq (D2) e no build do D1 | a franja escura fica (só aparece em renderização ampliada) | `C7/01_transparencias_D1_D2/`, `N3/01_*` |
| G-2 | **NOVO × NEW** — ✅ **APROVADO e ENCERRADO pelo Mike em 15/12** (D1 e D2; `AG/PROMPT_MIKE_15DEZ_G2_APROVACAO_SG_NEW.md`). Sem entrada nova no 22NOV_aq: o sg_new já é 1 das 84 (D1, já na entrega) e 1 das 53 (D2) do G-1 (`RESERVA_22NOV_aq.tsv`) | correção de transparência (vermelho) na EXP; no jogo fica igual ao NEW do JP | aprovar / não | entra no 22NOV_aq | fica o halo/linha (P05/P10) | `C7/02_NOVO_x_NEW/` |
| G-3 | **ESCOLHER / USAR?** (D1 e D2) — **15/12: o Mike não aprovou N1/N2/N4; CAND4 (refinada da N2) em `AG/G3_LETTERING_CAND4_15DEZ/`; ajuste fino (? 1 px à esquerda) = CAND4b; ✅ **APROVADO pelo Mike em 15/12 após remover o pixel do canto superior direito do USAR?** (`AG/G3_LETTERING_FINAL_15DEZ/`; `AG/PROMPT_MIKE_15DEZ_G3_PIXEL_FINAL_APROVACAO.md`); reservado para o 22NOV_aq (D1 l.347, D2 l.350; `RESERVA_22NOV_aq.tsv`)** | v6 vigente; CAND3 N1, N2 e N4 prontas | v6, N1, N2 ou N4, por disco | troca no manifesto | fica a v6 (limpa) | `C7/03_ESCOLHER_USAR_N1_N2_N4/` |
| G-4 | **USOU!!**, correção B (transparência) — ✅ **APROVADO e ENCERRADO pelo Mike em 15/12** (pequeno e grande, D1 e D2; `AG/PROMPT_MIKE_15DEZ_G4_APROVACAO_USOU.md`). Lettering editado pelo Mike preservado; E5 B mantida; pulsação de 250 ms (código do EBOOT) inalterada. Sem entrada nova no 22NOV_aq: as células 4/5 do `os_icon.gim` já estão nas texturas finais do G-3 (D1 l.347, D2 l.350; `RESERVA_22NOV_aq.tsv`). Franjas e animação: PPSSPP na ISO de teste consolidada | geometria = original; a sua edição foi mantida | aprovar B / não | entra B | fica o defeito de transparência | `C7/04_USOU_pequeno_grande/` |
| G-5 | **Indicadores Auto/Pular** (P11, D1 e D2) — ✅ **APROVADO e ENCERRADO em 15/12, 20h06** (`AG/PROMPT_MIKE_15DEZ_G5_APROVACAO_INDICADORES.md`): versões finais de `AG/G5_INDICADORES_FONTE_EN_15DEZ/candidatas/` (glifos do EN original, altura reduzida, "pular & auto" com o "&" idêntico ao original de cada disco); D1 md5 85c1567bda70860ff6ee7d5a937f6f38, D2 md5 8f6d2e6b03fc915846c6199aa1bed773 (sha256 em `RESERVA_22NOV_aq.tsv`); texturas protegidas (somente leitura); D2 troca a linha 344 no 22NOV_aq; D1 só num novo build do D1; PPSSPP na ISO de teste consolidada. (Histórico: a candidata P11 v2 não foi aprovada em 15/12.) | texto 1 px fora da linha do JP (medido) | aprovar a candidata / não | entra no manifesto | fica o desvio de 1 px | `C7/05_indicadores_de_modo/` |
| G-6 | **ORN120**, pequeno + cut-in — ✅ **APROVADO 15/12, 21h44** (`AG/PROMPT_MIKE_15DEZ_G6_APROVACAO_ORN120.md`): ícone de 18/11 com o raio corrigido (l.540), pequeno traduzido (l.541) e cut-in traduzido de 30/11 + E5 A (l.453, md5 fe450e78; a 5ª coluna com 本能 não é usada); `AG/G6_ORN120_FINAL_15DEZ/`; PPSSPP na ISO de teste consolidada | ícone já aprovado; o cut-in vigente tem a franja (versão corrigida pronta) | confirmar os derivados | formalizo | ficam os derivados atuais | `C7/06_ORN120/` |
| G-7 | **ORN126**, posição — ✅ **DEFINITIVAMENTE APROVADO e ENCERRADO 15/12, 22h28** (`AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_ORN126.md`, `AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_DERIVADOS.md`): ícone com o recuo do JP (8,7 px; o "!" fora da área visível, aprovado assim; md5 b54684ea, l.546), pequeno atualizado (d3e8f95c, l.547) e cut-in atualizado com acabamento de 30/11 + E5 A (a055e53e, l.459) — `AG/G7_ORN126_RECUO_JP_15DEZ/`, `AG/G7_ORN126_DERIVADOS_15DEZ/`; reservados para o 22NOV_aq, somente leitura; resta só o PPSSPP na ISO de teste consolidada | texto aprovado; na ISO ainda está o JP | escolher a posição (recuo) | entra no manifesto | o ORN126 fica em JP | `C7/07_ORN126/` |
| G-8 | **ORN149**: avaliação visual, da animação e do áudio — **16/12, 00h20: APROVADO VISUALMENTE pelo Mike** (A27m4: ícone cf1c4e66…/4ea60f65…, pequeno eaed456c…/9a4d6f67…, cut-in A 6673d48b…/cdf09385…; somente leitura; já no 22NOV_ap, l.482/550/551, sem entrada nova na reserva; `AG/PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`); animação, áudio e comportamento no PPSSPP da ISO de teste consolidada | A27m4 encerrada e formalizada; teste técnico feito | sua avaliação no PPSSPP | nada a mudar | — | `C7/08_ORN149_avaliacao/` |
| G-9 | **bd_thelp01** (D1 e D2) | PT atual (construtor) × PT corrigida de 20/11 | escolher | entra a escolhida | fica a atual | `C7/09_bd_thelp01/` |
| G-10 | **14 degraus** nos balões do D2 | candidatas de 01/12, sem problema de transparência | aplicar / não | entram no manifesto | ficam os degraus | `C7/10_14_degraus/` |
| G-11 | **et_icon** + **bd_tbg V3 no D1** — **pendência nova (15/12):** ordem do nome do minijogo no et_icon do D2 (TROCA-ROUPA / QUEBRA-BLOCOS → QUEBRA-BLOCOS / TROCA-ROUPA, como no glossário); ✅ **et_icon e et_icon2 do D2 APROVADOS pelo Mike em 15/12** (`AG/PROMPT_MIKE_15DEZ_G11_APROVACAO_ET_ICON.md`), reservados para o 22NOV_aq (linhas 368/369; `DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`); conferência no PPSSPP na ISO de teste consolidada. **O bd_tbg V3 no D1 continua pendente** | et_icon corrigido (E5) na ISO; o D1 tem o subtítulo antigo | aprovar | entram | D1 com o subtítulo antigo | `C7/11_Extras_e_letreiros/` |
| G-12 | **AG20**: "ersonagen" na pausa do minijogo | visto no jogo; a candidata mostra "Personagens" inteiro (ISO `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`) | autorizar a correção de posição | entra no manifesto (D1 e D2) | fica "ersonagen" | `C7/19_AG20_Personagens_minijogo/`, `N3/19_AG20_D1/` |
| G-13 | **「人生相談」 no ícone CENÁRIOS EXTRAS** (D2) | o kanji ficou em JP no ícone | A manter / B candidata PT | B exige autorizar a candidata | fica o kanji | `ED/LEIA-ME.md` §5 (+ 4 PNG) |

## 2. Texto (cenas, envpsp, Extras)
| id | item | situação | opções / recomendação técnica | se aprovar | se rejeitar | material |
|---|---|---|---|---|---|---|
| T-1 | `_JDAI_0001A`@169 "Ninguém quem?" (JP 誰に？) | eco truncado; não pergunta o que o JP pergunta | **A "Quem não pode saber?"** (recomendada) / B "Saber, quem?" / C "Por quem?" | troco 1 unidade | fica "Ninguém quem?" | `ED/LEIA-ME.md` §1 |
| T-2 | "Aperte um botão." × "Pressione um botão" (D1) | o D2 já é uniforme | D1 3215 e 4545 → "Pressione um botão" | só com o build do D1 | D1 inconsistente | `ED` §2 |
| T-3 | "Comentários das CGs 2" (D1) × "de CG 2" (D2) | inconsistência entre discos | D1 3213 → "Comentários de CG 2" | só com o build do D1 | fica | `ED` §3 |
| T-4 | "Disc 2" e "Bônus de Integração" (D1 3214) | — | manter "Disc 2"; 3214 → "Bônus de conexão de dados" | só com o build do D1 | fica | `ED` §4 |
| T-5 | **AG22**: texto ampliado ｛N：｝ que passa do pé da caixa (D2) | 7 caixas vistas em jogo normal: **5 cortadas** (`_GSEN_0025A`@20, `_JDAI_0003A`@254/@528, `_GSEN_0016A`@58, `_FAYA_0030A`@130) e 2 rentes e legíveis | (a) só as cortadas ou também as rentes; (b) forma: 1 = ¶ (2 caixas, mantém a escala do JP), 3 = escala menor (1 caixa, menos ênfase). A forma 2 (＿ como no JP) não resolve: o PT já amplia só o trecho do JP, e no `_GSEN_0025A`@20 o resultado ainda dá 400. Alturas calculadas para cada variante no §7. Recomendação técnica: forma 1 nos 5 casos (todas as caixas ≤ 300) | aplico, gero a ISO de teste e confiro as 5 no jogo | letras ou descendentes cortados nessas 5 caixas | `AG/AG22_altura_escala_07dez/LEIA-ME.md` §5–§7 (+ folhas de 13/12; variantes em `variantes_13dez/`) |
| T-6 | **18 falas do tipo 104** | ST rev1; os ramos A, B e C foram vistos no jogo (18/18) | revisão editorial (JP × EN × PT) | passo para ok | ficam rev1 | `C7/12_18_falas_tipo104/` (`CONFERENCIA_TEXTUAL.md` §1) |
| T-7 | **2 falas da cena de depuração** (`_AASTARTPOINT`) | em JP; não aparecem no jogo normal | traduzir / manter | traduzo | ficam em JP (invisíveis) | `C7/13_2_falas_depuracao/` |
| T-8 | **Dicas O.R.E.** (AG06) — 15/12, 22h38: simulação dos 6 títulos longos rediagramada (título em 2 linhas, 0 px no pontilhado; texto igual) em `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/` (`AG/PROMPT_MIKE_15DEZ_T8_DICAS_TITULOS_LONGOS_LAYOUT.md`); **16/12: diagramação APROVADA VISUALMENTE** (`AG/PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`); análise técnica em `ANALISE_TECNICA_16DEZ.md` (descrição: viável por texto; título em 2 linhas e uso da mesma string em outras telas: não comprovados, verificar no PPSSPP por gravação na RAM, sem ISO; **teste em memória AUTORIZADO em 16/12, ≈00h30**, para depois do horário permitido e com autorização de retomada: `AG/PROMPT_MIKE_16DEZ_T8_AUTORIZACAO_TESTE_MEMORIA.md`); 16/12, 15h06–16h46: TESTE EM MEMÓRIA FEITO (`AG/T8_DICAS_TITULOS_LONGOS_15DEZ/teste_memoria_16dez/LEIA-ME.md`): descrição com `_` inicial FUNCIONA (24 px abaixo, quebras da folha, 0 px no ícone, 0 no rodapé; 2542 termina em y 237); **título em 2 linhas NÃO é suportado** (`_`, U+FF3F e U+000A não quebram; o `_` aparece também na Lista O.R.E. e na barra antes do USAR?) = limitação registrada, nenhuma alternativa proposta; a página "2536" da folha é a pág. 3 do No. 06 (título real 2534 "Cachoeira casamenteira do Kiyomizu-dera"); tudo restaurado (memória byte a byte, cartão sha256, config sw1x, ISO md5 igual); REVISÃO DO DIAGNÓSTICO (16/12, `AG/PROMPT_MIKE_16DEZ_T8_REVISAO_DIAGNOSTICO_TITULOS.md`; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez/LEIA-ME.md`): pelas capturas reais, **5 títulos do D1 invadem** (No. 06/2534 +49 px, 08 +30, 18 +71, 46 +23, 64 +67; só o 64 cobre a arte de forma visível, 554 px), **No. 22 NÃO invade** (x 290), **D2: 0** (maior x 281); descrições = problema separado (deslocamento de 24 px validado); INVESTIGAÇÃO LOCALIZADA (16/12, noite; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/INVESTIGACAO_TITULOS_LOCALIZADA_16DEZ.md`): layout das Dicas no envpsp (título 55,42 escala 0,82; ícone 296,40; global, sem parâmetro por entrada); sem EBOOT/fonte/encurtar não há solução localizada; alternativas A (escala global ≈0,63), B (mover ícone, global), C (EBOOT: escala automática só no título que não cabe, 77–91 %), D (EBOOT: 2 linhas), E (redação); nada executado; SIMULAÇÃO DA ALTERNATIVA C (16/12, noite; `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/simulacao_alternativa_C_16dez/`): folha JP/EN/PT vigente (real)/PT C, escalas 76–91 %, 0 px na área do ícone; duas leituras (motor estimado com espaçamento irregular × redução uniforme); ALTERNATIVA C NÃO APROVADA (16/12); NOVA PROPOSTA simulada (`AG/T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/`): título 0,82 em 2 linhas (28 px), descrição 0,7 deslocada 28 px só nas 9 páginas das 5 entradas, quebras naturais recalculadas, texto intacto, 0 px no ícone e no rodapé; quebra nova do No. 06 para conferência; análise: patch localizado viável em princípio (U+000A invisível na lista; título dividido só na rotina da página de Dicas), falta localizar a rotina e testar a barra do Record; **16/12: diagramação em 2 linhas APROVADA VISUALMENTE** (`AG/PROMPT_MIKE_16DEZ_T8_APROVACAO_2LINHAS_INVESTIGACAO_DEPURADOR.md`); diagnóstico pelo depurador em `AG/T8_DICAS_TITULOS_LONGOS_15DEZ/DIAGNOSTICO_DEPURADOR_16DEZ.md`: título desenhado só em 0x6b9f8 (exclusivo da página de Dicas, provado no jogo; lista 0x6afa4 e barra do Record 0x6dc98 são outras chamadas); U+000A = 0 px na lista, nas Dicas sem patch e na barra do Record (controle `_` visível); folga do rodapé dos Nº 08/64 = 2 px (y 241); estratégia (desvio único em 0x6b9f8 + global do y da descrição; área do código ainda a provar) **aguarda autorização do Mike**; EBOOT/ISO intocados ; **17/12: CORREÇÃO EXECUTADA EM ISOs DE TESTE** (`AG/PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md`; `AG/T8_CORRECAO_COMPLETA_17DEZ/LEIA-ME.md`): 165/165 páginas no padrão aprovado (D1 84/87 → 0/87 e D2 78/78 → 0/78 com letra sobre a figura/rodapé, medido em capturas reais); EBOOT do D1 com desvio localizado (0x6b9f8 → 0x21b150, área provada); ISOs `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso` (0a2dfc09) e `…D2_TESTE_T8_DICAS_17dez.iso` (f3275816); **5 páginas com redação E4 (texto alterado) aguardam decisão editorial**; PENDENTE da conferência visual do Mike; nada promovido | 13 redações + 1 quebra + 6 títulos longos do D1; simulações com a fonte calibrada | aprovar por item | aplico os itens aprovados | ficam as atuais | `C7/14_Dicas_ORE/` (`CONFERENCIA_TEXTUAL.md` §4–§7) |
| T-9 | **P08**: Histórico do D2, "Trocar exibição" | problema visto no jogo | aprovar a proposta | aplico | fica fora da faixa | `C7/15_P08_Historico/` |
| T-10 | **13 títulos do Álbum** do D2 em JP | reservados | traduzir / decidir | traduzo | ficam em JP | `C7/16_Album_13_titulos/` |
| T-11 | **Revisão editorial** das unidades rev1: 2.567 da A6, 43 da V4; G4 14; G2 665 e G3 260 reservadas | importadas e conferidas tecnicamente; falta a sua aprovação editorial | aprovar como estão, por amostra, ou pedir revisão dirigida | passam a ok | ficam rev1 (não bloqueiam o build, mas a entrega final pede a sua palavra) | `C7/18_outras_pendencias/`, `PF/INVENTARIO_A6_2567.tsv` |

## 3. Executável (EBOOT) — só com autorização explícita
| id | item | situação | se aprovar | se rejeitar | material |
|---|---|---|---|---|---|
| E-1 | **P04**: はい/いいえ na janela "Voltar para esta fala?" (D1 e D2) | string fixa no EBOOT (D2 0x209e80, D1 0x20c530); proposta de bytes pronta | troco a string → "Sim/Não" (teste no jogo) | fica em japonês | `AG/P04_sim_nao/DIAGNOSTICO_P04.md` |
| E-2 | **AG08**: datas AA/MM/DD nas telas Salvar/Carregar | igual ao JP; leitura ambígua no Brasil (26/12/06) | exige mudar o código que desenha a data (investigação + teste) | fica como no JP | `AG/AG08_formato_data/` |

## 4. Limpeza que depende de você
| id | item | situação |
|---|---|---|
| L-1 | ISOs `estavel_*`, `TESTE_sem_ingles` e `base_jp_fonte_aprovada` (≈ 9,8 GB) | conteúdo único e só em parte reprodutível; ficam até a sua decisão |

---
**Já resolvidos (não estão na pauta):** USOU!! (versão atual mantida), AG19 e AG19b, ramo C do tipo 104 (visto no jogo), `_JDAI`
(998/998), os 64 finais, AG21 reproduzido, ORN149 (encerrado), P01/P06/AG15/AG17 (como no JP).
