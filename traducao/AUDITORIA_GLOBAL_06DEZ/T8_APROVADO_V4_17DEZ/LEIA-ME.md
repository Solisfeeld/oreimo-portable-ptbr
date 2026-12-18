# T-8 (Dicas O.R.E.) — v4 APROVADA DEFINITIVAMENTE (17/12/2026)

Aprovação do Mike: `AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`. Escopo:
* diagramação e revisão linguística das **165 páginas** das Dicas dos dois discos (120 entradas; D1 151 strings, D2 134);
* as **58 alterações linguísticas** (44 da v3 + 14 refinadas na v4) sobre a v2;
* a alteração localizada do **EBOOT do D1** (títulos em 2 linhas).

**A v4 é a referência definitiva do T-8. Pasta somente leitura.** Não houve promoção: a entrega do D1 continua 1ea0b2ba, e os
`traducao/disco{1,2}/sistema/envpsp.tsv` oficiais não foram alterados.

## Conteúdo
| Arquivo | O que é | sha256 (início) |
|---|---|---|
| `envpsp_D1_T8_v4.tsv` / `envpsp_D2_T8_v4.tsv` | envpsp aprovados (= oficiais com só 91 / 80 linhas das Dicas trocadas) | 0c1cbb88… / d52168bd… |
| `envpsp_D1_T8_v4.dat` / `envpsp_D2_T8_v4.dat` | o envpsp.dat que eles geram (das ISOs de teste v4) | 062ba984… / ea41a64c… |
| `EBOOT_D1_PATCH_T8.json` | patch do EBOOT do D1: faixas 0x6bab8–0x6babc (jal 0x6b9f8 → 0x21b150) e 0x21b210–0x21b34c (código na área livre provada), bytes da entrega e aprovados; o resto do EBOOT é idêntico ao da entrega | EBOOT aprovado 47b3286a… |
| `ALTERACOES_LINGUISTICAS_58_APROVADAS.tsv` | JP, PT v2, PT aprovado, versão (v3/v4), justificativa | — |
| `DIAGRAMACAO_FINAL_V4.tsv` | as 285 strings: linhas do título, número de linhas, larguras (u), texto com as quebras; 165/165 páginas no padrão | — |
| `LAYOUT_DICAS.json` | números de layout do envpsp (iguais aos oficiais) e regras de diagramação | — |
| `TOKENS_DICAS.tsv` | os 285 tokens (disco, No., tipo, página) | — |
| `ISO_TESTE_D{1,2}_v4.json` | registros das ISOs de teste v4 (D1 md5 9fdcd954…, D2 01c879fa…) | — |
| `reproducao/` | scripts e entradas: `eboot_dicas_titulo.py` (235566b9…), `t8_dicas_layout_17dez.py`, `t8_iso_teste_17dez.py`, `t8_revisao_linguistica_17dez.py` + `REVISOES_17DEZ.tsv`, `t8_refinamento_v4_17dez.py` + `textos_v4.py`, `DIAGRAMACAO_DICAS_D1_D2.tsv`, `t8_integrar_build_17dez.py`, `teste_t8_dicas_aprovado.py` | — |
| `EVIDENCIAS.md` | índice das evidências (capturas, medidas, pacotes de conferência) | — |
| `SHA256SUMS.txt` | hashes de tudo desta pasta | — |

## Diagramação aprovada
* Título: x 55, y 42, escala 0,82, limite x ≤ 292.
* Descrição: x 56, y 80, escala 0,7, 24 px por linha.
* Título longo (D1 No. 06, 08, 18, 46, 64): 2 linhas (U+000A), passo 28 px; a descrição começa em y 108 (patch do EBOOT).
* Figura em 296,40, com 128×128.
* Limites por linha: título de 1 linha → 4×360 + 3×580 u; título de 2 linhas → 3×360 + 3×580.
* Quebras naturais, sem nada sobre a figura nem no rodapé (y ≥ 244). Tudo medido em capturas reais.

## Procedimento de integração ao build consolidado (NÃO executado; só no build definitivo, com autorização do Mike)
1. `python3 AG/scripts/t8_integrar_build_17dez.py` (só verifica): tem de mostrar D1 151/91 e D2 134/80 e "demais linhas intocadas".
   Se o oficial mudou depois de 17/12, o script troca só o pt dos 285 tokens e mantém o resto; o JP de cada token tem de bater.
2. `python3 AG/scripts/t8_integrar_build_17dez.py --aplicar`: backup dos oficiais em `PF/_HISTORICO/` e troca token a token.
   Sobre os oficiais de 17/12, o resultado é byte a byte igual aos TSVs aprovados (conferido em memória em 17/12).
3. Build normal: o envpsp.dat sai do `envpsp.construir`. Sobre a mesma base, tem de dar o sha256 desta pasta.
4. **D1:** aplicar `ferramentas/eboot_dicas_titulo.aplicar()` ao EBOOT do build. O `construir.py` ainda NÃO chama esse patch, e a A3
   também não; o caminho já usado é o de `t8_iso_teste_17dez.py`. A função recusa um EBOOT que não seja o esperado.
5. **Regressão obrigatória** em cada ISO consolidada: `python3 testes/teste_t8_dicas_aprovado.py 1 <ISO_D1>` e `… 2 <ISO_D2>`, com
   resultado OK.
   * O teste confere as 285 strings, os números da lista O.R.E., o bloco de layout e, no D1, os bytes do patch do EBOOT.
   * Validado em 17/12: v4 OK nos dois discos. Detecta as 5 strings (D1) e 9 (D2) da v3, as 91 strings e os 2 trechos do EBOOT ausentes
     na entrega, e as 80 strings na EXP do D2.
6. Conferência no PPSSPP da ISO de teste consolidada, por amostra: uma página de título longo do D1 e uma página revisada de cada disco.
