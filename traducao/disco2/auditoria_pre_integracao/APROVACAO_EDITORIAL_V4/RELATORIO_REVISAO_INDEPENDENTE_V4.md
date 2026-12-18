# Parecer editorial independente — V4, Disco 2

**Base:** `TABELA_APROVACAO_43.tsv`, arquivos de categorias e `RELATORIO_APROVACAO_V4.md`, fornecidos pelo solicitante.

**Escopo:** 43 alterações em 26 cenas. Revisão textual do japonês e do português, sem acesso ao jogo, ao áudio, ao glossário integral ou aos blocos completos de contexto. Não houve teste de build nem de largura de caixa de diálogo.

## Parecer executivo

| Decisão | Qtd | Significado |
|---|---:|---|
| Aprovar V4 | 29 | Pode integrar, observando ressalvas indicadas. |
| Ajustar V4 antes da integração | 11 | Substituir por formulação revista e validar no jogo. |
| Manter tradução anterior | 1 | A V4 não corrige erro necessário. |
| Retraduzir; não integrar V4 | 2 | Há ambiguidade/erro material na V4; não integrar como está. |

O relatório original registra 21 indispensáveis, 18 recomendadas e 4 opcionais. Esses rótulos são **classificações originais**, não equivalentes às decisões acima. Em especial, `#20` não requer mudança; `#33` é preferência contextual e não erro inequívoco; `#37` já tinha sentido temporal no PT anterior; e `#38` pede formulação que preserve emoção sem impor ansiedade.

**Risco principal:** não aprovar todas as 43 em bloco, porque as linhas 4/9, 24 e 28 apresentam problemas semânticos ou de formulação que exigem intervenção.

## Problema documental: 13 divergências de número

O relatório usa 13 números incompatíveis com a numeração da tabela. O par `cena + @idx` permanece correto nesses registros; usar esse par como chave para qualquer integração automatizada.

| Nº no relatório | Nº correto na tabela | Cena | @idx |
|---:|---:|---|---:|
| 25 | 26 | `_GSEN_0005T` | 65 |
| 29 | 28 | `_GSEN_0009T` | 163 |
| 30 | 29 | `_GSEN_0013T` | 124 |
| 31 | 30 | `_GSEN_0014G` | 1 |
| 34 | 33 | `_GSEN_0025A` | 156 |
| 41 | 42 | `_LTAM_0001A` | 354 |
| 26 | 25 | `_GSEN_0003A` | 69 |
| 32 | 31 | `_GSEN_0022A` | 28 |
| 33 | 32 | `_GSEN_0023A` | 77 |
| 35 | 34 | `_GSEN_0027E` | 13 |
| 40 | 41 | `_LTAM_0000A` | 164 |
| 28 | 40 | `_LTAM_0000A` | 138 |
| 36 | 35 | `_GSEN_0027E` | 15 |

## Análise individual das 43 alterações

### 01. `_CKUR_0017B @75` — Aprovar V4

- **Original JP:** これが『《夜魔の女王：クイーン・オブ・ナイトメア》』がうけたという、魅惑の魔力……？
- **PT anterior:** Será que este é o poder mágico de sedução que a «Rainha dos Pesadelos: Queen of Nightmare» possuía...?
- **PT V4:** Será que este é o poder mágico de sedução que a «Rainha dos Pesadelos: Queen of Nightmare» recebeu...?
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 'Possuía' atribui posse estável; 受けた remete a receber/sofrer a ação. 'Recebeu' é aceitável, embora 'à qual foi submetida' explicite melhor a ação sofrida.
- **Alternativa / ressalva:** Se o contexto for de encantamento sofrido: '... à qual a Rainha dos Pesadelos foi submetida...?'.

### 02. `_CKUR_0017B @88` — Aprovar V4

- **Original JP:** くらくらと揺れる視界の中、私が思い浮かべたのはあの人の――
- **PT anterior:** Com a visão girando e oscilando, a única coisa que me veio à mente foi ele—
- **PT V4:** Com a visão girando e oscilando, o que me veio à mente foi ele—
- **Classificação do relatório:** OPCIONAL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A exclusividade de 'a única coisa' não está expressa; a V4 preserva o foco sem reforço desnecessário.

### 03. `_CKUR_0018A @64` — Aprovar V4

