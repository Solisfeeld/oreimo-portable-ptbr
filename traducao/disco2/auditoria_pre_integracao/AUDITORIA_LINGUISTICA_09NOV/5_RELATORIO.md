# Disco 2: auditoria linguística das pendências de tradução (09/11/2026)

Escopo: só tradução. Não mexi nos Records, no construtor nem nas ferramentas. Nada foi aplicado, importado ou construído.
Cenas, consolidados, `pendentes.tsv`, `reservadas.tsv`, envpsp, álbum e ferramentas têm SHA-256 iguais antes e depois
(`SHA256_ANTES.txt` / `SHA256_DEPOIS.txt`, 348 arquivos). Todos os arquivos desta pasta foram gerados por
`_geradores/` a partir dos originais, só por leitura.

## 1. As 303 novas e as 6 antigas: quantas tiveram comparação JP × PT de fato

Classifiquei cada chave pelo que está registrado, sem contar teste técnico ou visual como revisão
(`1_INVENTARIO_303_E_6.tsv`).

| nível | o que significa | 303 | 6 |
|---|---|---:|---:|
| N3 | 4 passagens independentes (Claude 4.6 → parecer independente → reavaliação crítica → proposta final): as 43 | 43 | — |
| N2 | 2 passagens (Claude 4.6 marcou DÚVIDA e a V2 reclassificou) | 43 | — |
| N1 | 1 passagem (Claude 4.6) com evidência verificável | 203 | 6 |
| N0 | 1 passagem com justificativa genérica ("Tradução direta e fiel", "Revisão manual complementar…") | 14 | — |
| **comparação efetiva (N1–N3)** | | **289** | **6** |
| aprovação humana | | **0** | **0** |

* A sessão de 07/11 (`REVISAO_FINAL_303_07NOV`) não comparou nenhuma: as 303 e as 6 ficaram como REVISAO_HUMANA_NECESSARIA.
  Toda a comparação que existe é a do Claude 4.6 e das rodadas seguintes.
* Na evidência do Claude 4.6, 272 justificativas citam um termo que está no JP da unidade, 10 são remissões
  ("idêntico a 0018A@N"), todas conferidas e corretas, 7 explicam a escolha sem citar o JP e 14 são genéricas.
  As 14 N0: `_KIFK_0021A` @56/57/64, `_KIFK_0022A` @39/61 e 9 interjeições ou falas curtas.
* Essa passagem errou pelo menos uma vez: a "correção" de `_LTAM_0003A` @31 (grávida → o bebê nasceu) estava errada
  e foi revertida na V3. Por isso as 203 N1, que só passaram por ela, não podem ser consideradas conferidas por
  um segundo olhar.
* Onde estão: 43 já estão nas cenas e na ISO V4. As outras 260 (257 falas e 3 títulos) estão só no consolidado e
  aparecem em japonês no jogo.
* **Não refiz a análise de sentido das 303.** Pelo critério de conteúdo do projeto (04/11 e 06/11), o Claude não
  traduz nem revisa romance ou intimidade com personagem menor de idade, e todas as 303 vêm desse conjunto
  reservado. Também é um limite meu. Fiz nas 303 + 6 só verificações objetivas, que não pedem reescrever o
  conteúdo. Elas acharam:
  * 7 textos truncados (§2);
  * 12 reticências encurtadas no início da fala, contra o GLOSSÁRIO e contra a prática dos dois discos
    (correção só de pontuação, em `3_PROPOSTAS`);
  * 4 pares de variantes paralelas com o mesmo JP e PT diferente (`_CKUR_0018A`/`0018B` ×3, `_EMAN_0027A` @74/@215),
    deixados para decisão humana;
  * honoríficos, ｗ → k, códigos ｛N：｝ e glifos: nenhum problema.
* Fora das 303: das 438 traduções antigas de CONFERÊNCIA EXTERNA, que estão nas cenas e entram na ISO, só as 6
  foram conferidas. As outras 432 nunca foram.

## 2. As 43 decisões: proposta preservada × V4 testada

A `PROPOSTA_FINAL_43` (37 V4, 3 terceiras versões, 3 retornos ao anterior) foi preservada sem mudança. O cruzamento
chave a chave está em `1b_CONFERENCIA_43_PROPOSTA_x_V4_TESTADA.tsv`.

**A ISO testada não é a proposta.** A integração de 08/11 (19:25) aplicou a `REAVALIACAO_CRITICA_V4`, escrita
depois da proposta (15:28). Resultado nas cenas e na ISO V4:

| situação | chaves |
|---|---|
| cena = proposta | 18 (todas vistas no jogo) |
| cena = reavaliação, ≠ proposta | 18: #4, 6, 7, 9, 13, 18, 20, 22, 24, 27, 28, 38, 39, 43 (ajustes/retradução) e #2, 5, 10, 12 (a cena tem a V4; a proposta pede o anterior ou a 3ª versão) |
| **cena truncada** | **7: #25, 29, 31, 32, 33, 34, 35** |

