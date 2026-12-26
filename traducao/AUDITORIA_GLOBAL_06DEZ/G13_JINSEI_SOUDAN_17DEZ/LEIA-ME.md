# G-13 — 「人生相談」 no 7º ícone dos Extras ("CENÁRIOS EXTRAS", D2) — apresentação para decisão (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_BD_TBG_D1.md` ("Prossiga para o G-13"). Origem: `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/LEIA-ME.md` §5.
**Estado (26/12): G-13 ENCERRADO pelo Mike. Não reabrir.** O 7º ícone do `et_icon2` mantém o kanji 人生相談 definitivamente, como no EN, com o rótulo "CENÁRIOS EXTRAS". Nenhum PNG muda: vale a textura aprovada no G-11 (md5 a3dd5fe7, reserva l.369). A candidata B continua recusada. O cartaz `CG312A` em uma linha foi aprovado em `AG/CG312A_UMA_LINHA_APROVADO_26DEZ/`.

*Histórico.* **Estado (17/12): G-13 ADIADO.** A candidata B NÃO foi aprovada (lettering pequeno, fino, com peso inferior ao JP) e fica só como referência (`AG/PROMPT_MIKE_17DEZ_G13_ADIADO_CG312A_T1.md`). A revisão gráfica futura será feita em conjunto com o cartaz CG312A ("SALA DE CONSELHOS DE VIDA" em uma linha), buscando peso, proporção, legibilidade e acabamento equivalentes ao JP. O kanji JP fica temporariamente, o que não é aprovação definitiva. Nenhuma candidata foi feita: a B só será preparada com autorização. Nenhuma ISO foi construída.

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

---

## Atualização 17/12 (tarde): alternativas A e B para conferência visual

Pedido: `AG/PROMPT_MIKE_17DEZ_G11_APROVACAO_V4_G13_ALTERNATIVAS.md` ("apresente novamente as alternativas A e B para minha conferência").
Para que a B possa ser vista, foi preparada **uma candidata B** (proposta; nada aprovado ou integrado; nenhuma ISO).

**A — manter o kanji.** É o ícone da PT aprovada no G-11 (`et_icon2` md5 a3dd5fe7, reserva l.369), sem nenhuma mudança.

**B — "CONSELHOS / DE VIDA"** (`candidata_B/D2_et_icon2_G13B_CONSELHOS_DE_VIDA_17dez.png`): md5 52b3944c78a1b1d58c8840dc0fd1cde8, sha256
f9cfc98809bd4458535bf22745e4e7f88c85bd2e64205735c60e9be61bb763a6. Script `AG/scripts/g13_candidata_b_17dez.py`, medidas em `candidata_B/medidas_B.json`.

- **Método:**
  - No JP, o pictograma reproduz em 2 colunas a caligrafia do cartaz 「…人生相談室」.
  - A B faz o mesmo com o **lettering PT já aprovado do cartaz** (CG312A v10): as palavras "CONSELHOS" e "DE VIDA" foram recortadas e
    reduzidas por área na mesma escala (0,134; sem distorção). A largura de "CONSELHOS" é de 30 px, a mesma do pictograma JP.
  - As duas linhas foram empilhadas e centralizadas na área do pictograma (x 337–366).
- **Cores:**
  - As do kanji (RGB 53,44,48, com alfa em degraus de 17): **0 cor nova** na paleta (255/256).
  - Os níveis de alfa 68 e 85, que não existem na paleta, foram para o nível vizinho (1 degrau).
- **Base:** o `et_icon2` aprovado no G-11. Só a área x 334–369 / y 0–35 muda (738 px). O rótulo "CENÁRIOS EXTRAS", a ordem do minijogo e
  os outros 6 ícones ficam pixel a pixel iguais; os texels transparentes são brancos (regra E5).
- **Medidas (A × B):**
  - altura das letras: "CONSELHOS" 9,5 px e "DE VIDA" 10,9 px (o rótulo tem 7 px);
  - tinta total: 257 na B contra 549 no kanji (47 px opacos contra 370);
  - caixa: a B ocupa y 8–30, o kanji y 4–34.
  - **A B é bem mais leve e mais "texto" que o kanji**, que é uma placa pesada. Engrossar o lettering mudaria o desenho aprovado do cartaz,
    por isso não foi feito.

### Folhas (`folhas_AB/`, PNG sem perda)

| Folha | Conteúdo |
|---|---|
| `G13_AB_icone_8x.png` / `G13_AB_icone_3x.png` | JP × A × B, só o 7º ícone |
| `G13_AB_menu_jogo_1x.png` / `G13_AB_menu_jogo_3x.png` | menu Extras: A = captura real no jogo (11/12); B = a mesma captura com o 7º ícone trocado pela B |

- A simulação é fiel: no jogo, o ícone aparece em escala 1:1 sobre fundo branco puro (casamento exato na posição 384,178).
- Na captura, o 1º ícone ainda tem a ordem antiga (v5); a ordem aprovada no G-11 não muda.
- Se a B for escolhida, falta a conferência no PPSSPP na ISO de teste consolidada (o ícone é visto pela Conexão de dados).
