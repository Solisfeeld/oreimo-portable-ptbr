# ORN149 — preparação da substituição J → A27m4 no manifesto (04/12) — PLANO, NÃO EXECUTADO

> **EXECUTADO em 04/12** (aprovação e autorização do Mike): manifesto 22NOV_ap criado, A3 `PADRAO = "22NOV_ap"`, testes = esperado.
> Resultado em `FORMALIZACAO_22NOV_ap.md`. O texto abaixo é o plano, mantido como estava (versão original em `historico/ANTES_formalizacao_22NOV_ap/`).


**Estado: nada abaixo foi feito.**
- Não existe manifesto novo. O 22NOV_ao segue vigente e intocado (sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d).
- A A3 continua com `PADRAO = "22NOV_ao"`.
- Nenhuma ISO, build, teste da A3 ou simulação foi rodado para a A27m4.

**Substitui** os planos da A27m3 (`../ORN149_definitivos_A27m3_04dez/PREPARACAO_FORMALIZACAO.md`), da A27m2 e da K3.2. Nenhum deles foi
executado.
- A A27m2 é a composição aprovada artisticamente. A A27m3 é ela mesma com os 5 px de canal corrigidos (opção B do Mike). A A27m4 é a A27m3
  com o px (39,98) do canal D–R corrigido (autorização do Mike). A27m4 × A27m2 = exatamente 6 px.
- A K3.2 foi superada e **não entra no manifesto**.

**Pré-requisitos, nesta ordem:**
1. Aprovação final do Mike da **A27m4** e dos derivados **pequeno** e **cut-in** (A ou B).
2. Autorização específica para formalizar.

## 1. Escopo: só as 3 linhas do ORN149, sem linha nova

As três entradas do ORN149 **já estão formalizadas** no 22NOV_ao, com os arquivos da J. A substituição troca o conteúdo dessas 3 linhas e
**não acrescenta nenhuma**:
- o manifesto continua com 577 linhas (`wc -l`, cabeçalho incluído);
- o número de linhas aplicáveis do D2 não muda.

| linha (ao) | recurso | arquivo J atual (md5) | arquivo A27m4 novo (`ORN149_definitivos_A27m4_04dez/`) | md5 novo | sha256 novo |
|---|---|---|---|---|---|
| 550 | `image_ornament/ORN149.gim` | `ORN149_definitivos_J_03dez/ORN149_ornament.png` (8582ff11…) | `ORN149_ornament.png` | cf1c4e668e03bc4a5ce8369c4915a6d1 | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 |
| 551 | `image_main/ORN149.gim` | `…/ORN149_main.png` (f033d371…) | `ORN149_main.png` | eaed456c47452b35974f5909804d2f78 | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 |
| 482 | `CUT_ORN149.gim` | `…/CUT_ORN149.png` (ea513fb4…) | `CUT_ORN149.png` (A) | 6673d48b1ed5edb743ca553751499d0f | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d |

Se o Mike escolher a B, o cut-in sai de `alternativa_B/CUT_ORN149.png` (md5 9e59e6dc7cd3eb6009ca4e94def73685, sha256
1e4f1582c187a04d1377693621f290d8a4755680a7fad738c5b5fa8e913b4d94). A recomendação é a A (`RELATORIO_TECNICO.md` §5).

**Colunas.**
- **Mudam:** `candidata_escolhida` e `caminho_completo` (pasta `ORN149_definitivos_A27m4_04dez`), `md5`, `sha256`, `aprovacao_visual`,
  `observacao`.
- **Não mudam:** `disco`, `recurso`, `grupo`, `original_jp`, `destino_integracao` e `ppsspp`. A coluna `ppsspp` continua "não testado no
  jogo (só textura)" até o teste do Mike.

**`aprovacao_visual`.**
- Escrever o texto **só depois** da aprovação real dos derivados. Modelo: "APROVADO DEFINITIVO (Mike, <data>): PODRE — matriz A27m4 (A27m2 + 6 px de canal) …".
- O texto **não pode conter** `CANDIDATA`, `aguarda`, `conferir`, `pendente` nem `derivado` (`TEXTO_PENDENTE` da A3). Se contiver, a A3 lê
  a linha como pendente e ela sai da aplicação.
- O texto da J sai da coluna, porque o texto de aprovação novo substitui o antigo. Ele vai para a `observacao`.

**`observacao`.** Acrescentar, mantendo o texto atual:
`22NOV_ap: versão definitiva A27m4 <data> (consolidação ORN149_definitivos_A27m4_04dez; A27m2 aprovada artisticamente + 6 px de canal);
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
  - `conferir_ORN149_definitivos_A27m4_04dez.py`: o JSON já existe, com `resumo_ok = true` (20/20 + 9/9). Reconferir os hashes por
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
  - A27m4: ícone 20e6f2d0…, pequeno dbc16ed1…, cut-in A 22dc9414…, cut-in B 26fa7061…;
  - A27m3 (não formalizada): f486bc73…, 8167c888…, 11afcfff…;
  - A27m2 (não formalizada): 43970d37…, f4b8765f…, c887fff9…;
  - J, pela mesma conta: 7ee5b99c…, 89ea2755…, 129b0cbe…;
  - K3.2 (não formalizada): 4c6e1ec9…, b9819643…, aa7e18f2….
- `alfa_igual_jp = False` continua informativo, como na J.

## 3. `VALIDACAO_TECNICA.tsv`

**Acrescentar** 3 linhas, sem reescrever as antigas. Usar um script no padrão de `validacao_tecnica_ORN149_22nov_ao.py`, com backup em
`IF/_historico_validacao/VALIDACAO_TECNICA_ANTES_22NOV_ap.tsv`.

Valores esperados, já medidos só por leitura em `preparacao_formalizacao/prevalidacao_tecnica.json` (`scripts/prevalidacao_ORN149_A27m4_04dez.py`):

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico |
|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 255 | 5 | 0 | 10159 | 2 | 0 | OK |
| pequeno | sim | 0–255 | 238 | 5 | 0 | 3020 | 0 | 0 | OK |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15111 | 3 | 0 | OK |

Os isolados são ruído de paleta invisível (`RELATORIO_TECNICO.md` §2).

## 4. Documentos de estado (na formalização)

- **`DECISOES_IMAGENS.tsv`:** linha "ORN149 PODRE — matriz A27m4 (A27m2 aprovada artisticamente + 6 px de canal) substitui a J (K3.2 superada, não formalizada)".
- **`INDICE_PENDENCIAS_01DEZ.md`, `REPASSE_IA_01DEZ.md`, `PROMPT_RETOMADA_01DEZ.md` e `STATUS.md`:** manifesto vigente e próximo item.
- **`CLAUDE.md`, "Estado vigente":** manifesto 22NOV_ap com sha256; próximo manifesto 22NOV_aq; o ORN149 passa a ser a A27m4.
- **`LEIA-ME.md` da A3:** seção "manifesto 22NOV_ap (ORN149 A27m4)".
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
- As consolidações K3.2 (`ORN149_definitivos_K3.2_03dez/`), A27m2 (`ORN149_definitivos_A27m2_04dez/`) e A27m3 (`ORN149_definitivos_A27m3_04dez/`), preservadas.
- O D1 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…).
- O ORN120, o ORN126 e todos os outros Records.
- As demais linhas do manifesto e a lista de pendentes da A3.
- Os builds e as ISOs existentes.
