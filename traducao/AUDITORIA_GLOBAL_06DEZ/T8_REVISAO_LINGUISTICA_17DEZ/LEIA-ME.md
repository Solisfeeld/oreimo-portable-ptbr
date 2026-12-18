# T-8 — revisão linguística das 165 páginas das Dicas (D1 + D2) = candidata v3, 17/12/2026

> **17/12 (tarde) — conferida pelo Mike:** 44 das 58 alterações APROVADAS; 14 refinadas na v4, em `AG/T8_REFINAMENTO_V4_17DEZ/`.
> Esta pasta fica preservada como está.

Pedido: `AG/PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md`. **T-8 PENDENTE** da conferência linguística e visual definitiva do Mike;
o G-9 não foi iniciado. Nada promovido; nenhum arquivo oficial alterado. A v2 aprovada visualmente está protegida em
`AG/T8_APROVADO_V2_17DEZ/` (somente leitura, sha256).

## 1. O que foi feito

* **Revisão individual das 120 entradas** (D1 64, D2 56; 120 títulos + 165 páginas). Material lido, entrada por entrada, com JP, EN e PT v2
  (`MATERIAL_REVISAO_D1.md`, `MATERIAL_REVISAO_D2.md`). O EN foi lido do `envpsp.dat` do EN pelo número da entrada, porque a coluna `en`
  do `envpsp.tsv` do D1 está desalinhada.
* **Alterado só o que tinha problema real**:
  - construção decalcada do JP;
  - regência, concordância ou sujeito quebrados;
  - ambiguidade criada pela tradução;
  - expressão que não existe em PT;
  - voz do Kyousuke destoando;
  - termo diferente do da cena correspondente.
  Nada mudou por preferência de estilo.
* **Resultado: 58 strings em 50 entradas.**
  - D1: 27 páginas (26 de texto + 1 só de quebra, 2587, em que "carregando" ficava sozinho numa linha).
  - D2: 29 páginas + 2 títulos.
  - As outras 109 páginas e 118 títulos ficaram como estão.
* **Consistência com as cenas** (os títulos são palavras-chave que também aparecem no jogo):
  - **D2 No. 28** "Grande Ursa" → "Sete Estrelas do Norte", que é o termo da cena `_DSAO_0012A`@139.
  - **D2 No. 49** "O armário problemático" → "O famoso armário", termo da cena `_GSEN_0007A`@15. 問題の = "o tal", não "problemático".
  - **D2 No. 14 p2**: Kyousuke trata o pai por "você" nas cenas, não "o senhor".
  - **D2 No. 50**, título "Porque ela é podre." **mantido de propósito**. A cena diz "fujoshi até o osso", e testei a troca (s26), mas a
    figura da página é a arte "PODRE" do ORN149, aprovada e encerrada pelo Mike. O título conversa com ela. Só o texto da página mudou.
  - **D1**: os títulos "Irmão mais velho da Kirino, não é?" e "O que quer fazer" coincidem com o 【】 das cenas BKIR_0045A@43 e
    CKUR_0150A@105. Ficam.
* **As 5 páginas apontadas pelo Mike** (D1 2533, D2 2610, 2611, 2614, 2700) foram todas revistas de novo. Detalhes e justificativas em
  `CONFERENCIA_CASOS_REVISADOS.md`.

## 2. Diagramação (padrão aprovado preservado)

* Mesmo gerador e mesmo padrão da v2: título 0,82, descrição 0,7, 24 px por linha, 4×360 + 3×580 (título em 2 linhas: 3×360 + 3×580).
  * As páginas alteradas foram requebradas por esse padrão.
  * Em 14 páginas (inclusive a 2587) a quebra automática partia expressões ("pisando em ovos", "por água abaixo", "como manda o figurino", "mulher feita",
    "fiz de tudo") ou deixava palavra órfã. Nessas, as linhas foram escolhidas à mão (`MANUAL` em `scripts/t8_revisao_linguistica_17dez.py`),
    com as larguras conferidas.
  * Em 3 páginas do D2 o trecho ficou mais curto só para caber com quebra natural, sem perda de sentido: 2622 "deve soar um desrespeito",
    2623 "vendo que", 2660 "dizendo que é".
  * D2 2610 e 2611 não cabiam com a 1ª redação e foram reescritas (registrado na tabela).
* **Medido em capturas reais** (software 1×; `MEDIDAS_V3.tsv`): 57 páginas (as 56 alteradas + a página do título alterado No. 49).
  - **0 px** de texto na figura; **0** faixas no rodapé; **0 px** de diferença no rodapé y 244–253 contra o ANTES;
  - x máximo ao lado da figura **293** (limite 294); última tinta **y 237**; título com x máximo **290** (limite 292).
* **Regressão** (`REGRESSAO_PAGINAS_IGUAIS_V3.tsv`): 14 páginas não alteradas das mesmas entradas, v3 × v2.
  - 13 com 0 px;
  - D2 No. 06 p1 com 3 px (abaixo da tolerância de 40 px adotada para o piscar do fundo).
