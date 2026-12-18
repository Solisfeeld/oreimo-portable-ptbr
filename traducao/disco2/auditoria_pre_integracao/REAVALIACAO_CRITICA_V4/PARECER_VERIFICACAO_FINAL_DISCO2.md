# Parecer de verificação documental — Revisão V4 do Disco 2

**Escopo:** conferência dos arquivos anexados em 8/11/2026; comparação dos TSVs originais, da terceira auditoria e das versões corrigidas. Não foram inspecionados os arquivos oficiais do projeto, o PPSSPP, a ISO, o áudio japonês nem os hashes protegidos.

## Resultado

- As duas tabelas corrigidas possuem exatamente **43 entradas únicas**, com as mesmas traduções finais, classificações, confianças e referências.
- Classificações: **29 APROVAR_V4, 13 AJUSTAR_V4, 1 RETRADUZIR**. Confiança: **34 ALTO, 9 MEDIO**.
- Todas as colunas `jp`, `pt_anterior` e `pt_v4` da tabela corrigida coincidem literalmente com `TABELA_APROVACAO_43.tsv`, inclusive marcadores `＿`.
- `＿` ocorre no japonês das entradas #11, #14, #19, #22, #34, #35 e #37. Na coluna de PT final há **apenas um**, na #11; o marcador e a posição concordam com a tabela original.
- **14 textos finais diferem de PT V4**: 13 AJUSTAR_V4 + 1 RETRADUZIR. As 29 APROVAR_V4 preservam a proposta V4.
- Não foram encontradas divergências entre as duas tabelas corrigidas, nem perdas de delimitadores de tag ao comparar `pt_v4` com `traducao_final_proposta`.

## Defeito no DELTA_CORRECOES.tsv recebido

O cabeçalho anuncia 7 colunas (`n`, `cena`, `idx`, `campo`, `antes`, `depois`, `motivo`), porém **todas as 13 linhas de dados possuem 5 colunas**. Os valores ficam sob cabeçalhos incorretos e `depois` e `motivo` aparecem vazios em parsers de TSV. Além disso, a linha #39 registra uma mudança de capitalização que não aparece nas duas versões de `TABELA_REAVALIACAO_43.tsv` comparadas.

Foi criado `DELTA_REVISAO_DIRIGIDA_VERIFICADO.tsv` com **32 diferenças reais de células** distribuídas por **15 entradas**, derivado automaticamente das duas versões da tabela de reavaliação. **Esse arquivo registra alterações entre auditorias e não é um delta de integração nos arquivos do jogo.**

## Documentação Markdown ainda desatualizada

O `RELATORIO_CRITICO_FINAL(1).md` anexado é byte a byte idêntico ao relatório anterior e ainda anuncia **30 APROVAR_V4 / 12 AJUSTAR_V4**, **35 ALTO / 8 MEDIO** e o título **`Viva os Lolicons!`**. Ele não reflete a tabela corrigida, que recomenda `Viva os lolicons!`. É necessário regenerar ou corrigir o relatório antes de fechar o pacote.

`CASOS_AMBIGUOS_PARA_DECISAO(1).md` também é idêntico ao anterior e preserva a descrição antiga do caso #6 como `APROVAR_V4`, enquanto a tabela corrigida o classifica `AJUSTAR_V4`.

## Ressalvas remanescentes

- **#28 `_GSEN_0009T @163`**: `tudo encharcado` é solução editorial defensável, mas perde parte do duplo sentido culinário de `ツユだく`. A confiança MEDIO está correta.
- **#38 `_KIFK_0003A @86`**: `Nem sentiu o coração disparar...` representa adequadamente `ドキドキ`; a expressão anterior `cara de quem estava com um saco enorme` continua pouco natural, mas a primeira metade está fora do escopo das alterações V4.
- **#24 `_GSEN_0003A @67`**: a segmentação em `お兄ちゃんと + してるとき` tem suporte contextual na documentação; a tradução final corrige a leitura anterior.
- **#39/#43 `ロリコン万歳`**: as propostas preservam o plural `os lolicons`, com `｛150：...｝` preservado na #39 e capitalização minúscula no título #43.
- Os casos externos `店員` e `maninha/mana` continuam pendentes.
- **30 alterações** carecem de conferência visual no PPSSPP, conforme relatórios anteriores.

## Recomendação

**Pacote de traduções: coerente em termos de estrutura e rastreabilidade. Aprovação editorial condicionada somente à escolha humana dos casos ainda ambíguos.**

**Documentação: ainda não está pronta para liberação formal da integração** por causa do delta com schema defeituoso e dos documentos Markdown desatualizados. Recomenda-se corrigir esse material, conferir os arquivos oficiais e seus hashes diretamente no projeto e então solicitar autorização explícita para a integração controlada. Não use o delta de revisão documental para aplicar substituições na tradução oficial.
