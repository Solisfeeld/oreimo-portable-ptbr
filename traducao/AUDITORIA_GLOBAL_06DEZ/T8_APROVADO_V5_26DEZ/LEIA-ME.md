# T-8 (Dicas O.R.E.) — v5, reticências de 18 Dicas do D1 (aprovada pelo Mike em 26/12/2026)

**A v5 é a referência vigente do T-8.** É a v4 (`AG/T8_APROVADO_V4_17DEZ/`, intacta, histórico) com uma única diferença: em 18 Dicas do
D1, `......` no meio ou no fim da frase virou `...` (26 trocas), pela norma R-A do `GLOSSARIO.md`. Nenhuma palavra e nenhuma quebra de linha
mudou. Pasta somente leitura.

Tokens: 2538, 2566, 2592, 2599, 2602, 2613, 2616, 2620, 2639, 2654, 2660, 2669, 2710, 2717, 2721, 2724, 2727 e 2730.

Mantidos por estarem na norma: `......` que abre o 2727; `............` que abre o 2724; `............` do 2610 (o JP também usa a pausa dupla).
As Dicas do D2 não mudaram.

| Arquivo | O que é | sha256 (início) |
|---|---|---|
| `RETICENCIAS_18_APROVADAS.tsv` | JP, PT v4 e PT v5 de cada token | — |
| `envpsp_D1_T8_v5.tsv` / `.dat` | textos aprovados do D1 e o envpsp.dat de referência | 12c24cd0… / 6b1fa243… |
| `envpsp_D2_T8_v5.tsv` / `.dat` | cópias idênticas dos arquivos da v4 | d52168bd… / ea41a64c… |
| `DIAGRAMACAO_FINAL_V5.tsv` | 285 strings com as quebras; larguras novas nas 18 linhas alteradas, todas menores e no limite | 35d8e2fa… |
| `EBOOT_D1_PATCH_T8.json`, `LAYOUT_DICAS.json`, `TOKENS_DICAS.tsv` | cópias idênticas às da v4 | 2779f1ca… / 045ac124… / 980ed719… |
| `reproducao/t8_reticencias_v5_26dez.py` | refaz a v5 a partir da v4 e confere (sem argumento, não grava nada) | — |
| `SHA256SUMS.txt` | hashes desta pasta | — |

As 58 alterações linguísticas, as evidências e as capturas aprovadas continuam na v4. As capturas dessas 18 páginas mostram a pontuação antiga.

## Integração (etapa local, com autorização do Mike)
O procedimento é o do `LEIA-ME.md` da v4. `AG/scripts/t8_integrar_build_17dez.py` e `testes/teste_t8_dicas_aprovado.py` já leem esta pasta:
1. `t8_integrar_build_17dez.py` (só verifica): D1 151/91 e D2 134/80. Depois, `--aplicar`. Os `envpsp.tsv` oficiais não mudaram na v5.
2. No D1, aplicar também o patch do EBOOT (`ferramentas/eboot_dicas_titulo.aplicar()`).
3. `python3 testes/teste_t8_dicas_aprovado.py 1 <ISO_D1>` e `… 2 <ISO_D2>` com resultado OK. O sha256 do `envpsp.dat` do build não será o desta
   pasta, porque os rodapés e os itens T-2 a T-4 mudaram depois; quem decide é o teste.
4. PPSSPP: ver por amostra algumas das 18 páginas.