- **Original JP:** 正直、理性の限界が近いんですがね……！
- **PT anterior:** Para ser sincero, estou quase no limite da minha sanidade...!
- **PT V4:** Para ser sincero, estou quase no limite do meu autocontrole...!
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 理性の限界 trata do limite da razão/autocontrole, não de sanidade mental.

### 04. `_CKUR_0018A @65` — Ajustar V4 antes da integração

- **Original JP:** このままで……いいじゃない
- **PT anterior:** Não está... ótimo assim?
- **PT V4:** Assim... já não está bom?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 'Já não está bom?' em português pode significar 'deixou de estar bom'. O JP このままでいいじゃない convida a permanecer na situação atual.
- **Alternativa / ressalva:** Assim... não está bom desse jeito?

### 05. `_CKUR_0018A @70` — Aprovar V4

- **Original JP:** ねえ……こっちを見て？
- **PT anterior:** Ei... não quer olhar para cá?
- **PT V4:** Ei... olha para cá?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 見て é pedido direto para olhar, sem 'não quer' explícito; V4 reproduz melhor a fala.
- **Alternativa / ressalva:** Alternativa de registro: 'Ei... olha pra cá?'.

### 06. `_CKUR_0018A @73` — Ajustar V4 antes da integração

- **Original JP:** 黒猫はそう言うと、突然俺の目に手近にあった布を巻きつけた。
- **PT anterior:** Assim que disse isso, a Kuroneko subitamente enrolou um pedaço de pano que estava por perto nos meus olhos.
- **PT V4:** Assim que disse isso, a Kuroneko subitamente enrolou nos meus olhos um pedaço de pano que estava por perto.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** O reordenamento da V4 ('enrolou nos meus olhos um pedaço de pano') soa pouco idiomático e obscurece o gesto de vendar.
- **Alternativa / ressalva:** Assim que disse isso, Kuroneko enrolou de repente um pano que estava por perto em volta dos meus olhos.

### 07. `_CKUR_0018A @78` — Ajustar V4 antes da integração

- **Original JP:** たまにはご褒美よ、今の私を見せてあげる。心の目に焼き付けなさい
- **PT anterior:** De vez em quando, uma recompensa é necessária, então vou te mostrar a minha forma atual. Grave bem essa imagem na sua mente.
- **PT V4:** De vez em quando merece uma recompensa. Vou te mostrar a minha forma atual. Grave essa imagem na sua mente.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 'De vez em quando merece' deixa sujeito implícito e soa truncado. Além disso, 心の目 é literalmente 'olhos da mente', uma imagem pertinente ao contexto de vendar.
- **Alternativa / ressalva:** De vez em quando, você merece uma recompensa. Vou te mostrar como estou agora. Grave bem essa imagem nos olhos da mente.

### 08. `_CKUR_0018A @92` — Aprovar V4

- **Original JP:** さあ、あなたも本性を曝け出しなさい……
- **PT anterior:** Agora, revele a mim a sua verdadeira natureza...
- **PT V4:** Agora, revele também a sua verdadeira natureza...
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** A V4 restaura あなたも ('você também'), fundamental para a reciprocidade; retira o 'a mim' não expresso.

### 09. `_CKUR_0018B @73` — Ajustar V4 antes da integração

- **Original JP:** このままで……いいじゃない
- **PT anterior:** Não está... ótimo assim?
- **PT V4:** Assim... já não está bom?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** É a mesma frase de #4; deve usar a mesma solução. A V4 contém a mesma leitura ambígua de 'já não'.
- **Alternativa / ressalva:** Assim... não está bom desse jeito?

### 10. `_CKUR_0018B @80` — Aprovar V4

- **Original JP:** ねえ……こっちを見て？
- **PT anterior:** Ei... não quer olhar para cá?
- **PT V4:** Ei... olha para cá?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Repete #5 em variante da cena; uniformizar as duas versões.

### 11. `_CKUR_0018B @85` — Aprovar V4

- **Original JP:** 思わず、肩に手を置いてしまう。＿手のひらから伝わる熱さに、気が遠くなりそうだった。
- **PT anterior:** Sem pensar, acabo colocando a mão no ombro dela.＿O calor que sentia vindo da palma da minha mão era tanto que eu sentia que ia perder os sentidos.
- **PT V4:** Sem pensar, acabo colocando a mão no ombro dela.＿O calor que vinha da palma da mão era tanto que eu quase perdia os sentidos.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Reduz redundância sem romper sentido. 'Da palma da mão' poderia ficar mais explícito, mas o contexto torna o referente recuperável.
- **Alternativa / ressalva:** Ajuste meramente estilístico: 'O calor que senti através da palma da mão quase me fez perder os sentidos'.

