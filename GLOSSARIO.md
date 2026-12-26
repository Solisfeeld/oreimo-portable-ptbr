# GLOSSÁRIO E GUIA DE ESTILO — Oreimo PT-BR

Fonte principal: **japonês**. Referências: EN (dizzyziddy/Rinjinbu v1),
HanabiWorks (PT-BR feito sobre o EN — tradução literal do inglês, herda os
erros dele; usar só como apoio), projeto espanhol `oreimo-es-main` (feito sobre o
EN; linha `ES:` em cada unidade — consultar sempre nas ambiguidades de sujeito/pronome,
ver CLAUDE.md "Pronomes, sujeitos e referências").

Nomes de locutores: `traducao/nomes.tsv` (aplicados automaticamente).
Decisões marcadas **[provisório]** podem ser revistas pelo Mike.

## 1. Convenções gerais

| tema | decisão |
|---|---|
| Nome do grupo de tradução | **Solisfeeld** (S maiúsculo, f minúsculo) — nome próprio do **grupo** responsável pela tradução brasileira (não é uma pessoa; há uma organização no GitHub com esse nome). Usar sempre essa capitalização nas atribuições do projeto (créditos em imagens, documentação, manifestos). Nunca "SolisFeeld". URLs e nomes de arquivo mantêm a grafia própria de cada identificador (não alterar automaticamente) — Mike, 18/11 |
| Ordem dos nomes | japonesa, como no original e no EN: *Kousaka Kirino*, *Kousaka Kyousuke* |
| Romanização | a do EN: Kyousuke, Kousaka (com "ou") |
| Honoríficos | mantidos: -san, -chan, -kun, -sama, -dono, -shi (Saori usa 氏 = "-shi": Kiririn-shi, Kyousuke-shi). Formas de tratamento de irmão em contexto otaku: Onii-chan, Onii, Aniki, Ani-kun |
| Artigo antes de nomes | evitar ("é Kirino", não "é a Kirino"), salvo quando soar artificial |
| Títulos de cena (700) | frase curta, só a 1ª letra maiúscula (ex.: "Minha irmã", "Burst no quarto") |
| Reticências | `...` (três pontos; `……` JP → `...`, `…………` → `......`) — o `…` da fonte é largo. **No início da fala** (silêncio antes de falar) o padrão aplicado é `……` → `......` (1857 falas × 17 com `...`, medido em 27/10). Balões de réplica: `......` também no meio/fim (12 balões; pendente de decisão do Mike se devem seguir o `...` das falas). **R-A aprovada pelo Mike (17/12): vale para os dois discos.** Dentro da frase e no fim, `……` → `...`; silêncio que abre a fala **ou a frase seguinte** (JP `。……`) → `......` (D1: 54 × 2, medido em 22/12). Aplicada nos dois discos (D2 em 22/12; D1 em 23/12, lotes E, F e G do L5) e cobrada por `testes/teste_pontuacao_travessao_reticencias.py`. Vale também para as Dicas O.R.E. (D1: 18 tokens, 26 trocas em 26/12, T-8 v5, `traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/`; o teste não cobre as Dicas). Não duplicar a pausa entre caixas consecutivas do mesmo personagem |
| ハンデ (jogo) | "desvantagem" (a que o mais forte assume para equilibrar); AKYO_0056T: ハンデ → "desvantagem", ハンディキャップ → "contrapeso" (a piada da troca de palavra) — 28/10 |
| 誤解 (predicativo) | "é **um** mal-entendido" (com artigo: "É um mal-entendido", "Isso é um mal-entendido"); sem artigo só nas expressões fixas ("dá margem a mal-entendido") — auditoria 27/10 |
| Travessão | `—` (U+2014) para os `──`/`――` do JP; norma T1–T7 aprovada pelo Mike (17/12; `traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ/etapa2/NORMA_PONTUACAO_TRAVESSAO.md`), com uma mudança: **pausa no meio da frase = `palavra — continuação`, com espaço dos dois lados** (nunca colado). Interrupção no fim: colado (`Senão—`); retomada: colado no início (`—Hã?`); prolongamento (vogal esticada) ou traço longo no JP (`────`): `——` (23/12, L5 lotes H e I; regra V5 da regressão); nunca ponto depois do travessão. Aplicada em 22/12 (L5); regressão `testes/teste_pontuacao_travessao_reticencias.py` |
| Aspas | `"..."` para 『』 e citações; `'...'` dentro de aspas |
| 【】 | mantidos como no original (destaque de nomes de lugares/eventos) |
| Rubi `《a：b》` | não usar no PT; traduzir o sentido (ex.: 《体：てい》よく → "com uma desculpa educada") |
| Registro | coloquial brasileiro natural ("pra", "tá" com moderação), sem gírias datadas ou muito recentes; sem regionalismos fortes |
| Palavrões | intensidade equivalente à do JP; てめえ → "seu/sua peste", "desgraçado" conforme o tom |

