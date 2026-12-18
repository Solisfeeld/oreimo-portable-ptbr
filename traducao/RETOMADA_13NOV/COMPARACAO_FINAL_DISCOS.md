# Comparação dos dois discos (13/11/2026)

Escrito para: você (Mike), para decidir se os dois discos estão num nível comparável antes da etapa de imagens.

Legenda da coluna "base": **R** = reproduzido nesta sessão (recalculei ou reexecutei); **D** = documentado por uma
fase anterior e não repetido; **I** = inconclusivo; **P** = pendente.

## 1. Quadro geral

| Aspecto | Disco 1 — candidata `D1_candidata_retomada.iso` | base | Disco 2 — candidata `F14_candidata_recursos.iso` | base |
|---|---|---|---|---|
| Cenas | 299 de jogo (+ AASTARTPOINT de depuração = 300 no RES.DAT) | R | 269 | R |
| Unidades de tradução | 18.852 | R | 18.986 | R |
| Unidades com PT nas fontes da candidata | 18.852 (100 %) | R | 18.986 (100 %) | R |
| Texto da ISO = fonte | 18.852/18.852 (entrega e candidata, unidade a unidade) | R | OBJ = build em memória 269/269 | D (F13/F14) |
| Origem da tradução | Claude, do JP, revisada em 299 cenas (`ok`), conferência manual sua em 31/10 | D | 16.376 Claude (do JP) + 2.610 externas (2.094 outra instância do Claude, 281 Codex, 192 pasta "AS 232") + 43 V4 | D |
| Revisão semântica JP × PT (por unidade) | 17.923 com leitura registrada (14.749 de 06/11; 1.625 + 451 relidas em 10/11; 2.748 lidas hoje, das quais 2.715 dentro do escopo) | D + R (hoje) | 16.376 traduzidas e revisadas na tradução + 1.628 das 2.610 relidas na F13 | D |
| Sem revisão semântica pelo Claude | 929 (896 sugestivo + 33 reclassificadas hoje) | R | 982 (665 sugestivo + 260 reservadas + 43 V4 + 14) | D |
| Aprovação humana | entrega aprovada por você em 31/10–01/11 (conferência manual); **as 11 correções novas não têm aprovação** | D | nenhuma | D |
| Correções linguísticas na candidata | 11 (10 de 10/11 + 1 de hoje) | R | 7 da F13 + 30 trocas editoriais + 3 no envpsp; 7 truncamentos restaurados | D |
| Falas truncadas | 0 (todas as 18.852 conferidas contra a fonte) | R | 7 achadas e restauradas (09/11) | D |
| Caixas de continuação | 50 (iguais à entrega; nenhuma correção mudou o nº de caixas) | R | 38 `REFORMULAR?` aceitas, 2 ORFA; 20 falas com caixa nova testadas | D |
| Records (1301) | 308 campos conferidos, 0 divergências; os 4 campos errados da entrega corrigidos | R | 0 inconsistências no oráculo (F13/F14); 1 campo corrigido (`_GSEN_0024A`) | D |
| Saltos (702) e réplicas (1400) | 1.189 + 588 campos, 0 divergências | R | 0 inconsistências | D |
| Outros blocos (não texto) | idênticos à JP em todas as cenas | R | 36.241 blocos especiais idênticos à JP (F10) | D |
| Arquivos da ISO que mudam em relação à entrega/base anterior | só RES.DAT e first.dat; 14 cenas (11 texto + 3 só Record) | R | F14 × F13: só RES.DAT, first.dat, envpsp.dat | D |
| Verificação de recursos (texturas, áudio, vídeo) | 15/17; as 2 falhas são linhas de base antigas (regra antiga do 1301; manifesto da entrega) | R | F14: 176 GIM no formato P8 do JP; áudio idêntico | D |
| Testes no PPSSPP | ver §2 | R | 13 (F14) + 16 (F13) + 30 (F12) + 11 (F10) execuções | D |
| Recursos gráficos ainda em JP/EN | entrega aprovada; nenhum pendente conhecido no Disco 1 | D | 9 balões, 13 títulos do Álbum, 8 imagens/grupos, 1 string do Fluxograma | D |
| Integridade dos protegidos | manifesto desta sessão (ver relatório final) | R | 13.929/13.929 em 10/11 | D |

## 2. Testes no PPSSPP do Disco 1 (esta sessão, base R)

* Record 53 (contagem corrigida 6 → 7) **validado** numa cadeia real de 6 cenas, com **controle negativo na entrega**
  mostrando o defeito (janela uma fala mais curta). É o mesmo tipo de validação que o Disco 2 teve nas Fases 8, 10 e 12.
* 3 das 7 correções de diálogo vistas no jogo; 4 em ramos não alcançados em jogo novo (conferidas só na ISO).
* Não testados: Records 28, 30 e 50; os 4 avisos de O.R.E.
* Comparação: o Disco 2 tem mais execuções documentadas (≈ 70 entre as Fases 8 e 14), mas também deixou ramos não
  alcançados (`_KIFK_0022A` @98, `_GSEN_0013T` 702@145, #35, #13, #39) e recursos só conferidos na ISO.

## 3. Leitura objetiva

* **Integridade estrutural**: equivalente. Nos dois discos as candidatas têm 0 divergências de saltos, réplicas e
  Records; no Disco 1 isso foi reproduzido hoje com um verificador independente, no Disco 2 está documentado com o
  oráculo das fases e os hashes batem.
* **Cobertura linguística**: comparável, com a mesma regra de escopo. Disco 1: 17.923 de 18.852 com leitura registrada
  (95 %); Disco 2: 16.376 traduzidas e revisadas do JP + 1.628 das 2.610 externas relidas (18.004 de 18.986, 95 %).
  Em ambos ficam fora as unidades sugestivas com personagem menor (929 × 982).
* **Diferença de qualidade de origem**: o Disco 1 foi todo traduzido do JP e conferido por você em 31/10; no Disco 2,
  2.610 unidades vieram de outras IAs/fonte externa, e 982 delas não tiveram releitura semântica. O Disco 2 tem, portanto,
  mais risco residual de sentido do que o Disco 1.
* **Validação funcional**: o mecanismo crítico (Records com continuação na janela) foi validado no jogo nos dois discos.
* **Estado de entrega**: o Disco 1 tem uma entrega aprovada e uma candidata melhor que ela (11 textos + 4 Records); o
  Disco 2 só tem candidatas, e o projeto oficial está a 2.567 unidades de distância delas.
* **Recursos gráficos**: o Disco 1 está fechado (entrega aprovada); o Disco 2 tem 35 itens ainda em JP.
* **Conclusão**: os dois discos estão num nível comparável de integridade estrutural e de cobertura de revisão, com o
  Disco 2 atrás em aprovação e em recursos gráficos. Nada disso impede começar a etapa de imagens.
