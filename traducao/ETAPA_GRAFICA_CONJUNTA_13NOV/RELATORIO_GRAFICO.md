# Relatório gráfico — etapa conjunta dos Discos 1 e 2 (13/11/2026)

Estado: **em andamento**. Lotes 1 a 6 de prévias apresentados; nenhuma imagem aprovada nesta etapa; nada integrado.
Arquivos oficiais, ISOs protegidas, candidatas preservadas e SAVEDATA do projeto não foram alterados (todas as
execuções do PPSSPP terminaram com "SAVEDATA do projeto: INALTERADO").

## 1. Inventário

| | Disco 1 | Disco 2 |
|---|---|---|
| Grupos de recursos gráficos | 347 (+ fonte) | 240 (+ fonte) |
| 1 — traduzida, aparentemente correta | 328 | 120 |
| 2 — traduzida, com problema visual | 11 | 72 |
| 3 — ainda em japonês | 0 | 23 |
| 4 — sem necessidade (decisão) | 0 | 24 |
| 5 — análise não concluída | 9 | 2 |

Fontes: `INVENTARIO_DISCO1.tsv`, `INVENTARIO_DISCO2.tsv`. PT do Disco 1 = candidata da retomada; PT do Disco 2 =
candidata F14. A categoria 2 do Disco 2 subiu de 8 para 72 por causa dos 61 balões com contorno verde (G14) e dos
carimbos.

## 2. Problemas encontrados (`PROBLEMAS_VISUAIS.tsv`)

| Id | Discos | Problema | Causa | Proposta | Estado |
|---|---|---|---|---|---|
| G01 | 1 e 2 | "Á" parece "À" ("Álbum") | agudo mal posicionado no glifo da FONTE.PGF | deslocar o acento 2 px, só nesse glifo | lote 1, aguarda avaliação |
| G02 | 2 | "100" desce 2 px em "SOFREU 100 DE DANO!" | escala do motor ancorada no topo; igual no JP | — | **encerrado: manter** (decisão do Mike) |
| G03/G04 | 1 / 2 | marca-d'água apagada no aviso de ficção | PT gravado sem a paleta JP | recompor sobre o JP | lote 1, aguarda avaliação |
| G05 | 1 e 2 | faixas no degradê do balão "página" | idem | recompor sobre o JP | lote 1, aguarda avaliação |
| G12 | 1 e 2 | ponta superior esquerda dos carimbos de explosão ausente | reconstrução de 27/10 sem essa ponta | v10: geometria medida no JP; nome P1, P2 ou P3 | lote 3, aguarda avaliação |
| G10 | 1 e 2 | degradê dos carimbos em degraus; pontas pálidas | fundo refeito sem o degradê JP | v10: pixels do JP fora do texto | lote 3, aguarda avaliação |
| G15 | 1 e 2 | tamanhos de fonte diferentes nos 7 carimbos | cada frase no maior tamanho que cabia | todas em 31, nome 26 | **regra decidida pelo Mike**; aplicada na v10 |
| G16 | 1 e 2 | letras grossas e contorno diferente do JP (cor/acabamento) | ExtraBold com contorno duro | v10: Bold (alt. Medium), contorno com o perfil medido no JP | lote 3, aguarda avaliação |
| G14 | 2 | contorno externo das letras verde em balão laranja (61 balões) | cor fixa do Disco 1 no gerador | repintar só a cor, pelo laranja da arte JP | mantida; vista no PPSSPP (lote 3); aguarda aprovação visual |
| G13 | 1 e 2 | balões de réplica: miolo com degraus de transparência | molde limpo posterizado (5–8 níveis; JP ~45) | restaurar a transparência do JP (323 balões) | defeito PT confirmado; alternativa no lote 3 |
| G06–G09 | 1 e 2 | restos do texto JP nos carimbos | apagamento incompleto | — | superado pela v9/v10 |
| G11 | 1 e 2 | "Informações" com letra mais leve que o JP | fonte aprovada em 24/10 | só registro | observação |

## 3. Conferência de silhuetas (pedido de 13/11)

- **Carimbos de explosão (t001/002/005/006):** a ponta marcada em vermelho existe no JP e faltava no balão PT (G12).
  O restante da silhueta confere: fora da área do nome, PT e JP diferem em 0–2 px.