* Envpsp v3 × v2: diferem exatamente nas 27 (D1) e 31 (D2) strings revisadas; todos os tokens são iguais.

## 3. ISOs de teste v3 (as v1 e v2 continuam em `build/iso_teste/`)

* `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v3.iso`, md5 **5b8b5a68931af3128071e5890fff0410**.
  - Base: entrega 1ea0b2ba.
  - envpsp sha256 c3d8395f….
  - EBOOT **47b3286a…** (= v2: mesma alteração localizada).
  - 26 outros arquivos iguais à base.
* `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v3.iso`, md5 **8a5781a0f6b7d84c563e5a7bb42b495c**.
  - Base: EXP 0f8c3adc.
  - envpsp sha256 0e70e7af….
  - 26 outros arquivos iguais à base.
* Provas: `T8_CORRECAO_COMPLETA_17DEZ/ISO_TESTE_D{1,2}_v3.json`. O envpsp oficial reproduz o da base byte a byte antes da troca.
* Gerador `scripts/t8_revisao_linguistica_17dez.py` (lê a v2 + `REVISOES_17DEZ.tsv`; só cópias) e construtor
  `T8_TSV_DIR=<esta pasta> scripts/t8_iso_teste_17dez.py 1|2 v3`.

## 4. Capturas (sessões em `testes/visuais/T8_17dez/`)

* **s25** (D1 v3) e **s26** (D2 v3): só as entradas alteradas, sw 1×, captura estável (todas estáveis).
  - Na s26, as capturas do No. 50 têm o prefixo `OBSOLETA_titulo_revertido_`: o título voltou ao da v2 e a ISO do D2 foi reconstruída.
  - **s27** recaptura o No. 50. O envpsp só difere no título 2753, então as demais capturas da s26 valem.
* ANTES: as capturas da v2 já existentes (s17/s18 no D1; s19/s14 no D2). Nenhuma página idêntica foi recapturada para evidência.
* **Folhas ANTES × DEPOIS** (`conferencia/PAR_*.png`, 57 pares, 2× sem interpolação, PNG sem perda). Documento completo:
  **`CONFERENCIA_CASOS_REVISADOS.md`**, com JP, EN, PT vigente, PT revisado, justificativa, medidas e o par de capturas de cada caso.

## 5. Verificações pendentes do pedido anterior — FEITAS

* **OpenGL 2× das 9 páginas de título longo** (s28, D1 v3, gravação; a config isolada foi trocada e restaurada com o sha256 conferido):
  - quadros em `gl2x_titulos_longos_D1/`;
  - folha `FOLHA_GL2x_9_paginas_titulos_longos_D1_v3.png`;
  - diferença média de 4,33 a 5,48 contra a sw 1× ampliada (mesmo desenho);
  - títulos em 2 linhas, nada sobre a figura nem o rodapé.
  - Até então só a D1 No. 05 tinha sido vista em GL com o EBOOT corrigido.
* **Barra do Record com as 5 palavras-chave**: `T8_CORRECAO_COMPLETA_17DEZ/barra_record_17dez/LEIA-ME.md`.
  - s23 (v2) × s24 (entrega): **0 px** nas 5 barras;
  - RAM restaurada e conferida;
  - os títulos longos não mudaram na v3.

## 6. Estado e próximo passo

* Cartão isolado igual a `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`; config sw 1×; nenhum PPSSPP aberto.
* **Aguardando o Mike:** conferência linguística e visual dos 58 casos. Os casos aprovados entram por cima da v2 protegida. Depois:
  encerramento do T-8 → G-9.

## Pacote de conferência (pedido `AG/PROMPT_MIKE_17DEZ_T8_ZIP_CONFERENCIA_V3.md`)

* `CONFERENCIA_MIKE_T8_v3_17dez.zip` (12,1 MiB; sha256 98dceed1b499aade…): 61 arquivos, conferidos por sha256 contra os originais.
  * `CONFERENCIA_CASOS_REVISADOS.md`.
  * `TEXTOS_COMPLETOS_58_ALTERACOES.md`: novo, gerado por `AG/scripts/t8_textos_completos_v3_17dez.py` só a partir das tabelas.
    Traz as 50 entradas inteiras em JP, EN, PT v2 e PT v3, com as 58 justificativas.
  * `REVISAO_LINGUISTICA_17DEZ.tsv`.
  * 57 pares PNG, guardados sem compressão.
  * `LEIA-ME_ZIP_CONFERENCIA.md`.
* Nenhuma alteração, nenhuma ISO e nenhum teste novo. A v2 (`T8_APROVADO_V2_17DEZ/`, sha256 8/8) e a v3 continuam intactas.
* T-8 aguarda a decisão do Mike sobre os casos revisados; G-9 não iniciado.
