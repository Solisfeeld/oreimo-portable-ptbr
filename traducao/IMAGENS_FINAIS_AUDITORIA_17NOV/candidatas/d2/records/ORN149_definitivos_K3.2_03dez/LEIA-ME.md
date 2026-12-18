# ORN149 PODRE — consolidação da matriz K3.2 (03/12) — matriz APROVADA; derivados CANDIDATOS; NADA FORMALIZADO

**Estado.**
- **Ícone:** a K3.2 foi aprovada definitivamente pelo Mike em 03/12 como **nova matriz artística do ORN149**, no lugar da J. O trabalho
  artístico do ícone está encerrado. O ícone é cópia byte a byte da matriz.
- **Pequeno 64×48 e cut-in 128×128:** derivados da K3.2 pelos métodos aprovados. São CANDIDATOS e aguardam aprovação do Mike; **nenhuma
  aprovação deles está registrada.**
- **Manifesto vigente:** continua o **22NOV_ao**, com os três formatos da **J** (`../ORN149_definitivos_J_03dez/`, formalizada). A substituição
  está só **preparada** (`PREPARACAO_FORMALIZACAO.md`): não foi criado manifesto, a A3 não mudou e nenhuma ISO ou build foi tocada.
- **PPSSPP:** não testado.
- **Consolidações anteriores intocadas:** `../ORN149_definitivos_03dez/`, `_anexo24_03dez/`, `_F1_03dez/` e `_J_03dez/`.

