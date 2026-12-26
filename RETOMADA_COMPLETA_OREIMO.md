# RETOMADA COMPLETA — Projeto Oreimo PT-BR (PSP, 2 discos)

> **22/12/2026 — PROJETO RETOMADO (modo nuvem, ramo `arquivo-completo`; pedido `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_22DEZ_RETOMADA_NUVEM_LOTES_1_2.md`).**
> A suspensão de 17/12 está encerrada e a ordem de apagar arquivos locais não vale mais. **Etapa L1 CONCLUÍDA NO FONTE: lotes 1, 2 e 3 = 143 falas aprovadas
> e aplicadas** (119 + 24 do lote 3, aprovado em 22/12; D1 18, D2 125; ST ok só nas 18 do T-6): `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/aplicacao/LEIA-ME.md`.
> Testes sem jogo OK; **pendente na etapa local**: OBJ em memória (`traducao/AUDITORIA_GLOBAL_06DEZ/ETAPA_LOCAL_22DEZ/PROMPT_LOCAL_OBJ_EM_MEMORIA.md`). Nenhuma ISO; entrega do D1
> intocada. **Próximo: L2** (leitura JP × PT de 1.901 falas do D2, 1.862 em BKIR; autorizada em 17/12) → L5 (travessão e reticências R-A).
>
> **O texto abaixo descreve o estado de 17/12; a §7.1 e a §15 ("nada aplicado") estão superadas pelo parágrafo acima.**
>
> **Projeto SUSPENSO por tempo indeterminado pelo Mike em 17/12/2026, ≈ 23h00 (horário de Brasília).**
> Este documento basta para outra pessoa ou IA retomar o trabalho sem nenhuma conversa anterior.
> Pedido de suspensão e arquivamento, na íntegra: `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_ARQUIVAMENTO_GITHUB_LIMPEZA.md`.
> **Nada foi aprovado na suspensão.** Propostas pendentes continuam pendentes; o estado abaixo é o do momento da interrupção.

---

## 0. Como retomar (resumo de 10 linhas)

1. Clonar o ramo de arquivo: `git clone --branch arquivo-completo git@github.com:Solisfeeld/oreimo-portable-ptbr.git Oreimo` (repositório **privado**).
2. Instalar `gh` e `zstd`; `gh auth login`; dentro da pasta: `python3 ARQUIVAMENTO/baixar_verificar_restaurar.py restaurar --destino .`
   (baixa os anexos da release `OREIMO_ARQUIVAMENTO_COMPLETO`, confere o SHA-256 de cada parte e de cada arquivo e restaura `build/`,
   `testes/visuais/`, `backups/` etc.). `python3 ARQUIVAMENTO/baixar_verificar_restaurar.py git --destino .` confere o próprio clone.
3. Obter cópias legítimas das 4 ISOs originais e conferir com a §3 (`python3 ARQUIVAMENTO/verificar_isos_originais.py <pasta>`);
   colocá-las nas pastas originais (`Ore no Imouto (Japan) Disc 1/…`, §3).
4. Reconstruir as ISOs derivadas que forem necessárias com os patches xdelta3 da §3.3 (`ARQUIVAMENTO/restaurar_isos.sh`).
5. Recriar o ambiente (§11–§12): Python 3.13, Pillow, numpy, venv com `ARQUIVAMENTO/requirements_venv.txt`, PPSSPP 1.20.4.
6. Ler, nesta ordem: este documento → `CLAUDE.md` (regras permanentes e histórico detalhado) → `STATUS.md` → `GLOSSARIO.md` →
   `FORMATOS.md` → `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md` (topo) →
   `traducao/AUDITORIA_GLOBAL_06DEZ/RETOMADA_POS_LIMITE_SEMANAL_08DEZ.md` (última seção).
7. Rodar as regressões da §12.4 antes de qualquer mudança.
8. Próximo passo recomendado: §15.

---

## 1. História e objetivo

* Tradução brasileira nova de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai* (PSP, NPJH-50568/50569,
  2 discos), **a partir do japonês**. Referências auxiliares por fala: EN (patch de fãs Rinjinbu sobre a ISO JP), ES (`oreimo-es-main`,
  projeto espanhol, CC BY-NC-SA 4.0), HB (HanabiWorks PT-BR, tradução automática). Peso: JP > EN > ES > HB.
* Início: outubro/2026. Disco 1 entregue em 01/11/2026 (ISO completa; publicada pelo Mike no Internet Archive, md5 53eab298) e
  substituído localmente em 14/12 pela versão D-D1 (md5 1ea0b2ba, não publicada). Disco 2: tradução completa importada (A6, 06/12),
  auditada, só em ISOs de teste; nunca entregue.
* Produto final definido pelo Mike (17/10): **ISO completa já traduzida** de cada disco (não patch), gerada pelo mesmo pipeline das ISOs de
  teste (`ferramentas/construir.py`). Uma ISO só está finalizada quando não houver texto traduzível pendente nem problema relevante aberto.
* Publicação: repositório público `Solisfeeld/oreimo-portable-ptbr` (site no GitHub Pages, README, release `v0.1.0-disc1` sem ISO).
  **Em 17/12 o repositório foi tornado PRIVADO para este arquivamento** (o site sai do ar; restauração na §13).

---

## 2. Onde está cada coisa no arquivamento

| Parte | Local | Conteúdo |
|---|---|---|
| Ramo git `arquivo-completo` (tag `OREIMO_ARQUIVAMENTO_COMPLETO`) | repositório privado | documentação, regras, traduções D1/D2 (arquivos de cena com JP/EN/HB/ES/PT/NT/ST), `envpsp.tsv`, ferramentas, scripts, fontes, recursos gráficos aprovados e candidatos, manifestos, A3, auditorias, propostas, pacotes de conferência, prompts do Mike, `Ore Imagens/`, testes (código e dados pequenos), `oreimo-es-main/`, CSVs de referência |
| Anexos da release `OREIMO_ARQUIVAMENTO_COMPLETO` | mesma tag, privada | pacotes `.tar.zst` (zstd sem perda, `--long=30`) em partes < 2 GiB, por categoria (§2.1) |
| Ramos `main` e `gh-pages` | mesmo repositório | site público e README (intocados) |
| `ARQUIVAMENTO/` | no ramo | inventários, hashes, scripts de empacotamento/restauração, relatório de integridade, patches xdelta3 (dentro do pacote P00) |

