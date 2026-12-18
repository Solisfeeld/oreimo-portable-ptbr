# Progresso — segunda IA tradutora (Claude 2), Disco 2

Atualizado em 06/11/2026.

## Números

- Planilhas: 132, uma por cena de `reservadas.tsv`, exceto `_FAYA_0014A`.
- Traduzidas (`AGUARDANDO REVISÃO`): 2.094.
- Sem tradução: 454 (campos idênticos à planilha original).
- Não examinadas: 62, todas em `_FAYA_0014A`. A gravação foi bloqueada pela ferramenta e nenhum arquivo dessa cena foi gerado.
- Total: 2.094 + 454 + 62 = 2.610.

## Auditoria JP × PT

- Segunda leitura integral, unidade a unidade contra o JP, das 2.094 traduções:
  as 657 da sessão anterior e as 1.437 desta, concluída em 06/11.
- Controle por unidade: `CONTROLE_AUDITORIA_CLAUDE2.txt` (cena, idx, situação, revisão, correção).
- Nada está aprovado: tudo continua dependendo de revisão humana.

### Correções desta auditoria (19)

Fidelidade e registro (9):
- `_FAYA_0027A` @111: o PT tinha sido contaminado por texto de controle durante a montagem; restaurado.
- `_FAYA_0025T` @47: acréscimo ("Pode confiar") a um simples ああ.
- `_FAYA_0027A` @21: すごいこと = "absurda", não "incrível".
- `_GSEN_0001T` @65: "sair de cima" acrescentava uma posição que o JP não diz.
- `_KIFK_0012A` @383: やっぱそうかな é concordância, e estava como dúvida.
- `_KIFK_0017A` @284: recuperada a 3ª pessoa da Kanako.
- `_FAYA_0032A` @81, @83, @110: registro da Ayase (はい / うん).

Redação e gramática (10): `_FAYA_0025T` @32, `_FAYA_0028A` @179, `_FAYA_0030A` @69, `_IYAM_0007E` @25,
`_KIFK_0001T` @132, `_KIFK_0010A` @65, `_KIFK_0016A` @95, `_KIFK_0026A` @76, `_KIFK_0031A` @76, `_LTAM_0002A` @82.

### Correções anteriores (11)

`_FAYA_0027A` @41 e @26; `_CKUR_0000A` @143; `_CKUR_0017A` @18; `_FAYA_0000A` @123; `_FAYA_0033E` @108;
`_BKIR_0027A` @182; `_FAYA_0009T` @74; `_FAYA_0011A` @16; `_FAYA_0017T` @129; `_CKUR_0016T` @126.

## Validação

- 132/132 planilhas com 0 erros no validador (`humana_disco2.py validar --provisorias`).
- Conferido: número e ordem das linhas iguais aos originais; `cena`, `idx`, `jp`, `codigos` e demais metadados
  intactos; nenhuma duplicata; códigos técnicos presentes.
- Aviso de caixa restante: `_GSEN_0013T` @126. Ocupa uma caixa de continuação de 2 linhas, sem palavra órfã;
  fica para avaliação visual.

## Próximo ponto

`_FAYA_0014A` (62 unidades, não examinadas). Não forçar a gravação.
