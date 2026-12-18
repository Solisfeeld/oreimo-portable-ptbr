# T-8 — arquivos APROVADOS (v2), protegidos para a construção consolidada final

Pedido: `AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_V2_ENCERRAMENTO.md` (17/12/2026): "Aprovo visualmente a diagramação das Dicas dos dois discos
e as cinco redações apresentadas na versão v2. Preserve integralmente esse resultado […] Registre e proteja os arquivos aprovados para a
construção consolidada final".

**Estado:** aprovação VISUAL da v2 (diagramação das 165 páginas, os 5 títulos longos em 2 linhas, as 5 redações, escalas, espaçamentos,
quebras, figuras e a alteração localizada do EBOOT do D1). O T-8 continua **PENDENTE**: o pedido seguinte
(`AG/PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md`) pediu uma revisão linguística das 165 páginas antes do encerramento. A revisão
gerou a candidata **v3** (`AG/T8_REVISAO_LINGUISTICA_17DEZ/`), que só troca texto em 56 páginas e 2 títulos, dentro do mesmo padrão
visual. Esta pasta é a base aprovada que não pode se perder: se a v3 for aprovada, ela substitui só as strings revisadas; se não for,
vale esta.

## Conteúdo (cópias somente leitura; sha256 em `SHA256SUMS.txt`)

| Arquivo | O que é |
|---|---|
| `envpsp_D1_T8.tsv`, `envpsp_D2_T8.tsv` | envpsp completos da v2 (cópias dos oficiais com só as páginas/títulos das Dicas trocados) |
| `DIAGRAMACAO_DICAS_D1_D2.tsv` | as 165 páginas: texto vigente × v2, larguras, linhas, origem |
| `eboot_dicas_titulo.py` | patch localizado do EBOOT do D1 (0x6b9f8 → código em 0x21b150, área provada); cópia de `ferramentas/` |
| `t8_dicas_layout_17dez.py` | gerador da v2 (padrão de diagramação aprovado + `REDACAO_17DEZ`) |
| `t8_iso_teste_17dez.py` | construtor das ISOs de teste (base + envpsp T8 + EBOOT no D1) |
| `ISO_TESTE_D1_v2.json`, `ISO_TESTE_D2_v2.json` | prova das ISOs v2: D1 md5 b676d4c6 (envpsp sha256 1fb93694…, EBOOT 47b3286a…), D2 md5 0c2d0a56 |

As ISOs v2 ficam em `build/iso_teste/` (reprodutíveis por estes arquivos; não apagar até a promoção).

## Procedimento de promoção (só com autorização do Mike; NÃO feito)

1. Backup dos `traducao/disco{1,2}/sistema/envpsp.tsv` oficiais em `PF/_HISTORICO/`.
2. Copiar o envpsp aprovado (v2, ou v3 se aprovada) sobre o oficial e conferir que o `envpsp.construir` gera o mesmo envpsp.dat da ISO
   de teste (sha256 no JSON).
3. D1: ligar `eboot_dicas_titulo.aplicar` ao build do D1 (hoje NÃO está ligado ao `construir.py`) e conferir o EBOOT = 47b3286a….
4. Regressões: `teste_roundtrip_disco1.py`, `verificar_recursos_finais.py`, área segura, e as medidas das Dicas.
5. ISOs consolidadas (22NOV_aq) e conferência no PPSSPP.