### 2.1 Pacotes da release

| Pacote | Conteúdo | Arquivos | Bruto (GiB) | Comprimido (GiB) | Partes |
|---|---|---|---|---|---|
| `P00_patches_iso` | 26 patches xdelta3 das ISOs derivadas (entrega D1, ISOs de teste, candidatas) | 26 | 0.52 | 0.09 | 1 partes |
| `P03_ppsspp_saves_checkpoints` | `build/ppsspp*` (PPSSPP isolado: config, cartão/SAVEDATA, vídeos, áudios), `build/checkpoints/` (saves do jogo) e `__fora__/org.ppsspp.PPSSPP/` (PPSSPP pessoal: saves NPJH50568/50569) | 2339 | 4.19 | 1.09 | 1 partes |
| `P05_build_outros` | demais pastas de `build/` (experimentos, imagens geradas, sondagens de RAM, EBOOTs com patch, vídeos PT, saídas de inspeção sem RES.DAT) | 34319 | 2.51 | 0.50 | 1 partes |
| `P06_backups` | `backups/` (C0_21nov etc.; ISOs como patch no P00) | 18 | 1.06 | 0.99 | 1 partes |
| `P07_diversos` | arquivos ≥ 50 MB fora dessas pastas e `__fora__/OreimoAnalise/` | 3 | 0.16 | 0.06 | 1 partes |
| `P01_testes_visuais` | `testes/visuais/`: capturas, folhas de contato, logs e relatórios de todas as sessões no PPSSPP (rotas, cobertura, conferências) | 137924 | 13.39 | 7.74 | 5 partes |
| `P02_testes_gravacao_inspecao` | `testes/gravacao/`, `testes/inspecao*/` e demais arquivos grandes de `testes/` | 29754 | 4.62 | 1.69 | 1 partes |
| `P04_build_raizes_fases` | `build/fase10…14/`, `build/d1final/`, `build/d1retomada/` (raízes de build de cada fase, sem arquivos do jogo) | 91398 | 4.77 | 0.42 | 1 partes |
| `P08_historico_claude` | `__fora__/claude_snapshot/`: histórico das conversas do Claude Code sobre o OREIMO (`~/.claude/projects/-home-mike-Documentos-Oreimo`, inclui `memory/`) e o anexo da sessão | 20 | 1.70 | 0.43 | 1 partes |
| **Total** | | 295801 | **32.92** | **13.01** | |


* Lista arquivo a arquivo (caminho, bytes, SHA-256, destino, pacote): `ARQUIVAMENTO/PLANO_ARQUIVAMENTO.tsv`.
* Partes e SHA-256 de cada parte: `ARQUIVAMENTO/MANIFESTO_PACOTES.tsv`.
* Excluídos (não estão no GitHub), com SHA-256 e motivo: `ARQUIVAMENTO/INVENTARIO_EXCLUIDOS.tsv` (§2.2).
* Relatório de integridade (clone novo + download de todos os anexos + SHA-256 de cada arquivo): `ARQUIVAMENTO/RELATORIO_INTEGRIDADE.md`.
* Caminhos `__fora__/<pasta>/…` nos pacotes = arquivos que estavam fora da pasta do projeto:
  - `__fora__/org.ppsspp.PPSSPP/…` → `~/.var/app/org.ppsspp.PPSSPP/…` (dados do PPSSPP pessoal do Mike: só saves NPJH50568/NPJH50569 do
    Oreimo, configuração e cache);
  - `__fora__/OreimoAnalise/…` → `~/OreimoAnalise/…` (análise inicial, outubro/2026);
  - `__fora__/claude_snapshot/projeto/…` → `~/.claude/projects/-home-mike-Documentos-Oreimo/…` (histórico das conversas; só para consulta) e `__fora__/claude_snapshot/uploads/…` (anexo enviado numa conversa).

### 2.2 O que NÃO está no GitHub (e como recuperar)

| Categoria | Motivo | Como recuperar |
|---|---|---|
| 4 ISOs originais (JP D1/D2, EN D1/D2) | conteúdo comercial | cópias legítimas; conferir pela §3 |
| ISOs derivadas (entrega D1, ISOs de teste, candidatas) | contêm o jogo | patches xdelta3 no pacote P00 (§3.3) + ISO original |
| `build/extraido/` e cópias idênticas a arquivos do jogo | arquivos originais do jogo | `ferramentas/isofs.py extrair` a partir das ISOs (§12.1) |
| `RES.DAT`/`first.dat`/`envpsp.dat` de saída do build | saídas reproduzíveis | `construir.py` (§12.3) |
| `build/venv/` | ambiente Python | `ARQUIVAMENTO/requirements_venv.txt` (§11) |
| `build/ollama/` (pesos `qwen3:8b`, `translategemma:12b`; binário 0.40.7) | modelos públicos, 13,6 GiB | `ollama pull` (§11); `ferramentas/tradutor_contextual/README.md` |
| Caches (`__pycache__`, cache de shader) | recriados | — |
| `Solisfeeld Development.txt`, `.claude/settings.local.json` | credenciais/configuração local | não arquivados de propósito |

---

## 3. As quatro ISOs originais

| Nome completo (pasta/arquivo) | Idioma | Região / ID / versão | Bytes | MD5 | SHA-256 | Papel |
|---|---|---|---|---|---|---|
| `Ore no Imouto (Japan) Disc 1/Ore no Imouto (Japan) Disc 1.iso` | japonês | JP / NPJH-50568 / DISC_VERSION 1.00 / APP_VER 01.00 / firmware 6.60 | 1493139456 | `0bf0132e8a5a6efdcffde355a35a3ff8` | `e076a074dbc7cbfee7b110da25fba158e18b3a5495cee20ca75b1939d7e74a0c` | base do Disco 1 PT (OBJ JP, fonte, recursos) e origem dos patches D1 |
| `Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso` | japonês | JP / NPJH-50569 / DISC_VERSION 1.00 / APP_VER 01.00 / firmware 6.60 | 1498316800 | `1b774694d0a93cabf79296c0ddf28a91` | `fbb0d374ef5870520a2e575d3320f5d471381d269005773979172a96b12d3f70` | base do Disco 2 PT (--base-jp) e origem dos patches D2 |
| `Ore no Imouto (English v1) Disc 1/Ore no Imouto (English v1) Disc 1.iso` | inglês (patch de fãs Rinjinbu sobre a ISO JP) | JP (NTSC-J, região 32768) / NPJH-50568 / DISC_VERSION 1.00 / APP_VER 01.00 / firmware 6.60 | 1405437952 | `0400f6093f9edfc7a0b6e9f54357da08` | `a2452008e46a69ae7e7c891997a499f74bc373d4ac39391f28918e5c1775d07b` | referência EN (linhas EN: das cenas; reserva EN do D1) |
| `Ore no Imouto (English v1) Disc 2/Ore no Imouto (English v1) Disc 2.iso` | inglês (Rinjinbu "Disc 2 Full Patch v1.0 20201231") | JP (NTSC-J, região 32768) / NPJH-50569 / DISC_VERSION 1.00 / APP_VER 01.00 / firmware 6.60 | 1423763456 | `03bdd2cd522db608a4a49c5d828213b5` | `dea19cd98663a4764f149e21ae6bd7c70acbee425fd1332c572da4a648764b34` | referência EN do D2 (linhas EN: das cenas) |

