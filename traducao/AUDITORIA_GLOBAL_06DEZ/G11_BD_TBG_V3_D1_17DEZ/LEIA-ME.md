# G-11 (resto): fundo do quebra-blocos `bd_tbg` V3 no D1 — CANDIDATA para conferência (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_G11_BD_TBG_V3_G12_TRES_BOTOES.md`. **Estado (17/12): APROVADA pelo Mike, exatamente como apresentada** (`AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_BD_TBG_D1.md`); cópia protegida e procedimento de integração em `AG/G11_BD_TBG_V3_D1_APROVADO_17DEZ/`. G-11 ENCERRADO.
Nada foi aprovado, integrado ao manifesto ou promovido, e nenhuma ISO foi construída.
A ordem do nome do minijogo já aprovada (et_icon/et_icon2 do D2, 15/12: QUEBRA-BLOCOS / TROCA-ROUPA) não foi reaberta. O subtítulo segue
essa ordem ("quebra-blocos troca-roupa"), que é o mesmo texto da V3 do D2.

## 1. O que foi constatado

| Textura `image_block/title/bd_tbg.gim` (512×272, P8) | md5 do GIM | Observação |
|---|---|---|
| D1 JP | 89fd7660… | logotipo **verde** (núcleo 90,213,0), 197 cores |
| D1 EN | 89fd7660… | **idêntica ao JP**: o EN não traduziu esta tela |
| D2 JP = D2 EN | 39796303… | logotipo **rosa** (núcleo 255,100,169), 134 cores |
| D1 PT vigente (entrega 1ea0b2ba) | d6f1b450… | subtítulo antigo (M PLUS Rounded, mais fino, ■ menor e deslocado, restos do romaji) **e o logotipo inteiro reduzido a 21 cores** (124.560 px fora da faixa diferem do JP, 1.492 deles em mais de 8 níveis) |

- O desenho do D1 é o mesmo do D2: a máscara de tinta coincide em 99,84 % dos pixels, e só 33 px diferem na faixa, por antisserrilhado. **A cor é
  outra:** verde no D1, rosa no D2.
- Por isso a V3 aprovada do D2 (`IF/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png`, manifesto 22NOV_ap l.352) **não pode ser copiada para
  o D1**: ela trocaria o logotipo verde pelo rosa.

## 2. Como a candidata do D1 foi feita (mesmo método da V3 aprovada)

Script: `AG/scripts/g11_bd_tbg_v3_d1_17dez.py`. Ele reaproveita sem alteração o `texto()`, a faixa e o ■ de `IF/scripts/bd_tbg_subtitulo_01dez.py`
e repete as etapas V1 → V2 → V3 (75 % V1 + 25 % V2).

- **A única generalização é a cor:** o núcleo e o canal de cobertura vêm do ■ do próprio JP. No D2 o resultado são as constantes originais:
  255,100,169, canal G, ÷155.
- **Prova:** aplicado ao JP do D2, o script reproduz **pixel a pixel** a V3 aprovada (830 px alterados, 240 cores).
- **D1:**
  - núcleo 90,213,0; canal B ÷255;
  - mesma fonte (Jost 10,75 px, peso 525), mesma entreletra, mesma linha de base e mesmo início (x 229,5);
  - limpeza da faixa (linhas 94–106, colunas 216–353) e ■ do JP mantido.
- **Etapa a mais, exigida pelo formato:**
  - O GIM é P8 (máx. 256 cores). A mistura criaria 237 cores novas, num total de 434.
  - Cada cor nova foi trocada pela cor opaca não branca mais próxima da **paleta do próprio JP**: erro máx. 2 níveis por canal (média 1,0),
    em 528 px.
  - Resultado: 197 cores, todas da paleta do JP. Nenhum pixel de texto virou branco.
  - No D2 essa etapa não ocorre.
- **Resultado:**
  - `candidata/D1_bd_tbg_subtitulo_v3_17dez.png`: md5 cb770a9c069169036824d79b209e9901, sha256 bae08679…; somente leitura.
  - 826 px alterados em relação ao JP, **0 fora da faixa**: o logotipo, o ■ e o fundo são o JP do D1 pixel a pixel.
  - V1 e V2 intermediárias e `medidas_D1_v3_17dez.json` também ficam em `candidata/`.

## 3. Folhas para conferência (PNG sem perda; ampliação por vizinho mais próximo)

| Folha | Conteúdo |
|---|---|
| `folhas/G11_D1_bd_tbg_1x.png` | JP, EN, PT vigente e PT candidata V3 em 1:1, textura inteira (xadrez = transparente, x 480–511) |
| `folhas/G11_D1_bd_tbg_ampliada_4x.png` | logotipo + subtítulo, 4× |
| `folhas/G11_D1_bd_tbg_subtitulo_8x.png` | linha do subtítulo, 8×, mais a V3 aprovada do D2 como referência |
| `folhas/G11_D1_bd_tbg_detalhe_16x.png` | ■ e início do subtítulo, 16× (antisserrilhado e cores) |

Fontes: `texturas/` (extraídas por `AG/scripts/g11_bd_tbg_extrair_17dez.py` das RES.DAT JP/EN extraídas e da ISO de entrega, que só foi
lida; `extracao.json`). Folhas: `AG/scripts/g11_bd_tbg_folhas_17dez.py`.

## 4. Limites e próximos passos (só com aprovação)

- **Não verificável no PPSSPP do D1:** o minijogo não está disponível no D1 (nem no JP original), e o Mike proibiu o desbloqueio artificial.
  A conferência é por textura.
- **O D1 não tem linha de `bd_tbg` no manifesto 22NOV_ap.** Hoje a entrega usa a saída do construtor (`ferramentas/imagens_texto.py`, `bd_tbg.gim`).
  Se a candidata for aprovada, vira uma linha nova do D1 no 22NOV_aq (reserva) e só entra num build futuro do D1. A entrega atual não muda.
- O registro anterior ("subtítulo do bd_tbg antigo", `INDICE_PENDENCIAS_01DEZ.md` §2.4) continua válido até a decisão.
