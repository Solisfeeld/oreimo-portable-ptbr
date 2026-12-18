# AG06 / E4 — revisão sistemática das Dicas O.R.E. (D1 80 páginas, D2 77) — PROPOSTA (06/12/2026)

Escrito para: Mike, para conferir e decidir. **Nada vigente foi alterado.** Os envpsp oficiais continuam os mesmos. As cópias
`envpsp_D{1,2}_PROPOSTA.tsv` servem só para um ensaio de build futuro, que depende de autorização. A base do D2 é o envpsp oficial
**depois** da importação A6 de 06/12, que trouxe a alteração editorial F13 da página 2619.

## 1. Regra seguida (medida no JP, `../LEIA-ME.md`)

* **Perfil do ícone:** linhas 1–4 com no máximo 360 unidades (terminam antes do ícone, x≈293); linhas 5–7 com no máximo 580; no
  máximo 7 linhas.
* **Régua:** `construir.width`.
* **Mínimo de intervenção:**
  * uma página que já respeitava o perfil fica com a quebra original (D1 2526);
  * nas outras, muda só a posição das quebras;
  * o texto muda apenas nas 5 páginas que não cabiam e em 9 páginas em que a quebra ruim era inevitável.
* **Qualidade da quebra:** mesmas regras do `quebra.py`, com proibição mais forte (custo 150). Nenhuma linha termina em
  preposição, artigo ou pronome solto, nenhum nome composto é partido e não há linha minguada.
* **Resultado:** 157 páginas dentro do perfil e 0 finais fracos (conferência no fim de `../../scripts/e4_revisao_dicas.py`).

| disco | páginas | invadiam o ícone | só requebra | requebra + ajuste de redação | reformulação compacta | sem alteração |
|---|---|---|---|---|---|---|
| D1 | 80 | 79 | 77 | 1 (2587) | 1 (2533) | 1 (2526) |
| D2 | 77 | 77 | 66 | 7 (2599, 2618, 2678, 2743, 2747, 2748, 2761) | 4 (2610, 2611, 2614, 2700) | 0 |

## 2. Arquivos

* **`REVISAO_DICAS_D1_D2.tsv`:** a tabela completa, uma linha por página. Colunas:
  * JP, EN;
  * PT anterior e PT revisado (o `_` marca a quebra);
  * número de linhas antes e depois;
  * largura máxima das linhas 1–4 e das linhas 5–7, antes e depois;
  * larguras de cada linha;
  * se as palavras são as mesmas;
  * motivo (inclui a justificativa pelo JP das mudanças de redação);
  * estado.
* **`envpsp_D1_PROPOSTA.tsv` / `envpsp_D2_PROPOSTA.tsv`:** cópias do envpsp oficial com só o campo `pt` das páginas O.R.E.
  trocado.
  * Diferem do oficial em 79 (D1) e 77 (D2) linhas.
  * As outras linhas são byte a byte iguais (round-trip de CSV conferido linha a linha).
* **`simulacao/` — SIMULAÇÃO, não é captura do PPSSPP:**
  * **Fonte:** glifos da PGF aprovada.
  * **Escala, x0 e entrelinha:** calibrados contra a captura PT real do No. 50. Valores: escala 0,68, x0 55, base da 1ª linha y 92,
    entrelinha 24; título com escala 0,81 e base y 56.
  * **`SIM_controle_captura_x_simulacao.png`:** captura real × simulação do mesmo texto. Valida o simulador: as linhas caem nos mesmos
    pixels.
  * **`SIM_icones_reais_antes_depois.png`:** No. 05/07/48/50 do D2 com o ícone real recortado da captura JP. O ícone do No. 50 é o JP
    「腐」, porque na captura PT o "PoDRE" está coberto pelo texto antigo. A seta vermelha à direita do No. 48 também vem da captura JP.
  * **`SIM_texto_alterado_antes_depois_{1,2}.png`:** as 13 páginas com redação alterada, vigente × proposta. O tracejado marca a região
    do ícone (x 296–440, y 40–170).
  * **`SIM_D{1,2}_folha_{1..4}.png`:** todas as páginas revisadas. O D1 usa o fundo do D2, porque não há captura das Dicas do D1.

## 3. As 13 mudanças de redação (5 reformulações + 8 ajustes; a quebra manual da D1 2523 não muda o texto) (justificativa completa no TSV e em `COMPACTAR`/`AJUSTES` do script)

**Reformulações (não cabiam em 7 linhas):**
* **D1 2533:** 野外学習 → "excursão de estudos".
* **D2 2610:** 最近付き合い始めた → "namorada há pouco tempo"; recupera ひと夏の思い出, "lembrança de verão", antes omitida.
* **D2 2611:** 晴れて大学生 → "enfim universitários"; 少なからず焦り → "bem aflito"; お互いの気持ち → "cada um confirmou o que sente pelo
  outro".
* **D2 2614:** キモいとか言うな → nada de "nojento"; 秋からは受験シーズン真っ只中 → "no outono, em pleno vestibular".
* **D2 2700:** わざわざ手動で → "se dá ao trabalho de carimbar à mão"; tira a repetição "os carimbos... carimbar".

**Ajustes para evitar quebra ruim:**
* **D1 2587:** "carregado de lembrancinhas".
  * Há uma alternativa sem mudar o texto, anotada no TSV.
* **D2 2599:** "lutei para que o nosso namoro fosse aceito".
* **D2 2618:** 一生懸命な → "esforçada".
* **D2 2678:**
  * "comandada pela Saori";
  * 俺とこいつらとの関係 → "a relação entre mim e essa turma", mais literal;
  * "a relação com a minha irmã".
* **D2 2743:** dois "eu" redundantes omitidos.
* **D2 2747:** "espalhou na escola inteira".
* **D2 2748:** "ficaram convencidos de verdade".
* **D2 2761:** 圧倒される → "fica até atordoado".

**Quebra manual (texto igual):**
* **D1 2523:** evita "de" no fim da linha 2.
  * Em troca, parte "autógrafos | dos dubladores" dentro das aspas, como o próprio JP parte 『…』.

## 4. Achado secundário: títulos longos do D1 (não corrigido; D1 só registrado)

* **Medida:** largura dos títulos com a escala do título calibrada (0,81).
* **D1:** 6 títulos passam da borda do ícone (x 293) na linha do título (y≈45–58):
  * 2536 "Um dos lugares aonde Manami quer ir na viagem escolar." (até x≈458), cujo JP também é longo;
  * 2542, 2578, 2593, 2670 e 2728 (até x≈296–370).
* **D2:** nenhum.
* **Risco:** só há conflito quando o ícone da página começa acima de y≈58, o que varia por ícone. É **risco potencial**, a conferir no
  jogo quando o D1 for reaberto.

## 5. Estado e próximo passo

* **Estado:** PROPOSTA, aguardando o Mike. Nenhuma aprovação foi registrada.
* **Decisão D-AG06:** aprovar ou ajustar a requebra e as 13 mudanças de redação.
  * D2: integrar no envpsp oficial, trocando o arquivo pelo `envpsp_D2_PROPOSTA.tsv`, conferido.
  * D1: só quando o D1 for reaberto.
* **Teste no jogo:** depende de uma ISO de teste, que exige autorização. Conferir No. 48/49/50 e 2 páginas reformuladas em software 1×
  e OpenGL 2×.