### 12. `_CKUR_0020T @67` — Aprovar V4

- **Original JP:** つまり、私の身体には見る価値がないということなのね……
- **PT anterior:** Ou seja, quer dizer que o meu corpo não vale a pena ser visto...
- **PT V4:** Ou seja, meu corpo não vale a pena ser visto...
- **Classificação do relatório:** OPCIONAL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Suprimir 'quer dizer que' evita redundância com 'Ou seja'; versão anterior também era defensável.

### 13. `_DSAO_0031A @70` — Ajustar V4 antes da integração

- **Original JP:** 第二問――沙織の３サイズを答えろ
- **PT anterior:** Segunda pergunta... Diga as medidas da Saori.
- **PT V4:** Segunda pergunta—— Diga as medidas da Saori.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Trocar reticências por pausa longa é correto, mas '——' (dois travessões) é atípico em PT-BR sem convenção específica documentada.
- **Alternativa / ressalva:** Segunda pergunta — diga as três medidas da Saori.

### 14. `_FAYA_0002A @121` — Aprovar V4

- **Original JP:** それとも、もう彼女にあんなことやこんなこと……＿しちゃってるでござるか！？
- **PT anterior:** Ou será que você já fez isso e aquilo... com a sua namorada?!
- **PT V4:** Ou será que você já fez isso e aquilo... com a sua namorada, deveras?!
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** O marcador でござるか integra a voz da personagem. Aceitar 'deveras' se a correspondência declarada no relatório for realmente a convenção vigente; glossário não foi anexado.
- **Alternativa / ressalva:** Revisar posição de 'deveras' apenas se o projeto permitir outra solução.

### 15. `_FAYA_0027A @65` — Aprovar V4

- **Original JP:** そんなこと言っても……お兄さんの手つきがいやらしいんですよっ！
- **PT anterior:** Mesmo que você diga isso... o jeito que você me toca é muito safado!
- **PT V4:** Mesmo que você diga isso... o jeito que as suas mãos se movem é muito indecente, Onii-san!
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 手つき descreve o jeito das mãos, sem garantir contato físico direto; V4 também recupera お兄さん.

### 16. `_FAYA_0027A @75` — Aprovar V4

- **Original JP:** あ……んっ…………はぁ……
- **PT anterior:** Ah... nnh... haaa...
- **PT V4:** Ah... nnh...... haaa...
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** A V4 diferencia pausa prolongada de reticências curtas, em conformidade com regra alegada pelo relatório; glossário original não foi fornecido.

### 17. `_FAYA_0027A @77` — Aprovar V4

- **Original JP:** あっ、そこは……んぁ……
- **PT anterior:** Ah, aí não... nhnn...
- **PT V4:** Ah, aí... nhnn...
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** そこは interrompido não contém negativa explícita; tirar 'não' evita alterar o sentido para recusa.

### 18. `_FAYA_0027A @81` — Ajustar V4 antes da integração

- **Original JP:** そうだ、これは背中じゃない、石だ……白くてすべすべした……って違う！
- **PT anterior:** Isso mesmo, isso não é uma costa, é uma pedra... Branca e lisinha... Não, pera! Que distração!
- **PT V4:** Isso mesmo, isso não são costas, é uma pedra... Branca e lisinha... Não, pera!
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** Corrigir 'costa' (litoral) e remover 'Que distração!' é necessário, mas 'isso não são costas' continua com sintaxe pouco natural.
- **Alternativa / ressalva:** Certo, não são costas, é uma pedra... Branca e lisinha... Não, espera!

### 19. `_FAYA_0027A @83` — Aprovar V4

- **Original JP:** うおおおおおおおおっ！！＿俺は石だ俺は石だ俺は石だ……………………
- **PT anterior:** Uoooooooooh!! Eu sou uma pedra, eu sou uma pedra, eu sou uma pedra...
- **PT V4:** Uoooooooooh!! Eu sou uma pedra, eu sou uma pedra, eu sou uma pedra......
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** A pausa longa está representada por seis pontos na V4, seguindo a regra relatada.

