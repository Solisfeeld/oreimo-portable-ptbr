# Disco 2: encerramento das decisões e plano de integração segura (09/11/2026)

**Nada foi aplicado, importado ou construído.** Só leitura dos arquivos atuais; este documento é novo.

## 0. Situação real dos arquivos (conferida agora)

| Item | Estado |
|---|---|
| Cenas oficiais | 43 chaves da V4 com PT (texto da reavaliação), entre elas **7 ainda truncadas**. **2.567 unidades sem PT** (o JP confere com o consolidado em 2.610/2.610) |
| Patch das 7 falas (`PATCH_RESTAURACAO_7_09NOV`) | ainda aplicável: as 6 cenas têm exatamente o hash "antes" esperado |
| Patch dos Records (Fase 9) | fora do código oficial; validado no PPSSPP na Fase 10 |
| Consolidado de referência | `RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv` (SHA-256 e993ec59…): as 43 no estado integrado e as 7 completas. Nas 2.567, o texto é **idêntico** ao de `TRABALHO_07NOV` |
| `importacao_preparada/IMPORTACAO_D2_2610_AGUARDANDO.tsv` (07/11) | **não é seguro como está**: traz as 43 chaves com o texto **anterior à V4** (42 diferentes do que está na cena), incluindo as 7. Nas outras 2.567, o texto é idêntico ao da cópia restaurada. Nenhuma linha APROVADA |
| Situação das 2.567 nesse arquivo | 2.293 VERIFICADA (revisão por IA); 260 SEM_REVISAO_LINGUISTICA (o resto das 303, conteúdo reservado); 14 CORRECAO_AGUARDANDO_DECISAO (decisões de 07/11, incluindo `_FAYA_0028A` @69/@74) |
| `revisao_humana/` e `humana/pendentes.tsv` | desatualizados: 2.610 linhas, todas PENDENTE DE TRADUÇÃO EXTERNA, sem PT; as 43 já integradas continuam listadas. Isso causa as 5 falhas preexistentes dos testes |
| Proteção do importador (`humana_disco2.py importar`) | só importa linhas APROVADA; confere se o JP é igual ao da cena e os códigos ｛N：｝/①/♪; **recusa unidade que já tem PT** (salvo `--sobrescrever`); com qualquer erro, não grava nada (salvo `--parcial`). **Não detecta texto truncado nem resumo com "..."** |

## 1. Decisões provisórias adotadas (Mike, 09/11)

1. Preservar o patch dos Records e as 7 falas restauradas, validados na Fase 10.
2. Nas 18 divergências: manter o integrado em 17 e adotar a proposta na #6. Nada aplicado.
3. #35: V4 completa; inspeção visual pendente.
4. Lolicon: manter "Viva os lolicons!"; as outras ocorrências ficam como estão até a padronização.
5. `_DSAO_0019A` @124: proposta "mana".
6. 先輩: seguir o GLOSSARIO, que distingue forma de tratamento ("senpai") e substantivo ("veterano").
7. 店員: pendente até a conferência auditiva.
8. Sem normalização global de reticências ou travessões nesta etapa.
9. "DEFENDER" mantido.

### Consequência da decisão 6 (alcance real)

São 9 unidades em que 先輩 é substantivo e o PT diz "senpai". Os vocativos ficaram de fora depois de conferidos:
`_GSEN_0018A` @213 e `_GSEN_0021G` @84.