- **Carimbos ovais (t003/004/007):** o canto atrás do nome confere com o espelho do lado direito do JP (0 px).
- **323 balões de réplica (242 do Disco 1, 81 do Disco 2):** comparados com o molde de cada forma, obtido pela mediana
  dos JP sem texto. Nenhum balão PT perde ou ganha silhueta em relação ao seu JP
  (`_trabalho/auditoria_baloes_modelo.tsv`).
- **Demais recursos traduzidos:** `_trabalho/auditoria_silhuetas.tsv`; diferenças de forma só nos cut-ins PCUT e
  ícones ORN, onde a forma é o próprio texto.

## 4. Testes (`TESTES_PPSSPP.tsv`)

- Vistos no PPSSPP: glifo Á (cabeçalho nos dois discos, fala no Disco 2); frases com número em escala (JP × PT);
  **balões laranja do Disco 2** em 3 cenas de Conversa a Dois, antes × depois (8 balões capturados, 6 com anel).
- Rodaram sem erro, mas **sem confirmação visual**: aviso de ficção e balão "página" (o percurso não os exibiu).
- **Não testados no PPSSPP**: carimbos v10 e a alternativa do miolo dos balões (G13). Só a codificação P8 sem perda
  foi conferida (407 pares recurso/disco).
- Inconclusivo: fala com Á no Disco 1 (roteiro parou no primeiro bloco).

## 4b. Revisão de tradução dos balões de réplica (`REVISAO_TRADUCAO_BALOES.tsv`)

Conferência por IA, não revisão humana. 333 linhas: 318 conferem, 5 observações de nuance, 1 proposta
("Era só vir como Bajeena") e 9 balões do Disco 2 mantidos em japonês, sem PT para conferir. No Disco 1, 24 casos
foram relidos na cena; 218 foram conferidos pelo JP, pelo PT e pela nota da tabela.

## 4c. Lote 4 (14/11) — decisões do Mike e primeiro levantamento das interfaces

Decisões registradas em `APROVACOES_VISUAIS.tsv`: ponta P3; peso Medium; frases em 31 e nome em 26 sem exceções;
manter o anel laranja; corrigir o miolo dos balões nos dois discos em cópia isolada; "Era só vir como Bajeena";
número 100 mantido como estava, sem novas alterações.

Feito neste lote:
- Carimbos v11 (P3, Medium, sombra refinada): a 3–5 px da letra a opacidade do marrom é 0,92 / 0,42 / 0,07, contra
  1,00 / 0,35 / 0,01 no JP (a v10 tinha 0,83 / 0,47 / 0,14).
- Miolo e anel dos balões do Disco 2 vistos no PPSSPP em 5 balões; balão "Era só vir como Bajeena" visto no jogo;
  fala da cena preparada em `PROPOSTAS_TEXTO/` (cena oficial não alterada).
- G17: abas "modo pular / modo auto / pular e auto" do Disco 2 recompostas sobre o JP do Disco 2.

Diagnosticado, ainda sem correção: G18 (botões de menu), G19 (`bd_smenu` do Disco 2 ainda em japonês na candidata),
G20 (ESCOLHA / USAR? / USOU!!) e G21 (resultados de missão do Disco 2). "Pegou!" ainda não foi levantado.

Duas premissas conferidas contra a candidata: os botões do Disco 2 **já usam as cores do Disco 2 japonês** (rosa e
pincelada preta), e o `bd_smenu` do Disco 2 **não foi traduzido** na F14 (o arquivo é idêntico ao JP).

## 4d. Lote 5 (14/11) — `bd_smenu` dos dois discos e abas do Disco 2 no jogo

- G19, `bd_smenu` do Disco 2: a candidata F14 ainda tinha a arte japonesa (arquivo idêntico ao JP). Propostas v1A
  (corpo 19) e v1B (corpo 21) feitas só a partir do JP do Disco 2: arabescos e asas são os pixels japoneses de cada
  faixa; nomes na cor do JP com contorno branco e brilho rosa medidos; "???" idêntico ao JP. Não testado no PPSSPP
  (minijogo fora do alcance dos roteiros).
- G22, `bd_smenu` do Disco 1: confere com o JP do Disco 1, exceto 4 pixels do "y" de Ayase na faixa de Kanako;
  correção separada de 4 pixels.
- G17, abas "modo pular / modo auto / pular e auto": vistas no PPSSPP antes × depois (cena normal e Conversa a Dois);
  a linha transparente e a linha clara repetida somem nos três estados.
- Pasta desta sessão: `RETOMADA_GRAFICA_NOVA_SESSAO/` (`ESTADO_RECUPERADO.md` e `LOTE_05/`).

