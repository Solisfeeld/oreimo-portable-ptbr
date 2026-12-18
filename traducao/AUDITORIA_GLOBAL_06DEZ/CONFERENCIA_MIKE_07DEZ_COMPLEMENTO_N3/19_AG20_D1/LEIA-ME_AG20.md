# AG20 — "Personagens" aparece como "ersonagen" no menu de pausa do minijogo (07/12/2026, noite)

Reabertura específica do `image_block/game_sharing/bd_pmenu.gim` autorizada pelo Mike (item 2), nos dois discos, só para este defeito.
**Nada foi integrado**: a candidata está em `candidata/` e só entra em ISOs de teste descartáveis (manifestos `MANIFESTO_TESTE_AG20_D{1,2}.tsv`).

## 1. Histórico do recurso
- bd_pmenu v3 (16/11): Anton corpo 16, espaçamento +1,1, negrito 0,40, sem diminuir a fonte. Aprovada pelo Mike "exatamente como na
  v3, inclusive com ~12% das letras fora da mancha branca no estado normal (vazado), como o 'Chara select' do JP". A regra de então era
  não diminuir, não comprimir, não reduzir o espaçamento, não aumentar a mancha e não deslocar
  (`ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/LEIA-ME.md`).
- 07/12: no jogo (s38, pausa do minijogo, D2), a palavra aparece como "ersonagen". O Mike reabriu o recurso: "Personagens" não pode
  aparecer assim.

## 2. Investigação (texturas em `texturas/`: JP, EN, PT vigente e v3 dos dois discos)
| ponto | resultado |
|---|---|
| geometria da textura | 256×280 = 5 linhas (Continuar, Personagens, Título, Próximo, Repetir) × 2 colunas de 128×56: coluna 0 = estado NORMAL (mancha branca com o texto vazado), coluna 1 = SELECIONADO (D1: mancha branca + texto verde; D2: mancha preta + texto rosa) |
| EN × JP | idênticos nos dois discos (md5 iguais): o EN não traduziu o botão |
| coordenadas/área exibida | casamento da célula da textura com a captura s38: 97,5% na posição (176,119), escala 1:1, sem nenhum pixel de mancha faltando na tela. **O jogo mostra a célula inteira: não há recorte por coordenada** |
| diferença normal × selecionado | no SELECIONADO a v3 desenha na cor do texto a parte das letras que passa da mancha, e a palavra aparece inteira. No NORMAL as letras são FUROS na mancha branca, e fora dela não há onde vazar |
| largura útil | mancha do "Personagens" normal: x 18/22 → 100/104 nas linhas do texto (~80 px). Palavra v3: x 14–108 (95 px). Sobram ~4–8 px de cada lado: a haste do P e o "s" ficam sem mancha e somem |
| JP | キャラ選択 (92 px) cabe inteiro na mancha (0 px fora). Só a legenda romanizada "Chara select" passa da borda, e o JP aceita esse corte decorativo |
| outros rótulos | medido (máscara da palavra × mancha opaca, estado normal, D1 e D2): Continuar 0/694, Título 0/352, Próximo 0/546, Repetir 0/528 px de letra fora da mancha; **Personagens 166/942**. O único corte comprovado é o "Personagens" normal |

**Causa:** com a tipografia v3, o "Personagens" é mais largo que a mancha branca; como o estado normal é vazado, o que passa da mancha
desaparece. Não é defeito de coordenada, de recorte nem do EN.

## 3. Candidata (`AG/scripts/ag20_bd_pmenu_07dez.py`, rodar com `build/venv/bin/python`)
- **A palavra não muda:** mesma máscara do gerador da v3 (`pmenu_v3.palavra`), mesma posição, fonte, corpo, espaçamento, negrito e
  antisserrilhado. Nada de diminuir a fonte nem de comprimir.
- **Só a mancha branca deste rótulo fica mais comprida:** a pincelada é cortada no meio, as duas pontas (bordas originais do JP,
  intactas) se afastam 10 px à esquerda e 9 à direita, e o vão recebe colunas do miolo da própria pincelada (bordas de cima e de baixo
  irregulares, como no original). A mancha passa de x 18–104 a x 8–113, dentro da célula de 128. Os respingos soltos ficam no lugar.
  É a extensão mínima que deixa as 942 px de letra vazadas dentro de mancha opaca, com 1 px de folga.
- Onde a mancha não muda (miolo, letras já visíveis), os pixels são os da base, byte a byte (5.815–5.896 de 7.168). Recalculados:
  ~1.300 px. Quantização na paleta da própria base (erro máx. 4, nenhuma cor nova); texels transparentes pela regra E5.
- **Fora da célula: 0 px diferentes** (as outras 9 células e o selecionado do Personagens ficam idênticos).
- Arquivos: `candidata/d{1,2}_bd_pmenu_AG20_sobre_E5.png` (base = versão E5 que já está nas ISOs experimentais) e
  `candidata/d{1,2}_bd_pmenu_AG20_sobre_v3.png` (base = v3 do manifesto, para o caso de o E5 não ser aprovado). A diferença entre as
  duas é só o RGB dos texels transparentes. Medidas: `candidata/MEDIDAS_AG20.txt`.