| Arquivo | Estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` (128×128) | **APROVADO** (matriz K3.2) | ae50a9f4b3f64eec209e90f551aece8071e36e3e94ac8302ad217d1a46a54855 | 176641e30ca0b90020081c66e1f058a6 |
| `ORN149_main.png` (64×48) | candidato | bf7ecc83a6b0edc63c99699390757924f5ca18e198f3d8d8627034a3b3d4c569 | 71e91f1be0a15ea99d7200ae58eaf67c |
| `CUT_ORN149.png` (128×128, A) | candidato, candidata principal | f798e840d0806292af8fadac3748cd55d0068cfc431c7b9406a32e2a02aee742 | 29c72474e295865b95267acf7e00f0ab |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental documentada | a28a45fef08041cf1a06a2f8ccec869d4f22a5260efdb60e195ee97f932c12cd | cdc4d561fa67b0afebf5ecc9699a5edf |

- O pequeno e o cut-in A são **idênticos pixel a pixel** às simulações da K3.2 que o Mike viu.
- Auditoria técnica: `conferencia_tecnica.json`, `resumo_ok = true`.
- Hashes de todos os arquivos em `SHA256SUMS` e `MD5SUMS`.

| Arquivo / pasta | Conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | arquivos; auditoria; medidas definitivas da K3.2; pequeno; cut-in e os 6 px (A × B); correção da métrica; perfil do pequeno; canais; folhas; evolução J → K1/K2/K3 → K3.1 → K3.1.1 → K3.2; limitações |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos reutilizáveis §1–§4 (iguais aos da J) e **§5 novo**: preenchimento do miolo, canais pela régua da referência, métrica de vãos lida corretamente e pelo perfil, sequência de derivados. Sem aplicação retroativa |
| `PREPARACAO_FORMALIZACAO.md` | **plano, NÃO EXECUTADO**: troca só das linhas 482, 550 e 551 do 22NOV_ao por um manifesto novo (22NOV_ap), sem linha nova; A3; contagens esperadas (32/32, 5 regressões, 3/0/4, 232/5/371); VALIDACAO_TECNICA; documentos |
| `PROCEDIMENTO_PPSSPP_ORN149.md` | ponto do jogo (`_GSEN_0011A`, blocos 143/144/172), ISO a gerar e o que conferir. NÃO REALIZADO |
| `conferencia_tecnica.json` | saída de `scripts/conferir_ORN149_definitivos_K3_2_03dez.py` |
| `preparacao_formalizacao/prevalidacao_tecnica.json` | as métricas do `VALIDACAO_TECNICA.tsv`, só leitura, para a K3.2 e a J (nada gravado na tabela) |
| `medidas.json` | matriz K3.2 (letras, hierarquia, vãos, contraformas, proximidade, miolo, canais, defeitos), perfis do pequeno, derivados, os 6 px |
| `camadas/` | camada do Pegou e Pegou isolado A/B; máscaras 8× da K3.2, K3.1.1, K3.1, K1, K2, K3, J, I, H e F1; PNGs nativos K1, K2, K3, K3.1, K3.1.1 e K3.2 antes dos canais; mapas de px alterados; simulações K3.2; pequeno base e linear (descartado) |
| `mapas/` | diferenças: ícone K3.2 × J, pequeno K3.2 × J, refino × base, cut A × J, B × A |
| `parametros/` | `parametros_composicao_K3.2.json` (cadeia, spec, colocação, render, canais, pequeno, cut-in, B); medidas da matriz, dos derivados e das rodadas K, K3.1 e K3.2; perfis da conferência; `J/` (parâmetros da consolidação J, que incluem F1 e anexo 24) |
| `folhas/` | `K3.2_deriv_1`–`_11` (derivados) e as folhas das rodadas K, K3.1, K3.2 e da conferência. As da J ficam em `../ORN149_definitivos_J_03dez/folhas/` |
| `scripts/` | 90 arquivos: fecho dos imports das cadeias K3.2, J, F1 e anexo 24, scripts da formalização da J (só referência) e `REFERENCIA_ferramentas_disco2_imagens.py` |
| `referencias/` | jp, en e mike (as da J), mais o retoque do Mike da rodada K (`ORN149_retoque_K_Mike_03dez.png`) e o retoque alinhado |
| `historico/` | `ORN149_candidatas_K_03dez_e_consolidacao_J.tar` e `INDICE_HISTORICO.tsv` (detalhe abaixo) |

**Conteúdo do tar em `historico/`:**
- as 6 pastas criadas depois da consolidação J:
  - `podre_lettering_K_03dez_v1_rascunho`, `podre_lettering_K_03dez`, `podre_lettering_K3.1_03dez`;
  - `podre_lettering_K3.2_03dez`, `podre_lettering_K3.2_conferencia_03dez`, `podre_derivados_K3.2_03dez`;
- a consolidação J inteira, menos o tar dela (33 MB; fica no lugar e já contém as anteriores);
- as 5 saídas intermediárias **descartadas** das rodadas K3.1/K3.2, em `_descartados_scratchpad_03dez/`:
  - K3.1 v0: miolo das letras errado (estouro de uint8);
  - K3.1 v1: texto da métrica errado;
  - K3.2 v0: alvo O–D 1,85 fechava o pequeno;
  - K3.2 v1: reclassificação sem o alfa novo;
  - K3.2 v2: 4-conexidade cortava o fio do vórtice.

`INDICE_HISTORICO.tsv` traz o caminho, o sha256 e a situação de cada arquivo. Os originais ficam no lugar.

**Folhas dos derivados:**

| Folha | Conteúdo |
|---|---|
| `K3.2_deriv_1` | JP × EN × J × K3.2: ícone, pequeno e cut-in a 1× (4 fundos) e 3× |
| `K3.2_deriv_2` / `_3` | ícone / cut-in a 6× nos 4 fundos |
| `K3.2_deriv_4` | pequeno: J × base × linear (descartado) × K3.2; letras 12×/24×; mapas |
| `K3.2_deriv_5` | cut aprovado × J × A × B; Pegou; mapas |
| `K3.2_deriv_6a` / `_6b` | Pegou isolado A/B; os 6 px de sombra a 24× |
| `K3.2_deriv_7` | detalhes JP × EN × J × K3.2 |
| `K3.2_deriv_8` | derivados J × K3.2 lado a lado + mapas de diferença |
| `K3.2_deriv_9` | espaçamento (pares 24×), ocupação do miolo, canais vermelhos (5 correções; ícone e cut-in) |
| `K3.2_deriv_10` | pequeno J × K3.2 |
| `K3.2_deriv_11` | tabela técnica definitiva |

**Reprodução**, com `build/venv/bin/python` a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_derivados_K3_2_03dez.py`
2. `folha_podre_derivados_K3_2_03dez.py`
3. `consolidar_ORN149_K3_2_03dez.py`
4. `conferir_ORN149_definitivos_K3_2_03dez.py`
5. `prevalidacao_ORN149_K3_2_03dez.py`
6. `consolidar_ORN149_K3_2_03dez.py --somas`

Nenhum deles sobrescreve pastas ou arquivos existentes. A matriz vem de `podre_lettering_K3_2_03dez.py`, também reproduzível; ele exige a
pasta de saída ausente.
