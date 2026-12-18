# Patch de restauração das 7 falas truncadas: validação (09/11/2026)

**Situação: preparado, NÃO aplicado.** As cenas oficiais, os consolidados, o construtor, as ISOs e os arquivos da
outra sessão não foram tocados (§5). `COPIA_RESTAURADA_2610.tsv` (`RECUPERACAO_INTEGRIDADE_09NOV/`) é a
**candidata de recuperação**, não uma versão aprovada.

## 1. O que o patch faz

Troca só a linha `PT:` de 7 unidades, em 6 arquivos de cena. O texto completo vem da V4, conferida em três ou
quatro fontes que coincidem byte a byte:

* `TRADUCOES_2610_COPIA_REVISADA_V4.tsv` (sha256 `0366f463…`);
* `CANDIDATA_PROPOSTA_FINAL`;
* `DIFERENCAS_V4_VS_TRABALHO`;
* `TABELA_37_DIFERENCAS`, em 6 das 7.

Nenhum resumo da tabela de aprovação foi usado.

| n | cena @idx | antes (cena/ISO V4) | o que volta | caixas | maior linha |
|---|---|---|---|---|---|
| 25 | `_GSEN_0003A` @69 | "...Como um senpai…" | início (2 frases + pergunta) | 1 → **2** | 453u |
| 29 | `_GSEN_0013T` @124 | "...acaba tendo o corpo…" | início | 1 → **2** | 459u |
| 31 | `_GSEN_0022A` @28 | "...Mas aí eu contaria…!..." | início e fim | 1 → **2** | 473u |
| 32 | `_GSEN_0023A` @77 | "...as fujoshis…" | início | 1 → 1 | 433u |
| 33 | `_GSEN_0025A` @156 | "...apareceu um monte…" | início | 1 → 1 | 480u |
| 34 | `_GSEN_0027E` @13 | "...não consegui avançar esse último ponto…" | 1ª frase | 1 → 1 | 480u |
| 35 | `_GSEN_0027E` @15 | "...não consegui avançar a contagem." | 1ª frase (V4 integrada, **provisória**) | 1 → 1 | 480u |

* **#35:** mantém provisoriamente a V4 integrada; a escolha entre o anterior e a V4 continua pendente.
* **Fora do patch:** as 18 divergências, a terminologia "lolicon" e as 302 propostas da auditoria.

## 2. Validação

