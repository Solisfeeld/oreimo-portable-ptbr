# Guia — tradução e conferência externas (Disco 1 e Disco 2)

Para o Mike. Todos os comandos abaixo existem e foram testados em 06/11. Rode-os a partir de `~/Documentos/Oreimo`.

## 0. Conteúdo do pacote (importante)

As unidades que faltam nos dois discos são, quase todas, romance, intimidade ou conteúdo sugestivo com personagens
menores de idade (e romance entre irmãos). Os prompts dizem isso com clareza à outra IA e pedem que, se ela não
traduzir uma unidade, deixe o campo vazio e marque `NÃO TRADUZIDA PELA IA` / `NÃO CONFERIDA PELA IA` — nunca um texto
substituto. Espere, portanto, devoluções parciais.

## 1. Disco 1 — o que entregar

| arquivo | para quê |
|---|---|
| `traducao/disco1/auditoria_fidelidade/PROMPT_PARA_OUTRA_IA_DISCO1.md` | instruções (entregue inteiro) |
| `traducao/disco1/auditoria_fidelidade/ocorrencias.tsv` (ou um recorte) | linhas a conferir: `FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA` e `SUSPEITA — REVISÃO NECESSÁRIA` |
| `GLOSSARIO.md` | terminologia e registro dos personagens |

A auditoria do Disco 1 ainda **não terminou** (ver `traducao/disco1/auditoria_fidelidade/LEIA-ME.md`); o arquivo
cresce a cada lote. Antes de enviar, regere: `python3 ferramentas/auditoria_disco1.py ocorrencias`.

## 2. Disco 2 — o que entregar

| arquivo | para quê |
|---|---|
| `traducao/disco2/humana/PROMPT_PARA_OUTRA_IA_DISCO2.md` | instruções (entregue inteiro) |
| `traducao/disco2/revisao_humana/<CENA>.tsv` | as 2.610 unidades `PENDENTE DE TRADUÇÃO EXTERNA` (133 cenas) — onde se traduz |
| `traducao/disco2/humana/auditoria_fidelidade_revisao.tsv` | as 438 traduções preservadas e não aprovadas, para conferir (`pt_atual` = texto atual) |
| `traducao/disco2/humana/reservadas.tsv` | consulta: motivo, falante/ouvinte com gênero, JP/EN/ES, contexto |
| `traducao/disco2/humana/glossario_consolidado.tsv`, `personagens.tsv`, `relacoes.tsv`, `GLOSSARIO.md` | consulta |

## 3. Como dividir em lotes sem perder contexto

- **Disco 2:** o lote natural é a planilha da cena (`revisao_humana/<CENA>.tsv`): ela já traz falas vizinhas
  (`contexto_antes`/`contexto_depois`), situação da cena e falante/ouvinte. Envie 5 a 10 cenas por vez, na ordem dos
  nomes (as rotas ficam juntas: `_BKIR`, `_CKUR`, `_DSAO`…). **Nunca divida uma cena entre dois lotes.**
- **Disco 1:** filtre `ocorrencias.tsv` por `CENA` (mantendo todas as linhas de uma cena juntas) ou por rota; a coluna
  `CONTEXTO` traz as falas anterior e seguinte.
- Guarde **uma cópia do arquivo enviado** de cada lote (ex.: `build/externo/enviado/<lote>.tsv`): a conferência da
  devolução compara com ela.

## 4. Como a outra IA devolve

