# ORN149 — preparação da substituição J → A27m3 no manifesto (04/12) — PLANO, NÃO EXECUTADO

**Estado: nada abaixo foi feito.**
- Não existe manifesto novo. O 22NOV_ao segue vigente e intocado (sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d).
- A A3 continua com `PADRAO = "22NOV_ao"`.
- Nenhuma ISO, build, teste da A3 ou simulação foi rodado para a A27m3.

**Substitui** `../ORN149_definitivos_A27m2_04dez/PREPARACAO_FORMALIZACAO.md` e o da K3.2. Nenhum dos dois foi executado.
- A A27m2 é a matriz aprovada artisticamente. A A27m3 é ela mesma com os 5 px de canal corrigidos (opção B do Mike).
- A K3.2 foi superada e **não entra no manifesto**.

**Pré-requisitos, nesta ordem:**
1. Decisão do Mike sobre o (39,98) (`RELATORIO_TECNICO.md` §2.1): aceitar, ou autorizar especificamente esse px. Se for autorizado, a matriz
   muda de hash e os derivados são regerados; os hashes abaixo deixam de valer.
2. Aprovação final do Mike da **A27m3** e dos derivados **pequeno** e **cut-in A**.
3. Autorização específica para formalizar.

## 1. Escopo: só as 3 linhas do ORN149, sem linha nova

As três entradas do ORN149 **já estão formalizadas** no 22NOV_ao, com os arquivos da J. A substituição troca o conteúdo dessas 3 linhas e
**não acrescenta nenhuma**:
- o manifesto continua com 577 linhas (`wc -l`, cabeçalho incluído);
- o número de linhas aplicáveis do D2 não muda.

| linha (ao) | recurso | arquivo J atual (md5) | arquivo A27m3 novo (`ORN149_definitivos_A27m3_04dez/`) | md5 novo | sha256 novo |
|---|---|---|---|---|---|
| 550 | `image_ornament/ORN149.gim` | `ORN149_definitivos_J_03dez/ORN149_ornament.png` (8582ff11…) | `ORN149_ornament.png` | 871a5a95e091a44653685500787c518a | 84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90 |
| 551 | `image_main/ORN149.gim` | `…/ORN149_main.png` (f033d371…) | `ORN149_main.png` | 5bbe0aee9d0e78a39611ff0e05883b94 | 48324bca3b1669b33954178ae9e244310cf9a872df0e7b7bbe3099ed26566991 |
| 482 | `CUT_ORN149.gim` | `…/CUT_ORN149.png` (ea513fb4…) | `CUT_ORN149.png` (A) | 80d7905ca887d24e0d7463d2bba1d70b | 881069bf7bbd2904bd00975f36258e4d662212bf7cd8e3168d7bc45d603b3c60 |

Se o Mike escolher a B, o cut-in sai de `alternativa_B/CUT_ORN149.png` (md5 5e1a4da69435fd60f8e70a9ccf879ea0, sha256
d20faf1a3868092752f31eee6548737e2118177708fb138ff8718c151ce91724). A recomendação é a A (`RELATORIO_TECNICO.md` §5).

**Colunas.**
- **Mudam:** `candidata_escolhida` e `caminho_completo` (pasta `ORN149_definitivos_A27m3_04dez`), `md5`, `sha256`, `aprovacao_visual`,
  `observacao`.
- **Não mudam:** `disco`, `recurso`, `grupo`, `original_jp`, `destino_integracao` e `ppsspp`. A coluna `ppsspp` continua "não testado no
  jogo (só textura)" até o teste do Mike.

**`aprovacao_visual`.**
- Escrever o texto **só depois** da aprovação real dos derivados. Modelo: "APROVADO DEFINITIVO (Mike, <data>): PODRE — matriz A27m3 (A27m2 + 5 px de canal) …".
- O texto **não pode conter** `CANDIDATA`, `aguarda`, `conferir`, `pendente` nem `derivado` (`TEXTO_PENDENTE` da A3). Se contiver, a A3 lê
  a linha como pendente e ela sai da aplicação.
- O texto da J sai da coluna, porque o texto de aprovação novo substitui o antigo. Ele vai para a `observacao`.

**`observacao`.** Acrescentar, mantendo o texto atual:
`22NOV_ap: versão definitiva A27m3 <data> (consolidação ORN149_definitivos_A27m3_04dez; A27m2 aprovada artisticamente + 5 px de canal);
anterior <caminho J> md5 <md5 J>; aprovação anterior: <texto J>; K3.2 (03/12) aprovada e superada, não formalizada`.

**Script (a criar na formalização).** `IF/scripts/manifesto_ORN149_22nov_ap.py`, no padrão de `manifesto_ORN149_22nov_ao.py`. Ele deve:
- conferir o sha256 do 22NOV_ao;
- não sobrescrever nada;
- conferir md5 e sha256 dos PNGs desta pasta contra os `SHA256SUMS` / `MD5SUMS` daqui;
- recusar texto pendente;
- gravar 0444;
- manter as outras linhas byte a byte.

Comparação ao × ap com `comparar_manifestos_22nov_*`. Esperado: **só as linhas 482, 550 e 551** diferentes, nas colunas acima.

## 2. A3 (`traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/`)

- **Backup automático:** `execucoes/sobrepor_manifesto_ANTES_22NOV_ap.py.txt`.
- **Mudanças em `sobrepor_manifesto.py`:**
  - `MANIFESTOS["22NOV_ap"] = (caminho, sha256)`;
  - `PADRAO = "22NOV_ap"`.