Título no PARAM.SFO: 俺の妹がこんなに可愛いわけがない ポータブル が続くわけがない Ｄｉｓｃ１ / Ｄｉｓｃ２ (as ISOs EN têm o mesmo DISC_ID: são a ISO JP com o patch de fãs aplicado). Registro: `ARQUIVAMENTO/ISOS_ORIGINAIS.tsv`.


### 3.1 Papel de cada ISO

* **JP Disc 1 (NPJH-50568)** — base do Disco 1 PT: o construtor lê os OBJ japoneses (blocos `@N` dos arquivos de cena = índices do OBJ JP),
  a fonte e os recursos; o build do D1 usa o OBJ JP com o EN como reserva para o que não tem PT (FORMATOS.md). Base dos patches D1.
* **JP Disc 2 (NPJH-50569)** — base do Disco 2 PT: build com `--base-jp` (`SEM_INGLES=True`, sem reserva EN). Base dos patches D2.
* **EN Disc 1 / EN Disc 2** (patch de fãs Rinjinbu Translations, "Disc 2 Full Patch v1.0 20201231"; mesmo DISC_ID e mesma versão 1.00
  do JP) — referência de texto (linhas `EN:` das cenas, via `alinhar.py`) e de alguns recursos gráficos/EBOOT em comparações; o D1 PT
  herdou a estrutura da ISO EN nas primeiras versões (ver `FORMATOS.md`). Não são base dos builds vigentes do D2.
* Projeto espanhol `oreimo-es-main/` (no ramo) e `Hanabi_textos.csv` (raiz) = referências ES e HB.

### 3.2 Verificar uma cópia legítima obtida no futuro

1. `python3 ARQUIVAMENTO/verificar_isos_originais.py "<pasta com as ISOs>"` — calcula MD5/SHA-256/tamanho e compara com a tabela acima;
   lê `UMD_DATA.BIN` e `PARAM.SFO` (DISC_ID, DISC_VERSION, TITLE) e diz qual papel a ISO cumpre.
2. Se o SHA-256 bater: copiar para a pasta com o nome exato da tabela (o código usa esses caminhos).
3. Se não bater (outro dump, outra revisão, ISO compactada CSO, ISO "prepatched"): **não usar sem análise**. Conferir DISC_ID/versão; se
   iguais, extrair `RES.DAT`, `first.dat` e `EBOOT.BIN` e comparar com os SHA-256 de `build/extraido/` registrados em
   `ARQUIVAMENTO/INVENTARIO_EXCLUIDOS.tsv` (arquivos de jogo idênticos ⇒ os patches e o pipeline funcionam; só o empacotamento ISO difere).
   Os patches xdelta3 exigem a ISO byte a byte igual (o xdelta3 recusa uma origem diferente, por checksum).

### 3.3 ISOs derivadas preservadas como patch xdelta3