## 4e. Lote 6 (14/11) — revisão do `bd_smenu` e Escolha / Usar / Usou

- G22, `bd_smenu` do Disco 1 (pedido do Mike): "???" passa a ser o do JP, pixel a pixel; nomes em duas propostas com
  Noto Serif CJK JP Bold (letras latinas da família Mincho dos kanji), maiúsculas de 18 e 17 px; área de tinta da
  proposta 1 a 1 % da do JP; 4 pixels de Ayase removidos.
- G19, `bd_smenu` do Disco 2: A × B comparadas a 1× sobre o fundo da tela de seleção (simulação) e diagnóstico da área
  transparente (nenhum arabesco visivelmente cortado). Preferência provisória do Mike: B.
- G20, `os_icon` dos dois discos: ESCOLHA e USAR? refeitos em letras de pixel com contorno próprio e sombra, como no JP;
  USOU!! (edição do Mike de 25/10) intacto; teste no PPSSPP do Disco 2 antes × depois.
- G17: a validação no PPSSPP das abas auto/pular fica registrada como automatizada, não como aprovação manual.

## 4f. Lote 7 (15/11) — ajustes do lote 6 e resultado de missão do Disco 2

- G22, `bd_smenu` do Disco 1: proposta 1 (Mincho 18) + "???" do JP + 4 px de Ayase é a candidata principal (escolha do
  Mike); as cores dos oito nomes conferem com o JP do Disco 1.
- G19, `bd_smenu` do Disco 2 (v3B): cor de cada nome = cor dominante das letras JP (Ayase 245,51,60, antes 246,103,111);
  113 pixels fracos (alfa ≤ 24) que sobravam do brilho dos kanji foram removidos. Os pontos magenta do lote 6 vinham
  da simulação: a área branca do `bd_sbg` é transparente.
- G20, ESCOLHA v2: 7 linhas, O/H/A com 4 px. No PPSSPP (L6b) a captura é idêntica à textura; o "borrão" do lote 6 era
  da minha ampliação de 1,5× na prévia.
- G21, Missão Cumprida!/Fracassada! v2: direção nova do Mike (tipografia de "Success!"/"Failure!"). A fonte do JP parece
  Gill Sans Ultra Bold (comercial); a Bowlby One (OFL) foi a mais próxima entre 13 fontes livres medidas (IoU 0,53).
  O brilho foi medido na linha inglesa do JP. P1/P2 foram para `_superadas/`. Não testado no PPSSPP.
- Fontes baixadas para comparação: `fontes_experimentais/` (todas OFL, licença ao lado de cada uma). Só a Bowlby One é
  usada numa proposta.

## 5. Limitações

- Os carimbos `s2_t00x` não aparecem em nenhuma cena conhecida; o minijogo `bd_*` não é acessível pelos roteiros.
- Os carimbos e os balões TK fazem parte da ISO de entrega do Disco 1, que continua intocada; qualquer troca ali
  depende de autorização expressa.
- O trecho da ponta escondido atrás do 介 não é visível no JP: a borda usada ali é a reta entre os dois trechos
  medidos.

## 6. Pendências (`PENDENCIAS.tsv`)

Principais: escolha P1/P2/P3 e do peso (Bold ou Medium) nos carimbos; decisão sobre o miolo dos balões (G13) e sobre a proposta de tradução; ver no jogo o aviso de ficção e o balão "página";
23 recursos do Disco 2 ainda em japonês; 13 títulos do Álbum; confirmação da decisão sobre os 24 ícones ORN; revisão
visual das demais imagens PT do Disco 2; decisão G13.

## 7. Onde está cada coisa

- Prévias: `PREVIAS_PARA_AVALIACAO/LOTE_01/` a `LOTE_06/` (cada um com `LEIA-ME.md`).
- Recursos corrigidos: `RECURSOS_CORRIGIDOS/` (fonte, imagens, `baloes_d2_anel/`; versões superadas em `_superadas/`).
- Decisões e avaliações: `APROVACOES_VISUAIS.tsv`. Comparações de referência: `COMPARACOES/`.
- Scripts reproduzíveis: `scripts/`. Material de trabalho: `_trabalho/`.

## 8. Fim da etapa (15/11)

O lote 8 e a consolidação estão em `RELATORIO_GRAFICO_FINAL.md`; o índice único para a avaliação é `INDICE.md`.