### 20. `_FAYA_0032A @57` — Manter tradução anterior

- **Original JP:** お兄さん。実は……両親は遠出してて、今日はもう帰ってこないんです
- **PT anterior:** Onii-san. Na verdade...... meus pais foram viajar e hoje não voltam para casa.
- **PT V4:** Onii-san. Na verdade...... meus pais foram viajar e hoje não voltam mais para casa.
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 'Hoje não voltam para casa' já expressa adequadamente 今日はもう帰ってこない no contexto de não voltar mais naquele dia. Adicionar 'mais' não é indispensável e pode insinuar ausência permanente.
- **Alternativa / ressalva:** Manter: '... meus pais foram viajar e hoje não voltam para casa.'

### 21. `_GSEN_0001T @54` — Aprovar V4

- **Original JP:** ……ま、またおっぱい見て笑ってませんでしたか？
- **PT anterior:** ...V-você estava rindo enquanto olhava para os meus peitos de novo?!
- **PT V4:** ...V-você não estava rindo enquanto olhava para os meus peitos de novo?
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A forma interrogativa negativa 笑ってませんでしたか exige a leitura retórica 'não estava rindo...?'; V4 é semanticamente mais aderente.

### 22. `_GSEN_0002A @51` — Ajustar V4 antes da integração

- **Original JP:** 密室で手取り足とり何を学んでるんですか、＿先輩ったら！　フヒヒヒヒ
- **PT anterior:** Trancados num quarto, aprendendo cada detalhe, mão na massa... O que será que vocês dois estão estudando, hein, Senpai? Fuhihihihi!
- **PT V4:** Trancados num quarto, ensinando passo a passo... O que será que estão estudando, hein, Senpai? Fuhihihihi!
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 手取り足とり descreve orientação minuciosa; V4 remove gíria inadequada, mas a construção 'trancados ... ensinando' tem sujeito confuso, e 密室 não exige porta trancada.
- **Alternativa / ressalva:** Num quarto fechado, com um ensinando tudo passo a passo ao outro... O que vocês andam aprendendo, senpai? Fuhihihihi!

### 23. `_GSEN_0003A @55` — Aprovar V4

- **Original JP:** やだなあ、いつも部長が真壁先輩にしているような、あれのことですよ
- **PT anterior:** Ah, para com isso... Sabe, aquela coisa que o Diretor está sempre fazendo com o Makabe-senpai.
- **PT V4:** Ah, para com isso... Sabe, aquela coisa que o Presidente está sempre fazendo com o Makabe-senpai.
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 部長 é presidente/chefe do clube conforme a própria cena; 'Diretor' quebra consistência interna.

### 24. `_GSEN_0003A @67` — Retraduzir; não integrar V4

- **Original JP:** そういえば、高坂先輩は普段お兄ちゃんとしてるときにどうしてるんですか？　ウチけっこう壁薄いですよね？
- **PT anterior:** Falando nisso, como o veterano Kosaka costuma agir quando está fazendo o papel de 'irmãozinho'? As paredes da minha casa são bem finas, sabe?
- **PT V4:** Falando nisso, Kousaka-senpai, como vocês costumam fazer quando estão no papel de 'irmãozinho'? As paredes da minha casa são bem finas, sabe?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Falha de segmentação provável: お兄ちゃんと + してるとき = 'quando [você] está fazendo [aquilo] com meu irmão', não 'quando estão no papel de irmãozinho'. A V4 mantém o erro semântico do texto anterior.
- **Alternativa / ressalva:** Falando nisso, Kousaka-senpai, o que você costuma fazer com meu irmão? As paredes lá de casa são bem finas, sabia?

### 25. `_GSEN_0003A @69` — Ajustar V4 antes da integração

- **Original JP:** またまたぁ…受けの先輩として！！
- **PT anterior:** ...Como um veterano na arte de ser o passivo!!
- **PT V4:** ...Como um senpai especialista em ser o passivo!!
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Preservar 'senpai' pode ser consistente, mas 'senpai especialista em ser o passivo' soa artificial. 受けの先輩 conserva ideia de experiência/precedência como uke.
- **Alternativa / ressalva:** ...Como um senpai experiente no papel de passivo!!

### 26. `_GSEN_0005T @65` — Aprovar V4