**Truncamento (o problema mais grave).** Em 8 linhas, a coluna `pt_v4` da proposta guarda só um resumo com "..." e
não o texto completo (#25, 29, 31–35). Em 7 delas a coluna `pt_final_proposto` também está resumida. A integração
copiou o resumo para as cenas. No jogo aparece, por exemplo, "...as fujoshis ao redor vão acabar ficando
alvoroçadas, sabia...?" sem o começo da fala (captura `TESTES_INSPECAO_V4/capturas/_GSEN_0023A/n32_…png`). O teste
visual comparou com o mesmo resumo e aprovou #29, 31, 32 e 34. Essas 4 aprovações não valem. Os textos completos,
reconstruídos da V4 (ou do anterior, no #35 MANTER_ANTERIOR), estão em `3_PROPOSTAS` com prioridade ALTA. Cabem em
1–2 caixas e no máximo 480u.

**Lolicon.** São três formas no Disco 2:

| onde | forma |
|---|---|
| cena e teste | 「Viva os lolicons!!!」 e título 「Viva os lolicons!」 |
| proposta e V4 | 「Viva o lolicon!!!」 e título 「Viva o **L**olicon!」, com L maiúsculo |
| envpsp 2619, resumo que já está no jogo | 「…despertei para a lolicon…」「Viva **a** lolicon!!」, no feminino |

O título 6109 「ロリコン万歳！」 do envpsp está vazio. A reavaliação diz que "os lolicons" é preferência sua, mas não
achei esse registro em nenhum documento. As duas leituras do JP são possíveis (pessoas ou conceito); o feminino não
tem base. Decisão D01.

## 3. O que ainda aparece em japonês (ou incompleto) no jogo

Inventário individual em `2_TEXTOS_SEM_PT.tsv` (2.991 linhas), com detalhe nos `2b–2e`.

| categoria | exibido? | quantos | situação |
|---|---|---:|---|
| falas/narração sem PT nas cenas | sim | 2.535 | todas têm PT no consolidado das 2.610 (257 das 303 + 2.278 revisadas por IA); falta aprovar e importar |
| títulos de cena (bloco 700) sem PT | sim (Histórico) | 32 | idem |
| falas truncadas | sim, incompletas | 7 | §2 |
| balões de réplica | sim | **91 de 91** | o Disco 2 não reaproveita nenhum: os nomes (`CKUR_0020TA`…) diferem dos do Disco 1 (`TKA0020A`…), e `tukkomi.py` só lê o TSV do Disco 1. 「見てない」 é o `CKUR_0020TB` |
| títulos de cena no envpsp | sim (fluxograma/lista) | 232 | 200 já têm PT no bloco 700 da cena: falta só `sincronizar_envpsp.py --disco 2`. 32 dependem das 2.610 |
| títulos do Álbum (Extras) | sim | **70 de 71** | não citado nos relatórios anteriores |
| imagens com texto | sim | 22 itens + selo do Record | revisão visual suspensa desde 04/11; o selo da janela de Record não está no `imagens_qa.tsv` |
| Record 54 「ぼうぎょ」 | — | 1 | **já está em PT**: "DEFENDER" é o verbo (série LUTAR / DEFENDER / GOLPE ESPECIAL). Os testes de 09/11 o leram como inglês. Só se quiser evitar a confusão: "DEFESA" (D08) |
| metadados do envpsp | não | 584 | nomes de arquivo, códigos BG, números, ON/OFF, nomes de música em inglês no próprio JP: mesmo tratamento do Disco 1 (`2e`) |

## 4. Propostas (`3_PROPOSTAS_POR_CENA.tsv`, 302 linhas, nenhuma aplicada)

| tipo | quantas | origem |
|---|---:|---|
| restaurar texto completo (truncamento) | 7 | proposta/V4, sem redação nova |
| reticências no início da fala | 12 | só pontuação (GLOSSARIO l.21) |
| balões de réplica | 59 | JP do balão + PT já integrado da fala correspondente; até 31 caracteres (Disco 1: até 32) |
| títulos do Álbum | 24 | JP, com o EN da ISO EN como referência; 2 passam de 44 caracteres e precisam ser conferidos na tela |
| títulos do envpsp | 200 | cópia do bloco 700 da cena |

Não propus texto para nada que dependa de conteúdo reservado: 28 balões, 41 títulos do álbum e as 2.567 falas.
Também não propus onde falta base: 4 balões sem a fala correspondente ou com duplo sentido, e 5 títulos do álbum com
gênero ou número não ditos no JP ou falante incerto. Esses casos estão em `4_DECISOES_HUMANAS.tsv`.

## 5. O que falta para concluir o Disco 2 (só a parte de tradução)

1. **Corrigir os 7 truncamentos** nas cenas e refazer o teste visual dessas linhas. Os 4 "aprovados" não valem.
2. **Decidir as 18 divergências** entre a proposta e o texto testado (D02) e a forma de "lolicon" (D01). Se a
   decisão for pela proposta, o texto muda e o teste visual dessas chaves precisa ser refeito.
3. **Revisão humana das 303** (prioridade N0 → N1) e das **432 antigas** nunca conferidas. Depois, aprovar e
   importar as 2.610 (`humana_disco2.py importar`), o que tira do japonês 2.567 unidades e os 32 títulos.
4. **Balões (91), álbum (70) e títulos do envpsp (232).** Aprovar as propostas. Adaptar `tukkomi.py` ao Disco 2 é
   ferramenta e fica fora deste escopo. Rodar a sincronização dos títulos depois da importação.
5. **Decisões pendentes:** vendedor/vendedora (D03), maninha/mana (D04), senpai × veterano (D05), reticências
   do Disco 2 × Disco 1 (D06: o Disco 2 usa "......" no meio e no fim da fala em ~92% dos casos, contra o
   GLOSSÁRIO), variantes paralelas (D07), DEFENDER (D08), selo do Record (D12).
6. **Imagens com texto** (22 itens), quando a revisão visual for retomada.

Estimativa honesta: hoje, além das imagens, ficam em japonês ou incompletas no jogo cerca de 2.567 unidades de
diálogo, 7 falas truncadas, 91 balões, 70 títulos do álbum e 232 títulos de fluxograma. Quase todo o diálogo depende
da revisão humana e da importação, não de tradução nova.
