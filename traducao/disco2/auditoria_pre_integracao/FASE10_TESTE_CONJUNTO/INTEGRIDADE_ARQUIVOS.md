# Fase 10: integridade dos arquivos e testes

Data: 2026-11-09. Tudo foi conferido por hash. Nenhum arquivo oficial foi alterado.

## 1. Arquivos protegidos (antes × depois)

`hashes/protegidos.py` repete a lista da Fase 9 e acrescenta as pastas `FASE9_PATCH_RECORD_EXPERIMENTAL/patch` e
`PATCH_RESTAURACAO_7_09NOV`.

| Conferência | Resultado |
|---|---|
| `hashes/antes.sha256` (início da fase) × `hashes/depois.sha256` (fim, depois de todos os testes) | **4.646/4.646 intactos**: 0 alterados, 0 removidos, 0 novos |
| Os 4.627 da Fase 9 dentro desse conjunto | iguais aos do fim da Fase 9 |
| ISO V4 `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` | SHA-256 `30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5` (inalterada) |
| Entrega do Disco 1 `entrega/Oreimo_Disco1_PTBR.iso` | md5 `53eab2987b900657fc51d702f92518aa` (inalterada) |
| `build/iso_teste/` | as mesmas 13 ISOs do fim da Fase 9; todas as ISOs temporárias desta fase foram apagadas |
| Cenas oficiais `traducao/disco2/cenas/` e consolidados | dentro dos 4.646; intactos |
| Construtor oficial `ferramentas/oreimo_script.py` | dentro dos 4.646; intacto |
| Pastas da outra sessão (`AUDITORIA_LINGUISTICA_09NOV/`, `RECUPERACAO_INTEGRIDADE_09NOV/`) | não lidas como entrada e não alteradas. A única exceção autorizada é `PATCH_RESTAURACAO_7_09NOV/`, usada só para leitura |

## 2. Entradas exatas do build (`evidencias/entradas_build.tsv`)

* **Raiz isolada:** `build/fase10/raiz/`. É uma cópia física de `ferramentas/`, `traducao/` (sem
  `disco2/auditoria_pre_integracao/`), `build/extraido/{disco1_jp,disco2_jp,disco2_en}`, `build/imagens`, `build/eboot`,
  `build/fonte`, `build/venv` e da ISO JP do Disco 2.
* **Arquivos registrados:** 13.518, com SHA-256 de cada um. **13.511 são idênticos ao oficial**; o `build/venv` (1.761
  arquivos) foi só contado.
* **Exatamente 7 arquivos diferem do oficial.** Cada um foi conferido byte a byte contra a fonte autorizada:

  | Arquivo na raiz isolada | Origem |
  |---|---|
  | `ferramentas/oreimo_script.py` | `= FASE9_PATCH_RECORD_EXPERIMENTAL/patch/oreimo_script_exp.py` (cmp) |
  | `traducao/disco2/cenas/_GSEN_0003A.txt`, `_0013T`, `_0022A`, `_0023A`, `_0025A`, `_0027E` | `= PATCH_RESTAURACAO_7_09NOV/cenas_restauradas/` (cmp), aplicadas por `aplicar_patch7.py --destino` (hashes antes/depois conferidos pelo próprio script) |

* **Controle sem patches:** a mesma raiz isolada, antes de receber os patches, reproduziu a ISO V4 byte a byte (SHA-256
  30f39ef4…85d5). Isso confirma que a cópia é fiel. A ISO de controle foi apagada depois da conferência
  (`build/fase10/logs/registro_isos.tsv`).
* **Comando do build:** `python3 ferramentas/construir.py --disco 2 --base-jp --saida build/iso_teste/F10_conjunta_RT.iso`,
  rodado dentro da raiz isolada. Log em `build/fase10/logs/build_conjunta.log`.
* Depois do build, e **só para rodar a suíte** (§5), foram copiados para a raiz isolada: `testes/teste_quebra.py`,
  `teste_humana_disco2.py`, `teste_auditoria_d2.py`, `testes/auditoria_d2/`, `GLOSSARIO.md`, `AS 232 FALAS/` e 4 TSV de
  entrada da auditoria (`REVISAO_SEMANTICA`, `REVISAO_FINAL_1122`, `CORRECOES_REVISAO_1122`, `CORRECOES_TRABALHO_07NOV`).
  Não entraram no build: o registro de entradas foi feito antes dessas cópias.

## 3. ISO de teste conjunta