- **Original JP:** おまえと話すとどうしても視界に入って来るんだよ、仕方ねえだろ？
- **PT anterior:** Sempre que falo com você, elas acabam entrando no meu campo de visão, não tem jeito, tá legal?
- **PT V4:** Sempre que falo com você, eles acabam entrando no meu campo de visão, não tem jeito, tá legal?
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Se o antecedente da cena é おっぱい = 'peitos', o pronome masculino 'eles' é o referente esperado em PT-BR.

### 27. `_GSEN_0006A @93` — Ajustar V4 antes da integração

- **Original JP:** この間は足がもつれてちょいとＨなイベントがあったし、今日は悩んでるところに話しかけてやったし。
- **PT anterior:** Outro dia a gente se atrapalhou e rolou aquele evento meio safado, e hoje eu cheguei nela bem na hora que ela estava preocupada.
- **PT V4:** Outro dia tropecei e rolou aquele evento meio ecchi, e hoje eu fui falar com ela na hora que estava preocupada.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A V4 corrige 足がもつれて para 'tropecei' e 話しかけ para 'fui falar'; porém 'na hora que estava preocupada' deixa ambíguo quem estava preocupado.
- **Alternativa / ressalva:** Outro dia tropecei e rolou aquele evento meio ecchi, e hoje fui falar com ela quando ela estava preocupada.

### 28. `_GSEN_0009T @163` — Retraduzir; não integrar V4

- **Original JP:** もう出来上がってるラフもあるんですよ、見ます？　描いてたら止まらなくなっちゃって、気づけばツユだくっていうかｗｗｗ
- **PT anterior:** Eu já tenho alguns rascunhos prontos, quer ver? Eu não conseguia parar de desenhar e, quando percebi, acabei exagerando na dose, rsrs
- **PT V4:** Eu já tenho uns rascunhos prontos, quer ver? Comecei a desenhar e não consegui parar, quando vi já estava escorrendo todo, tipo kkk
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A troca para 'kkk' decorre de convenção relatada, mas 'já estava escorrendo todo' não identifica o que escorre e sugere indevidamente o narrador. ツユだく evoca molho/caldo abundante e aqui produz duplo sentido.
- **Alternativa / ressalva:** Eu já tenho uns rascunhos prontos, quer ver? Comecei a desenhar e não consegui parar; quando percebi, estava tudo bem 'molhadinho', kkk.

### 29. `_GSEN_0013T @124` — Aprovar V4

- **Original JP:** イケメンすぎる男の子に言い寄られてコロッときちゃうノンケの彼とか、美形だからって友達に体中触られたり女装させられたりする男の子とか
- **PT anterior:** ...deixa os amigos tocarem em todo o seu corpo ou o forçam a se vestir de mulher...
- **PT V4:** ...acaba tendo o corpo todo tocado pelos amigos ou sendo forçado a se vestir de mulher...
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A forma passiva do japonês não implica consentimento. A V4 elimina 'deixa os amigos tocarem'; o estilo poderia ser mais fluido em uma revisão geral.
- **Alternativa / ressalva:** Se houver espaço, preferir 'os amigos passam a mão pelo corpo dele e o obrigam a se vestir de mulher' para evitar passiva pesada.

### 30. `_GSEN_0014G @1` — Aprovar V4

- **Original JP:** 素直な好意×素直な肉欲
- **PT anterior:** Afeto Sincero × Desejo Sincero
- **PT V4:** Afeto Sincero × Desejo Carnal Sincero
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 肉欲 é desejo carnal; a V4 recupera oposição semântica do título entre afeição e desejo físico.

### 31. `_GSEN_0022A @28` — Aprovar V4

- **Original JP:** いや断られたら泣いちゃうけども！　お兄ちゃんに言いつけて、その場で裸にひんむいてもらうけど！　キャーそれも捨てがたい！
- **PT anterior:** ...Mas aí eu contaria pro meu irmão e pediria pra ele tirar toda a roupa dele ali mesmo!...
- **PT V4:** ...Mas aí eu contaria pro maninho e pediria pra ele tirar toda a roupa dele ali mesmo!...
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 'Maninho' recupera o tratamento afetivo お兄ちゃん, embora 'meu irmão' também fosse gramaticalmente válido. Aprovação de estilo, não correção obrigatória.

### 32. `_GSEN_0023A @77` — Aprovar V4