- Uma tentativa anterior do script (quantização pela cor mais próxima sem respeitar o alfa) mandava texels transparentes para cores
  visíveis. Ela foi descartada antes de qualquer uso, e o script atual é o corrigido.

## 4. Decisão do Mike (pendente)
Aprovar ou não a mancha alongada. A alternativa sem mexer na mancha seria voltar o espaçamento do "Personagens" para perto do da v1
(−0,1 → 83 px, que cabe), mas isso desfaz o refinamento de legibilidade que o Mike pediu em 16/11, e por isso não foi preparada.

## 5. Validação no jogo (07/12/2026, noite) — D2, PPSSPP software 1×
- ISO de teste: `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso` (md5 19c23a39…; A3 oficial pelo wrapper com
  `MANIFESTO_TESTE_AG20_D2.tsv`, `--recursos bd_pmenu`, sobre a ISO EXP do D2). Só o bd_pmenu muda em relação à ISO EXP
  (resumo `jogo/a3_d2/`: 1 linha, 1 entrada do RES.DAT). Fica em `build/iso_teste/` para você abrir; é reprodutível.
- Rota (`jogo/rota_pausa_minijogo.txt`): título → Extras → Troca-roupa/Quebra-blocos → Iniciar → Kirino → fase 1 → START (pausa)
  → direita/esquerda. Mesma rota no JP (s50), na ISO EXP vigente (s49) e na candidata (s48), em `testes/visuais/etapaE_07dez/`.
- Folha: `jogo/FOLHA_AG20_JOGO_D2_JP_VIGENTE_CANDIDATA_sw1x.png` (capturas reais, 1:1 e 3× sem interpolação).
  - **Vigente:** no estado normal aparece "ersonagens" (sem o P e com o s cortado), como na s38.
  - **Candidata:** "Personagens" inteiro no estado normal; o selecionado é idêntico ao vigente (texto rosa inteiro; P e s passam da
    mancha preta, como o "Chara select" do JP).
  - Continuar e Título: iguais nas duas.
  - A dúvida sobre o P e o s rosa no selecionado do D2 está resolvida: com o escurecimento da pausa eles ficam legíveis. O JP faz o mesmo.
- **D1:** o minijogo não aparece no Extras do D1 neste save de teste (5 ícones, sem Troca-roupa; a pasta é `game_sharing`). A
  candidata do D1 só foi validada por textura (mesma célula, mesma geometria do D2). Não foi gerada ISO de teste do D1 para isso.
- Estado: **CANDIDATA**. A aprovação é sua (§4).

## 6. Conferência pedida em 07/12 (continuidade pós-ISO EXP do D1) — sem novas variantes
- **ISO de teste do AG20:** existe e foi preservada: `build/iso_teste/Oreimo_D2_teste_AG20_07dez.iso` (md5 19c23a39…).
- **Itens conferidos na folha do jogo (§5):**
  - palavra inteira no estado normal e no selecionado;
  - mancha coerente com as de Continuar e Título (mesmo branco, borda irregular, respingos mantidos);
  - sem sobreposição com a célula vizinha (0 px fora da célula);
  - acabamento original (paleta da base, erro de quantização ≤ 4, sem cor nova).
- **Coerência entre os discos:** a extensão aplicada é a mesma nos dois (L = 10 px, R = 9 px, 942/942 px de letra dentro da mancha).
  - As manchas do bd_pmenu do D1 e do D2 já diferiam antes do AG20: todas as 10 células diferem entre os discos, inclusive as
    que o AG20 não toca.
  - Isso vem das versões v3 de cada disco que estão no manifesto, e não do AG20.
- **Acesso ao minijogo no D1 (investigado, comparado com o JP):**
  - O atlas `et_icon` do Extras do D1 tem só 5 ícones: Álbum, Músicas, Cenas, Fluxograma e Lista O.R.E. Isso vale para o JP e para o
    PT. O Extras do D1 JP no jogo (s47) mostra os mesmos 5. O D2 tem o 6º ícone (Troca-roupa/Quebra-blocos).
  - Os dois discos têm as mesmas pastas `image_block` (game, game_sharing, select, sharing, title) e as mesmas strings do EBOOT
    ("Block Stage Select", "ST_LOAD_SHARING_IMAGE").
  - A pasta `game_sharing` e as strings de "sharing" indicam um modo de compartilhamento entre PSPs (Game Sharing).
  - Esse acesso não foi confirmado e não dá para testar num único PPSSPP.
  - `MGIM_0000` é uma cena de história ("ｉｆ・兄と妹の事情編"), não o minijogo.
  - **Conclusão:** a ausência do minijogo no Extras do D1 é o comportamento do JP nas mesmas condições, e não um defeito do PT.
  - A candidata do D1 segue validada só por textura: mesma célula e mesma geometria da do D2, que foi validada no jogo.
- Estado: **CANDIDATA**, aguardando a sua decisão (§4).
