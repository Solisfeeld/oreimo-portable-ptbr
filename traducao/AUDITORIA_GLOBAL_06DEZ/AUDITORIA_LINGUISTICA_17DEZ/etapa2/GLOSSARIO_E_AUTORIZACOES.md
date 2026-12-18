# O que mudou no glossário e conferência de que nenhum texto oficial foi alterado sem autorização (17/12/2026)

Pedido 4 de `PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`.

## 1. A correção da linha dos Records (GLOSSARIO.md, linha 275)

`diff` entre o backup `PF/_HISTORICO/GLOSSARIO_antes_T5_17dez.md` e o `GLOSSARIO.md` atual (sha256 d7901095…): só **2 linhas**
mudaram, a 274 e a 275.

| Linha | Antes | Depois | Motivo |
|---|---|---|---|
| 275 | `\| 小学生 / 中学生 (Records) \| Aluna do fundamental / Aluna do ensino médio \| nomes de Record da abertura … \|` | `\| 中学生 / 高校生 (Records) \| Aluna do fundamental / Aluna do ensino médio \| nomes de Record da abertura … \|` | Os Records do jogo são 中学生 (token 2590) e 高校生 (token 2593). O glossário trazia 「小学生」 no lugar de 「高校生」, e assim parecia dizer que 小学生 = "Aluna do fundamental". |
| 274 | `｛N：texto｝` → "manter o comando" | "**não usar no PT** (padrão definitivo do Mike, T-5, 17/12/2026)…" | Registro da regra aprovada no T-5. |

Na linha 275 mudou **só a coluna do JP**. Os termos em PT ("Aluna do fundamental", "Aluna do ensino médio") são os mesmos de
antes, e são os do jogo:
- `traducao/disco2/sistema/envpsp.tsv`, 2590 中学生 / Middle Schooler / **Aluna do fundamental**;
- 2593 高校生 / High Schooler / **Aluna do ensino médio**.

O D2 não tem Record 小学生 (o único 小学生 do envpsp é o texto 2654, "aluna do primário"). A correção é de documentação. Ela não
mudou nenhuma tradução do jogo.

O `FORMATOS.md` ganhou uma nota no item da escala (o PT não usa escala desde o T-5). Backup:
`PF/_HISTORICO/FORMATOS_antes_T5_17dez.md`.

## 2. Nenhum texto oficial do jogo foi alterado sem autorização

Conferido em 17/12, depois de todo o trabalho da auditoria linguística:

| Objeto | Conferência | Resultado |
|---|---|---|
| Cenas do D2 (269 arquivos) | `testes/teste_estado_d2_pos_A6.py`: a cadeia de hashes S0 → A6 → E2B → REG → AG19 → EDIT → atual exige que toda diferença esteja num registro aprovado, e reconstrói os OBJ em memória | **TUDO OK**. As únicas alterações de hoje são as 368 do T-5 (aprovadas) e as 2 do T-1 (@168/@169 do `_JDAI_0001A`, aprovadas). Os arquivos de cena do D2 foram gravados pela última vez às 21h15, na aplicação do T-5. |
| Cenas do D1 (300 arquivos) | data da última gravação | o arquivo mais recente é de **01/11/2026**: nada mudou desde a entrega |
| envpsp do D1 | sha256 | `656d4d89…` = último registro (T-4, `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv`) |
| envpsp do D2 | sha256 | `c3df9080…` = último registro (T-4, `traducao/disco2/APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`) |
| ISO entregue do D1 | md5 | `1ea0b2ba…` (14/12, 23h17): intocada |
| ISOs | — | nenhuma ISO construída nesta etapa |
| 80 propostas linguísticas, 60 de pontuação, norma do travessão e das reticências, níveis escolares, T-6 | — | **nada aplicado**: tudo está em arquivos de proposta nesta pasta |

## 3. Correção de um erro meu: teste e ferramenta históricos revertidos

Na aplicação do T-5, eu tinha ajustado `testes/teste_auditoria_d2.py` e `ferramentas/auditoria_pre_integracao_d2.py`. São o
teste e a ferramenta **históricos**, preservados por hash desde a decisão de 07/12
(`AG/TESTE_AUDITORIA_D2_DIAG_07DEZ/SHA256_TESTE_HISTORICO_PRESERVADO_07dez.txt`).
- **Os dois foram restaurados byte a byte** a partir dos backups `PF/_HISTORICO/*_antes_T5_17dez.py`. O `sha256sum -c` do
  arquivo de preservação dá 6/6 corretos.
- As versões que eu tinha alterado estão guardadas como `PF/_HISTORICO/*_versao_T5_REVERTIDA_17dez.py`, só como registro.
- A regra do T-5 continua coberta pelos testes vigentes:
  - `testes/teste_dialogos_escala_100.py` (novo, permanente);
  - `testes/teste_estado_d2_pos_A6.py`;
  - `ferramentas/verificar.py`.

  Nenhuma verificação foi enfraquecida ou desativada.
- A cópia protegida `AG/T5_APROVADO_17DEZ/` (somente leitura) cita a alteração antiga no LEIA-ME. A correção está no adendo
  `AG/T5_APROVADO_17DEZ/ADENDO_17DEZ_REVERSAO_TESTE_HISTORICO.md`, sem mexer nos arquivos protegidos.