## 1b. Risadas, gírias e memes (decisões de 17–19/10/2026, sempre por contexto)

| JP | PT-BR | nota |
|---|---|---|
| ｗ / ｗｗｗ / ｗｗｗｗ (internet: Barrage, chat, fala/narração em tom de internet) | k / kkk / kkkk | equivalente fiel; manter intensidade e função |
| 笑 / （笑）, risadas de personagem (ふふ, はは) | conforme o JP ("Fufu", "Haha"…) | |
| risada que não existe no JP | não acrescentar | |
| 兄貴 como **tratamento/chamado** (Kirino, Rinko; gritos do Barrage "兄貴いいい", "兄貴がんばれ") | Aniki | padrão do jogo |
| 兄貴 **descritivo** ("é um bom 兄貴", narração, Barrage "兄貴優しすぎる") | irmão (mais velho) | padrão do jogo |
| あんちゃん / ねーちゃん (Rock) | mano / mana | jeito de falar do Rock |
| 俺の嫁 (comentário otaku) | waifu | é o termo otaku nascido desse meme; registro de comentário |
| 京介△ (meme: △ = かっけー) | "Kyousuke é demais" | trocadilho intraduzível; evitar meme BR ("mito") que não está no JP |
| ズコー (queda cômica) | "Caí da cadeira" | recria a piada |
| 《淑女：レディ》 (Kanako, KIFK_0000A @252/@254) | lady | estrangeirismo para se fazer de fina; o Kyousuke ri disso ("\"Lady\" kkkk") |

Coloquialismos de fala comum ("pô", "ferrou", "caramba") são aceitos quando o personagem fala assim.

## 2. Termos recorrentes

