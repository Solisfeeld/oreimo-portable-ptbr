# T-11 — revisão editorial das unidades rev1 do Disco 2: o que cada uma já recebeu (15/12/2026)

Escrito para: Mike, para a conferência (inclusive com o ChatGPT). **Só leitura.** Nenhum texto foi alterado, aprovado ou passado
para `ok`.

Arquivo principal: **`T11_UNIDADES_2610.tsv`**, uma linha por unidade.
- Colunas: cena, bloco, conjunto (A6/V4), grupo, classe de revisão, detalhe (fontes e resultados), aprovação humana, ST atual,
  JP e PT atual. O JP e o PT foram tirados dos arquivos de cena oficiais em 15/12.

## 1. Resumo: revisão linguística × só validação técnica

| grupo | unidades | o que recebeu | classe |
|---|---|---|---|
| **G1** | 1.625 | Leitura individual JP × PT pela **IA** na F13 (sentido, omissões, acréscimos, sujeito, negação, tempo, registro; EN quando havia sinal). Resultado: 1.615 sem divergência, 5 correções, 5 notas (as correções já estão no PT). Antes, em novembro, só o veredito "OK/FIEL" da IA, sem justificativa | **revisão linguística (IA)** |
| **G1** ("documentada 07/11") | 3 | Revisão linguística documentada de 07/11; sem resultado individual na F13 | **revisão linguística (documentada)** |
| **G4** | 14 | Revisão documentada de 07/11 (8 "erro corrigido", 6 pela revisão semântica); as decisões foram resolvidas pela F13 (IA), e 3 delas foram lidas de novo individualmente (1 sem divergência, 2 correções). Estado: 9 correções pendentes da sua confirmação, 2 dúvidas, 3 fiéis com nota | **revisão linguística; falta a sua confirmação** |
| **V4** | 43 | Revisão editorial documentada (IA, novembro): cada alteração classificada com justificativa (21 indispensáveis, 18 recomendadas, 4 opcionais) + parecer independente (`traducao/disco2/auditoria_pre_integracao/APROVACAO_EDITORIAL_V4/`). Na F13, só as decisões | **revisão editorial (IA)** |
| **G2** | 665 | **Só verificação objetiva** na F13: ficaram fora do escopo de leitura pelo conteúdo (sexual, sugestivo, nudez, droga, erótico). Em novembro, só o veredito "FIEL" da IA, sem justificativa individual (relatório da F11: "sem evidência individual suficiente") | **só validação técnica** |
| **G3** | 260 | Não analisadas. Reservadas para revisão humana especializada. Só verificação objetiva | **só validação técnica** |

**Validação técnica, comum às 2.610** (relatório da F13 §verificações objetivas; `_trabalho/verificacoes_2610.tsv`):
- códigos ｛N：｝/①/♪/【】, glifos na fonte, marca de truncamento, nomes, honoríficos, negação, pergunta, números, risada ｗ→k, termos
  do GLOSSARIO;
- depois da importação A6, OBJ em memória 269/269 = F14;
- quebra e área segura OK.

**Aprovação humana: NÃO REGISTRADA em nenhuma das 2.610.** Toda revisão linguística existente foi feita pela IA. Os totais da F13 sobre as 1.628 lidas (1.616 sem divergência, 7 correções, 5 notas) somam o G1 e as 3 do G4.

Totais:
- **1.685 com revisão linguística da IA** (G1 1.628 + G4 14 + V4 43), das quais 14 dependem da sua confirmação;
- **925 só com validação técnica** (G2 665 + G3 260).

## 2. Fontes (sem nada gerado de novo)
- `traducao/PREPARACAO_FINAL_21NOV/INVENTARIO_A6_2567.tsv`: grupo, resultado da F13, motivo da reserva.
- `traducao/disco2/auditoria_pre_integracao/COBERTURA_AUDITORIA.tsv`: verificação linguística, estado e fontes de cada uma das 2.610.
- `…/REVISAO_SEMANTICA.tsv` e `…/REVISAO_FINAL_1122.tsv`: vereditos de novembro.
- `…/FASE13_REVISAO_EDITORIAL_AUTONOMA/RELATORIO_FINAL.md`: método e números da F13.
- `…/FASE11_ENSAIO_IMPORTACAO/RELATORIO_FINAL_FASE11.md`, linha 170: os vereditos de novembro não têm justificativa individual.
- `…/APROVACAO_EDITORIAL_V4/`: as 43.
- `traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade/IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`: importação oficial e NT.

## 3. Atenção: o universo rev1 do D2 é maior que o T-11
- **No D2, todas as 19.004 unidades estão com `ST: rev1`.** No D1, as 18.852 estão com `ok`.
- O T-11 do índice cobre só as 2.610 acima (A6 + V4). Além delas há as 18 do tipo 104 (item T-6), as 2 de depuração (T-7) e
  **≈ 16.370 unidades traduzidas nas fases de outubro e novembro**, também em rev1.
- O que essas ≈ 16.370 receberam (revisões por cena, `revisar_pronomes.py`, auditorias de novembro) **ainda não foi levantado unidade
  a unidade**. Não está nesta tabela e não foi presumido. Se quiser, levanto na próxima sessão, com o mesmo formato.

## 4. Opções para a sua decisão (do índice; nada aplicado)
- Aprovar como estão.
- Aprovar por amostra (por exemplo, todo o G4 + amostra do G1 e da V4).
- Pedir revisão dirigida, por exemplo para o G2 e o G3, que não têm revisão linguística com evidência individual.
- Quem passa para `ok` é decisão sua. A unidade fica rev1 até lá; rev1 não bloqueia o build.
