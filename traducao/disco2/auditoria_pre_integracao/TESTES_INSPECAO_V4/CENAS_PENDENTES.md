# Cenas pendentes — teste manual (Mike, PPSSPP)

Fase 7 · 2026-11-09. Seis entradas V4 ficaram sem teste visual porque dependem de estado que só existe jogando (Record obtido em
cena anterior, ou variável). Este documento traz também os testes do defeito de Record (Disco 2 e Disco 1).
Caminho até cada cena: `../BUILD_TESTE_V4/GUIA_TESTES_MANUAIS_V4.md` ("Como chegar a cada cena"). Abra
`build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` no seu PPSSPP e use savestates próprios (o Claude não mexe na sua configuração).

Para cada item, anote em `RESULTADOS_43_ENTRADAS.tsv` (ou me passe): APROVADO/REPROVADO, captura e o que viu.
Confira: texto igual ao esperado, personagem, momento (falas vizinhas), nada cortado ou saindo da caixa, quebras de linha,
acentos, tag `｛150：…｝` sem aparecer como texto (o texto sai ampliado) e nenhuma trava.

> Como a janela de Record aparece no Disco 2: ícone laranja "ESCOLHA" no canto de cima (só à esquerda = 1 opção; nos dois
> cantos = 2 opções) com o ícone do Record. Escolha com ←/→ e confirme com □. Na Fase 7, a janela **não abriu** em jogo novo
> quando o Record vinha de outra cena. Por isso é preciso jogar a rota e obter o Record antes.

## 1. Entradas que dependem de Record

| # | Cena (V4@) | Record necessário | Onde se obtém | Onde se usa | Texto esperado (linhas da ISO) |
|---|---|---|---|---|---|
| 13 | `_DSAO_0031A` @70 (Kaori) | 21 | `_DSAO_0004A` (bloco 74) | janela do 1301@16 (1ª pergunta do quiz, fala @19 "Primeira pergunta—diga o nome verdadeiro da sua namorada."), opção 1. A #13 aparece com a janela do 1301@69 aberta | 「Segunda pergunta — diga as três medidas da Saori.」 |
| 24 | `_GSEN_0003A` @67 (Sena) | 47 | `_GSEN_0000A` (bloco 85) | janela do 1301@62 (1 opção), durante a narração @63 | 「Falando nisso, Kousaka-senpai, o que você costuma / fazer com meu irmão? As paredes lá de casa são / bem finas, sabia?」 |
| 25 | `_GSEN_0003A` @69 (Sena) | 47 | idem | idem (mesmo ramo, 2 falas depois) | 「...Como um senpai especialista em ser o passivo!!」 |
| 33 | `_GSEN_0025A` @156 (Akagi) | 54 | `_GSEN_0024A` (bloco 83) | janela do 1301@57 (2 opções), **opção 2** (Record 54; a opção 1 é o 53), durante @58 "Desta vez eu tô diferente......?" | 「...apareceu um monte de fotos suas olhando / para os peitos da Sena-chan!」 |

Observação para a #33: o Record 54 se obtém em `_GSEN_0024A`, a cena com o defeito do construtor (§3). Obter o Record não
depende do ramo afetado. Se a cena 0024A estiver no caminho, aproveite para fazer o teste do §3.

## 2. Entradas que dependem de variável

O tipo 1 (condicional) executa ou pula o bloco seguinte conforme uma variável. **Em que escolha anterior cada variável é
definida não foi determinado.**