| Unidade | Onde está | JP | Texto atual | Mudança mínima |
|---|---|---|---|---|
| `_GSEN_0003A` @69 (#25, **R1**) | restaurada | 受けの先輩として | "Como um senpai especialista em ser o passivo!!" | "um veterano"; **altera uma fala validada na Fase 10** |
| `_GSEN_0002A` @54 | cena | 部活の先輩 | "o senpai do clube" | "o veterano do clube" |
| `_GSEN_0023A` @55 | cena | 先輩と後輩 | "a relação de senpai e kouhai" | "veterano e caloura" (GLOSSARIO l.77; a Sena é a caloura) |
| `_GSEN_0018A` @110 | cena | 先輩たち | "os senpais" | "os veteranos" |
| `_GSEN_0020T` @1 (título) | cena | にぶい先輩 | "o senpai lerdo" | "o veterano lerdo"; sincroniza no envpsp |
| `_DSAO_0030A` @153 | cena | セクハラ先輩 (apelido) | "senpai do assédio" | "Veterano do Assédio" (GLOSSARIO l.276). A mesma fala diz "as kouhais" para 後輩たち: o JP não dá gênero, então conferir junto |
| `_GSEN_0029E` @38 | cena | セクハラ先輩 | "o senpai do assédio" | "Veterano do Assédio" |
| `_GSEN_0000A` @82 | consolidado | セクハラ先輩 | "seu senpai assediador" | "Veterano do Assédio": acertar **antes** de aprovar a linha para importação |
| `_GSEN_0009T` @181 | consolidado | 先輩たち | "dos senpais" | "dos veteranos": idem |

Observação de grafia: `_GSEN_0018A` @21 tem o apelido em minúscula ("veterano do assédio"). Vale decidir se o apelido
leva sempre maiúsculas.

## 2. O que ainda precisa de autorização editorial

| Item | O que falta |
|---|---|
| As 18 divergências (E01–E18) | aprovação final: 17 ficam como estão (não mudam arquivo); **#6** muda o texto |
| #35 (E19) | aprovação da V4 |
| `_DSAO_0019A` @124 "mana" (E22) | aprovação do texto |
| 先輩 (§1): as 9 unidades | aprovação de cada texto; em especial a **#25**, que altera uma fala restaurada e validada, e o gênero de "kouhais" em `_DSAO_0030A` @153 |
| 店員 (E24) | ouvir `build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav`; decidir @55 (cena) e @69/@74 (consolidado) juntas |
| Lolicon (E20) | padronização do envpsp 2619 (feminino sem base) e do título vazio 6109 |
| Vocativo da Sena para o irmão (E23: "maninho" × "mano" × "Onii-chan") | decisão em aberto |
| As 14 CORRECAO_AGUARDANDO_DECISAO (07/11) | seu OK, como em `REVISAO_FINAL_303_07NOV/RELATORIO_FINAL_REVISAO.md` |
| Revisão humana | 260 unidades das 303 (prioridade nas 14 N0), 432 antigas sem justificativa individual, 4 pares de variantes (D07) |
| GLOSSARIO | registrar as decisões: mana, regra de 先輩, apelido, DEFENDER, lolicon provisório, reticências adiadas |

## 3. O que pode ser aplicado depois da aprovação (sem nova decisão de texto)

| Ordem | Passo | Como | Conferência |
|---|---|---|---|
| 1 | Patch dos Records + verificadores, teste novo e FORMATOS §4 | `FASE9…/RELATORIO_FINAL_FASE9.md` §4 | suíte; build das cenas atuais = V4, exceto o campo de `_GSEN_0024A` |
| 2 | Restaurar as 7 falas | `aplicar_patch7.py --destino traducao/disco2/cenas --aplicar --oficial-autorizado` (confere os hashes antes e depois) | o build oficial tem de sair **idêntico à ISO da Fase 10** (SHA-256 d7de8c53…02a4). Se sair, não precisa de teste visual novo |
| 3 | Edições de texto aprovadas nas cenas (#6, mana, 先輩, depois 店員 @55) | por troca condicionada, como o `aplicar_patch7.py`: cada chave com o texto antigo esperado; recusa se não bater. **Nunca** `--sobrescrever` em massa | diff: só as chaves previstas mudam |
| 4 | Atualizar `pendentes.tsv` (`humana_disco2.py exportar`) e a base da auditoria | depois do passo 3 | as 5 falhas preexistentes devem sumir |
| — | Sem mudança de arquivo | as 17 divergências mantidas, #35, DEFENDER, reticências adiadas | só registro |

Os passos 1 e 2 vêm antes de tudo e no mesmo build. É o único jeito de comparar com a ISO já validada.

## 4. O que exige novos testes visuais

| Item | Motivo |
|---|---|
| #6 `_CKUR_0018A` @73 | texto muda |
| `_DSAO_0019A` @124 | texto muda |
| As 7 unidades de 先輩 que estão nas cenas, incluindo a **#25** | texto muda; a #25 deixa de ser a validada na Fase 10 |
| `_FAYA_0028A` @55 | se a decisão for "vendedora" |
| #13 `_DSAO_0031A` @70 e #39 `_KIFK_0007A` @120 | nunca vistas no jogo (dependem de Record ou variável) |
| #35 `_GSEN_0027E` @15 | pendente (variável 15) |
| As 2.567 depois da importação | por amostragem em cada lote, mais todas as cenas com janela de Record ou réplica em que os blocos se deslocarem |
| Não precisam | patch dos Records + 7 restauradas, **desde que** o build oficial reproduza byte a byte a ISO da Fase 10 |

## 5. Plano para importar as 2.567 sem perder as 43 nem as 7

**Pré-requisito:** passos 1–3 da §3 aplicados. O patch dos Records precisa vir antes: a importação vai criar muitas caixas
de continuação e, com o construtor antigo, janelas de Record de 2 opções e contagens seriam remapeadas errado (o defeito
da Fase 7).

1. **Não usar o arquivo de 07/11.** Gerar um novo arquivo de importação por script:
   * texto tirado **por chave** da `COPIA_RESTAURADA_2610.tsv`;
   * só as chaves cujo PT na cena está vazio. As 43 (e, portanto, as 7) ficam de fora **por construção**;
   * as edições aprovadas no consolidado (§1: `_GSEN_0000A` @82, `_GSEN_0009T` @181; §2: 店員 @69/@74, as 14
     decisões de 07/11) entram como troca condicionada sobre o texto da cópia, registrada linha a linha.
2. **Estado APROVADA por lote**, só onde houver aprovação sua. Sugestão: por rota/cena. Primeiro as 2.293 VERIFICADA;
   as 260 reservadas só depois da revisão humana. O resto continua AGUARDANDO e o importador ignora.
3. **Ensaio numa cópia:** `OREIMO_CENAS_D2=<cópia> humana_disco2.py importar <arquivo> --simular`, depois sem
   `--simular` na cópia. **Nunca `--sobrescrever`.** Sem `--parcial`: qualquer erro para o lote inteiro.
4. **Conferência da cópia contra o oficial:**
   * só as chaves do lote passam de vazio para PT;
   * cada PT gravado é igual, byte a byte, ao do arquivo de origem (hash por chave);
   * as 43 + 7 continuam byte a byte iguais (manifesto de hashes dessas 50 linhas);
   * nenhuma outra linha muda.
5. **Só então aplicar no oficial**, com a sua autorização para o lote.
6. **Depois de cada lote:**
   * `verificar.py`, `auditar_caixas.py`, `teste_quebra`;
   * `sincronizar_envpsp.py --disco 2` (títulos: 200 já possíveis e mais 32 com a importação);
   * build de ISO de teste;
   * oráculo de saltos, Records e réplicas (0 inconsistências) **antes** do PPSSPP;
   * comparação ISO × cenas de todas as unidades, como na `RECUPERACAO_INTEGRIDADE`;
   * testes visuais por amostragem.
7. **Por último**, numa etapa separada, quando as falas correspondentes estiverem aprovadas: balões de réplica (91, que
   exigem adaptar `tukkomi.py` ao Disco 2), títulos do Álbum (70) e imagens (22 + selo).

Nota sobre a origem do texto: o importador grava NT "tradução humana (importada em …)". Para as 2.293 revisadas por IA,
isso não seria verdade. A coluna `observacoes` do arquivo novo deve levar a origem real (Claude2/Codex/externa) para o NT
ficar correto.

## 6. Como preservar o que existe e evitar novos truncamentos

O truncamento de 08/11 nasceu de um texto copiado de uma **tabela de resumo** ("..." + trecho) para a cena. Para não se
repetir:

1. **Uma única fonte de texto.** Cena e importação recebem texto só por chave, de um TSV versionado com hash (o
   consolidado). Nunca de relatório, proposta, tabela de aprovação ou mensagem. Colunas de resumo devem se chamar
   "trecho", nunca "texto"/"pt".
2. **Troca condicionada** em toda alteração de texto existente: o script exige o texto atual esperado e o hash do
   arquivo antes; se não bater, não grava (modelo do `aplicar_patch7.py`).
3. **Verificação automática antes de gravar:**
   * PT começa com "..." e o JP não começa com …… → bloqueia;
   * PT termina com "..." e o JP não termina com …… → bloqueia (teria pegado as 7; os 2 casos legítimos,
     `_FAYA_0009T` @127 e `_KIFK_0012A` @382, entram numa lista de exceções conferida);
   * PT diferente do texto de origem → bloqueia.
4. **Manifesto de chaves protegidas:** cena, idx e SHA-256 do PT das 43 + 7 e das edições aprovadas, conferido pelo
   `verificar.py` (ou por um script irmão) depois de cada passo.
5. **Teste visual contra o texto completo**, conferindo o começo e o fim de cada caixa, como na Fase 10. Nunca contra um
   resumo.
6. **Um passo por autorização**, com backup e hashes antes e depois. Sem `--sobrescrever` e sem `--parcial` na
   importação em massa.
