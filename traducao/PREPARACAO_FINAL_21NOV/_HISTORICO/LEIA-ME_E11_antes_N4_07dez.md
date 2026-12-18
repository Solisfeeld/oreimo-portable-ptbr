# E11 — cobertura funcional dos dois discos (07/12/2026, pedido "continuidade pós-ISO EXP do D1", item 7)

São três tipos de evidência, e cada linha diz qual delas usa:
- **estática**: leitura dos OBJ e das tabelas das ISOs, sem rodar o jogo;
- **inspeção**: a cena no lugar do prólogo, com a pasta inteira, num jogo novo. É mecanismo de teste, não jogo normal;
- **execução normal**: jogo a partir do título ou de um save do cartão isolado.

## 1. Escolhas, saltos e finais — evidência estática (`E11_GRAFO_*.tsv`, `E11_GRAFO_RESUMO.txt`)
Script: `AG/scripts/e11_grafo_cenas_07dez.py`. Ele só lê e reutiliza, sem mudança, a `conferir_cena` do verificador histórico.

O que ele faz, para cada ISO PT contra o JP do mesmo disco:
- **por cena:** a sequência de blocos tem de ser igual (fora as caixas de continuação), com os mesmos ids de voz, e **todo** índice
  de salto, janela e opção de Record tem de apontar para o bloco equivalente ao do JP;
- **nomes de cena:** a lista do `scriptname.txt` tem de ser igual à do JP (os saltos entre cenas usam índices dela);
- **grafo de cenas:** os blocos 703 são lidos separadamente no PT e no JP e comparados aresta por aresta;
- **alcance:** são calculadas as cenas que o grafo alcança a partir do início do disco. O cálculo exclui o `AASTARTPOINT`, menu de
  depuração que aponta para todas as cenas.

| ISO | cenas | erros de salto/opção/voz | grafo PT = JP | finais alcançáveis | não alcançáveis pelo grafo |
|---|---|---|---|---|---|
| D1 EXP (1ea0b2ba…) | 300 | **0** | sim | **30/30** | 0 |
| D1 entrega (53eab298…) | 300 | **1 = AG21** (BKIR_0107A, Record, 2ª opção → salto para o fim de cena) | sim | 30/30 | 0 |
| D2 EXP (0f8c3adc…) | 269 | **0** | sim | **17/17** | 7 (`_JDAI_*`, ver §2) |

**Limite desta evidência:** "alcançável no grafo" não quer dizer "garantido em jogo". As condições não entram no cálculo: flags,
Records possuídos, respostas. O que a tabela prova é que o PT leva **aos mesmos destinos do JP**, escolha por escolha e salto por
salto. Se o JP alcança um final, o PT da ISO EXP alcança o mesmo final pelo mesmo caminho.

## 2. `_JDAI_0000A`–`_JDAI_0007A` (D2): "Cenários extras" (おまけシナリオ)
- São 7 cenas, uma por heroína: 桐乃編, 黒猫編, 沙織編, 麻奈実編, あやせ編, 瀬菜編, 加奈子編. Todas abrem com o programa de 佳乃.
  Nenhum 703 do jogo leva a elas, fora o `AASTARTPOINT` de depuração.
- O acesso é pelo menu: Extras › "Cenários extras". O desbloqueio vem do "Bônus de conexão de dados" (envpsp do D2):
  - 4766: 「『データ連動特典』の開放条件を満たしていません。Ｄｉｓｃ１をやり込むと特典が開放……？」
  - 4768: 「『データ連動特典』『おまけシナリオ』が開放されました。…※各ヒロインのＧＯＯＤエンドを見ることで、各ヒロインの人生相談を見ることができます。」
- A condição é um save do **D1 jogado a fundo**, e os "conselhos de vida" de cada heroína exigem o GOOD END dela.
- Não há save assim nos ambientes autorizados, a mesma situação do ramo C do tipo 104 (P07 §8). **Bloqueado, sem save fabricado.**
- No D2 EXP as 7 cenas têm 0 erro no C1 e estão integradas (PT em todas as unidades, ST rev1), mas não foram vistas no jogo.

## 3. No jogo — o que já foi visto (consolidado de `COBERTURA_SESSOES_07DEZ.md` e desta etapa)
| função | D1 | D2 |
|---|---|---|
| título, menu, Carregar, Salvar | EXP s43/s44; JP/entrega/EXP OpenGL s45–s47 | s12–s19, s24, s29, s31, s32 |
| diálogo, Histórico | (entrega; sessões anteriores) | s18, s32, s42 |
| janela de Record (ESCOLHA/USAR?/USOU!!) | — | s12, s13, s16, s18, s20 |
| cut-in "Pegou!" | **AKYO_0030A, inspeção, JP/entrega/EXP, sw1x + OpenGL 2× (s60/s61)** | s32–s35 (execução normal) |
| Início da Conversa a Dois + balão de réplica (□) | **AKYO_0020T, inspeção (s62/s63)**: ver `D1_CUTINS_JOGO_07DEZ/` | — |
| Lista O.R.E., Dicas | EXP s43/s44 (lista vazia) | s12, s19, s24–s29 |
| Extras: Álbum, Músicas, Cenas, Fluxograma | s43–s47 | s24–s29, s38 |
| minijogo Troca-roupa/Quebra-blocos | não está no Extras do D1, **igual ao JP** (AG20 §6) | s38, s48–s50 |
| Opções, Conexão de dados | Conexão (s43/s44) | s38 |
| mensagens de save de jogo anterior / tipo 104 | — | ramo A (s42), ramo B (s18, s32); ramo C bloqueado |
| Cenários extras (`_JDAI`) | — | bloqueado (§2) |
| Instalar | não visto | não visto |
| rotas completas, finais, créditos, vídeos de final | **só estática (§1)** | **só estática (§1)** |

As cenas citadas em alguma sessão de teste, pela coluna n7 da matriz v2, são D1 34/300 e D2 7/269. A inspeção desta etapa acrescenta
AKYO_0030A e AKYO_0020T (D1) e `_GSEN_0024A` (D2), esta última se a sessão nova passar.

## 4. Áudio, vídeo e instalação — evidência estática já existente (verificador, `VERIFICADOR_14_17_D1_07DEZ/`)
- D1 EXP:
  - bgm, comment, music, se e voice.awb idênticos ao JP e ao EN;
  - 713 HCA internos idênticos;
  - OIP_OP e OIP_ED.pmf idênticos ao JP;
  - OIP_GEB01/02 com o áudio idêntico ao JP, pack a pack;
  - ids de voz de todas as cenas iguais aos do JP (18.132).
- D2: o `verificar_recursos_finais_D2_04dez.py` (ver `ISO_EXP_D2_07DEZ/LEIA-ME.md`):
  - os .awb de áudio (A1) estão OK;
  - A2 e A3/A4 têm referências fixas do D1 e falham igual na 22NOV_ap e na EXP;
  - **não existe ainda uma conferência de vídeo e HCA própria do D2.** Fica registrada como lacuna.
- A sincronia de voz e a reprodução dos vídeos no jogo continuam como teste manual seu (regra do projeto).
