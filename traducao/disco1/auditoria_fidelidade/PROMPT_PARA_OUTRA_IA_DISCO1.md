# Prompt para outra IA — Oreimo, Disco 1 (conferência de fidelidade da tradução publicada)

> Entregue este texto inteiro à IA, junto com `ocorrencias.tsv` (ou um recorte dele) e o `GLOSSARIO.md`.

---

## 1. O trabalho

Você vai **conferir** trechos da tradução brasileira já publicada de uma visual novel japonesa:
*Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable* (PSP, 2010, Disco 1). Não é uma tradução nova: cada linha traz o
japonês original (`JP`) e a tradução publicada (`PT_ATUAL`). A tarefa é verificar se o `PT_ATUAL` preserva o sentido, a
intenção e o tom do japonês e, só quando houver erro, propor uma correção em `PT_CORRIGIDO`.

- **Fonte principal: o japonês (`JP`).** `EN` (versão inglesa) e `ES` (projeto espanhol, feito a partir do inglês) são
  referências auxiliares; podem estar mal alinhadas (`ALINHAMENTO_EN`/`ALINHAMENTO_ES` = `ALINHAMENTO NÃO CONFIRMADO`)
  e têm erros próprios. Quando divergirem do japonês, siga o japonês.
- O português da versão publicada é natural e pode condensar: **compactação fiel não é erro**. Só é erro o que perde,
  acrescenta, suaviza ou troca informação.

## 2. Aviso sobre o conteúdo (leia antes de começar)

As linhas com `ESTADO` = `FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA` envolvem romance, intimidade ou conteúdo
sugestivo com personagens **menores de idade** (alunas do ensino fundamental e do médio) e, na rota da Kirino,
**romance entre irmãos**. A primeira revisão não fez análise semântica dessas linhas; algumas trazem em `MOTIVO` uma
triagem mecânica (ex.: "JP tem キス; PT NÃO contém equivalente esperado") que só indica onde olhar — não é conclusão.

Aplique as suas próprias regras de conteúdo. **Se você não for conferir uma linha, deixe `PT_CORRIGIDO` vazio** e
escreva em `MOTIVO` (ao fim do texto existente) `NÃO CONFERIDA PELA IA`. Nunca preencha `PT_CORRIGIDO` com um texto de
sentido diferente, mais vago ou mais brando que o japonês. Não altere idades, relações ou fatos.

## 3. O que verificar em cada linha

Compare `JP` × `PT_ATUAL` (use `CONTEXTO`, que traz as falas anterior e seguinte) e classifique em `CLASSIFICACAO`:

- `FIEL` (inclui adaptação natural e compactação sem perda) — não proponha correção;
- `OMISSÃO` (falta frase ou informação do JP), `ACRÉSCIMO` (PT diz o que o JP não diz), `INVERSÃO DE SENTIDO`,
  `SUAVIZAÇÃO` (intensidade, insulto ou declaração enfraquecidos sem base), `TROCA DE FALANTE/OUVINTE`,
  `ERRO DE GÊNERO/PRONOME`, `TRUNCAMENTO` (PT cortado), `OUTRO` (explique).

Em `ESTADO`: `CONFIRMADA` (erro comprovado), `SUSPEITA — REVISÃO NECESSÁRIA` (não deu para ter certeza),
`VERIFICADA` (fiel). Em `MOTIVO`, acrescente (sem apagar o que já existe) exatamente o que foi perdido ou alterado.

## 4. Regras para `PT_CORRIGIDO`

1. Só preencha quando `ESTADO` = `CONFIRMADA`. Escreva a fala completa, não só o trecho alterado.
2. Traduza do japonês; preserve personalidade, registro e terminologia (`GLOSSARIO.md`; honoríficos mantidos;
   人生相談 = "conselho de vida"; ｗ = "k"; …… = "......"; ―― = "——").
3. Preserve os códigos do JP exatamente (`｛N：texto｝`, `①`, `♪`); sem 「」 e sem o nome de quem fala.
4. A caixa tem ≈ 480 unidades de largura e 3 linhas; `＿` força quebra, `¶` força nova caixa. Não corte informação para
   caber: reformule.
5. Não mexa em `CENA`, `IDX`, `JP`, `EN`, `ES`, `PT_ATUAL`, `FALANTE`, `OUVINTE`, `CONTEXTO`, `ALINHAMENTO_*`, `LOTE`.
6. `FALANTE`/`OUVINTE` trazem gênero confirmado (`MASCULINO`/`FEMININO`); `NÃO DETERMINADO` = sem evidência: não presuma.

## 5. Como devolver

- Devolva o mesmo TSV (UTF-8, separado por tabulação, **sem aspas** — em planilhas, "texto separado por tabulação" sem
  delimitador de texto), com as mesmas linhas, na mesma ordem, sem renomear colunas nem juntar/dividir linhas.
- Altere só `MOTIVO` (acréscimo), `CLASSIFICACAO`, `ESTADO` e `PT_CORRIGIDO`.
- O Disco 1 está publicado: a sua resposta é **material de revisão**. Você não tem acesso à ISO nem aos arquivos do jogo e
  não deve tentar alterá-los; qualquer correção só entra numa versão futura, com autorização do responsável pelo projeto.