| # | Cena (V4@) | Condição | No jogo novo (Fase 7) | O que fazer | Texto esperado |
|---|---|---|---|---|---|
| 34 | `_GSEN_0027E` @13 | var15@11 → 702@12 → 15 | apareceu a #34 (já aprovada) | — | "...não consegui avançar esse último ponto / da contagem." |
| 35 | `_GSEN_0027E` @15 | idem: aparece quando o 702@12 é executado (exclusiva com a #34) | não apareceu | jogar a rota GSEN até `_GSEN_0027E` com escolhas diferentes; a cena pode vir de `_GSEN_0024A` @398 ou de `_GSEN_0025A` @185/@253 | "...não consegui avançar a contagem." |
| 39 | `_KIFK_0007A` @120 (Kanata) | var123@17 e **var122@44**: se o 702@45 for executado, salta para 139 e a #39 não aparece | o salto aconteceu (~43 → depois de 121) | jogar a rota KIFK até `_KIFK_0007A` | 「Viva os lolicons!!!」 **ampliado** (tag ｛150｝), logo depois de Kyousuke "......O quê?" e antes de 京介「うるせえよ！」 |

#36 e #37 (`_GSEN_0028A`, var111@184) foram vistas com o valor de jogo novo. Se jogar essa cena, confirme que aparecem também na rota real.

## 3. Teste do defeito de Record — Disco 2 (`_GSEN_0024A`)

**Já reproduzido no PPSSPP** na Fase 7 (ISO de inspeção de pasta inteira, V4 × JP; `DIAGNOSTICO_RECORDS.md` §5). Repetir no
jogo normal é opcional. Depois de uma eventual correção do construtor (a autorizar), este é o teste de aceitação:

1. Jogar `_GSEN_0024A`. Os Records 53 e 54 são obtidos nela (blocos 74 e 83).
2. 2ª janela de Record (Akagi: 「Mas, no fim das contas, gente assim não passa de um estranho que tá só de passagem!!」):
   escolher a **direita** (Record 54, nome na tela "DEFENDER") e □.
3. Esperado (igual ao JP): narração **"Acalmei a cabeça e resolvi esperar o ataque do Akagi."**, seguida de Akagi
   「Hmph, acha que dá pra me derrubar só se defendendo!?」…
4. ISO V4 atual (defeito): vai direto para "Na cabine que começava a descer devagar, a nossa briga inútil continuava."
5. Na 1ª janela (Akagi: 「Escuta, Kousaka. Quem mais conhece o lado anjo da Sena-chan sou eu…」), a direita já funciona
   hoje: segue o ramo e volta ao mesmo ponto do JP.

## 4. Teste do defeito de Record — Disco 1 (`BKIR_0107A`, ISO entregue)

Não reproduzido no jogo (a entrega não foi usada para gerar ISO de inspeção). Só leitura: **não altere a entrega**.

1. Rota Kirino do Disco 1: obter o **Record 28** em `BKIR_0105A` (bloco 59).
2. Em `BKIR_0107A`, a janela de Record do bloco 217 aparece logo depois da narração "A Saori murchou na hora, e os olhos da
   Kuroneko não estão marejados?". As duas opções são o Record 28 (opção 1 → 466, correta; opção 2 → 465, errada).
   Se houver dois ícones, teste os dois lados.
3. Esperado: Kyousuke 「Então esse é o sentimento verdadeiro desse tal... "novo eu" de agora?」 (bloco 467).
4. Previsão do defeito na opção 2: troca de cena (703 → cena 94) **sem** essa fala.
5. Se confirmar, a correção do Disco 1 exige nova ISO e decisão explícita sua (a entrega md5 53eab298… continua como está).

## 5. Itens fora do escopo, registrados

* Unidades do Disco 2 sem PT aparecem em japonês e algumas estouram a caixa (ex.: `_GSEN_0003A`@63).
* Balão de réplica 「見てない」 em japonês (`_CKUR_0020T`).
* Nome do Record 54 em inglês ("DEFENDER"); selo do canto superior direito em japonês.
* 200 títulos de cena do envpsp com PT vazio (inclui `_GSEN_0014G` e `_LTAM_0003A`). O Histórico mostra o título do OBJ,
  já traduzido; a origem é o `sincronizar_envpsp.py`, que não foi rodado para eles. Não foi corrigido.
* Editoriais externos (não tratados): 店員 em `_FAYA_0028A`; "maninha" × "mana" em `_DSAO_0019A @124`.
