# T-1 — `_JDAI_0001A` @168/@169 (D2) — APROVADO (alternativa D) e ENCERRADO (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md` (texto integral). Apresentação: `AG/T1_JDAI_0001A_169_17DEZ/LEIA-ME.md`.

| Bloco | Quem | JP | PT anterior | PT aprovado |
|---|---|---|---|---|
| @168 | Kuroneko | そして何より難しいのは、この戦いは知られてはならないということ | E o mais difícil de tudo é que ninguém pode saber desta guerra. | E o mais difícil de tudo é que esta guerra＿não pode ser revelada. |
| @169 | Daisuke | 誰に？ | Ninguém quem? | A quem? |
| @171 | Kuroneko | 我知らず…馬鹿な人物に、よ | sem alteração (intacta) | — |

- **Na caixa:** "E o mais difícil de tudo é que esta guerra / não pode ser revelada." O ＿ força a quebra, e "não pode ser revelada"
  fica inteiro. "A quem?" ocupa 1 linha.
- **Aplicado** no arquivo oficial `traducao/disco2/cenas/_JDAI_0001A.txt`, com ST ok e NT de aprovação nas 2 unidades:
  - sha256 antes: 3def71914a742848e2b02fdf190f5763f698fba9092d2625f2677f9c8fe46658;
  - sha256 depois: ce76d9f1e20ecb6d0198c42682bc5f572be20b451585a327300926c34de28cff;
  - backup: `PF/_HISTORICO/T1_JDAI_0001A_17DEZ/_JDAI_0001A.txt`.
- **Preservação da cena** (OBJ montado em memória com o construtor oficial, base JP do D2; `RESULTADO_T1_APLICACAO.json`):
  - 267 blocos antes e depois, todos com o mesmo tipo;
  - **só os blocos de texto 168 e 169 mudam**; os outros 265 (vozes, comandos, saltos, @171) são byte a byte iguais;
  - nenhuma caixa extra; nenhum texto em JP de reserva;
  - OBJ sha256 574ed406… → b29f75b2….
- **Registro de aprovação humana:** `traducao/disco2/APROVACOES_EDITORIAIS_D2.tsv`, criado em 17/12; é o primeiro registro do D2.
- **Regressão:**
  - `testes/teste_estado_d2_pos_A6.py` recebeu o elo EDIT (backup do teste em `PF/_HISTORICO/teste_estado_d2_pos_A6_antes_T1_17dez.py`).
  - **TUDO OK**: a cadeia S0 → … → AG19 → EDIT → atual confere, o estado bate unidade a unidade, e os OBJs × 22NOV_ap têm 5 cenas com
    diferença, todas registradas.
  - Os 14 negativos são detectados, inclusive a reversão do T-1.
- **Build consolidado:** a alteração está no arquivo de cena oficial e entra automaticamente no próximo build do D2
  (`construir.py --base-jp`). Depois do build:
  - rodar `testes/teste_estado_d2_pos_A6.py`;
  - extrair o OBJ do `_JDAI_0001A` da ISO e conferir os blocos 168/169.
- **PPSSPP:** fica para o teste consolidado (Extras → Cenários extras → Kuroneko; @168–@171; texto em 2 linhas e voz do Daisuke).
- Nenhuma ISO foi construída.

Conteúdo: `_JDAI_0001A_APROVADO_T1.txt` (cópia do arquivo de cena aprovado), `APROVACOES_EDITORIAIS_D2_T1_17dez.tsv`,
`RESULTADO_T1_APLICACAO.json`, `t1_aplicar_17dez.py`, `SHA256SUMS.txt`.