- **Original JP:** もう……そんなところに白いものをつけてたら、周りの腐女子が色めき立っちゃいますよ……？
- **PT anterior:** ...as fujoshis ao redor vão acabar ficando excitadas, sabia...?
- **PT V4:** ...as fujoshis ao redor vão acabar ficando alvoroçadas, sabia...?
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 色めき立つ permite 'alvoroçar-se'; V4 reduz leitura explicitamente sexual sem necessariamente perder o subtexto. É preferência de nuance, não erro inequívoco do anterior.

### 33. `_GSEN_0025A @156` — Aprovar V4

- **Original JP:** それはこっちのセリフだ！　写真を整理してたらおまえが瀬菜ちゃんの胸を見てる写真が大量に出てきたんだよ！
- **PT anterior:** ...descobri que tem um monte de fotos suas secando os peitos da Sena-chan!
- **PT V4:** ...apareceu um monte de fotos suas olhando para os peitos da Sena-chan!
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** 'Olhando' é mais literal para 見てる, mas 'secando' é gíria brasileira estabelecida e pode adequar-se ao contexto de encarar peitos. Aprovar V4 sem classificar a anterior como erro obrigatório.

### 34. `_GSEN_0027E @13` — Aprovar V4

- **Original JP:** 結局、おっぱいカウントダウンは止まったまま。＿あれから最後の１カウントを進ませるには至っていない。
- **PT anterior:** ...não consegui fazer o cronômetro avançar esse último número.
- **PT V4:** ...não consegui avançar esse último ponto da contagem.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** カウントダウン remete a contagem regressiva; 'cronômetro' cria um instrumento não citado. 'Ponto da contagem' é pouco elegante, mas compreensível.
- **Alternativa / ressalva:** Alternativa opcional: '...não consegui avançar a contagem nem um único passo'.

### 35. `_GSEN_0027E @15` — Aprovar V4

- **Original JP:** 結局、おっぱいカウントダウンは止まったまま。＿あれからカウントを進ませるには至っていない。
- **PT anterior:** ...não consegui avançar nem mais um número.
- **PT V4:** ...não consegui avançar a contagem.
- **Classificação do relatório:** OPCIONAL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A V4 elimina ênfase não explícita em カウントを進ませる; as duas versões são aceitáveis.

### 36. `_GSEN_0028A @279` — Aprovar V4

- **Original JP:** も、揉まねーよ！
- **PT anterior:** N-não vou apalpar!
- **PT V4:** N-não vou apertar!
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** SIM.
- **Parecer:** 揉む pode ser 'apertar/amassar'; usar 'apertar' junto a @280 cria uniformidade terminológica.

### 37. `_GSEN_0028A @280` — Ajustar V4 antes da integração

- **Original JP:** いや、いずれ揉むけど。＿でもまだ揉まねーよ？
- **PT anterior:** Não, quer dizer, eu vou apertar mais cedo ou mais tarde. Mas não agora.
- **PT V4:** Não, quer dizer, eu vou apertar mais cedo ou mais tarde. Mas ainda não, tá?
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** SIM.
- **Parecer:** A versão anterior ('não agora') já transmitia pragmaticamente まだ; a melhora não é indispensável. 'Tá?' transmite interlocução que pode não ser intencional.
- **Alternativa / ressalva:** Não, quer dizer, vou apertar mais cedo ou mais tarde. Mas ainda não vou apertar, viu?

### 38. `_KIFK_0003A @86` — Ajustar V4 antes da integração

- **Original JP:** 超めんどくさそうにぬってたし。ちっともドキドキしてなかったじゃん
- **PT anterior:** Você passou o óleo com uma cara de quem estava com um saco enorme. Nem ficou excitado...
- **PT V4:** Você passou o óleo com uma cara de quem estava com um saco enorme. Nem ficou nervoso...
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** ドキドキ descreve palpitações por nervosismo, emoção ou atração, não apenas ansiedade. 'Nervoso' pode suprimir o subtexto afetivo, assim como 'excitado' pode exagerá-lo.
- **Alternativa / ressalva:** Você passou o óleo com uma cara de quem estava com um saco enorme. Seu coração nem chegou a disparar!

### 39. `_KIFK_0007A @120` — Aprovar V4

