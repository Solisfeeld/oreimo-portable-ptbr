# AG11 / A6 — reprodutibilidade do texto do Disco 2 (06/12/2026)

Escrito para: Mike e para quem retomar o projeto. Nada oficial foi alterado: as cenas, `humana/`, `sistema/` e `ferramentas/`
foram conferidos por sha256 antes e depois (`ENSAIO_A6_RESULTADO.json`, `oficiais_intactos: true`). Nenhuma ISO foi gerada.

## 0. Esclarecimento do Mike (06/12) — leitura correta do AG11

As **2.567 unidades** com `PT:` vazio nos arquivos oficiais de cena do D2 **não são traduções faltantes**. Elas:
* já estão traduzidas, consolidadas, auditadas (Fases 8–14) e integradas na ISO experimental F14;
* tiveram a importação oficial **adiada deliberadamente** (pendência A6; decisão de 21–22/11: "preservar o inventário e os grupos; sem
  importação").

Não devem ser traduzidas de novo. O AG11 confirma um **risco de reprodutibilidade já conhecido**: hoje o texto completo do D2 só existe
na F14 (e nas ISOs derivadas dela), e não nas fontes oficiais. Não é uma lacuna de tradução. O pedido está em
`../PROMPT_MIKE_06DEZ_COMPLEMENTO_HISTORICO_AG11.txt`.

## 1. O que já se sabia (fases anteriores) × o que é novo nesta etapa

| | já conhecido (até 22/11) | novo em 06/12 |
|---|---|---|
| as 2.567 | inventário `PF/INVENTARIO_A6_2567.tsv`; grupos G1–G4; importação adiada | ensaio completo numa raiz isolada (§3) |
| procedimento | F13 `RELATORIO_FINAL` §9 e F14 §9 (ordem dos passos); `humana_disco2.py importar`; T5 de 17/11 (0 erros) | executado de ponta a ponta numa cópia, com as ferramentas oficiais copiadas |
| 7 falas truncadas | causa (M6, 17/11) e patch pronto (`PATCH_RESTAURACAO_7_09NOV`) | **continuam truncadas nas cenas oficiais** (o patch nunca foi aplicado ao oficial); na F14 e nas ISOs de teste estão completas |
| 17 alterações editoriais da F13 em unidades fora das 2.567 | `ALTERACOES_EDITORIAIS.tsv` ("mano", "Veterano do Assédio" etc.) | **não aplicadas ao oficial**; a ISO de teste tem a versão da F13 |
| build a partir das fontes oficiais | "a F14 contém tudo" | medido (§4): **138 cenas** sairiam diferentes da F14, e **2.567 unidades ficariam em japonês** |
| reserva EN | — | **correção do relatório da etapa D**: o D2 é construído com `--base-jp` (F14 `RELATORIO_FINAL` l.26), então a unidade sem PT fica em **JP**, não em EN |

## 2. Conjuntos históricos (contados por chave; NÃO somar)

| conjunto | unidades | ∩ 2.567 | ∩ 43 (V4) | fora das 2.610 | observação |
|---|---|---|---|---|---|
| 2.610 reservadas | 2.610 | 2.567 | 43 | 0 | = 2.567 + 43 (sem interseção) |
| 232 (`CONFERENCIA_232.tsv`, pasta "AS 232 FALAS") | 232 | 192 | 40 | 0 | contido no 1.122 |
| 303 (`REVISAO_FINAL_303_07NOV`) | 303 | 260 | 43 | 0 | contido no 1.122; 224 em comum com o 232 |
| 438 (`CONFERENCIA_438.tsv`) | 438 | 0 | 0 | **438** | cenas oficiais fora das 2.610 |
| 1.122 (`REVISAO_FINAL_1122.tsv`) | 1.122 | 1.079 | 43 | 0 | 147 em comum com o 1.628 |
| 1.628 (F13 `REVISAO_INDIVIDUAL.tsv`) | 1.628 | 1.628 | 0 | 0 | 1.625 G1 + 3 "revisão linguística documentada" |
| união dos cinco | 3.041 | 2.560 | | | |

Script: inline em `../scripts/ag11_comparar_cenas.py` (comparação) e a contagem acima (registrada aqui).

## 3. Ensaio da integração (raiz isolada `build/ag11_a6_ensaio_06dez/raiz`, 83 MB)

Script `../scripts/ag11_ensaio_a6.py`, que reaproveita o procedimento oficial na ordem da F13 §9 e da F14 §9:

| passo | ferramenta / fonte | resultado |
|---|---|---|
| 3. patch das 7 falas | `PATCH_RESTAURACAO_7_09NOV/aplicar_patch7.py --destino <cópia>` | 6 arquivos, 7 unidades; sha256 de antes = estado auditado |
| 4. alterações editoriais da F13 | `ALTERACOES_EDITORIAIS.tsv`, troca **condicionada** (só se o PT atual = texto anterior) | 17 aplicadas, 0 conflitos; 13 vazias ficam para o passo 5 (já embutidas no consolidado) |
| 5. importação das 2.567 | `CONSOLIDADO_CANDIDATO_2610.tsv` → `humana_disco2.py importar` (cópia) | 2.567 importadas, **0 erros** (19 avisos de caixa "REFORMULAR?", já conhecidos); as 43 da V4 conferem com o consolidado |
| envpsp | `sincronizar_envpsp.py --disco 2` (sem `--atualizar`) + L2 da F13 (token 2619) | 232 títulos; igual à `CANDIDATA_RECURSOS/envpsp.tsv` da F14, salvo a nota (NT) do token 6109 |
| álbum | `album.tsv` da `CANDIDATA_RECURSOS` (o oficial é a base citada no MANIFESTO) | copiado |

**Resultado:** 18.986/18.986 unidades com PT; **PT idêntico ao da F14 em 18.986/18.986**, incluindo as 2.567.

**Dois cuidados descobertos no ensaio:**
* O `CONSOLIDADO_CANDIDATO_2610.tsv` mistura campos com aspas de CSV (170 linhas com `""`) e falas que apenas começam ou terminam
  com aspas.
  * Lido com o `csv` padrão, ele **apaga as aspas de 16 falas**.
  * O ensaio lê o arquivo linha a linha e só desfaz as aspas de um campo com aspas internas dobradas. Assim as 16 ficam iguais às da
    F14.
  * Qualquer importação oficial tem de usar a mesma leitura.
* O importador grava em NT "tradução humana (importada em …)", um rótulo herdado do fluxo de tradução humana. Para estas unidades
  ele é **falso**. No ensaio, o rótulo foi substituído por "A6 ENSAIO 06/12 — importação experimental (NÃO é aprovação editorial);
  procedência; grupo; aprovação humana: NÃO REGISTRADA".
  * O estado `APROVADA` no arquivo de importação é só o gatilho técnico do importador. Não é aprovação.

## 4. Validação de build independente da F14 (`VALIDACAO_BUILD_INDEPENDENTE.json`)

Script `../scripts/ag11_validar_build_independente.py`. O construtor copiado na raiz monta os OBJs em memória no modo do D2
(`--base-jp`) e os compara byte a byte com a ISO F14 e com a ISO de teste 22NOV_ap.

| fonte | OBJs iguais à F14 | iguais à 22NOV_ap | unidades em JP por falta de PT | envpsp.dat = F14 |
|---|---|---|---|---|
| **ensaio A6** | **269/269** | **269/269** | **0** | **sim** (byte a byte) |
| cenas oficiais de hoje | 131/269 | 131/269 | **2.567** (130 cenas) | não (2.633 strings PT × 2.865) |

* O envpsp da 22NOV_ap difere do da F14 só nos 2 números do HUD que a A3 aplica com `--hud`, aprovados em 17/11 (tokens 3173 e 3175).
  É o esperado.
* **Conclusão:** com os passos 3, 4 e 5, o envpsp e o álbum, as fontes oficiais passam a reproduzir o texto da F14 sem depender dela.
  Isso foi demonstrado nos OBJs das 269 cenas e no envpsp.dat. Sem esses passos, um build novo do D2 perderia as 2.567 falas: ficariam
  em japonês.

**Ainda não coberto pela validação:**
* o `AlbumList.txt` e o `map.dat` do Fluxograma dentro do RES.DAT. A F14 conferiu os dois na ISO (58/71 títulos; 250/251 strings).
  O ensaio copia o mesmo `album.tsv`, e o arquivo extra do Fluxograma (A8) já está em `traducao/disco2/sistema/fluxograma_extra.tsv`.
* as imagens. Elas vêm da A3/manifesto, um caminho separado do texto.

## 5. Estados do texto do D2 (sem duplicar unidades; 18.986 unidades de diálogo, título e aviso)

| estado | unidades | onde |
|---|---|---|
| tradução inexistente | **0** (nas unidades extraídas) | as 18 falas tipo 104 (P07) são uma pendência à parte, fora das 18.986 |
| integrada oficialmente (arquivos de cena) | 16.419 | `traducao/disco2/cenas` |
| … das quais revisadas pelo Claude (estado técnico `rev1`; não é aprovação) | 16.376 | |
| … das quais externas da V4 sem revisão semântica | 43 | |
| … das quais **truncadas** (o texto oficial está errado; a F14 está certa) | 7 | patch pronto (passo 3) |
| … das quais com alteração editorial da F13 ainda não aplicada | 17 | passo 4 |
| preparada, aguardando importação (A6) | 2.567 | consolidado da F13 |
| … G1: revisada individualmente JP×PT (IA) | 1.628 | 1.616 sem divergência, 7 corrigidas, 5 com nota |
| … G2: só verificação objetiva (conteúdo sugestivo com menor) | 665 | sem revisão semântica |
| … G3: reservada para revisão humana especializada | 260 | |
| … G4: decisão de 07/11 resolvida pela F13 (IA), falta a confirmação do Mike | 14 | |
| integrada experimentalmente (F14, 22NOV_ap, ensaio de 06/12) | 18.986 | |
| tecnicamente validada (build = F14; ISO verificada; PPSSPP por amostragem) | 18.986 no build; amostras no jogo | `FASE12…`, `FASE13…/TESTES_PPSSPP_F13.tsv`, `FASE14…` |
| editorialmente aprovada pelo Mike | **0** | |
| definitivamente aprovada | **0** | |

As 982 unidades sem revisão semântica humana (665 + 260 + 43 + 14) continuam pendentes de revisão humana. Uma importação técnica não
muda isso.

## 6. O que falta para concluir a A6 (cada item depende da autorização do Mike)

1. **Decisão editorial da A6:** importar (a) as 2.567, (b) só as 1.628 G1, ou (c) as 1.628 G1 e as 665 G2. As opções e os riscos estão
   no `PF/RELATORIO_PREPARACAO_FINAL_21NOV.md` A6, e continuam válidos. Só a (a) reproduz a F14.
2. **Autorização para aplicar no oficial,** na ordem do ensaio:
   * patch das 7;
   * 17 trocas condicionadas;
   * importação;
   * sincronização do envpsp e L2;
   * `album.tsv`.

   O backup deve ir para `PF/_HISTORICO`. A importação deve usar a leitura bruta do consolidado e a marca correta de NT (§3).
3. Depois:
   * rodar de novo `ag11_validar_build_independente.py` contra a raiz oficial (o esperado é 269/269 e o envpsp igual);
   * rodar `teste_roundtrip`, `auditar_caixas`, `verificar.py`;
   * conferir no PPSSPP por amostragem, quando houver uma ISO autorizada.
4. **Opcional (ferramenta):** fazer o `humana_disco2.py` aceitar o rótulo de procedência em vez de "tradução humana". É uma mudança no
   importador e pede autorização. Sem ela, basta marcar depois, como no ensaio.

## 7. Arquivos

* `COMPARACAO_UNIDADES_VIGENTE_F13_F14.tsv`, `RESUMO_COMPARACAO.txt`: comparação unidade a unidade (só hashes de PT).
* `ENSAIO_A6_RESULTADO.json`, `SHA256_RAIZ_ENSAIO_06DEZ.txt` (cenas, envpsp e álbum do ensaio).
* `VALIDACAO_BUILD_INDEPENDENTE.json`.
* Raiz do ensaio: `build/ag11_a6_ensaio_06dez/raiz`. É reprodutível (`python3 ../scripts/ag11_ensaio_a6.py` a recria do zero).

## 8. ATUALIZAÇÃO 06/12 (noite) — importação OFICIAL autorizada e executada

* **Autorização:** o Mike autorizou a importação oficial das 2.567 ("COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL"), ou seja, a opção
  (a) do item 6.1.
* **Execução:** pelo procedimento do ensaio, com backup e validação. Detalhes: `IMPORTACAO_OFICIAL_06DEZ/LEIA-ME.md`.
* **Resultado:**
  * 18.986/18.986 unidades com PT;
  * 0 traduções pré-existentes sobrescritas indevidamente;
  * as 24 trocas previstas (7 + 17);
  * 2.567 iguais à F14;
  * **OBJ em memória: 269/269 iguais à F14 e à 22NOV_ap.**
* **AG11 está resolvido na parte de reprodutibilidade:** os arquivos oficiais reproduzem a F14 sem herança da ISO.
* **Continua pendente:** a revisão editorial (G2/G3/G4 e a confirmação do Mike). A importação não é aprovação editorial.
* **Itens do §6:**
  * 6.1 e 6.2 estão feitos;
  * 6.3 está feito em parte: validação em memória, `verificar` e `auditar_caixas`. O `teste_roundtrip` (grava ISO temporária) e o
    PPSSPP aguardam autorização de ISO;
  * 6.4 continua opcional.
