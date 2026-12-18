# G-11 — conferência tipográfica localizada do subtítulo do `bd_tbg` (D1 e D2) e candidatas V4 (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_G11_CONFERENCIA_TIPOGRAFICA_BD_TBG.md`.
**Estado (17/12): V4 dos dois discos APROVADAS DEFINITIVAMENTE pelo Mike** (`AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_V4_G13_ALTERNATIVAS.md`); cópias protegidas e procedimento em `AG/G11_BD_TBG_V4_APROVADO_17DEZ/`. G-11 ENCERRADO. As V4 são candidatas. Nada foi aprovado ou integrado ao manifesto, e
nenhuma ISO foi construída. As V3 foram preservadas: a do D2 (manifesto 22NOV_ap l.352) e a do D1 (`G11_BD_TBG_V3_D1_APROVADO_17DEZ/`), sem alteração.
Escopo: só o `bd_tbg` dos dois discos; nenhuma outra fonte ou recurso foi tocado.

## 1. A diferença observada no "a" é real, e a V3 rosa do D2 tem a mesma diferença

- O romaji JP ("■kise kae block kuzushi") usa o **"a" de um andar**: bojo redondo com haste à direita, como no Futura.
- A V3, nos dois discos, usa o **"a" padrão da Jost, de dois andares**: arco em cima e bojo embaixo. São as 3 ocorrências de "quebra",
  "troca" e "roupa".
- A Jost tem o "a" de um andar como alternativa própria (recurso OpenType `ss01` → `a.alt`), com o mesmo desenho do "q".

Medidas (`analise_letras.json`, `ajuste_letras_D{1,2}.json`; cobertura da tinta comparada com a do JP, letra a letra, com posição ótima):

| Letra do JP | Erro com a Jost (D2 / D1) | Leitura |
|---|---|---|
| "a" padrão (V3) | 5,08 / 4,99 | desenho diferente |
| "a" ss01 (V4) | **2,41 / 2,34** | mesmo desenho do JP |
| demais letras (k i s e b l o c u z h) | 0,7–3,2 | mesmo desenho do JP (V3 e V4 iguais) |

- Posições das 19 letras do JP contra os avanços da Jost: RMS **0,16 px** com o "a" de um andar, 0,32 px com o "a" padrão.
- O kerning não muda o ajuste. O JP é, portanto, coerente com a Jost `ss01` no desenho e no espaçamento.

## 2. Reaproveitar diretamente os glifos do JP?

Avaliado e medido (`reuso_glifos_jp.json`); **não melhora a fidelidade**:

- Só 16 das 24 letras de "quebra-blocos troca-roupa" existem no romaji JP. **q, r (×3), t, p e o hífen (×2) não existem** e teriam de
  vir da Jost de qualquer forma. A linha misturaria dois rasterizadores diferentes.
- Colados em pixel inteiro, os glifos JP ficariam fora da posição em 0,17 px em média e até 0,44 px. A V4 segue o espaçamento do JP
  com RMS de 0,16 px.
- No JP as letras dividem colunas de antisserrilhado com as vizinhas ("k-a-e", "l-o-c-k"), então recortá-las traria parte da vizinha.
- A Jost já reproduz cada letra do JP com erro 0,7–3,2 depois da correção do "a". O ganho do reaproveitamento seria nulo, e o risco é
  um espaçamento irregular.

## 3. Candidatas V4

Script `AG/scripts/g11_bd_tbg_v4_17dez.py`. É o método da V3 (V1 → equalização de tons pelo romaji JP → 75/25), com só duas mudanças:

1. o "a" de um andar (`ss01`);
2. o espaçamento medido no JP: avanço × 1,0151 − 0,189 px por letra, e a tinta do "q" começando onde começa a do "k" do JP (q em x 229,27).

Ficam iguais à V3:
- fonte (Jost), corpo 10,75 px, peso 525, linha de base 103,75;
- a faixa e o ■ original;
- o logotipo e o fundo (0 px alterados fora da faixa);
- o texto "quebra-blocos troca-roupa".

| | D2 (rosa) | D1 (verde) |
|---|---|---|
| Arquivo | `candidatas/D2_bd_tbg_subtitulo_v4_17dez.png` | `candidatas/D1_bd_tbg_subtitulo_v4_17dez.png` |
| md5 | 999efb952cb8d3b8246ab4dc835bd753 | e47f4b131836c1a4867cf913cd2793be |
| sha256 | 90d77bd0818ab2b649790fbfeff2666e8f9fec175e48e24cfee67c0408a9989e | 93c0ce090d2d41d8c2ab378500a12ef3acc5ff0a565bc2e446fb281a17fe5744 |
| px ≠ V3 (só na faixa, x 229–353, y 95–106) | 711 | 710 |
| px fora da faixa ≠ JP | 0 | 0 |
| Cores | 245 (método da V3 do D2) | 197, todas da paleta do JP (ajuste ≤ 2 níveis, como na V3 do D1) |
| Tinta do texto | x 229–353 (V3: 229–350) | x 229–353 |

A linha fica cerca de 2,5 px mais longa que a V3, porque o "a" de um andar é mais largo e o espaçamento passa a ser o do JP. Ela continua
dentro da faixa limpa e não encosta na caligrafia (verificação automática).

## 4. Folhas (`folhas/`, PNG sem perda, vizinho mais próximo)

| Folha | Conteúdo |
|---|---|
| `G11_tipografia_D2_1x.png`, `G11_tipografia_D1_1x.png` | JP × V3 × V4, textura inteira 1:1 |
| `G11_tipografia_D2_subtitulo_8x.png`, `G11_tipografia_D1_subtitulo_8x.png` | linha do subtítulo, 8× |
| `G11_tipografia_D2_letras_20x.png`, `G11_tipografia_D1_letras_20x.png` | a, b, c, e, l, o, s, u: JP × V3 × V4, 20× |

Scripts (só leitura, exceto a geração das V4): `g11_tipografia_analise_17dez.py`, `g11_tipografia_ajuste_letras_17dez.py`,
`g11_tipografia_reuso_jp_17dez.py`, `g11_bd_tbg_v4_17dez.py`, `g11_tipografia_folhas_17dez.py` (em `AG/scripts/`).

## 5. Se a V4 for aprovada (só com autorização)

- **D2:** a V4 substituiria a V3 na linha 352 do 22NOV_aq.
- **D1:** a V4 substituiria a V3 na linha de reserva do D1.
- Mesmo procedimento de integração já registrado em `G11_BD_TBG_V3_D1_APROVADO_17DEZ/LEIA-ME.md`: ciclo da A3 sem quantização e com
  0 px, e conferência por extração.
- No D2 também caberia uma conferência no PPSSPP da ISO de teste consolidada (o D1 não tem o minijogo).