- **Original JP:** ｛150：ロリコンばんざい！！！｝
- **PT anterior:** ｛150：Viva as lolicons!!!｝
- **PT V4:** ｛150：Viva o lolicon!!!｝
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** ロリコン não designa um grupo de garotas ('as lolicons'); o singular 'o lolicon' preserva o conceito, em linha com o título correspondente.

### 40. `_LTAM_0000A @138` — Aprovar V4

- **Original JP:** ……ひなちゃんと、たまちゃんかぁ……じゅるっ
- **PT anterior:** ...A Hina-chan e a Tama-chan, hein... *slurp*
- **PT V4:** ...Hina-chan e Tama-chan, hein... *slurp*
- **Classificação do relatório:** OPCIONAL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Sem artigo antes do nome é opção válida; a forma com artigo também é natural em várias variedades do português brasileiro. Mudança puramente estilística.

### 41. `_LTAM_0000A @164` — Aprovar V4

- **Original JP:** 妹が取って喰われるかもしれないって、思われているんだろう。
- **PT anterior:** Ela deve estar achando que as irmãs dela podem ser raptadas e devoradas pela Kirino.
- **PT V4:** Ela deve estar achando que as irmãzinhas podem ser raptadas e devoradas pela Kirino.
- **Classificação do relatório:** RECOMENDADA. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** A versão V4 é mais enxuta e consistente com 'irmãzinhas' na cena, desde que o referente Kuroneko esteja claro no bloco anterior.

### 42. `_LTAM_0001A @354` — Aprovar V4

- **Original JP:** 日向ちゃんにまで、いかがわしい目を向けおって。
- **PT anterior:** Até pra Hinata-chan você lança esses olhares indecentes.
- **PT V4:** Até pra Hinata-chan ela lança esses olhares indecentes.
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** No contexto descrito no relatório, o alvo do pensamento é Kirino, terceira pessoa; 'ela' corrige a referência de 'você'. Dependente da atribuição de falante adjacente reportada.

### 43. `_LTAM_0003A @1` — Aprovar V4

- **Original JP:** ロリコン万歳！
- **PT anterior:** Viva as Lolicons!
- **PT V4:** Viva o Lolicon!
- **Classificação do relatório:** INDISPENSÁVEL. **Teste PPSSPP reportado:** NÃO.
- **Parecer:** Mesmo problema de #39; 'Viva o Lolicon!' harmoniza título e grito sem inventar plural feminino.

## Pendências externas às 43 alterações

### `_FAYA_0028A` — 店員 (atendente)

店員/店員さん não fixa gênero. A tradução inglesa com *she* não determina o japonês; o texto PT com "o vendedor"/"ele" também impõe gênero. Antes de decidir, consultar áudio e eventuais pistas visuais. Sem confirmação, é preferível reescrever os trechos para evitar pronomes marcados, quando couber: "quem estava atendendo", "a pessoa do balcão". Não há material suficiente para escolher masculino ou feminino.

### `_DSAO_0019A @124` — "maninha" × "mana"

O japonês お姉ちゃん indica irmã mais velha; "maninha" pode ser diminutivo carinhoso de irmã de qualquer idade em PT-BR, mas pode sugerir irmã mais nova. "Mana" é solução menos ambígua, embora perca o contraste explícito de idade do JP. **Recomendação:** aceitar "mana" por segurança contextual, se consistente com o tratamento da personagem no restante do jogo.

## Limites e encaminhamento

1. Verificar o `GLOSSÁRIO` efetivo antes de obrigar a equivalência でござる → "deveras", o uso de kkk, a normalização de reticências e honoríficos; o relatório cita regras, mas o glossário não foi anexado.
2. Aplicar as correções por chave `cena + @idx`, e não pelo `n` divergente do relatório.
3. Revisar e testar no PPSSPP as alterações em aberto. A auditoria anterior informa 13 verificadas e 30 não verificadas; não houve testes adicionais nesta revisão.
4. O julgamento é editorial, não autorização automática para sobrescrever arquivos protegidos ou fazer build.

### Referências lexicais externas pontuais

- Kotobank / Shogakukan, verbete 手取り足取り (orientar/ensinar minuciosamente): https://kotobank.jp/word/手取り足取り-573134
- Yomiuri TV, explicação de つゆだく como caldo/molho abundante: https://www.ytv.co.jp/michiura_time/contents/202407/65hp3p5m0c4wm5vf.html