- **Sem mudança em `PENDENTES_LISTA`.**
- **Antes de tudo, conferir:**
  - `conferir_ORN149_definitivos_A27m3_04dez.py`: o JSON já existe, com `resumo_ok = true` (20/20 + 9/9). Reconferir os hashes por
    `SHA256SUMS`;
  - o 22NOV_ao continua com sha256 fbe8a97b….

### 2.1 Testes, regressões e simulações esperados (a partir do estado atual, 22NOV_ao)

| teste | 22NOV_ao (obtido em 03/12) | esperado no 22NOV_ap | por quê |
|---|---|---|---|
| `testes_a3.py` | 32/32 | **32/32** | os testes não dependem do conteúdo das linhas do ORN149 |
| regressões anel_continuo, faixa_branca, fundo_bordas, residuo_verde, acabamento_contorno | 5 OK | **5 OK** | tratam dos balões (`tukkomi`); o ORN149 não entra nelas |
| simulação ORN149 isolada (F14, só leitura): `--disco 2 --recursos '^(image_ornament/ORN149\.gim\|image_main/ORN149\.gim\|CUT_ORN149\.gim)$'` | 3 linhas, 0 fora, 4 entradas RES.DAT | **3 / 0 / 4**, sem divergências | mesmas 3 linhas e mesmas 4 entradas; só muda o conteúdo |
| simulação D2 completa `--hud` (F14, só leitura) | 232 entram, 5 fora, 371 entradas RES.DAT, 4 first.dat | **232 / 5 / 371 / 4** | nenhuma linha entra ou sai; os 5 fora continuam ORN120 (main + CUT) e ORN126 |
| diferença das simulações ao × ap | — | **só o conteúdo** de `image_ornament/ORN149.gim`, `image_main/ORN149.gim`, `image_cutin/CUT_ORN149.gim` e `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim` | nenhum outro Record muda |
| validação das 3 linhas na simulação | md5/sha256 ok, dimensões = JP, GIM 5, ciclo 0 px, PRONTO | **idem** | pré-validação: ciclo 0 nos três (§3) |

- Os sha256 dos GIM gz no RES.DAT mudam nas 4 entradas; os novos saem na simulação.
- Para comparação, a pré-validação codificou os GIM brutos (sem gz, encoder `encode_to_gim`):
  - A27m3: ícone f486bc73…, pequeno 8167c888…, cut-in 11afcfff…;
  - A27m2 (não formalizada): 43970d37…, f4b8765f…, c887fff9…;
  - J, pela mesma conta: 7ee5b99c…, 89ea2755…, 129b0cbe…;
  - K3.2 (não formalizada): 4c6e1ec9…, b9819643…, aa7e18f2….
- `alfa_igual_jp = False` continua informativo, como na J.

## 3. `VALIDACAO_TECNICA.tsv`

**Acrescentar** 3 linhas, sem reescrever as antigas. Usar um script no padrão de `validacao_tecnica_ORN149_22nov_ao.py`, com backup em
`IF/_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ap.tsv`.

Valores esperados, já medidos só por leitura em `preparacao_formalizacao/prevalidacao_tecnica.json` (`scripts/prevalidacao_ORN149_A27m3_04dez.py`):

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico |
|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK |
| pequeno | sim | 0–255 | 238 | 5 | 0 | 3020 | 0 | 0 | OK |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK |

Os isolados são ruído de paleta invisível (`RELATORIO_TECNICO.md` §2).

## 4. Documentos de estado (na formalização)

- **`DECISOES_IMAGENS.tsv`:** linha "ORN149 PODRE — matriz A27m3 (A27m2 aprovada artisticamente + 5 px de canal) substitui a J (K3.2 superada, não formalizada)".
- **`INDICE_PENDENCIAS_01DEZ.md`, `REPASSE_IA_01DEZ.md`, `PROMPT_RETOMADA_01DEZ.md` e `STATUS.md`:** manifesto vigente e próximo item.
- **`CLAUDE.md`, "Estado vigente":** manifesto 22NOV_ap com sha256; próximo manifesto 22NOV_aq; o ORN149 passa a ser a A27m3.
- **`LEIA-ME.md` da A3:** seção "manifesto 22NOV_ap (ORN149 A27m3)".
- **Esta pasta:** `FORMALIZACAO_22NOV_ap.md` com esperado × obtido. Os documentos alterados ficam preservados em
  `historico/ANTES_formalizacao_22NOV_ap/`.

Se outro item for formalizado antes (por exemplo, o pequeno e o cut-in do ORN120), o nome do manifesto avança. Este plano vale igual sobre
o manifesto que estiver vigente: trocar só as 3 linhas do ORN149 e manter as contagens.

## 5. ISO de teste e PPSSPP (cada um com autorização própria)

- **ISO de teste:** `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso`, gerada pela A3 (`--disco 2 --hud --aplicar`) sobre a F14.
  - Depois: `testes/verificar_recursos_finais.py`.
  - Espaço: cada ISO tem 1,4 GB. Conferir o espaço livre antes.
  - ISOs de teste anteriores do ORN149, se existirem, ficam obsoletas e podem ser apagadas depois de conferidas (regra 6).
- **PPSSPP:** `PROCEDIMENTO_PPSSPP_ORN149.md`.

## 6. O que NÃO muda

- O manifesto 22NOV_ao e os arquivos da J (`ORN149_definitivos_J_03dez/`, que fica como histórico).
- As consolidações K3.2 (`ORN149_definitivos_K3.2_03dez/`) e A27m2 (`ORN149_definitivos_A27m2_04dez/`), preservadas.
- O D1 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…).
- O ORN120, o ORN126 e todos os outros Records.
- As demais linhas do manifesto e a lista de pendentes da A3.
- Os builds e as ISOs existentes.