| verificação | resultado |
|---|---|
| unidades de cena comparadas (todas as 269 cenas) | 18.986: **7 alteradas, só o campo PT**. JP/EN/ES/NT/ST, cabeçalhos e ordem iguais |
| visão das 2.610 (consolidado + cenas) | **7 alteradas, 2.603 idênticas**; resultado igual à `COPIA_RESTAURADA_2610.tsv` nas 2.610 |
| linhas por arquivo | mesmo número de linhas; 1 linha alterada por chave (`PATCH_RESTAURACAO_7.diff`) |
| marcadores | nenhum ｛N：｝ nem ①–⑳ no JP ou no PT (iguais); nenhum ＿ ou ¶ manual (a quebra fica com o construtor); o "..." inicial sai, e as reticências internas e finais de cada fala se mantêm |
| texto antigo é trecho do novo | sim, nas 7 |
| largura | todas ≤ 480u; três exatamente no limite (#33, 34, 35) |
| OBJ em memória | o construtor, rodado só em memória, reproduz byte a byte o OBJ da ISO V4 nas 6 cenas sem o patch; com o patch, só as 7 unidades mudam e o texto emitido é o completo (`VALIDACAO_OBJ_EM_MEMORIA.tsv`) |
| continuação | #25, 29 e 31 voltam a ter 2 caixas; `_GSEN_0003A`, `_GSEN_0013T` e `_GSEN_0022A` passam a ter 1 bloco a mais no OBJ |
| aplicador (`aplicar_patch7.py`) | testado numa cópia descartável das cenas: recusa a pasta oficial sem `--oficial-autorizado`; só simula sem `--aplicar`; confere o SHA-256 antes e depois; reaplicar não muda nada; só os 6 arquivos mudaram |

## 3. Interação com a correção experimental dos Records

* **Cenas que ganham um bloco** (`_GSEN_0003A`, `_GSEN_0013T`, `_GSEN_0022A`):
  * nenhuma tem 1301 com 2 opções, a classe do defeito;
  * o único 1301 nelas é `_GSEN_0003A` @62: 1 opção, destino @66, janela 66–67, anterior ao bloco inserido em @69.
    Segundo `records_1301_disco2.tsv`, o patch não cria caso novo.
* **Cena com 1301 de 2 opções** (`_GSEN_0025A` @57): não ganha bloco.
* **Para o teste conjunto:** o #29 fica dentro do ramo da réplica (1400@115, ramo 118–130). Conferir que, depois da
  2ª caixa, a cena continua no bloco certo. Esse remapeamento de 1400 já é feito hoje pelo construtor, mas a
  sequência ainda não foi vista no jogo.
* **Aplicação no teste:** o patch pode ser aplicado a uma cópia das cenas usada pela outra sessão
  (`aplicar_patch7.py --destino <cópia> --aplicar`) e construído junto com o construtor corrigido.

## 4. Inspeções visuais a refazer (`INSPECOES_VISUAIS_A_REFAZER.tsv`)

**Todas as 7 precisam de inspeção.**

| n | situação na Fase 7 | ação | como chegar |
|---|---|---|---|
| 29 | aprovada com texto truncado | **refazer; aprovação invalidada** | réplica □ no 1400@115 |
| 31 | aprovada com texto truncado | **refazer; aprovação invalidada** | caminho padrão |
| 32 | aprovada com texto truncado | **refazer; aprovação invalidada** | caminho padrão, sem o Record 52 |
| 34 | aprovada com texto truncado | **refazer; aprovação invalidada** | var15 de jogo novo |
| 25 | nunca vista | fazer | Record 47 (`_GSEN_0000A` @85); gameplay real |
| 33 | nunca vista | fazer, **junto com o teste dos Records** | Record 54, obtido em `_GSEN_0024A` @83 (a cena do defeito) |
| 35 | nunca vista | fazer | exclusiva com a #34 (var15@11) |

Conferir em cada uma:
* a fala inteira aparece, sem "..." no início;
* nas #25, 29 e 31, a 2ª caixa está presente.

## 5. Integridade

* As 6 cenas tinham o mesmo SHA-256 do estado auditado antes da geração. As fontes protegidas foram conferidas de
  novo depois (`SHA256_FONTES_ANTES_DEPOIS.txt`).
* Nada foi gravado fora desta pasta. A cópia de teste das cenas no scratchpad foi apagada.
* A outra sessão (`FASE9_PATCH_RECORD_EXPERIMENTAL/`) não foi lida nem alterada.

## 6. Arquivos

| arquivo | conteúdo |
|---|---|
| `PATCH_RESTAURACAO_7.tsv` | as 7 chaves: antes, depois, origem, trechos devolvidos, marcadores, caixas, largura |
| `PATCH_RESTAURACAO_7.diff` | diff unificado das 6 cenas (7 linhas) |
| `cenas_restauradas/` | as 6 cenas já restauradas (cópias isoladas) |
| `SHA256_CENAS_ANTES_DEPOIS.tsv` | hash esperado antes e depois, usado pelo aplicador |
| `aplicar_patch7.py` | aplicador com simulação, trava da pasta oficial e conferência de hash |
| `VALIDACAO_OBJ_EM_MEMORIA.tsv`, `VALIDACAO.json` | resultados da validação |
| `INSPECOES_VISUAIS_A_REFAZER.tsv` | as 7 inspeções |
| `_geradores/` | script que gerou tudo (só leitura do projeto) |
