# Progresso Codex — Disco 2, última passagem pelas 292 pendências

Atualizado em 06/11/2026 (America/Sao_Paulo).

As 292 chaves de `ESCOPO_ETAPA2.tsv` foram conferidas nas planilhas originais, devoluções Claude2, cópias Codex e arquivos oficiais de cena. Todas estavam realmente sem PT. Foram lidos o JP completo, as referências EN/ES disponíveis e os metadados de cada unidade; os trechos vizinhos necessários foram conferidos antes de produzir as traduções.

- **60 novas traduções nesta etapa**, em **27 cenas**, todas em `AGUARDANDO REVISÃO`.
- **60 traduções passaram pela segunda leitura JP × PT**; foram feitas duas releituras após a tradução, registradas em `CONTROLE_REVISAO_ETAPA2.tsv` com SHA-256 do PT final.
- **4 problemas linguísticos corrigidos nesta etapa**: generalização de 水着, preservação da incapacidade de movimento, regência de oração interrompida e valor concessivo de のに. Registro antes/depois em `CORRECOES_ETAPA2.tsv`.
- **232 unidades continuam sem PT**, com `pt`, `estado` e `observacoes` preservados nas cópias de cena. Não foram acrescentados motivos individuais.
- As **224 PT Codex anteriores permanecem integralmente intactas**, inclusive metadados e observações. O Codex soma agora **284 PT** em arquivos separados.
- Nenhuma tradução desta etapa ficou com a conferência JP × PT incompleta. Todas dependem de aprovação humana.

| Fonte, sem sobreposição de cena/idx | Unidades |
|---|---:|
| PT integradas pela primeira IA | 16.376 |
| PT Claude2, ainda separadas | 2.094 |
| PT Codex da etapa anterior, ainda separadas | 224 |
| PT Codex desta etapa, ainda separadas | 60 |
| Sem PT | 232 |
| Total do Disco 2 | 18.986 |
| Total com PT disponível | **18.754** |

A tradução textual ainda não está 100% concluída. A contagem usou somente as fontes de cena/devolução por chave única; o arquivo-resumo de 60 traduções não foi contado como outra fonte.

As traduções novas estão nas cópias integrais `<CENA>.tsv` desta pasta e, para facilitar a revisão exclusiva desta etapa, em `NOVAS_TRADUCOES_ETAPA2.tsv`, que mantém todas as colunas originais e contém somente as 60 linhas novas. Não reimportar o mesmo texto a partir das duas cópias.

A entrega humana está pronta em **`TRADUCAO_FINAL_PENDENTE.tsv`**, com **232 linhas de dados e 12 colunas**: cena, idx, JP, EN, ES, falante, ouvinte, contexto, códigos, PT, estado e observações. Gêneros confirmados foram mantidos nos campos de identificação. O contexto reúne referências e limitações de alinhamento, situação da cena e falas vizinhas completas. O PT está vazio; os demais dados preservados foram comparados com as fontes. Instruções curtas de preenchimento e validação: **`INSTRUCOES_TRADUCAO_FINAL.md`**.

Validação final pela ferramenta existente: **66 planilhas integrais + o resumo das 60 traduções + o template de pendências = 68 arquivos**, todos sem erros. **Zero avisos de caixa** nas traduções. O template vazio não contém PT para o validador conferir; suas 232 linhas, ordem, chaves, colunas e referências foram conferidas adicionalmente contra as fontes. A largura das traduções foi simulada pelo mecanismo existente; não houve inspeção visual em emulador.

Foram conferidos cabeçalhos, número e ordem de linhas, IDs, JP, EN/ES, códigos e ausência de duplicatas. As alterações nas cópias de cena ficaram restritas a `pt` e `estado` das 60 unidades novas. Os SHA-256 de **539 arquivos protegidos** continuam idênticos; não houve alteração de arquivos oficiais, devoluções Claude2, ISO ou integração/publicação.

Evidências e índices atualizados:

- `BASE_ETAPA2.json`: base das 292 pendências e dos registros completos das 224 PT anteriores.
- `ESCOPO_ETAPA2.tsv`: as 292 chaves de entrada.
- `PT_INICIAL_ETAPA2.json`: PT antes das correções desta etapa.
- `NOVAS_TRADUCOES_ETAPA2.tsv`: somente as 60 novas traduções, com todas as colunas originais.
- `CONTROLE_REVISAO_ETAPA2.tsv`: conferência por unidade e hashes finais.
- `CORRECOES_ETAPA2.tsv`: quatro correções linguísticas.
- `PENDENTES_RESTANTES.tsv`: 232 identificadores ainda vazios.
- `TRADUCAO_FINAL_PENDENTE.tsv`: entrega humana completa das 232 lacunas.
- `INSTRUCOES_TRADUCAO_FINAL.md`: preenchimento e comando de validação existentes.
- `RESUMO_POR_CENA.tsv`: distribuição acumulada das 516 unidades iniciais, separando as duas etapas Codex.
- `VALIDACAO_OFICIAL_ETAPA2.txt` e `VALIDACAO_ETAPA2.json`: validação e contagem cruzada finais.

O relatório da etapa anterior foi preservado em `PROGRESSO_ETAPA1.md`; `VALIDACAO_TECNICA.json`, `VALIDACAO_OFICIAL.txt`, `CONTROLE_REVISAO_CODEX.tsv` e `CORRECOES_LINGUISTICAS.tsv` referem-se àquela etapa. Para a situação atual, use este checkpoint e os arquivos da etapa 2.

O próximo ponto de continuidade é preencher e devolver `TRADUCAO_FINAL_PENDENTE.tsv`, seguindo suas instruções. A primeira chave ainda vazia é `_CKUR_0000A @182`. Não refazer as 18.754 unidades com PT disponível. A passagem dirigida desta instância está encerrada, sem lote em andamento.