| ISO derivada (caminho original) | Bytes | MD5 | SHA-256 | Origem | Patch (MiB) | Conferência |
|---|---|---|---|---|---|---|
| `build/iso_teste/estavel_37370ce7.iso` | 1405437952 | `37370ce729b7c89ada8408db0c618e15` | `499ef3a59c5abe1c…` | JP1 | 25.5 | OK |
| `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso` | 1501853696 | `19c23a391308df5095290916033e5ce6` | `021b3e82b4ab3eb9…` | JP2 | 6.7 | OK |
| `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` | 1705205760 | `0bd94f1dc7af0ccd9188523ae30e639b` | `a7e03d510409fdec…` | JP2 | 9.5 | OK |
| `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez.iso` | 1501853696 | `f3275816332aa5dbb3438d56ca61dfa4` | `9548dc6769e895ac…` | JP2 | 6.7 | OK |
| `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` | 1499793408 | `cdc50c1888494d6c59070c017758f30f` | `7c1b3d48fd930c5b…` | JP2 | 3.6 | OK |
| `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` | 1501853696 | `0f8c3adc4e7ff492e291af7c7ecb47aa` | `95462ccc0dbfe9ac…` | JP2 | 6.7 | OK |
| `build/iso_teste/estavel_4252605a.iso` | 1405437952 | `4252605a45c7183c867d19649442edab` | `f1e5748b33fa3304…` | JP1 | 25.5 | OK |
| `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v2.iso` | 1696772096 | `b676d4c66c0b9c6225f20ae7e08831ac` | `d24e4b56a3dcf7e5…` | JP1 | 36.2 | OK |
| `build/iso_teste/estavel_92831eb6.iso` | 1405437952 | `92831eb66220a43e3c0fcafc1776e390` | `3f04426bdaa34df9…` | JP1 | 25.5 | OK |
| `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso` | 1696772096 | `0a2dfc0997001e07bf57479ef211de32` | `4a56b0843b4f2e6a…` | JP1 | 36.2 | OK |
| `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v3.iso` | 1501853696 | `8a5781a0f6b7d84c563e5a7bb42b495c` | `fce2094dfbfb4e1f…` | JP2 | 6.7 | OK |
| `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso` | 1494978560 | `d5323d86b46f7d23285a9574784654b7` | `2e524cf87f62ca70…` | JP1 | 24.9 | OK |
| `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v4.iso` | 1501853696 | `01c879fa2bc40f6a347a9825dcaffec0` | `daf6e4836616f320…` | JP2 | 6.7 | OK |
| `build/iso_teste/base_jp_fonte_aprovada_995c9a3e.iso` | 1494616064 | `995c9a3e8b3e1ec81c066b1d4048012a` | `a21ce022554a9557…` | JP1 | 24.8 | OK |
| `build/iso_teste/estavel_48eec897.iso` | 1405437952 | `48eec89716e95d560aec1609c79363ce` | `baa2c214c4916865…` | JP1 | 25.6 | OK |
| `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v3.iso` | 1696950272 | `5b8b5a68931af3128071e5890fff0410` | `e33aca513b82589b…` | JP1 | 36.3 | OK |
| `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` | 1696772096 | `1ea0b2ba2f9c3f636a0a50b812b26380` | `9b67a1f8851ae2fa…` | JP1 | 36.2 | OK |
| `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v2.iso` | 1501853696 | `0c2d0a569825997dbaceb3d93321689b` | `5dcc86531554b731…` | JP2 | 6.7 | OK |
| `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` | 1499793408 | `78698b927e4aa1dac52a74c5649b2192` | `30f39ef4b5c2662c…` | JP2 | 4.3 | OK |
| `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v4.iso` | 1696950272 | `9fdcd9546292bf20a04660a844b5b873` | `46a6b4c5bc9f3bed…` | JP1 | 36.3 | OK |
| `build/iso_teste/estavel_b482e312.iso` | 1405437952 | `b482e312a1848bd70d1ba6f07ddd1c94` | `ff2dcfab24df7c7a…` | JP1 | 25.6 | OK |
| `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso` | 1499793408 | `363bddc769817c5024432f439ce62971` | `d731d2ebc596a420…` | JP2 | 5.3 | OK |
| `build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso` | 1494616064 | `9158d9c2003ea73898961844be0e41d0` | `af328a36ce046ab2…` | JP1 | 24.8 | OK |
| `backups/disco1/Oreimo_Disco1_PTBR_ENTREGA_2026-11-01_md5-53eab298.iso` | 1494616064 | `53eab2987b900657fc51d702f92518aa` | `7cfecbde7222111d…` | JP1 | 24.8 | OK |
| `backups/disco1/Oreimo_Disco1_PTBR_BACKUP_2026-10-31_md5-55305fb6.iso` | 1405437952 | `55305fb6cb578730496672e5b44939c6` | `c772d9d21b616563…` | JP1 | 25.6 | OK |
| `entrega/Oreimo_Disco1_PTBR.iso` | 1696772096 | `1ea0b2ba2f9c3f636a0a50b812b26380` | `9b67a1f8851ae2fa…` | JP1 | 36.2 | OK |

JP1/JP2 = ISO japonesa do Disco 1/2. Lista completa (SHA-256 inteiro do patch e da ISO): `ARQUIVAMENTO/PATCHES_ISO.tsv`. Os patches estão no pacote P00 (`ARQUIVAMENTO/patches_iso/`).


Reconstruir: `bash ARQUIVAMENTO/restaurar_isos.sh` (confere a ISO original, aplica `xdelta3 -d -s <original> <patch> <saída>` e confere o
SHA-256 do resultado com a tabela). As ISOs de teste são reconstruíveis também pelo pipeline, a partir das cenas e dos manifestos.

---

## 4. Estrutura de pastas (no ramo + pacotes)

```
CLAUDE.md, STATUS.md, GLOSSARIO.md, FORMATOS.md, PROMPT_RETOMADA_06DEZ.md, RETOMADA_COMPLETA_OREIMO.md (este)
*.csv (raiz)             textos JP/EN/HB de referência (originais do Mike; regra 1: nunca alterar)
extrair_oreimo_gpda.py, *.zip   originais do Mike (nunca alterar)
Ore Imagens/            capturas de referência do Mike (25 arquivos, preservados integralmente)
oreimo-es-main/         projeto espanhol (referência ES; CC BY-NC-SA 4.0)
ferramentas/            pipeline: isofs.py, oreimo_script.py, alinhar.py, tradfile.py, construir.py, quebra.py, imagens_texto.py,
                        tukkomi.py, video_pmf.py, verificar.py, sincronizar_envpsp.py, revisar_pronomes.py, auditar_caixas.py,
                        oreimo_core/ (vendorizado), fontes/ (OFL), ppsspp/ (lançador isolado, cenários, piloto), publicacao/,
                        tradutor_contextual/ (Ollama)
traducao/
  nomes.tsv
  disco1/cenas/*.txt    D1: arquivos de cena (@N, JP/EN/HB/ES, PT, NT, ST)   | disco1/sistema/ (envpsp.tsv, tukkomi.tsv, imagens_qa.tsv…)
  disco2/cenas/*.txt    D2: idem                                              | disco2/sistema/, APROVACOES_EDITORIAIS_D2*.tsv
  IMAGENS_FINAIS_AUDITORIA_17NOV/   manifesto gráfico vigente 22NOV_ap + candidatas + definitivos (ORN149 etc.)
  PREPARACAO_FINAL_21NOV/           A3 (ferramenta_a3, PADRAO 22NOV_ap), checkpoints, INDICE_PENDENCIAS_01DEZ.md, _HISTORICO/ (backups)
  AUDITORIA_GLOBAL_06DEZ/           auditoria global, PROMPT_MIKE_* (todos os pedidos na íntegra), aprovações G-*/T-*, DECISOES_MIKE_13DEZ/,
                                    AUDITORIA_LINGUISTICA_17DEZ/, scripts/, ROTAS_08DEZ/, COBERTURA_*
  (demais pastas de auditoria gráfica de nov/2026)
testes/                 regressões (*.py, *.sh), visuais/ (capturas e logs de todas as sessões — pacote P01), gravacao/, inspecao*/ (P02)
build/                  checkpoints/ (saves do jogo, P03), ppsspp/ (PPSSPP isolado: config, SAVEDATA, vídeos, P03), raízes de build
                        de fases (P04), demais saídas e experimentos (P05); iso_teste/ e extraido/ só como patch/registro
backups/                backups/C0_21nov (P06); backups/disco1 (ISOs → patch)
entrega/                Oreimo_Disco1_PTBR.iso (→ patch)
ARQUIVAMENTO/           tudo sobre este arquivamento
```

---

## 5. Estado de cada disco (17/12/2026, 23h)

