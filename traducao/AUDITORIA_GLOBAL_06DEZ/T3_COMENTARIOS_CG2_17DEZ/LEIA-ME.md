# T-3 — nome do bônus 『ＣＧコメンタリーその２』 — apresentação (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md`. Nada foi alterado. Aguarda a escolha do Mike.

## 1. Correção do levantamento anterior

O `ED` §3 (12/12) dizia "D1 'das CGs' × D2 'de CG'". A conferência completa dos dois `envpsp.tsv` oficiais mostra que o nome
aparece em **6 tokens**. A inconsistência existe **dentro de cada disco**, não entre os discos:

| Disco | Token | Mensagem | Nome atual |
|---|---|---|---|
| D1 | 3213 | aviso de CGs completas (Álbum) | Comentários **das CGs** 2 |
| D1 | 4714, 4716 | aviso da conexão de dados (o D1 também tem esse texto) | Comentários **de CG** 2 |
| D2 | 3253 | aviso de CGs completas (Álbum) | Comentários **das CGs** 2 |
| D2 | 4765, 4767 | aviso da conexão de dados | Comentários **de CG** 2 |

A proposta antiga (só D1 3213) deixaria o D2 3253 em "das CGs" e o D2 continuaria inconsistente consigo mesmo.

## 2. Contexto

- **D1 3213.** Aparece ao abrir o Álbum depois de completar as CGs de evento. Foi visto no jogo na s96 (EXP do D1, que é igual à
  entrega atual nesse texto): `capturas/D1_3213_album_s96_EXP_1x.png`.
  - Vem seguido do 3214 (aviso do □ e do Disc 2; é o assunto do T-4) e do 3215 (agora "Pressione um botão", T-2; a captura é
    anterior ao T-2).
- **D2 4765/4767.** Aparecem depois da Conexão de dados com o D1. Foram vistos no jogo na s99:
  `capturas/D2_4765_conexao_s99_EXP_1x.png`.
- **D2 3253.** Mesmo texto JP do D1 3213, dentro do envpsp do D2. Não foi visto no jogo do D2.
- **Na grade do Álbum**, o botão do comentário usa outro termo do JP: コメント / コメント２ → "Comentário" / "Comentário 2" (D1
  3279/3308/3315; D2 3319/3348/3355). Isso não faz parte do item e não muda.

| | Texto |
|---|---|
| JP (3213/3253) | イベントＣＧをコンプリートしたので_『ＣＧコメンタリーその２』が開放されました。 |
| EN (D2 3253) | Event CG has been fully completed_『CG Commentary #2』has been unlocked. |
| EN (D2 4765) | … Unlocked 『Data Import Special』_『CG Commentary 2』… |
| PT atual (3213/3253) | Você completou as CGs de evento:_"Comentários das CGs 2" foi liberado. |
| PT atual (4714/4716/4765/4767) | Transferência de dados salvos concluída.＿"Bônus de conexão de dados"_"Comentários de CG 2" foi liberado.＿… |

**Tradução.** ＣＧコメンタリー é o nome do recurso, "comentários de CG", e その２ é "o 2º". "de CG" segue o JP sem artigo, como
nome de recurso. "das CGs" acrescenta artigo e plural, que o JP não tem.

## 3. Alternativas

| | Nome único | Tokens alterados | Efeito |
|---|---|---|---|
| **A (recomendada)** | **Comentários de CG 2** | D1 3213 e D2 3253 (2) | A forma mais próxima do JP e mais curta. Já é a que aparece no D2 na conexão. A linha do aviso passa de 37 para 35 caracteres. |
| B | Comentários das CGs 2 | D1 4714/4716 e D2 4765/4767 (4) | Muda a mensagem da conexão, já vista no D2. A linha passa de 35 para 37 caracteres. |
| C (proposta de 12/12) | — | só D1 3213 (1) | O D2 3253 continua "das CGs". Não recomendada. |

- Nas duas formas, "foi liberado" concorda com o nome do bônus tratado como título (singular), como hoje.
- Cabem as duas. Nas capturas, a linha de 37 caracteres do D1 3213 sobra folgada na janela, e o aviso do D2 já mostra uma linha de 45
  caracteres.

## 4. Se for aprovada

- O `pt` (e o NT, com a procedência) dos tokens escolhidos seria alterado nos `envpsp.tsv` oficiais, com backup em `PF/_HISTORICO/`.
- O `APROVACOES_EDITORIAIS_D{1,2}.tsv` registraria a mudança.
- O envpsp.dat seria verificado em memória (só os tokens escolhidos mudam), e o T-8 continuaria sem conflito (nenhum desses tokens está
  nas Dicas).
- Uma cópia protegida seria gravada e uma linha entraria na reserva do 22NOV_aq.
- O D1 só muda num build novo do D1. Nenhuma ISO seria construída.