| Item | Valor |
|---|---|
| Caminho | `build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso` |
| Tamanho | 1.499.793.408 bytes (igual à V4) |
| SHA-256 | `d7de8c5346bee27bb15e82732b5665bfe523e736511ee6a35a5d8d6ff22902a4` |
| Diferenças em relação à V4 (`evidencias/verificacao_pos_build.txt`) | só `RES.DAT` e `first.dat` mudam de conteúdo, e o registro de diretório só muda o tamanho do RES.DAT (205.617.152 → 205.619.200). As 12 entradas de topo do RES.DAT fora de `script/` são idênticas. **Exatamente 7 cenas mudam**: 0003A, 0013T, 0022A, 0023A, 0024A, 0025A, 0027E |
| OBJ das 269 cenas | = build RT em memória (269/269) |
| Oráculo 702/1400/todas as opções do 1301 | 0 inconsistências (a V4 tem 1: `_GSEN_0024A` op2 250 → 251) |

## 4. PPSSPP: perfil, SAVEDATA e ISOs de inspeção

* **Perfil:** exclusivo, `build/ppsspp_f10`, com o lançador `testes/inspecao_v4_f10/rodar_ppsspp_f10.sh`. O cartão de memória é
  uma cópia descartável. A configuração pessoal do PPSSPP nunca foi usada; o lançador aborta com código 99 se ela mudar, e
  todas as execuções terminaram com rc = 0.
* **SAVEDATA do projeto (`build/ppsspp`):** conferido depois de **cada** execução contra `savedata_projeto_antes.sha`.
  Resultado: **INALTERADO nas 11 execuções** (`execucoes/*/cartoes.txt`).
* **SAVEDATA descartável:** o jogo gravou nele nas execuções longas; isso é esperado e foi registrado. Os saves, as
  capturas e os `relatorio.json` foram preservados.
* **ISOs de inspeção:** 7 foram criadas, cada uma com a pasta inteira de uma cena da ISO conjunta no lugar do prólogo, e
  todas foram apagadas depois dos testes. Em cada uma, o OBJ foi conferido como **idêntico ao da ISO conjunta**. Registro
  com SHA-256 em `testes/inspecao_v4_f10/registro_isos.tsv`.

## 5. Testes: aprovados, reprovados e falhas preexistentes comprovadas

Saídas em `resultados_suite/`.

| Teste | Onde rodou | Resultado | Situação |
|---|---|---|---|
| `verificar_pre_build.py` (Fase 10) | memória, raiz isolada | OK | **passou** |
| `verificar_pos_build.py` (Fase 10) | ISO conjunta | OK | **passou** |
| `teste_quebra.py` | raiz isolada (cenas restauradas) | 73.916/73.916 | **passou** |
| `teste_roundtrip_disco1.py` | projeto, com o módulo experimental injetado em memória | 35/35 (a ISO temporária do T7 foi apagada pelo teste) | **passou** |
| `teste_humana_disco2.py` | raiz isolada | 27/29 | **reprovou: falha preexistente comprovada** |
| `teste_auditoria_d2.py` | raiz isolada | 3 falhas | **reprovou: falha preexistente comprovada** |
| Testes no jogo (PPSSPP) | 11 execuções | ver `RESULTADOS_RECORDS.tsv` e `RESULTADOS_7_FALAS.tsv` | 14/14 casos de Record e desvio OK; 6/7 falas conferidas e 1 não alcançada |

### Por que as 5 falhas são preexistentes e não afetam a segurança

As saídas são **idênticas, linha a linha**, às do código oficial com as cenas oficiais (Fase 9, `__oficial`). Única
exceção: a contagem de arquivos intactos do `teste_humana` (637 contra 750), porque a raiz isolada não contém a pasta
`auditoria_pre_integracao`. Diagnóstico em `evidencias/falhas_preexistentes/`, com scripts e saídas:

* **`teste_humana_disco2` (2 falhas: `exportar` e `revisao --todas`).**
  * O `pendentes.tsv` e as planilhas de `revisao_humana/` oficiais têm **2.610** unidades; regeneradas a partir das cenas
    atuais, dão **2.567**.
  * As 43 que somem são exatamente as **43 entradas integradas na V4** (`INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv`). As demais
    divergências (idx e jp) são só deslocamento de linhas.
  * Os arquivos de referência não foram regenerados depois da integração da V4.
* **`teste_auditoria_d2` (3 falhas: ocorrências técnicas, COBERTURA e modo trabalho).**
  * Todas as divergências são de 43 chaves, todas da V4: "a unidade já tem PT no arquivo de cena (não deveria: ainda não
    integrada)".
  * A base de comparação `testes/auditoria_d2/base_original` é de 07/11, anterior à integração da V4.
* **Nenhuma das duas envolve o construtor, os Records ou o build da ISO.** Elas comparam planilhas de controle com bases
  antigas. Não as "corrigi", como pedido: isso exigiria mexer em dados oficiais.

Outra referência, de fase anterior: `verificar_recursos_finais.py` aplicado à entrega do Disco 1 sem `--base-jp` dá 15/17,
e 17/17 com a opção (Fase 9). Esse teste é do Disco 1 e não foi repetido aqui.
