# G-13 — 「人生相談」 no 7º ícone dos Extras ("CENÁRIOS EXTRAS", D2) — apresentação para decisão (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_BD_TBG_D1.md` ("Prossiga para o G-13"). Origem: `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/LEIA-ME.md` §5.
**Estado: aguardando a decisão do Mike (A ou B).** Nenhuma candidata foi feita: a B só será preparada com autorização. Nenhuma ISO foi construída.

## Fatos medidos

- **Recurso:** `image_title/image_title/et_icon2.gim.gz` (D2, 512×56).
  - Só o `et_icon2` tem o 7º ícone; o `et_icon` não tem.
  - A versão vigente é a **aprovada no G-11** (15/12): reserva do 22NOV_aq l.369, md5 a3dd5fe7. Ela não deve ser reaberta.
- **Pictograma 「人生相談」** (caligrafia, 2 colunas: 人生 / 相談): x 337–366, y 4–34, ou seja **30×31 px**.
  - Na PT aprovada ele é o JP pixel a pixel: 0 px visíveis diferentes.
  - **O EN também manteve o kanji** (42 px com até 10 níveis de diferença, por requantização) e só traduziu o rótulo ("OMAKE SCENARIO").
- **Rótulo PT:** "CENÁRIOS / EXTRAS" (y 36–51), já aprovado. As letras do rótulo medem cerca de 4 px de largura e 7 px de altura.
- **Paleta:** a textura PT usa **255 das 256 cores** (P8). Qualquer pictograma novo teria de caber nessa paleta.
- **Contexto:**
  - O pictograma é a "placa" da sala do cartaz 「高坂大介のぼっこぼこ人生相談室」 (CG312A).
  - O cartaz já está em PT ("Kousaka Daisuke, NA PORRADA / SALA DE CONSELHOS DE VIDA", 22NOV_ap l.487).
  - Visto no jogo em 11/12 (Conexão de dados, D2 EXP). É o único texto JP que restou nesse menu.

## Opções

- **A. Manter o kanji** como pictograma: a placa da sala, como no EN. Sem trabalho e sem risco. O rótulo PT já diz o que o item é.
- **B. Recriar o pictograma em PT**, no pincel do cartaz PT: por exemplo "CONSELHOS / DE VIDA".
  - Restrição medida: em 30 px de largura, "CONSELHOS" (9 letras) dá cerca de 3,3 px por letra. Isso é menor que as letras do próprio rótulo,
    e o 2×2 do kanji não tem equivalente em PT.
  - Exige candidata nova sobre a versão do G-11, dentro da paleta de 256 cores, com comparação lado a lado e teste no jogo.
  - Abreviar ("CONS. VIDA") iria contra a regra "nada de abreviações apertadas".
- **Observação técnica (não é decisão):** com essas medidas, a B provavelmente deixaria o pictograma ilegível ou com cara de texto
  miúdo, e não de placa. A recomendação de 12/12 (B, "se você quiser o menu 100 % em PT") foi feita antes da medição; agora a A parece
  a escolha de menor risco. A decisão é sua.

## Folhas (`folhas/`, PNG sem perda; ampliação por vizinho mais próximo)

| Folha | Conteúdo |
|---|---|
| `G13_icone_1x.png` | 7º ícone JP / EN / PT aprovada, em 1:1 |
| `G13_icone_8x.png` | o mesmo em 8× |
| `G13_cartaz_CG312A_JP_PT_1x.png` | cartaz JP × PT (referência tipográfica da placa) |
| `G13_menu_extras_jogo_D2_EXP_3x_11dez.png` | faixa dos ícones no jogo (11/12), 3× — cópia de `CONFERENCIA_MIKE_12DEZ_EDITORIAL/05_icone_extras_D2_EXP_jogo_3x.png` |

Script: `AG/scripts/g13_folhas_17dez.py` (só leitura).