### Disco 1 (NPJH-50568)
* **Entrega vigente:** `entrega/Oreimo_Disco1_PTBR.iso`, md5 1ea0b2ba…, sha256 9b67a1f8… (D-D1, promovida em 14/12 com autorização;
  = EXP de 07/12 com E5 + AG21 + v6). Anterior (publicada no Internet Archive): md5 53eab298… (`backups/disco1/`).
* Cenas do D1 sem alteração desde 01/11; `envpsp.tsv` do D1 sha256 656d4d89… (com T-2, T-3, T-4 aplicados para um build novo).
* Aprovados e reservados para um **build novo do D1** (não estão na entrega): T-2, T-3, T-4 (envpsp), T-8 v5 (Dicas + EBOOT), G-5, G-9,
  G-11 bd_tbg V4, G-3 lettering final. Regra de build do D1: `OREIMO_ANEL_LEGADO=1` enquanto as 119 correções de contorno do D1 não forem
  autorizadas (`ferramentas/tukkomi.py`).
* Reservas de revisão: D1 FORA 4.073 falas (dependem do Mike; `AUDITORIA_LINGUISTICA_17DEZ/etapa2/PLANO_REVISAO_LINGUISTICA.md`).

### Disco 2 (NPJH-50569)
* Tradução completa nos arquivos de cena (importação oficial A6 de 06/12: 2.567 unidades; tipo 104: 18 falas do `_AKYO_0000A`, ramos A+B+C
  vistos no jogo, ST rev1). Cadeia de estado verificada por `testes/teste_estado_d2_pos_A6.py` (S0 → A6 → E2B → REG → AG19 → EDIT → atual):
  **TUDO OK** em 17/12.
* `envpsp.tsv` do D2 sha256 c3df9080…; manifesto gráfico vigente `MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv` (sha256 293772fa…); próximo
  manifesto = **22NOV_aq** (reserva em `traducao/AUDITORIA_GLOBAL_06DEZ/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`), ainda não montado.
* ISOs de teste: EXP pós-A6+E5 (07/12), AG20 (07/12), T-8 v4 (17/12, só envpsp), 22NOV_ap ORN149 (04/12). Nenhuma promovida; D2 nunca entregue.
* T-5 aplicado (368 falas em 100 %); T-1 aplicado; aprovações gráficas G-1…G-11 reservadas para o 22NOV_aq.

---

## 6. Aprovado, corrigido e testado (índice)

O histórico completo, item a item, com datas, md5/sha e caminhos, está em `CLAUDE.md` (seção "Estado vigente e retomada") e no topo de
`INDICE_PENDENCIAS_01DEZ.md`. Resumo:

* **Auditoria funcional por fala ENCERRADA (14/12):** D1 18.472/18.475, D2 18.427/18.681 + 251 fechadas por captura/código morto;
  finais D1 34/34, D2 30/30 em jogo normal; `_JDAI` 998/998; matriz `AG/COBERTURA_JOGO_D1_D2_v5_12dez.tsv`.
* **Gráficos aprovados:** G-1 (E5 D1 84 na entrega + D2 53), G-2, G-3 (lettering os_icon final), G-4, G-5, G-6 (ORN120), G-7 (ORN126 +
  derivados), G-8 (ORN149 A27m4), G-9 (bd_thelp01), G-10 (14 balões), G-11 (et_icon ordem + bd_tbg V4). Cópias somente leitura em
  `traducao/AUDITORIA_GLOBAL_06DEZ/G*_APROVADO*/` e `…_FINAL_15DEZ/`.
* **Texto aprovado:** T-1 (D2 `_JDAI_0001A`), T-2, T-3, T-4 (envpsp D1/D2), T-5 (diálogos PT em 100 % nos dois discos; regressão
  `testes/teste_dialogos_escala_100.py`), T-6 (18 falas tipo 104, `ST: ok`), T-7 (2 falas de depuração em `_AASTARTPOINT` mantidas em JP,
  igual ao EN), T-8 v5 (Dicas, 165 páginas, 58 alterações, 18 reticências do D1, EBOOT do D1; `AG/T8_APROVADO_V5_26DEZ/` + `testes/teste_t8_dicas_aprovado.py`),
  T-9 (6 tokens do rodapé do Histórico D2: `"Ir à fala"` + `"Trocar exibição"`, substituídos em 26/12 por `"Voltar à fala"` + `"Trocar"` no padrão único dos rodapés), T-10 (13 títulos do Álbum D2 em `album.tsv`, 71/71 preenchidos),
  T-11 (2.610 unidades promovidas para `ST: ok` + 4 padronizações de título em par com `envpsp.tsv`) e 2 títulos da Issue #2 (`_KIFK_0037A`/5921
  e `_LTAM_0002A`/6105). Total da lista oficial: **25/28 (89%) concluídos** (`D-D1`, `G-1..G-13`, `T-1..T-11`).
* **Correções técnicas:** extrator tipo 104, AG19 (quebras ＿), AG21 (Record BKIR_0107A, corrigido na entrega D-D1), E5 transparências.

---

## 7. Pendências (estado exato na suspensão)

### 7.1 Auditoria linguística (D1+D2)
* **Etapa 1** (17/12): `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/LEIA-ME.md`.
* **Etapa 2** (17/12): `…/AUDITORIA_LINGUISTICA_17DEZ/etapa2/` — 80 propostas (`PROPOSTAS_v2.md/.tsv`), 60 de pontuação final
  (`PONTUACAO_FINAL_CLASSIFICADA.tsv`, 310 linhas: 60 PROPOR, 250 MANTER), norma do travessão T1–T7 (`NORMA_PONTUACAO_TRAVESSAO.md`,
  2.429 ocorrências), reticências R-A/B/C, níveis escolares, T-6 (`T6_18_FALAS.md`), plano L0–L7 (`PLANO_REVISAO_LINGUISTICA.md`).
  ZIP de conferência `CONFERENCIA_AUDITORIA_LINGUISTICA_ETAPA2_17dez.zip`.
