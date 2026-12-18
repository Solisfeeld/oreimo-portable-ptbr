# T-8 v4 — textos dos 14 refinamentos pedidos pelo Mike em 17/12 (dados; usado por AG/scripts/t8_refinamento_v4_17dez.py).
# "linhas" = quebra escolhida à mão (mesmo padrão 4×360 + 3×580 u, conferido por cabe()); sem "linhas" = DP do padrão aprovado.
V4 = {
    (1, "2533"): dict(
        texto="Uma das atividades que encerram os três anos do colegial: um estudo de campo de quatro dias e três noites percorrendo "
              "Kyoto. Dá pra entender por que eu esqueci tudo isso, né? O grande evento da viagem, além do contato com a região e "
              "da história local, é falar de quem a gente gosta com os amigos depois que apagam as luzes.",
        linhas=["Uma das atividades que encerram", "os três anos do colegial: um estudo", "de campo de quatro dias e três noites",
                "percorrendo Kyoto. Dá pra entender", "por que eu esqueci tudo isso, né? O grande evento da viagem,",
                "além do contato com a região e da história local, é falar de quem",
                "a gente gosta com os amigos depois que apagam as luzes."],
        justificativa="Sugestão do Mike para すっかり忘れていたのは、みんなもわかるよね？ (\"Dá pra entender por que eu tinha esquecido tudo "
                      "isso, né?\"; \"esqueci\" para caber junto com \"percorrendo\"). 巡る volta a \"percorrendo Kyoto\" e 消灯時間後 a "
                      "\"depois que apagam as luzes\"."),
    (1, "2598"): dict(
        texto="Assim como Rock tem um carinho enorme pela Manami, será que Kirino sente o mesmo por mim...?",
        justificativa="Forma pedida pelo Mike para 桐乃も俺のことを……？ (o JP deixa o verbo implícito: \"sente o mesmo\"). "
                      "……？ no fim da fala = \"...?\" (GLOSSARIO, Reticências)."),
    (1, "2613"): dict(
        texto="Para a Kirino de agora, com amnésia, Kuroneko e Saori, que não escondem que são otakus, parecem não despertar nada "
              "além de repulsa. Mesmo sendo passageiro, eu não queria ouvir isso dela, que valoriza as amigas cem vezes mais que o "
              "irmão. Mas Kuroneko e Saori são amigas de verdade de Kirino. Se eu explicar o motivo, talvez......?",
        justificativa="オタクまるだし = otaku às claras, sem disfarce: \"que não escondem que são otakus\" no lugar de \"otakus escancaradas\"."),
    (1, "2657"): dict(
        texto="Ou seja, algo que nem uma vida inteira (e só temos uma) bastaria para realizar. Como são palavras pesadas, Saori, "
              "que as usou, deve ter uma determinação à altura. Palavras para usar com muito cuidado.",
        linhas=["Ou seja, algo que nem uma vida inteira", "(e só temos uma) bastaria para realizar.", "Como são palavras pesadas, Saori,",
                "que as usou, deve ter uma determinação", "à altura. Palavras para usar com muito cuidado."],
        justificativa="Construção sugerida pelo Mike para 一度きりの人生を使い切っても叶わない; \"(e só temos uma)\" mantém 一度きり "
                      "(a vida que só se vive uma vez). Parênteses em vez de travessões para nenhuma linha começar com \"—\"."),
    (1, "2687"): dict(
        texto="Quem nasce homem quer, pelo menos uma vez antes de morrer, estufar o peito e se gabar por aí de ter uma namorada. "
              "Desta vez, por certos motivos, Manami virou minha namorada, mas a ficha ainda não caiu.",
        linhas=["Quem nasce homem quer,", "pelo menos uma vez antes de morrer,", "estufar o peito e se gabar por aí de ter",
                "uma namorada. Desta vez, por certos", "motivos, Manami virou minha namorada,", "mas a ficha ainda não caiu."],
        justificativa="大きな顔して存在を吹聴したい = contar a todos, cheio de si, que ela existe: agora fica claro que ele quer se gabar "
                      "de ter uma namorada (\"se gabar por aí\" = 吹聴), sem \"ter algo para se gabar\"."),
    (2, "2592"): dict(
        texto="Mesmo achando que levei a vida direitinho, nunca se sabe onde tem uma armadilha escondida. ......Tipo a minha "
              "situação agora. Bom, o que eu quero dizer é—eu não gostei dela por ser do fundamental; a garota de quem eu passei a "
              "gostar é que, por acaso, era do fundamental. Isso é importante, viu? Não vai entender errado!",
        justificativa="落とし穴 = armadilha (buraco escondido no caminho): \"nunca se sabe onde tem uma armadilha escondida\" no lugar da "
                      "casca de banana."),
    (2, "2598"): dict(
        texto="A resposta a que cheguei na escolha do destino. Ao mesmo tempo, o primeiro passo que me leva a um verão cheio de "
              "reviravoltas. Com certeza, no futuro que me espera, vou ser arrastado pela Kirino mais do que nunca. Bom, não tenho "
              "outros planos mesmo, então vou fazer companhia pra ela.",
        justificativa="運命の選択の果てに、俺が選んだ答え: \"a resposta a que cheguei\" dá o 果て (chegar ao fim de um processo) sem o "
                      "estranho \"no fim da escolha\". \"Escolha do destino\" = termo das cenas para 運命の選択."),
    (2, "2603"): dict(
        texto="Namorando a Kuroneko, fiquei mais do que convencido. De quê? De que essa garota é desastrada pra caramba e se esforça "
              "de verdade. Não vem dizer que demorei. Daqui pra frente, quero ser um homem ao lado de quem a Kuroneko fique "
              "tranquila, pra ela não se afobar e sair fazendo besteira.",
        justificativa="心の底から思い知らされた: \"fiquei mais do que convencido\" mantém a intensidade de forma natural; 何がって？ = \"De quê?\"."),
    (2, "2610"): dict(
        texto="Convidar a Manami, amiga de infância e namorada há pouco tempo. Este ano nós dois prestamos vestibular... bom, eu até "
              "que estou na faixa de aprovação, e a Manami também parece tranquila. Último verão do colegial, e não vai ter "
              "outro—não é má ideia criar uma lembrança dele. Mas fazer um convite assim, todo formal, me deixa sem graça...",
        linhas=["Convidar a Manami, amiga de infância", "e namorada há pouco tempo. Este ano", "nós dois prestamos vestibular... bom,",
                "eu até que estou na faixa de aprovação,", "e a Manami também parece tranquila. Último verão do colegial,",
                "e não vai ter outro—não é má ideia criar uma lembrança dele.",
                "Mas fazer um convite assim, todo formal, me deixa sem graça..."],
        justificativa="改めて誘う = convidar formalmente (a amiga de infância de sempre): \"fazer um convite assim, todo formal\"; "
                      "照れくさい = \"me deixa sem graça\"."),
    (2, "2611"): dict(
        texto="Enfim na faculdade, graças à gentileza do avô da Manami, fomos viajar para Kyoto. Eu andava bem aflito porque a gente "
              "não avançava, então topei na hora... —quem diria que era tudo plano do vovô. Bom, graças a ele, reafirmamos o que "
              "sentimos um pelo outro... então, vá lá, um obrigado eu até dou pra ele.",
        justificativa="再確認 = \"reafirmamos\" (pedido do Mike). 感謝くらいは、しといてやるか: \"vá lá, um obrigado eu até dou pra ele\" "
                      "mantém a relutância (くらい = pelo menos; やる = concessão meio a contragosto)."),
    (2, "2614"): dict(
        texto="Convidar a minha namorada, Lovely My Angel Ayase-tan. ......Ei, você aí, sem essa de \"nojento\". No outono, em "
              "pleno vestibular, a gente deve se ver menos, então o plano é encher este verão de lembranças. E, justo agora, ela "
              "avisou por e-mail que o trabalho já vai acabar: vou buscá-la e, de quebra, tentar convidá-la sem dar bandeira.",
        linhas=["Convidar a minha namorada, Lovely My", "Angel Ayase-tan. ......Ei, você aí,", "sem essa de \"nojento\". No outono,",
                "em pleno vestibular, a gente deve", "se ver menos, então o plano é encher este verão de lembranças.",
                "E, justo agora, ela avisou por e-mail que o trabalho já vai acabar:",
                "vou buscá-la e, de quebra, tentar convidá-la sem dar bandeira."],
        justificativa="ちょうど = \"justo agora\" no lugar de \"bem a calhar\"; 減るだろう = \"deve\" (probabilidade); 誘ってみる = "
                      "\"tentar convidá-la\"; それとなく = \"sem dar bandeira\" (\"como quem não quer nada\" não cabe junto)."),
    (2, "2645"): dict(
        texto="Ultimamente me acostumei totalmente ao jeito da Kuroneko e passei a entender o que ela quer dizer. Me sinto bem "
              "confiante de que acerto boa parte das vezes. Mas, sabe? Quando ela fica estranhamente inquieta, sem sossego, aí eu "
              "não entendo nada. E justo nessas horas, mesmo perguntando, ela não responde.",
        linhas=["Ultimamente me acostumei totalmente", "ao jeito da Kuroneko e passei", "a entender o que ela quer dizer.",
                "Me sinto bem confiante de que acerto", "boa parte das vezes. Mas, sabe? Quando ela fica",
                "estranhamente inquieta, sem sossego, aí eu não entendo nada.",
                "E justo nessas horas, mesmo perguntando, ela não responde."],
        justificativa="結構な確率で当てる自信がある = confiança, não certeza: \"Me sinto bem confiante de que acerto boa parte das vezes\"."),
    (2, "2700"): dict(
        texto="Pelo visto, a Manami se dá ao trabalho de carimbar este cartão pra mim, à mão, toda vez que fica feliz. Bom, do meu "
              "ponto de vista é praticamente automático, mesmo... Aliás, logo de cara ela já carimbou demais. Assim os pontos se "
              "acumulam rapidinho e... não, melhor não pensar mais nisso. Senão não vou conseguir encarar a Manami.",
        linhas=["Pelo visto, a Manami se dá ao trabalho", "de carimbar este cartão pra mim, à mão,", "toda vez que fica feliz. Bom,",
                "do meu ponto de vista é praticamente", "automático, mesmo... Aliás, logo de cara ela já carimbou demais.",
                "Assim os pontos se acumulam rapidinho e... não, melhor não",
                "pensar mais nisso. Senão não vou conseguir encarar a Manami."],
        justificativa="\"Os pontos se acumulam rapidinho\" (pedido do Mike; 貯まる). わざわざ…押してくれる: \"pra mim\" recupera o "
                      "benefactivo くれる; para caber, sai \"a própria\" (わざわざ continua em \"se dá ao trabalho\" e \"à mão\")."),
    (2, "2719"): dict(
        texto="A Ayase agora está se esforçando pra entender o hobby da Kirino. Pensar nos amigos é ótimo... mas escolher Akiba pro "
              "encontro com o namorado, aí já é demais, né? Gosta tanto assim da Kirino, hein... Fiquei muito curioso pra saber "
              "como ficam eu e a Kirino na lista de prioridades da Ayase.",
        linhas=["A Ayase agora está se esforçando", "pra entender o hobby da Kirino. Pensar", "nos amigos é ótimo... mas escolher",
                "Akiba pro encontro com o namorado,", "aí já é demais, né? Gosta tanto assim da Kirino, hein...",
                "Fiquei muito curioso pra saber como ficam eu e a Kirino", "na lista de prioridades da Ayase."],
        justificativa="どんだけ桐乃大好きなんだ…… = \"Gosta tanto assim da Kirino, hein...\" (sugestão do Mike)."),
}