| JP | PT-BR | nota |
|---|---|---|
| 人生相談 | conselho de vida | bordão da série. 『人生相談があるの』 → "Preciso de um conselho de vida." **[provisório]** |
| 妹 | irmã / irmã mais nova; **irmãzinha** quando é o tema/gênero (『妹』, 妹モノ, 妹ゲー) | |
| 妹モノのゲーム / 妹ゲー | jogo(s) de irmãzinha | |
| 兄貴 | irmão mais velho (narração); "Aniki" quando é forma de tratamento | |
| オタク | otaku | |
| ギャルゲー | galge | |
| エロゲー | eroge | |
| 美少女ゲーム | jogo(s) de garotas bonitas | "美少女ゲーム──いわゆるギャルゲー" = "jogos de garotas bonitas — os chamados galges" |
| 表の顔 / 裏の顔 | fachada (face pública) / face oculta | |
| 同志 | camarada(s) | |
| 抱き枕 | dakimakura | |
| 変態 | pervertido(a) | |
| キモい | nojento / que nojo | |
| ハンドルネーム | nome de usuário(a) / nick | |
| 中学 / 中学生 | ensino fundamental / aluno(a) do fundamental | Kirino: 14 anos |
| 高校 / 高校生 | ensino médio / colégio | Kyousuke: 18 anos neste jogo |
| níveis escolares (alternativa A, aprovada pelo Mike em 17/12) | 小学 = primário; 中学 = fundamental; 高校 = ensino médio | 中1/2/3 = 7º/8º/9º ano; 高n = nº ano do ensino médio; "colegial" = substantivo na fala; "colégio" = a escola |
| 県 | província | |
| 夏コミ / コミケ | Comiket de Verão / Comiket | |
| 秋葉原 / アキバ | Akihabara | |
| ラジ館 | Radio Kaikan | loja em Akihabara (palavra-chave O.R.E.) |
| 神ゲー | jogo divino | |
| 電波ソング | música denpa | palavra-chave O.R.E.; música bizarra/grudenta (EN: denpa song) |
| メイド喫茶 | maid café | |
| メイト | Animate | loja |
| ゆかいな仲間たち | turma divertida | |
| 後輩 / 先輩 | caloura/calouro / veterano(a) | Kuroneko é caloura de Kyousuke |
| 部活 | clube (atividade de clube) | |
| ハンドルネーム（narração） | (nome de usuária/usuário) | |
| オタクっ娘あつまれー | "Garotas Otaku, Juntem-se!" | comunidade da Saori **[provisório]** |
| ツーショット会話 | Conversa a Dois | sistema de jogo (EN: Two-Shot Conversation) **[provisório]** |
| ツッコミ（を入れる） | réplica (dar a réplica) | mecânica da Conversa a Dois (EN: retort) **[provisório]** |
| スイーツ（笑） | patricinha | insulto de Kuroneko p/ Kirino (EN: "fashion monger") |
| 地味子 | Sem-graça | apelido que Kirino dá a Manami (EN: "Plain Girl") **[provisório]** |
| 幼馴染み | amigo(a) de infância | |
| 黒いの | a de preto | como Kirino chama Kuroneko (EN: "the black one") |
| シスコン | siscon | |
| 邪気眼（電波女） | (pirada/doida) do olho maligno | insulto de Kirino a Kuroneko (chuuni) |
| 中二（病） / 厨二 | chuuni | |
| 熾天使（ウリエル） | Serafim Uriel | como Kuroneko chama Kirino |
| 堕天聖 | Santa Caída | título chuuni de Kuroneko (EN: "Fallen Angel" — impreciso) **[provisório]** |
| 人間風情 | mero(s) humano(s) | fala de Kuroneko |
| 受験生 / 受験 | vestibulando / vestibular | |
| 先輩（Kuroneko → Kyousuke） | senpai | mantido |
| キモオタ | otaku esquisitão / esquisitona | |
| メール | e-mail | (celular japonês: mensagens por e-mail) |
| 写メ | foto de celular | |
| 修羅場 (produção de doujin) | sufoco; "inferno do prazo" em CKUR_0180A (trocadilho com 修羅) | |
| 新刊を落とす | furar o lançamento | jargão de círculo |
| オフセ本 / コピー本 | livro em offset / (livro) xerocado | CKUR_0180A |
| ペンタブ | mesa digitalizadora | |
| 原稿 | original (para impressão) / manuscrito | |
| 使い魔 | familiar | chuuni da Kuroneko |
| 呪い / 契約 | maldição / pacto | chuuni da Kuroneko |
| 義妹（いもうと）, お義姉さま/ちゃん | cunhadinha; "cunhada querida" / "mana cunhada" | CKUR_0210E |
| 闇の眷属 | estirpe das trevas | chuuni da Kuroneko |
| リア充 | (alguém) de vida resolvida | |
| でかいの / ぐるぐる眼鏡 | a grandona / (a dos) óculos espiral | Kirino sobre a Saori |
| 年貢の納め時 | hora de pagar o tributo | Saori (também = enfim casar) |
| ビームサーベル | sabre de luz | |
| あんちゃん / ねーちゃん (Rock) | mano / mana | Rock → Kyousuke / Manami |
| 紅白饅頭 | manju vermelho e branco (de comemoração) | |
| 火照る (Manami) | estar "com fogo" (duplo sentido proposital) | EMAN_0044T |
| 恋に恋する | estar apaixonada pela ideia de amar | |
| 留学 | intercâmbio | Kirino |
| 大尉 (Saori Bajeena) | Capitã | patente (Quattro Bajeena, Gundam) |
| 星野きらら / プリティガーデン | Hoshino Kirara / Pretty Garden | maid e café de Akiba |
| 闇猫 | Yamineko | persona "anjo da vingança" da Kuroneko (FAYA) |
| スイーツ２号 | Patricinha nº 2 | Kuroneko → Ayase |
| ラブタッチ / あやかちゃん | Love Touch / Ayaka-chan | game do 1º jogo |
| 全年齢版 | versão livre (para todas as idades) | |
| まなちゃん | Mana-chan | Kirino criança → Manami |
| ざんねん　きょうすけの　ものがたりは… | —QUE PENA! A AVENTURA DE KYOUSUKE TERMINOU AQUI! | paródia de Dragon Quest (game over) |
| 沙織編 títulos ～でござる | "Rota Saori · Do/Da…", "…, deveras" | registro arcaico |
| お土産 | lembrancinha | |
| ご当地メルル | Meruru regional | palavra-chave O.R.E. 【Meruru regional】 (edição temática de cada região) **[provisório]** |
| モテモテ | Popularíssimo | palavra-chave O.R.E. 【Popularíssimo】 **[provisório]** |
| 縁結び（の滝） | (cachoeira) casamenteira | Kiyomizu-dera, Cachoeira Otowa |
| 陰陽師 | onmyoji | Abe no Seimei (o JP do diálogo grafa 安倍清明; a figura histórica é 安倍晴明) |
| 幼馴染み（腐れ縁） | amizade de longa data, inseparável | |
| ラブリーマイエンジェルあやせたん | Lovely My Angel Ayase-tan | mantido em inglês, como o katakana |
| 人聞きの悪い | (dizer algo) que pega mal | |
| 男の娘（オトコノコ） | otokonoko (menino-menina) | GIFG_0016A; mantido |
| にわか（オタク） | otaku de araque | |
| カメコ | fotógrafos amadores | |
| 聖地巡礼 | peregrinação aos lugares sagrados | locais reais de anime |
| ～なう | "now" | moda do Twitter |
| 往年のギャグ「死刑！」 | "pena de morte" | provável alusão a Gakideka |
| 腐女子 / ＢＬ | fujoshi / BL (Boys' Love) | |
| ゲー研 | clube de games | clube do Kyousuke e da Sena |
| 旅館を探検 | Explorar a pousada | palavra-chave O.R.E. |
| 裏の顔 | face oculta | palavra-chave O.R.E. (envpsp 2722) |
| 裏伏見稲荷 | Fushimi Inari Oculto | HKYM |
| マネージャー (Kanako) | empresário | o Kyousuke fingindo ser agente da Kanako |
| 魔空間 | espaço demoníaco | esconderijo otaku da Kirino |

## 3. Títulos de obras dentro do jogo

| JP | PT-BR | nota |
|---|---|---|
| 星くず☆うぃっちメルル | Hoshikuzu ☆ Witch Meruru | romanizado (EN: "Stardust ☆ Witch Meruru") **[provisório]** |
| 妹メーカーEX | Imouto Maker EX | |
| しすしす / 妹×妹～しすこんラブすとーりぃ～ | SisSis / "Sister×Sister ~Siscon Love Story~" | (EN: Sis×Sis). Palavra-chave O.R.E. 【しすしす】 = 【SisSis】 |
| ゴッドイーターバースト | God Eater Burst | jogo real, mantido |
| 真妹大殲シスカリプス (シスカリ) | Shin Imouto Taisen Siscalypse ("Siscaly") | conferir grafia do EN/anime ao traduzir |
| 妹と恋しよっ♪ | Imouto to Koi Shiyo♪ | romanizado **[provisório]** |
| カス妹 / おにぱん | Kasu-Imo / Onipan | títulos fictícios romanizados **[provisório]** |
| 妹都市（マイシティー） | "My City" | romance de celular da Kirino neste jogo |
| ちょっぴりアレなメガネっ娘のヒミツ☆ | "O segredo meio assim da garota de óculos☆" | |
| 触手妹 (魔導院レイカ) | Irmãzinha Tentáculo (Madouin Reika) | personagem de Siscaly |
| りんこ / りんこりん / みやび | Rinko / Rinko-rin / Miyabi | irmãs de SisSis |

## 4. Personagens e modo de falar

| personagem | fala no JP | como reproduzir |
|---|---|---|
| Kyousuke | masculino, informal, irônico (俺, おまえ, ～だろ) | coloquial, sarcástico na narração |
| Kirino | adolescente, ríspida, gírias (あたし, あんた, キモ, ～じゃん, っしょ) | coloquial jovem; "você" com atitude; "nojento", "né?" |
| Kuroneko | arcaico/teatral, chuuni (私, ～わ, ～かしら) | formal, levemente rebuscado, frases secas |
| Saori | otaku com fala de samurai (拙者, ～でござる, ～ですわ quando sem óculos) | pomposa/arcaica ("esta humilde pessoa"); manter o contraste quando ela muda de modo ; sem óculos/ao telefone: わたくし e 京介さん → "eu", "Kyousuke-san", tom de dama |
| Manami | gentil, calma; chama Kyousuke de きょうちゃん | "Kyou-chan"; tom doce |
| Ayase | educada (です/ます) mas agressiva com Kyousuke; chama-o de お兄さん | educada + cortante ("Morra, por favor."); "Onii-san" |
| Kanako | delinquente, rude, idol de evento (Meruru) | coloquial rude; fala de si na 3ª pessoa ("a Kanako") |
| Daisuke (pai) | severo, seco | formal/seco |
| Akagi Kouhei | colega de classe de Kyousuke, galhofeiro, siscon (irmã Sena no 1º ano) | coloquial, provocador ("o casalzinho") |
| Akagi Sena | irmã do Akagi, fujoshi, do clube de games | educada com "Kousaka-senpai"; chama o irmão de "Onii-chan" |
| Irmãs da Kuroneko (姉 = Hinata, primário; 妹 = Tamaki, jardim) | Hinata: moleca, ルリ姉, 高坂くん; Tamaki: polida infantil (～ですよ), おねぇちゃん, おにぃちゃん | "Ruri-nee", "Kousaka-kun"; Tamaki: "Onee-chan" (para Hinata), "Onii-chan" (Kyousuke) — mesma convenção de honoríficos |
| Outras irmãs mais velhas (aprovado pelo Mike, 22/12) | Saori → Kaori: 姉さん; Kanako → Kanata: 姉貴 | "Nee-san" e "Aneki" quando chamam a irmã; "a minha irmã" em 3ª pessoa. Nunca "mana" para elas (confunde com "Mana-chan", da Manami) |

## 4b. Títulos de rota e de capítulo

| JP | PT-BR |
|---|---|
| 〇〇編・ | Rota 〇〇 · |
| 俺の妹が〜わけがない | Não tem como minha irmã… (eco do título da série) |
| 俺の妹がこんなに可愛いわけがない (título da série / O.R.E.) | **Não tem como minha irmã ser tão fofa assim** **[provisório]** |
| 〜Ｇ (cenas "G") | mesmo título + " G" |
| ｉｆ・極悪桐乃編 | if · A Kirino malvada |
| ｉｆ・とある京都面妖編 | if · Um certo mistério em Kyoto |
| ｉｆ・禁断の百合編 | if · Yuri proibido |
| ｉｆ・ロックなロック編 | if · Um Rock bem rock |
| 加奈子編 | Rota Kanako |
| ｉｆ・友情の赤城編 | if · A amizade do Akagi |
| ｉｆ・兄と妹の事情編 | if · As circunstâncias de irmão e irmã |

Apelidos/insultos recorrentes: クソ猫 = "gata dos infernos"; 邪気眼厨二病女 = "pirada do olho
maligno, chuuni"; 田村先輩（ベルフェゴール） = "Belphegor" (Kuroneko sobre Manami); 痴話喧嘩 (Kirino×Kuroneko)
= "brigar como namoradas".

## 5. Trocadilhos e referências registrados

| cena/linha | JP | decisão |
|---|---|---|
| AKYO_0010A título | バーストする部屋 (God Eater **Burst** + Kirino irrompendo) | "Burst no quarto" |
| AKYO_0010A @124 | “きょうちゃん” (Kuroneko imita Manami) | "Kyou-chan" entre aspas |
| BKIR_0070A @33 @167 @269 | 凶介 (em vez de 京介: 凶 = "azar/mau") nas falas da Saori no chat | mantido "Kyousuke-oniisama" (19/10, decisão fundamentada): alfinetada só gráfica (mesma leitura, sem voz, ninguém reage); o PT não tem grafia homófona e qualquer adaptação viraria apelido visível que o JP não tem. Perda registrada em NT |
| BKIR_0102A @91 | 本気と書いてマジ | "Sério com S maiúsculo" |
| BKIR_0120A @85 | プライスレス (literal) | "não tem preço... no sentido literal" |
| BKIR_0125A @255 | 筋金入り→鉄筋入り | "siscon de ferro! Não, de concreto armado!" (鉄筋 = vergalhão de concreto armado) |
| BKIR_0125A @334 / 0160E @338 | あたしの兄貴がこんなにかっこいいわけ… / 俺の妹がこんなに可愛いわけがない | "Não tem como o meu irmão ser... tão legal assim" / "Não tem como minha irmã ser tão fofa assim" |
| BKIR_0083T @89 | ……ねえ (Kyousuke, ramo sem réplica) | "......Ei..." (decisão provisória do Mike, 19/10: repreensão). Em revisão: a sequência @93 「聞こえないんですケド？」 → @146 「…って言ったんだよ！」 favorece ねえ = fim de 言わねえ (ver NT) |
| AKYO_0000A @217 | 兄くん | "Ani-kun" (referência a *Sister Princess*); EN errou ("Nii-kun") |

## 6. Erros do EN/HanabiWorks já identificados (não copiar)

| cena @unidade | erro |
|---|---|
| AKYO_0000A @85 | 子ども向けアニメ = anime **para** crianças (EN: "impróprio para crianças") |
| AKYO_0000A @116 | quem se esforça é Kyousuke (EN: "Working herself up") |
| AKYO_0000A @187 | "dias de dar úlcera" (EN: "vida massacrada") |
| BKIR_0125A | ~36 falas cortadas no EN (ver FORMATOS.md §5) |
| GIFG_0014A @33 | o desconforto é do Kyousuke (EN: Manami "uncomfortable") |
| GIFG_0035E @80 | Kyousuke levará bronca como "irmão que ataca as amigas da irmã" (EN: as amigas ficariam bravas) |
| GIFG_0037A @122 | a fala combina com a Kirino (EN: "him") |
| IYAN_0000E @1199/@1371 | o remetente das ameaças não tem gênero no JP (EN: "he") |
| IYAN_0000E @1379 | Kirino ia deixar o celular igual ao da Ayase (EN: "Ayase borrowed") |
| MGIM_0000 @192 | 兄弟方 = irmão ou irmã da mãe (EN: "brother") |
| HKYM_0000E @87 | 魑魅魍魎 = espíritos e assombrações (EN errou o sentido) |

## 7. Interface (envpsp.dat) — termos fixos

| JP | PT-BR | nota |
|---|---|---|
| バックログ | Histórico | (EN: Backlog) **[provisório]** |
| バックジャンプ (□, Histórico) | Voltar à fala | volta a história até a fala selecionada (confirmado no jogo) |
| 表示切替 (△, Histórico; Carregar e Carregar rápido) | Trocar | no Histórico, cicla: esconde o texto → esconde toda a interface (só a imagem) → normal. Padrão único dos rodapés, D1 e D2, aprovado em 26/12 (antes "Alternar exibição" e "Trocar exibição"). O rodapé é alinhado à direita; escala e margem ficam no envpsp (FORMATOS §7) |
| 再生 (○, Histórico) | Ouvir | toca a voz da fala selecionada |
| 再生 (Músicas e Cenas) | Tocar | toca a música ou a cena escolhida; D1 e D2 iguais desde 26/12 |
| データ連動 / 引き継ぎ | conexão de dados / transferência de dados salvos | mensagens do jogo anterior; como rótulo de menu: "Conexão de dados" |
| ツーショット弾幕 / ツーショットヒント | Comentários na Conversa a Dois / Dicas da Conversa a Dois | Opções e avisos 302 |
| 遅/速, 薄/濃, 小/大 (extremos dos controles deslizantes) | - / + | o EN deixou em japonês |
| 記録メディア | cartão | (memory stick) |
| はじめから (botão do título) | "Novo jogo" | botão (imagem) traduzido em 19/10 — antes os textos citavam "Initial start", o rótulo inglês da imagem; as 4 menções no envpsp foram atualizadas |
| つづきから / インストール / おまけ / オプション / データ連動 (menu do título) | Continuar / Instalar / Extras / Opções / Conexão de dados | imagem sg_title_select (19/10); "Integração de Dados" (1 menção) → "Conexão de dados" |
| ツーショット開始 / ツーショット終了 (cut-in) | Conversa a Dois — início / fim | CUT_PCUT03/04 |
| オートセーブ / スキップ / オート (avisos) | Autossalvar / Pular / Auto | imagem sg_systex (rótulos curtos: cada um tem de caber no recorte do original) |
| インフォメーション (fluxograma) | Informações | fl_info |
| 着せ替えブロック崩し (minigame) | quebra-blocos troca-roupa | só a linha em romaji do logotipo; o logotipo JP fica |
| ミッション成功 / 完了 / 失敗 / 開始 | Missão cumprida! / Missão completa! / Missão fracassada! / Missão iniciada! | minigame |
| スタート / ヘルプ / やめる; つづける / キャラ選択 / タイトル / 次へ / リトライ | Iniciar / Ajuda / Sair; Continuar / Personagens / Título / Próxima / Repetir | minigame |
| ツッコミ画像 (balões de réplica) | texto curto coerente com a fala de réplica da cena | `traducao/disco1/sistema/tukkomi.tsv`; imagens idênticas no JP ficam idênticas (TKA0143D = TKA0020A) |
| この物語はフィクションであり… (CG200A) | Esta história é uma obra de ficção e não tem nenhuma relação com pessoas, organizações ou quaisquer outros nomes reais. | o EN tinha trocado o aviso pelos créditos da equipe inglesa |
| セーブ / ロード | Salvar / Carregar | |
| クイックセーブ / クイックロード | Salvamento rápido / Carregamento rápido | |
| オプション | Opções | |
| 決定 / 戻る | Confirmar / Voltar | |
| はい / いいえ | Sim / Não | |
| O.R.E.リスト | Lista O.R.E. | |
| 緊急回避 | Fuga de emergência | (EN: Urgent Evasion) **[provisório]** |
| フローチャート | Fluxograma | |

## 8. Disco 2 (desde 03/11/2026)

Mesmo padrão do Disco 1; nomes novos de locutores em `traducao/disco2/nomes.tsv` (os de gênero incerto estão marcados "conferir").

| JP | PT-BR | nota |
|---|---|---|
| 運命の記述 (rubi デスティニー・レコード) | Registro do Destino | mundo das fadas da abertura (_AKYO_0000A) |
| レコード / 【レコード】 | Record | os itens do Sistema O.R.E. (Order Record Effect, em inglês como no Disco 1). Kiririn: 略してレコード = "também dá pra chamar só de Record": com "Registro" a abreviação perderia a ligação com a sigla. Decidido em 03/11 |
| 稀人 (まれびと) | visitante de outro mundo | |
| きりりん / くろにゃん | Kiririn / Kuronyan | fadas da abertura; Kuronyan chama o jogador de 雄 → "macho" |
| 義妹ルート (eroge) | rota da irmã de criação | irmã sem laço de sangue; ≠ 義妹 = cunhada (CKUR_0210E, Disco 1) |
| 加奈子△ | Kanako é demais | mesmo meme de 京介△ (§1b) |
| 小学生 | aluno(a) do primário | 中学 continua "fundamental" (§2) |
| ｛N：texto｝ | **não usar no PT** (padrão definitivo do Mike, T-5, 17/12/2026): todo diálogo PT em 100 %, sem ampliação, redução ou efeito gradual, mesmo onde o JP/EN usam escala; a ênfase fica no texto (pontuação, letras repetidas) | comando de escala do motor do Disco 2 (FORMATOS §11); regressão `testes/teste_dialogos_escala_100.py`; até 17/12 a regra era "manter o comando" |
| 中学生 / 高校生 (Records) | Aluna do fundamental / Aluna do ensino médio | nomes de Record da abertura (resposta sobre a namorada) |
| 義妹バレ | descobrir que é irmã de criação | |
| セクハラ先輩 | Veterano do Assédio | apelido do Kyousuke (Sena) |
| めてお☆いんぱくと | Meteo☆Impact | música de Meruru (romanizada, §3) |
| ブラコン | brocon | como siscon |
| クソガキ (locutor) | Pestinha | uma criança; neutro |
| 迷える子羊よ | Ovelha desgarrada | Kuronyan nos teatros (finais ruins); **[provisório, 04/11]** |
| 運命の袋小路 / 袋小路 | beco sem saída do destino / beco sem saída | teatros **[provisório]** |
| それじゃ、まったね～ | Então, até a próxima~! | despedida da Kiririn nos teatros **[provisório]** |
| バッドエンド / ハッピーエンド / 死亡エンド | Bad End / Happy End / Final com Morte | "Bad End" como no Disco 1 **[provisório]** |
| 魔王様 (a Manami como obstáculo) | Lorde Demônio | par de ベルフェゴール = Belphegor **[provisório]** |
| 闇天使：ダークエンジェル | anjo das trevas | rubi não usado (§1) **[provisório]** |
| せなちー | Senachi | apelido da Sena **[provisório]** |
| SELECT / SET? / SET!! (ícones de Record, os_icon) | ESCOLHA / USAR? / USOU!! | termos do Disco 1 nas cores do Disco 2 |
| Get! (cut-ins de Record) | Pegou! | decisão do Disco 1; no Disco 2 o "Get!" é laranja → creme |
| 着せ替えブロック崩し (romaji kise kae block kuzushi) | quebra-blocos troca-roupa | legenda do minijogo (o logotipo JP fica) |

