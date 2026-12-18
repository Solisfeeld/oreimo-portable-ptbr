# A6 — IMPORTAÇÃO OFICIAL das 2.567 unidades do Disco 2 (06/12/2026)

Escrito para: Mike e para quem retomar.

* **Autorização:** do Mike, em 06/12 ("COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL"). Equivale à opção (a) da decisão A6 de
  21/11: as 2.567.
* **Autorização de importação ≠ aprovação editorial.** As unidades entraram com `ST: rev1`. O NT de cada uma diz:
  * "A6 06/12 — importação oficial autorizada pelo Mike (autorização de importação, NÃO é aprovação editorial)";
  * a procedência (Claude2, externa232…);
  * o grupo (G1–G4);
  * "aprovação humana: NÃO REGISTRADA", como no `INVENTARIO_A6_2567.tsv`.
* **Nenhuma ISO foi gerada nem alterada, e nenhum build foi executado.** As conferências de OBJ foram feitas em memória.

## 1. Procedência e versão (conferidas antes de gravar)

* **Consolidado:** `CONSOLIDADO_CANDIDATO_2610.tsv` (F13), sha256 `2cb09c36…`. É o mesmo do `MANIFESTO.tsv` da F13 e dos hashes
  antes/depois da F14.
* **Pré-condição:** o ensaio (`../../scripts/ag11_ensaio_a6.py`) foi refeito a partir dos oficiais do momento. Resultado: 0 diferenças
  de PT em relação à F14 e 2.567/2.567 iguais à F14.

## 2. O que foi feito (`../../scripts/a6_importacao_oficial.py`; resultado em `RESULTADO_IMPORTACAO_OFICIAL.json`)

* **Backup:** `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/A6_IMPORTACAO_OFICIAL_06DEZ/`.
  * `disco2_cenas_envpsp_album_ANTES_A6.tar.gz`, sha256 `e40a4218…`, somente leitura.
  * `SHA256_ANTES_A6.txt`, com 271 arquivos.
  * O arquivo de importação usado: `importacao_A6_oficial_06dez.tsv`.
  * Os relatórios derivados anteriores: `relatorios_derivados_antes/`.
* **Primeira tentativa:** parou na trava do `aplicar_patch7.py`, que recusa a pasta oficial sem `--oficial-autorizado`, **antes de
  gravar qualquer coisa**.
  * A segunda execução conferiu que os oficiais eram exatamente os do backup e passou a flag (autorização do Mike).
* **Passos executados:**
  1. patch das 7 truncadas, em 6 arquivos;
  2. 17 alterações editoriais da F13, por troca condicionada, sem nenhum conflito;
  3. importação das 2.567 pelo `humana_disco2.py importar`, com a leitura bruta do consolidado; o "APROVADA" do arquivo de importação
     é só o gatilho técnico do importador;
  4. correção do NT: o importador escreve "tradução humana", o que é falso aqui;
  5. `sincronizar_envpsp.py --disco 2`, que sincronizou 232 títulos;
  6. a L2 da F13 no 2619, aplicada 2×;
  7. `album.tsv` da CANDIDATA_RECURSOS da F14.

## 3. Validação

| verificação | resultado |
|---|---|
| unidades com PT antes → depois | 16.419 → 18.986 (de 18.986); nenhuma vazia |
| PT pré-existente alterado | só as 24 previstas (7 do patch + 17 editoriais F13); **0 indevidas** |
| ST pré-existente alterado | 0 |
| unidade do inventário que já tinha PT (sobrescrita) | 0 |
| 2.567 importadas × F14 (PT e ST) | 0 diferenças |
| cenas oficiais × raiz do ensaio | iguais byte a byte, depois de trocar só o rótulo do NT |
| PT de todas as unidades × F14 | 0 diferenças |
| envpsp × ensaio / álbum × F14 | iguais / iguais |
| outros arquivos (`traducao/disco2`, `ferramentas/*.py`, `nomes.tsv`) | intactos |
| OBJ em memória com as ferramentas e as cenas oficiais (`VALIDACAO_EM_MEMORIA_OFICIAIS_POS_A6.json`) | **269/269 iguais à F14 e à 22NOV_ap**; 0 fallback; envpsp.dat = F14 (≠ 22NOV_ap, como já era) |
| `verificar.py --disco 2` | 0 problemas; 2 pendentes, ambas na cena de depuração `_AASTARTPOINT` (vieram do tipo 104 depois, ver P07) |
| `auditar_caixas.py --disco 2` | 38 `REFORMULAR?` e 2 ORFA: os mesmos sinais registrados na F11/F13 |

**Não executado:** `teste_roundtrip_disco1.py`, que grava uma ISO temporária (T7), e o teste no PPSSPP, que exige uma ISO autorizada.

## 4. Estados (não confundir)

| estado | unidades | observação |
|---|---|---|
| integrado oficialmente | 2.567 (+ 16.419 anteriores) | nos arquivos de cena oficiais |
| validado tecnicamente | sim | OBJ = F14 em memória |
| revisão editorial | **pendente** | G1 1.628: revisadas JP×PT pela IA (F13); G2 665: só verificação objetiva; G3 260: reservadas a revisão humana especializada; G4 14: aguardam a confirmação do Mike |
| aprovado editorialmente pelo Mike | 0 registrado | |
| aprovado definitivamente | 0 | |

## 5. Para desfazer (se for preciso)

1. Extrair o tar.gz na raiz do projeto: ele restaura `traducao/disco2/cenas`, `sistema/envpsp.tsv` e `sistema/album.tsv`.
2. Conferir com `SHA256_ANTES_A6.txt`.