O mesmo TSV, com as mesmas linhas e colunas, UTF-8, separado por tabulação e **sem aspas** (em planilhas: "texto
separado por tabulação", sem delimitador de texto). Ela altera só:
- Disco 2: `pt`, `estado` (`AGUARDANDO REVISÃO`), `observacoes`;
- Disco 1: `MOTIVO` (acréscimo), `CLASSIFICACAO`, `ESTADO`, `PT_CORRIGIDO`.

## 5. Validar o material recebido (só leitura)

```bash
# duplicadas, omitidas, acrescentadas, JP/identificador trocado, colunas protegidas alteradas, códigos ausentes
python3 ferramentas/conferir_devolucao.py build/externo/enviado/LOTE.tsv build/externo/recebido/LOTE.tsv

# Disco 2: confere também JP contra o arquivo de cena, códigos, 「」, aspas e caixas (inclui AGUARDANDO REVISÃO)
python3 ferramentas/humana_disco2.py validar build/externo/recebido/LOTE.tsv --provisorias
```

Erros de "unidade trocada" (JP diferente), duplicata ou omissão: devolva o lote à IA. Avisos de caixa
(`REFORMULAR?`, `CURTA`…) indicam fala que não cabe bem: peça reformulação sem cortar conteúdo.

## 6. Revisar antes de integrar

Para cada linha com `pt` preenchido: compare `jp` × `pt` (sentido, quem fala com quem, gênero, registro, termos do
glossário); se estiver bom, mude `estado` para `APROVADA`. Só `APROVADA` é importada; `AGUARDANDO REVISÃO` fica de fora.
Nas 438 da auditoria: aprove só as linhas em que a IA escreveu uma correção em `pt` e você concorda com ela.

## 7. Integrar no Disco 2

```bash
python3 ferramentas/humana_disco2.py importar ARQ.tsv --simular   # mostra o que entraria; não grava
python3 ferramentas/humana_disco2.py importar ARQ.tsv             # grava (tudo ou nada; erros = nada gravado)
# correções das 438 (já têm PT na cena): é preciso --sobrescrever
python3 ferramentas/humana_disco2.py importar build/externo/recebido/auditoria.tsv --sobrescrever
# depois de cada importação
python3 ferramentas/humana_disco2.py revisao --todas
python3 ferramentas/humana_disco2.py exportar
python3 ferramentas/humana_disco2.py situacao
python3 ferramentas/verificar.py --disco 2
python3 ferramentas/auditar_caixas.py --disco 2
```

O importador aceita unidades reservadas (testado em simulação em 06/11). Elas continuam listadas em
`humana/reservadas.tsv` como histórico. `situacao` e `exportar` contam pelo arquivo de cena, então mostram o número
real do que ainda falta.

## 8. Correções futuras do Disco 1 (sem tocar na ISO publicada)

**Limitação atual:** não existe importador para o Disco 1. O `humana_disco2.py` trabalha só nas cenas do Disco 2, e
nada nesta etapa altera `traducao/disco1/cenas/`, a ISO `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298…) ou os backups.
As correções ficam em `PT_CORRIGIDO` dentro de `ocorrencias.tsv`, ao lado do `PT_ATUAL`, para comparar antes e depois.

Para uma futura versão corrigida, só com sua autorização expressa, é preciso, nesta ordem:
1. Copiar as cenas para uma pasta de trabalho.
2. Aplicar ali as linhas `CONFIRMADA` com `PT_CORRIGIDO` aprovado. Para isso, uma ferramenta nova precisa ser escrita
   e testada.
3. Gerar uma ISO de teste em `build/iso_teste/` com `construir.py`.
4. Testar no PPSSPP.
5. Só depois decidir sobre uma nova entrega.

A ISO atual nunca é sobrescrita.

## 9. Encontrar traduções duplicadas, omitidas ou na unidade errada

- Na devolução: use `conferir_devolucao.py` (seção 5).
- Depois de importar no Disco 2: `humana_disco2.py validar todas` e `verificar.py --disco 2` (0 problemas esperado).
  `situacao` mostra quantas unidades ainda estão sem PT. Uma unidade que deveria ter entrado e não entrou continua em
  `revisao_humana/<CENA>.tsv`.
- Na auditoria do Disco 1: `python3 ferramentas/auditoria_disco1.py resumo` mostra quantas unidades estão em cada estado.