* **Decisões do Mike sobre a etapa 2 (17/12, 22h30)** — texto integral em
  `traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_DECISOES_ETAPA2_LINGUISTICA.md`:
  - **50 propostas APROVADAS** (lista no arquivo: L01, L02, L03, L05, L06, L07a–f, L08a–f, L09, L10, L16, L18, L19a, L19c, L19d, L20b,
    L21a, L21d, L21f, L21g, L21h, L21j, L22b, L22c, L22e–i, L22l, L22m, L23, L26a–d, L27b, L27c, L28, L29, L31) — **NÃO APLICADAS**;
  - **17 para reavaliar** (L04, L13, L14, L17, L21c, L21i, L21k–n, L22n, L24, L25, L27a, L36a, L36b, L32) com orientações no arquivo;
  - 13 em unidades reservadas: não aplicar;
  - norma do travessão aprovada, com pausa = "palavra — continuação" (com espaços); reticências **R-A** aprovada; níveis escolares **A**
    (não mexer em Records/Dicas); princípio da pontuação final aprovado, com 4 reavaliações (`_DSAO_0018A`@191, `_KIFK_0017A`@229,
    `_IYAM_0005A`@66, `_KIFK_0029A`@92), sem pausas duplicadas, layout a reconferir, 4 reservadas sem aplicar;
  - T-6 aprovado, com "do jogo anterior" em @240/@261 e conferência de @263 — **NÃO APLICADO** (as 18 falas seguem ST rev1);
  - autorizados L1 (aplicação com registro), L2 (começando pelas 1.902 falas do D2 sem revisão documentada) e L5; **não** L3/L4; sem ISOs.
* **ESTADO DE EXECUÇÃO dessas decisões: INICIADO, NADA APLICADO.** Feito apenas:
  1. `testes/teste_estado_d2_pos_A6.py` passou a aceitar várias linhas EDIT por unidade (backup
     `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/teste_estado_d2_pos_A6_antes_ling_L1_17dez.py`); rodado: TUDO OK;
  2. aplicador genérico `traducao/AUDITORIA_GLOBAL_06DEZ/scripts/ling_aplicar_17dez.py` (TSV: disco, cena, idx, PT_antes, PT_depois,
     ST_depois, NT_marca, rotulo; confere PT_antes, layout e OBJ em memória; backup em `PF/_HISTORICO/LING_<ITEM>_17DEZ/`; registro
     D2 `APROVACOES_EDITORIAIS_D2.tsv`, D1 `traducao/disco1/APROVACOES_EDITORIAIS_D1_CENAS.tsv`) — **nunca executado**.
  Retomar por: montar o TSV das 50 aprovadas + T-6 → rodar o aplicador → regressões → depois reavaliações → L2 → L5.

### 7.2 Gráficos e outros
* **G-12** (três botões do menu de pausa do minijogo: Continuar, Personagens, Título; inclui o AG20 "ersonagens") — ADIADO pelo Mike.
  Candidata AG20 validada no jogo (`build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso`, agora patch xdelta3), aprovação pendente.
* **G-13** (pictograma CENÁRIOS EXTRAS / 人生相談) + cartaz CG312A ("SALA DE CONSELHOS DE VIDA" em uma linha) — ENCERRADO pelo Mike em 26/12:
  kanji mantido definitivamente, como no EN; cartaz aprovado em `AG/CG312A_UMA_LINHA_APROVADO_26DEZ/`.
* **T-5:** aprovado e aplicado; falta a conferência visual com capturas reais na ISO de teste consolidada do D2.
* **T-8:** encerrado; falta integrar no build (procedimento em `AG/T8_APROVADO_V5_26DEZ/`).
* Conferências no PPSSPP previstas para a ISO de teste consolidada do D2: G-5, G-7, G-8 (animação/áudio), G-9 (tela Ajuda sw 1× e GL 2×),
  G-10 (amostra), T-1, T-5.
* **Rodapés de comando (26/12):** padrão único aplicado no fonte dos dois discos (escala 0,600, margem 476, "Trocar"); falta a conferência no PPSSPP,
  com a lista no topo do `STATUS.md`. O `envpsp.dat` do build não terá mais o sha256 da pasta do T-8, porque os rodapés mudaram; quem decide é
  `testes/teste_t8_dicas_aprovado.py`.
* Montar o manifesto **22NOV_aq** a partir da reserva → ISO de teste consolidada do D2 → regressões → conferência do Mike.
* Build novo do D1 com os itens reservados (só com autorização).
* Lacunas registradas da auditoria funcional (6, abaixo do limite) — `COBERTURA_FALAS_12DEZ/CLASSIFICACAO_LACUNAS_13DEZ.md` §7.2.
* Reservas de revisão: D1 FORA 4.073, D2 G2 655 / G3 257 (decisão do Mike).
* Outras decisões abertas: `traducao/AUDITORIA_GLOBAL_06DEZ/DECISOES_MIKE_13DEZ/LEIA-ME.md`.

---

## 8. Último pedido e execução

* Último pedido de trabalho: decisões da etapa 2 (17/12, 22h30) — **iniciado, nada aplicado** (§7.1).
* Pedido final: suspensão + arquivamento + limpeza (17/12, ≈ 23h00, complemento ≈ 23h10) — executado conforme
  `ARQUIVAMENTO/RELATORIO_INTEGRIDADE.md`. A limpeza local só ocorre após confirmação explícita do Mike.

---

## 9. Regras (resumo; o texto vinculante está em CLAUDE.md, GLOSSARIO.md e FORMATOS.md)

* **Fidelidade ao JP**; não omitir nem acrescentar; preservar humor, ironia, registro e o jeito de cada personagem; nenhuma substituição global.
* **Pronomes/sujeitos:** sempre decididos pelo JP (contexto, áudio); ambiguidade = construção neutra ou `ST: duvida` + `NT:`.
* Arquivos de cena: `PT:` sem nome e sem 「」; `＿` força quebra; `¶` força caixa; largura 480 unidades, 3 linhas por caixa; maior trecho
  natural por linha; diálogos PT em 100 % (T-5; sem ｛N：｝). `ST:` rev1 / duvida / ok.
* Pontuação: norma do travessão T1–T7 (pausa "palavra — continuação", aprovada 17/12), reticências do glossário (R-A aprovada).
* Imagens com texto: padrão de localização oficial (tipografia compatível, composição bilíngue × peça única, fundos limpos, P8 do JP,
  dimensões e alfa); transparentes dos PNG seguem o RGB do JP (E5); validação lado a lado + PPSSPP; nada aprovado sem revisão do Mike.
