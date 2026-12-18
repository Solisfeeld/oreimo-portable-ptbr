# Preenchimento e devolução das pendências finais — Disco 2

O arquivo `TRADUCAO_FINAL_PENDENTE.tsv` contém somente as 232 unidades que continuam sem PT após a última passagem. Cada linha traz o japonês integral, as referências EN/ES existentes, falante, ouvinte, contexto, gêneros registrados e códigos. Limitações de alinhamento estão em `contexto`; as observações históricas foram preservadas.

1. Abra como texto UTF-8 separado por tabulação, sem delimitador de texto. Preserve cabeçalho, ordem e número de linhas. Não introduza tabulações nem quebras de linha reais dentro dos campos.
2. Altere somente `pt`, `estado` e, quando houver dúvida linguística concreta, `observacoes`. Preencha a tradução integral em português brasileiro a partir do JP. EN e ES são apoios; o contexto informa o alinhamento e as divergências verificadas. Não complete referentes ou fatos sem evidência.
3. Quando preencher `pt`, marque `estado` como `AGUARDANDO REVISÃO`. Não marque `APROVADA`. Se deixar uma unidade vazia, preserve seus campos e observações anteriores.
4. Mantenha a quantidade, a ordem e os números dos blocos de fonte `｛N：texto｝`, traduzindo apenas seu conteúdo. Preserve `①`, `♪` e `【】` quando presentes. Não substitua os caracteres de controle por caracteres ASCII parecidos. Traduza o sentido dos rubis `《a：b》`, sem inserir rubi no PT. Não acrescente nome do locutor nem `「」` ao PT.
5. A quebra é automática pela largura da fonte. `＿` força uma linha e `¶` uma nova caixa; use somente quando necessário, conforme as regras existentes. O `＿` do JP é opcional no PT. Confira as caixas e releia cada tradução contra o JP.
6. Consulte a terminologia em `traducao/disco2/humana/glossario_consolidado.tsv` e o estilo em `GLOSSARIO.md`. Devolva o mesmo TSV preenchido, na pasta `devolucoes_codex`, preservando os demais campos.

Para validar com a ferramenta existente, a partir da raiz `/home/mike/Documentos/Oreimo/`:

```bash
python3 -B ferramentas/humana_disco2.py validar traducao/disco2/humana/devolucoes_codex/TRADUCAO_FINAL_PENDENTE.tsv --provisorias
```

Se a devolução tiver outro nome, substitua apenas o caminho do arquivo. O validador aceita estas colunas e confere as linhas em `AGUARDANDO REVISÃO` com PT. Antes de preencher o arquivo, o comando encontra zero traduções a conferir: isso não significa que as pendências estejam resolvidas. Corrija erros e confira eventuais avisos de caixa; a validação estrutural não substitui a conferência de fidelidade linguística.

A entrega é para revisão. A integração nos arquivos oficiais será uma etapa posterior.
