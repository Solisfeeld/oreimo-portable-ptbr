# T-8 — refinamento final das Dicas (v4), 17/12/2026

Pedido: `AG/PROMPT_MIKE_17DEZ_T8_CONFERENCIA_V3_REFINAMENTO_14.md`. **17/12: v4 APROVADA DEFINITIVAMENTE; T-8 ENCERRADO** (`AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`;
referência protegida em `AG/T8_APROVADO_V4_17DEZ/`). Nada promovido.

## Decisão do Mike sobre a v3
* Diagramação visual satisfatória.
* **44 das 58 alterações da v3 APROVADAS**, incluindo os títulos "Sete Estrelas do Norte" e "O famoso armário". Lista em
  `APROVADAS_V3_44.tsv`; estão idênticas na v4.
* **14 casos para refinar:** D1 2533, 2598, 2613, 2657, 2687; D2 2592, 2598, 2603, 2610, 2611, 2614, 2645, 2700, 2719.

## O que foi feito
* `textos_v4.py`: os 14 textos novos, conferidos com o JP, mais as justificativas e as linhas escolhidas à mão.
* `AG/scripts/t8_refinamento_v4_17dez.py`: parte da v3 (`T8_REVISAO_LINGUISTICA_17DEZ/envpsp_D{1,2}_T8_v3.tsv`, só leitura) e troca
  só as 14 strings, no mesmo padrão aprovado (4×360 + 3×580 u).
  * A quebra é a mesma DP da v3 em 6 páginas e escolhida à mão em 8, para evitar "não caiu." sozinho, linha começando com travessão,
    "sem / essa", "estranhamente / inquieta" e "lista / de prioridades", ou para caber.
  * Saídas: `envpsp_D{1,2}_T8_v4.tsv`, que diferem da v3 só nessas linhas (conferido: D1 5, D2 9), e `REFINAMENTO_V4_17DEZ.tsv`.
* ISOs de teste pelo mesmo `t8_iso_teste_17dez.py` (`T8_TSV_DIR` + sufixo v4); registros em `T8_CORRECAO_COMPLETA_17DEZ/ISO_TESTE_D{1,2}_v4.json`:
  * `build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez_v4.iso`: md5 9fdcd9546292bf20a04660a844b5b873. EBOOT 47b3286a = o aprovado
    (v2/v3), sem alteração; envpsp 062ba984….
  * `build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez_v4.iso`: md5 01c879fa2bc40f6a347a9825dcaffec0; envpsp ea41a64c….
* Capturas reais em software 1×, só das entradas afetadas, todas estáveis: s29 (D1, 6 páginas) e s30 (D2, 14 páginas), em
  `testes/visuais/T8_17dez/`.
* `AG/scripts/t8_v4_medir_folhas_17dez.py` → `MEDIDAS_V4.tsv`, `REGRESSAO_PAGINAS_IGUAIS_V4.tsv` e `conferencia/` (14 pares v3 | v4).
  * **14/14 no padrão:** figura 0 px; rodapé 0 faixas e 0 px em y 244–253; x máx 293 (limite 294); última tinta y 237 (limite 243);
    título x máx 279; número de linhas igual ao gerado.
  * **Regressão (6 páginas não alteradas das mesmas entradas, v4 × v3):** 3 com 0 px; D2 No34 p1 1 px e p3 2 px (piscar do fundo);
    D1 No23 p2 95 px, todos em y 72–81, x 206–272 (os olhos da Kirino do fundo piscando). O texto é idêntico, e o envpsp 2599 é
    igual na v3 e na v4.
* Não repetidos, porque a v4 não os afeta:
  * barra do Record: as 5 palavras-chave são títulos, e nenhum título mudou;
  * OpenGL 2× dos títulos longos: nenhuma das 9 páginas mudou;
  * as outras 151 páginas.
* `CONFERENCIA_14_REFINAMENTOS.md` (`AG/scripts/t8_relatorio_v4_17dez.py`): JP, PT v3, PT v4, justificativa, medidas e par de cada caso.
* Pacote: `CONFERENCIA_MIKE_T8_v4_17dez.zip`.

## Preservado
* v2: `T8_APROVADO_V2_17DEZ/`, sha256 8/8.
* v3: tabelas, pacote e ISOs (D1 5b8b5a68, D2 8a5781a0).
* ISOs v1 e v2; entrega D1 1ea0b2ba; envpsp oficiais.
* Cartão = `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`; config do PPSSPP em sw 1×; nenhum PPSSPP aberto.