* Regras de operação: nunca alterar os originais; nunca aprovar em nome do Mike; documentar cada etapa logo após concluí-la; backup em
  `PF/_HISTORICO/` antes de editar registros; só números medidos; limite diário 00h45/01h00/01h05 (guarda de lotes); PPSSPP sempre isolado
  (nunca a config pessoal); um teste de PPSSPP por vez; nada público sem autorização (regra 5; exceção concedida só para este arquivamento privado).

## 10. Metodologias aprovadas

* Pipeline: `alinhar.py` → edição das cenas → `verificar.py`, `sincronizar_envpsp.py`, `auditar_caixas.py`, `teste_quebra.py` →
  `construir.py` → `teste_roundtrip_disco1.py`, `verificar_recursos_finais.py` → PPSSPP isolado (`ferramentas/ppsspp/rodar_ppsspp.sh`).
* Gráficos: manifesto + A3 (`traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/`, `PADRAO = "22NOV_ap"`), testes 32/32 + 5 regressões.
* Rotas: saves do próprio jogo no cartão isolado, árvore de ramificações (`AG/scripts/rotas_arvore_12dez.py`), lotes desacoplados
  (`AG/scripts/rotas_sessao/lote_destacado.sh`, guarda `guarda_lotes.py`), PARAR_LOTE, registro em `testes/visuais/etapaE_08dez/`.
* Aprovação: candidata em pasta própria → conferência do Mike (JP/EN/PT, lado a lado) → cópia somente leitura → reserva do próximo manifesto.
* Edição de texto aprovada: aplicador com conferência do PT anterior, layout e OBJ em memória, backup e registro (`APROVACOES_EDITORIAIS_*.tsv`).

## 11. Versões exatas do ambiente (17/12/2026)

| Item | Versão |
|---|---|
| Sistema | Ubuntu 25.04 (kernel 6.14.0-37), x86_64 |
| Python (sistema e venv) | 3.13.3 |
| Pillow / numpy (sistema) | 11.1.0 / 2.2.3 |
| venv (`build/venv`, `--system-site-packages`) | `ARQUIVAMENTO/requirements_venv.txt` (opencv-python-headless 5.0.0.93, faster-whisper 1.2.1, onnxruntime 1.31.0, av 19.0.1, ctranslate2 4.8.3…) |
| PPSSPP | 1.20.4, flatpak `org.ppsspp.PPSSPP` (Flathub, ramo stable, instalação de sistema) |
| git / xdelta3 / zstd | 2.48.1 / 3.0.11 / 1.5.6 |
| gh (só para o arquivamento) | 2.108.0 |
| Ollama | cliente 0.40.7 (em `build/ollama/bin`); modelos `qwen3:8b`, `translategemma:12b` |
| Claude Code (assistente usado) | modelos Claude (Opus) via extensão VS Code |


## 12. Restaurar, testar e reconstruir

### 12.1 Restaurar o projeto
1. `git clone --branch arquivo-completo git@github.com:Solisfeeld/oreimo-portable-ptbr.git Oreimo && cd Oreimo`
2. `python3 ARQUIVAMENTO/baixar_verificar_restaurar.py git --destino .` (todos OK).
3. `python3 ARQUIVAMENTO/baixar_verificar_restaurar.py restaurar --destino .` (≈ 13.0 GiB de download; espaço livre necessário
   ≈ 36 GiB). Para restaurar só uma parte: `--pacotes P03_ppsspp_saves_checkpoints,...`.
4. Copiar `__fora__/org.ppsspp.PPSSPP/` para `~/.var/app/org.ppsspp.PPSSPP/` apenas se quiser os saves pessoais (o projeto usa o PPSSPP
   isolado em `build/ppsspp/`); `__fora__/OreimoAnalise/` para `~/OreimoAnalise/` se necessário.
5. Pôr as 4 ISOs originais conferidas (§3.2) nas pastas originais e extrair os arquivos do jogo:
```bash
for d in "Japan) Disc 1:disco1_jp" "English v1) Disc 1:disco1_en" "Japan) Disc 2:disco2_jp" "English v1) Disc 2:disco2_en"; do
  n="${d%%:*}"; o="${d##*:}"; iso="Ore no Imouto ($n/Ore no Imouto ($n.iso"
  python3 ferramentas/isofs.py listar "$iso" > /dev/null   # confere a leitura
  # extrair cada arquivo listado em ARQUIVAMENTO/INVENTARIO_EXCLUIDOS.tsv sob build/extraido/$o/ (ex.: RES.DAT, first.dat, EBOOT.BIN, *.pmf)
done
bash ARQUIVAMENTO/restaurar_extraido.sh   # faz isso automaticamente e confere os SHA-256
```
6. ISOs derivadas: `bash ARQUIVAMENTO/restaurar_isos.sh` (patches xdelta3 da §3.3; recria `entrega/`, `build/iso_teste/`, `backups/disco1/` e as ISOs das raízes de fase).
7. Links de pasta das raízes `build/fase1{0,1,3,4}/raiz`, `build/d1final/raiz_*`, `build/d1retomada/raiz` apontam para `build/venv`,
   `build/extraido/*` e as pastas das ISOs JP: recriar o venv e as ISOs antes de usar essas raízes.

### 12.2 Ambiente
```bash
sudo apt install python3 python3-pil python3-numpy xdelta3 zstd git   # Ubuntu 25.04 usado; Python 3.13.3
python3 -m venv --system-site-packages build/venv && build/venv/bin/pip install -r ARQUIVAMENTO/requirements_venv.txt   # opencv (inpaint), faster-whisper
flatpak install flathub org.ppsspp.PPSSPP   # 1.20.4 usado; o lançador do projeto usa o flatpak com XDG_* isolados
# Ollama (opcional; tradutor contextual): instalar o binário 0.40.x em build/ollama/bin e `ollama pull qwen3:8b`, `ollama pull translategemma:12b`
```

### 12.3 PPSSPP isolado (testes visuais)
* Nunca usar a configuração pessoal. O lançador `ferramentas/ppsspp/rodar_ppsspp.sh` redefine `XDG_*` para `build/ppsspp/` e aborta
  (código 99) se a config pessoal mudar; trava `flock` (um teste por vez, código 98).
* Configuração base: `ferramentas/ppsspp/ppsspp_base.ini`; a configuração viva está em `build/ppsspp/config/ppsspp/PSP/SYSTEM/ppsspp.ini`
  (pacote P03), em **software 1×**; variantes salvas `build/ppsspp/ppsspp_ini_*` (OpenGL 2× para conferências).
