# AG06 — Dicas da Lista O.R.E.: texto PT por cima do ícone 128 — DIAGNÓSTICO (06/12/2026)

**Estado:** CONFIRMADO nos dois discos (no jogo para o D2; por medida para o D1). O defeito foi **introduzido pela tradução**: o JP
respeita o ícone em todas as páginas; o EN invade em parte; o PT invade em todas. Proposta: requebrar as descrições PT. Ainda **não
aplicada**: mexe nos textos vigentes do envpsp e precisa de autorização; o D1 fica só registrado.

## 1. Evidências no jogo (software 1×)
- PT D2 (ISO 22NOV_ap, sessão s12): `evidencias_jogo/PT_D2_22NOV_ap_Dicas_No50_sw1x.png`. As linhas 1–4 do No. 50 ("Porque ela é
  podre.") passam por cima do ícone (até x≈400; o ícone começa em x≈296).
- JP D2 original (sessão `testes/visuais/etapaD_06dez/s19_d2JP_original_sw1x_AG06_dicas`, slot 04 do cartão isolado, ISO JP só leitura):
  `evidencias_jogo/JP_D2_original_Dicas_No01_05_07_48_49_50_sw1x.png`.
  - **Regra do original:** as linhas ao lado do ícone (1–4, até y≈165) são curtas e terminam antes de x≈295; as linhas de baixo
    (5–7) são longas, até x≈440.
  - Exemplos: No. 48, quatro linhas curtas e depois longas; No. 05, curtas ao lado do retrato e longas abaixo.
  - O No. 01 (はい) não tem descrição. A captura do No. 49 saiu vazia (tirada na transição); não é dado.

## 2. Medida em todos os textos (`../scripts/auditar_dicas_icone.py` → `AUDITORIA_dicas_icone_D1_D2.tsv`)
Régua: `construir.width` (a mesma do build). 1 unidade ≈ 0,656 px na tela das Dicas, calibrado na captura PT (a última linha mede 336 un.
= 218 px; as linhas 1 e 3, medidas por cima do ícone, dão 0,665 e 0,656). Limites: linhas 1–4 ≤ 360 un. (≈ x 293); linhas 5–7 ≤ 580 un.;
no máximo 7 linhas por página.

| | páginas | JP com linha 1–4 > 360 | EN | PT (linhas invasoras) | requebra simulada cabe em 7 linhas |
|---|---|---|---|---|---|
| D1 | 80 | **0** | 18 | **79** (238) | 79/80 |
| D2 | 77 | **0** | 3 | **77** (283) | 73/77 |

- O zero do JP nos dois discos confirma a regra medida na tela. A largura dos caracteres JP na régua (18 un.) é um pouco menor que a
  real (~19,7 un.); a conclusão não muda, porque as linhas JP 1–4 ficam todas bem abaixo do limite nas capturas.
- O PT atual usa quebras manuais longas (≈ 480–560 un. por linha), sem considerar o ícone.

## 3. Proposta (NÃO aplicada)
1. Requebrar o PT das descrições O.R.E. do D2 com o perfil do original: 4 linhas curtas (≤ 360 un.) e até 3 longas (≤ 580 un.), sem
   cortar conteúdo, seguindo as regras de quebra do projeto (sem preposição/artigo no fim, sem nome partido).
   - A coluna `simul_texto_NAO_REVISADO` do TSV traz uma quebra **gulosa automática**, que só demonstra a viabilidade. Ela tem quebras
     ruins (ex.: "…com a Sena. No" no fim da linha) e precisa de revisão linha a linha.
2. **5 páginas não cabem em 7 linhas** no perfil (D1 2533; D2 2610, 2611, 2614, 2700). Pedem reformulação fiel mais compacta, decidida
   caso a caso (nunca cortar informação).
3. D1: registrar apenas (entregue e intocado). As 79 páginas ficam para quando a reabertura do D1 for autorizada.
4. Integração: muda `traducao/disco2/sistema/envpsp.tsv`, entra no build pelo pipeline normal; validar no PPSSPP algumas páginas com
   ícone (ex.: No. 48, 49, 50) em software 1× e OpenGL 2×.

## 4. Decisão do Mike
- D-AG06: autorizar a requebra das descrições O.R.E. do D2 nesse perfil (e a reformulação das 4 páginas do D2 que não cabem).
