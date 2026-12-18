# T-8 — barra do Record com as 5 palavras-chave de título longo (D1), 17/12/2026

Pedido: `AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md` ("se as cinco palavras-chave afetadas foram verificadas na barra do Record").
Estado anterior: só a No. 21 tinha sido vista na ISO de teste (s12b) e o U+000A na barra provado com uma sonda (s07, 16/12). **Agora
feito para as 5.**

## Método (só RAM; nada gravado em string)

* As janelas reais dessas palavras (`ROTAS_08DEZ/ROTAS_D1_JANELAS.tsv`: No. 06 AKYO_0045A@162 e AKYO_0145A@198; No. 08 AKYO_0048A@114;
  No. 18 AKYO_0145A@401 e FAYA_0000A@59; No. 46 DSAO_0024A@199; No. 64 FAYA_0044A@168) só aparecem com o Record obtido na própria
  partida. Não há checkpoint nelas, e fabricar um save está proibido.
* Usou-se a janela REAL do checkpoint `T8_16dez_slot6_BKIR0058A_bloco81` (BKIR_0058A@81, Record "Tratar como estranho"). Método do
  2º ciclo da s07: **antes** de a barra surgir, o objeto (início, fim, capacidade) da string-mestre "Tratar como estranho" é apontado
  para a string-mestre da palavra-chave tal como a ISO a carregou (v2: com U+000A; entrega: sem). A barra copia o texto quando surge e o
  desenha pelo caminho normal (0x6d90c → 0x80494 → 0x78c04). Os 12 bytes do objeto são restaurados logo depois e conferidos (5/5 + 5/5
  `restaurado: true`, em `t8_barra_NoXX_RESTAURADO.json` de cada sessão).
* 1ª tentativa (s22, entrega): redirecionar o objeto da cópia com a barra já visível NÃO muda a barra (registrado; sessão mantida como
  evidência do método que não serve).
* Script: `AG/scripts/t8_barra_record_17dez.py` (1 palavra por ciclo; reset + `carregar 6` entre os ciclos).

## Resultado (sw 1×, medido)

| No. | String na RAM (v2) | Barra v2 × entrega (faixa y 2–25, x 100–479, limiar 48) |
|---|---|---|
| 06 | "Cachoeira casamenteira \ndo Kiyomizu-dera" | 0 px |
| 08 | "Quanto mais chance \nde vencer, melhor" | 0 px (o quadro "a" da v2 saiu durante a animação de entrada; o "b" = 0 px) |
| 18 | "Papel absorvente \nda tradicional loja de washi" | 0 px |
| 46 | "Nem Buda aguenta \nmais de três vezes" | 0 px |
| 64 | "Não tem como minha irmã ser \ntão fofa assim" | 0 px |

**Conclusão:** com o U+000A, a barra do Record mostra as 5 palavras-chave numa linha, idênticas pixel a pixel às da entrega.
Folha: `FOLHA_barra_record_5_palavras_ANTES_DEPOIS_2x.png`. Sessões: `testes/visuais/T8_17dez/s22_*` (método descartado),
`s23_D1_v2_barra_record_sw1x` (DEPOIS), `s24_D1_entrega_barra_record_sw1x` (ANTES). O cartão continua igual ao checkpoint do slot 6
depois das 3 sessões.

Limite registrado: o fundo é o da janela do BKIR_0058A, não o das cenas reais. A barra é um elemento de interface com o mesmo
desenho em todas as cenas; o que muda é só a string, e a string real é a testada.