* Cartão de memória isolado: `build/ppsspp/config/ppsspp/PSP/SAVEDATA/` (P03); checkpoints em `build/checkpoints/<NOME>/` (P03) —
  `--checkpoint NOME` / `--salvar-checkpoint NOME` (ver CLAUDE.md §Testes visuais).
* Vídeos/áudios de gravação: `build/ppsspp/config/ppsspp/PSP/VIDEO|AUDIO/` (P03).
* Saves pessoais do Mike (PPSSPP do sistema): `__fora__/org.ppsspp.PPSSPP/` (P03).

### 12.4 Testes de regressão (rodar antes de qualquer mudança)
```bash
python3 ferramentas/verificar.py
python3 testes/teste_estado_d2_pos_A6.py          # esperado: RESUMO: TUDO OK
python3 testes/teste_dialogos_escala_100.py        # T-5
python3 testes/teste_area_segura_caixas.py         # AG19
python3 testes/teste_t8_dicas_aprovado.py          # T-8 (precisa das ISOs/extraídos)
python3 testes/teste_roundtrip_disco1.py           # pipeline D1 (precisa das ISOs originais)
python3 traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/testes_a3.py   # A3 (usa build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso → patch)
```

### 12.5 Reconstruir os discos
* **D1 entrega vigente (1ea0b2ba):** pelo patch (§3.3) ou pelo procedimento de `traducao/AUDITORIA_GLOBAL_06DEZ/DD1_RECONSTRUCAO_D1_14DEZ/LEIA-ME.md`
  (reconstrução byte a byte provada em 14/12).
* **D1 build novo (com T-2/T-3/T-4/T-8/G-*):** `OREIMO_ANEL_LEGADO=1 python3 ferramentas/construir.py --saida build/iso_teste/<nome>.iso`
  + integração do T-8 (`AG/T8_APROVADO_V5_26DEZ/`, EBOOT com desvio 0x6b9f8 → 0x21b150) + recursos reservados; só com autorização.
* **D2 ISO de teste consolidada:** montar o 22NOV_aq a partir de `RESERVA_22NOV_aq.tsv` → A3 → `construir.py --base-jp …` (D2) → `--hud`;
  procedimentos: `ISO_EXP_D2_07DEZ/LEIA-ME.md`, `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md` §5, `T8_APROVADO_V5_26DEZ/`.
* A reprodutibilidade das ISOs de teste está registrada nos LEIA-ME de cada uma (md5 esperados); compare com a §3.3.

## 13. Site público (GitHub Pages) — restaurar no futuro

* Fonte do site: ramo `gh-pages` do mesmo repositório (commit c5e50e2…); README e páginas em `main` (3270c75…); tag `v0.1.0-disc1`.
  Cópia local que existia: `~/Documentos/oreimo-portable-ptbr` (limpa, sem arquivos não versionados). Ferramenta de montagem/auditoria
  da publicação: `ferramentas/publicacao/preparar.py` e `auditar.py` (lista explícita; nunca publicar textos/ISOs).
* Para voltar ao ar: tornar o repositório público de novo **depois de apagar o ramo `arquivo-completo`, a tag
  `OREIMO_ARQUIVAMENTO_COMPLETO` e a release de arquivo** (ou movê-los para outro repositório privado: `git push <novo> arquivo-completo
  --tags` e baixar/reenviar os anexos), e reativar Settings → Pages → Source = `gh-pages` / root. Alternativa: plano GitHub pago
  (Pages em repositório privado) — gera custo, só com autorização.

## 14. Licenças e direitos
* Código do projeto: autoria do Mike/Claude; `ferramentas/oreimo_core/` deriva de `oreimo-es-main` (CC BY-NC-SA 4.0, `ORIGEM.md`); fontes OFL
  em `ferramentas/fontes/`.
* O repositório de arquivo contém, com autorização excepcional do Mike (17/12), textos e imagens do jogo para preservação **privada**.
  Não tornar público sem remover esse material.

## 15. Próximo passo recomendado

1. Restaurar e verificar (§12.1), recriar o ambiente (§12.2) e rodar as regressões (§12.4).
2. Retomar o último pedido de trabalho (§7.1): montar o TSV das **50 propostas aprovadas + T-6 (com "do jogo anterior" em @240/@261 e
   conferência de @263)**, aplicar com `ling_aplicar_17dez.py`, rodar as regressões, registrar; depois as 17 reavaliações e as 4 de
   pontuação; depois L2 (1.902 falas do D2) e L5. Não aplicar as 13 reservadas nem L3/L4 sem nova decisão.
3. Montar o manifesto 22NOV_aq e a ISO de teste consolidada do D2; conferências pendentes no PPSSPP (§7.2).
4. G-12 e G-13: encerrados pelo Mike em 25/12 e 26/12.
5. `T-7`, `T-9`, `T-10`, `T-11` e os 2 títulos da Issue #2 (`_KIFK_0037A`/5921 e `_LTAM_0002A`/6105): encerrados e aplicados no fonte em 26/12 (**25/28 — 89%** na lista oficial; restam no ambiente local: `E-1`/`P04`, `E-2`/`AG08`, `L-1`, reconstrução de OBJ em memória, manifesto `22NOV_aq`/build e PPSSPP).
6. Frente gráfica: encerrada no fonte em 26/12 (grupos **19/19 — 100%**, texturas **585/585 — 100%**), com o `bd_tmenu` D1/D2 por último (`traducao/AUDITORIA_GLOBAL_06DEZ/BD_TMENU_LETTERING_EN_APROVADO_26DEZ/`); restam o manifesto `22NOV_aq`, o build e o PPSSPP.
7. Balão "página" da Lista O.R.E. (`sg_page`, D1/D2): refeito com as letras do original e aprovado em 26/12 (`traducao/AUDITORIA_GLOBAL_06DEZ/SG_PAGE_LETRAS_ORIGINAIS_APROVADO_26DEZ/`); já na `RESERVA_22NOV_aq.tsv`; falta o PPSSPP.
8. T-8 v5: reticências de 18 Dicas do D1 (26 trocas, mesmas quebras), aprovadas em 26/12 (`traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/`); entram no `envpsp.tsv` oficial com `--aplicar`, na etapa local; falta o PPSSPP.
