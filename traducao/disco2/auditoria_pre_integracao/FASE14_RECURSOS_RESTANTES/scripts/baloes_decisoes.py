#!/usr/bin/env python3
"""Fase 14: decisão de texto dos 91 balões de réplica do Disco 2 (Claude, revisão automatizada — não humana).

Para cada balão: JP lido na própria imagem (capturas/baloes/jp_*.png; confere com 2b_BALOES_REPLICA_91.tsv), EN lido na
imagem da ISO inglesa (capturas/baloes/en_*.png), fala de réplica e contexto pelo mapa dos blocos 1400
(_trabalho/mapa_baloes.txt, scripts/contexto_baloes.py), precedente aprovado do Disco 1 (traducao/disco1/sistema/tukkomi.tsv)
e proposta de 09/11. Critério de conteúdo do projeto (RELATORIO_GERAL §4): balão cuja fala de referência é de escopo
OBJETIVA (conteúdo sexual/sugestivo envolvendo menores; Fase 13 base_2610) não é traduzido aqui — fica PENDENTE.
Pontuação: a do JP (como no Disco 1); ? quando o JP é pergunta com か/の sem ？ (o PT precisa do sinal).
Saída: _trabalho/baloes_decisoes.json
"""
import json
from pathlib import Path

F14 = Path(__file__).resolve().parents[1]

# imagem: (EN lido na imagem, PT final ou None, fundamento)
D = {
    "BKIR_0004TA": ("There's no such thing!", "Claro que não",
                    "んなわけあるか = 'nem pensar/claro que não'; mesmo JP de CKUR_0009TC (fala @117 'Claro que não!') e precedente "
                    "aprovado do Disco 1 (TKA0136B んなわけあるかぁ → 'Claro que não!'); o JP não tem '!'. Contexto: Kanako diz que a "
                    "Kirino 'contou tudo' (que ele é o namorado dela); a fala que segue é 'Peraí!'"),
    "BKIR_0004TB": ("That's wrong!", "Tá errado!",
                    "違う！ aqui é 'errado': a fala que segue é @136 'Só o final tá errado!!' (Kanako resume a situação e erra o "
                    "final); 'Não é isso!' (09/11) não casa com a fala; o EN também diz 'That's wrong!'"),
    "BKIR_0013TA": ("We're dating.", "A gente tá namorando", "= @39 'a gente tá namorando.'; precedente do Disco 1 TKF0043D 付き合ってる → 'A gente tá namorando'"),
    "BKIR_0020TA": ("Don't act like someone else!", "Esse bordão é dos outros!",
                    "人の芸風だろ！ = 'esse é o estilo (bordão) de outra pessoa!'; fala @37 'Não copia o bordão dos outros!'"),
    "BKIR_0020TB": ("It's a lie, stupid.", "É mentira, boba", "@70 'É mentira, óbvio, sua boba.' (dita à Sena: feminino com base no JP/contexto, @72)"),
    "BKIR_0023TA": ("Is your head okay?", "Tá bem da cabeça?", "= @44 'Você tá bem da cabeça?' sem o sujeito (o JP também omite)"),
    "BKIR_0030TA": ("We won't break up!", "A gente não vai terminar!",
                    "別れない！; fala @46 'A gente não vai terminar, então tudo bem.' (escopo COMPLETA: namoro, lido na Fase 13)"),
    "BKIR_0030TB": ("I won't!", "Não vou—!!", "しねぇ――よ!!; fala @105 '｛150：Não vou—!!!｝' (resposta a 'ele pode ficar balançado/trair')"),
    "CKUR_0001TA": ("I wanna talk now.", "Quero falar agora", "= @41 'Eu quero falar agora.' sem o sujeito"),
    "CKUR_0001TB": ("That's not it!", "Não é isso", "そうじゃない; fala @91 'Não é nada disso!'; o JP do balão não tem '!'"),
    "CKUR_0001TC": ("Hey, you okay!?", "Ei, tá tudo bem!?", "おい、大丈夫か!?; fala @132 'Ei, Kuroneko. Tá tudo bem?'"),
    "CKUR_0005TA": ("I feel the same way.", "Concordo", "= @33 'Concordo. ...'"),
    "CKUR_0005TB": ("Let's go to the electronics shop.", "Vamos numa loja de eletrônicos?",
                    "電器屋にでも行くか (か = convite/pergunta); = @63 'Vamos numa loja de eletrônicos? ...'"),
    "CKUR_0005TC": ("I'll pay.", "Eu pago", "俺が払うよ; fala @94 'Esta eu pago.'"),
    "CKUR_0009TA": ("Yeah.", "Quero",
                    "おう responde a @34 'もしかしてあなた……私と撮りたいの？' (quer tirar foto comigo?); a fala @37 é 'Q-quero.' — "
                    "'Sim' (Disco 1, おう！) também serviria, mas 'Quero' casa com a fala"),
    "CKUR_0009TB": ("I think you're plenty cute.", "Acho que já tá bem fofa", "十分可愛いと思う; fala @68 'Acho que você já tá bem fofa assim.' (Kuroneko: feminino)"),
    "CKUR_0009TC": ("No way!", "Claro que não", "= @117 'Claro que não! ...'; mesmo texto de BKIR_0004TA (mesmo JP)"),
    "CKUR_0016TA": ("It's fine then", None, "PENDENTE: fala de referência @35 de escopo OBJETIVA (conteúdo sexual + droga); critério de conteúdo"),
    "CKUR_0016TB": ("It's nothing", None, "PENDENTE: fala @71 de escopo OBJETIVA; critério de conteúdo"),
    "CKUR_0016TC": ("It's a misunderstanding!", None, "PENDENTE: fala @100 de escopo OBJETIVA; critério de conteúdo"),
    "CKUR_0020TA": ("You're not foolish", "Que nada",
                    "そんなことない responde a @31 'Eu de agora há pouco parecia uma palhaça......'; = @38 'Que nada.' (fala fora das "
                    "2.610, já oficial)"),
    "CKUR_0020TB": ("I saw nothing", None, "PENDENTE: fala @65 de escopo OBJETIVA (tema sexual envolvendo menor); critério de conteúdo"),
    "CKUR_0020TC": ("Of course", None, "PENDENTE: fala @91 de escopo OBJETIVA; critério de conteúdo"),
    "DSAO_0003TA": ("Why did you run off?", "Por que você fugiu?", "なんで逃げた？; fala @33 'Por que você fugiu assim, do nada?'"),
    "DSAO_0003TB": ("Just come as Bajeena", "Era só vir de Bajeena", "= @100 'Era só vir de Bajeena, ué.' ('Bajeena' = forma usada nas cenas, 34 ocorrências)"),
    "DSAO_0025TA": ("You guys", "Em vocês",
                    "おまえら responde a @36 '今度はいったい、どなたにお節介を焼くのでしょう？' (em quem vai se meter); = @39 'Em vocês.'"),
    "EMAN_0002TA": ("Leave it to me", "Deixa comigo", "まかせとけ; = @40 'Deixa comigo! ...'"),
    "EMAN_0002TB": ("That will be Manami", "Isso é a Manami",
                    "それは麻奈実だな responde a 'você não tinha alguma coisa que queria comprar?' (@81); = @86 'Isso é a Manami.'"),
    "EMAN_0002TC": ("I have nothing in mind", "Não decidi nada", "特に決まってない; = @130 'Não decidi nada.'"),
    "EMAN_0008TA": ("Manami's imagining things", "É impressão sua, Manami", "= @33/@189"),
    "EMAN_0008TB": ("Extremely nervous", "Meu coração disparou", "すげードキドキした; = @78/@234"),
    "EMAN_0008TC": ("Wanna go again?", "Quer ir ver de novo?", "また見に行くか？; fala @110 もう一度見に行くか？ 'Quer ir ver de novo?'"),
    "EMAN_0015TA": ("Why are you saying this now?", "Nem precisa dizer isso agora",
                    "今頃そんなこと言わなくても = 'nem precisava dizer isso agora'; a fala @35 é 'Por que esse obrigada agora?' "
                    "(Manami agradeceu por uma lembrança antiga)"),
    "EMAN_0015TB": ("Do I have to answer?", "Tenho que responder?", "答えなきゃダメか？; fala @74 'T-tenho que responder?'"),
    "EMAN_0015TC": ("Somewhere else?", "Outra parte......",
                    "別のところを…… (massagem: 'o pé melhorou?' @128); fala @137 'Mais que o pé, outra parte é que......' e Manami "
                    "responde 'Ombro? Lombar?' (@139). O balão mantém a mesma ambiguidade do JP e da fala, sem explicitar nada. "
                    "Personagens já fora do ensino médio (@29 高校んとき 'no ensino médio'), então a cena não envolve menores: "
                    "decisão tomada (estava como DECISÃO HUMANA em 09/11)"),
    "EMAN_0018TA": ("Rokuon-ji Temple", "É o Rokuon-ji", "鹿苑寺だな; fala @41 'Essa eu sei. Rokuon-ji, né?'"),
    "EMAN_0018TB": ("No, that's wrong!", "Não, não foi", "いや、違うだろ (sobre quem construiu o Kinkaku-ji, @71–74); = @68/@235 'Não, não foi.'"),
    "EMAN_0018TC": ("It's 1394, right?", "Foi em 1394, não?", "１３９４年だろ？; = @107/@274"),
    "EMAN_0023TA": ("Like an evil magistrate?", "Tipo magistrado corrupto?", "= @44/@250"),
    "EMAN_0023TB": ("You almost fell!", "Você quase caiu, né", "落ちそうになっただろ; fala @84 'Você quase caiu de verdade, né.'"),
    "EMAN_0023TC": ("Of course.", "Claro", "もちろんだ; fala @115 'Claro que vamos. ...'"),
    "FAYA_0005TA": ("Naturally", "Claro", "勿論だ; fala @39 'Claro. ...'"),
    "FAYA_0005TB": ("For Kirino's sake", "É pela Kirino", "桐乃のためだ; fala @83 'Isto também é pela Kirino.'"),
    "FAYA_0005TC": ("I really wanted to see it", None, "PENDENTE: fala @112 de escopo OBJETIVA (fantasia reveladora, Ayase); critério de conteúdo"),
    "FAYA_0009TA": ("Of course I love you", "Claro que gosto",
                    "もちろん好き responde a @34 '……今、好きって言ってくれたら' (se você dissesse agora que gosta de mim); a fala "
                    "@40 é 'A única de quem eu gosto é você...!'; o JP omite o objeto e o PT também (escopo COMPLETA: romance)"),
    "FAYA_0009TB": ("In that case...", "Então......", "それじゃあ……; = @66 'Então...' (…… → '......', GLOSSARIO; precedente TKG0014C 'Assim......')"),
    "FAYA_0009TC": ("Now I'm curious", "Fiquei curioso", "気になる; fala @106 'Não para no meio. Fiquei curioso, né?' (Kyousuke: masculino)"),
    "FAYA_0013TA": ("If no one's around...", "Sem ninguém olhando......", "人目がなければ……; fala @34 'Quer dizer que, sem ninguém olhando, você deixa?'"),
    "FAYA_0013TB": ("I really can't?", "Não pode mesmo?", "本当にダメ？; fala @63 'Escuta, não pode mesmo?'"),
    "FAYA_0013TC": ("The shade of that tree", "Ali na sombra da árvore", "そこの木陰で; fala @88 'Então, ali na sombra da árvore?'"),
    "FAYA_0017TA": ("I'm looking at Ayase", "Tô olhando pra Ayase", "あやせを見てる; fala @37 'É que agora eu tô ocupado olhando pra Ayase.'"),
    "FAYA_0017TB": ("Hold your hand...", "Segurar a sua mão......", "手を握っても……; fala @75 '......Posso segurar a sua mão?'"),
    "FAYA_0017TC": ("Let's hug each other", "Quer que eu te abrace?", "抱きしめてやろうか (か = oferta); fala @105 'Então, quer que eu te abrace?'"),
    "FAYA_0025TA": ("Sorry", "Foi mal", "悪かったよ; = @39 'Foi mal.'"),
    "FAYA_0025TB": ("That swimsuit looks good on you.", "Ficou bem de roupa de banho",
                    "水着、似合ってるぞ; fala @70 'Essa roupa de banho ficou bem em você.' ('roupa de banho' = termo desta cena); o JP "
                    "omite o sujeito (a Ayase) e o PT também"),
    "FAYA_0025TC": ("Of course I'd follow Ayase!", "Claro que a Ayase", "あやせに決まってる; fala @108 'Óbvio. Claro que eu ia atrás de você, Ayase.'"),
    "GSEN_0001TA": ("It's not an excuse!", "Não é desculpa!", "言い訳じゃねーって (insistência, balão de espinhos); fala @32 'Não é desculpa, aquilo foi força maior!'"),
    "GSEN_0001TB": ("I don't mean it that way!", "Não era essa a intenção",
                    "そういうつもりじゃない; fala @48 'N-não, não era essa a intenção...'; Disco 1 TKG0038A そういうつもりじゃ → 'Não foi o que eu quis dizer'"),
    "GSEN_0001TC": ("A-Ah... It doesn't happen often", None, "PENDENTE: fala @68 de escopo OBJETIVA (Sena, sugestivo); critério de conteúdo"),
    "GSEN_0005TA": ("That's a huge problem!", None, "PENDENTE: fala @49 de escopo OBJETIVA (Sena, sugestivo); critério de conteúdo"),
    "GSEN_0005TB": ("He might have his reasons", "Ele pode ter os motivos dele",
                    "あいつにも事情があるのかも (かも = talvez); fala @85 '...mas ele deve ter os motivos dele, não acha?'"),
    "GSEN_0005TC": ("You're guilty of it too!?", "Você também fez!?", "おまえもしたのかよ!?; = @111 'Você também fez isso!?' (fala fora das 2.610, já oficial)"),
    "GSEN_0009TA": ("Support", "Apoio", "サポート; fala @53 'O de apoio, digamos.'"),
    "GSEN_0009TB": ("Play tester", "Testador", "テストプレイヤー; @84/@116/@119 'testador'"),
    "GSEN_0009TC": ("His life points are zero", "Tá com a vida zerada",
                    "ライフがゼロだぞ (o JP omite de quem); fala @166 '...a vida do Makabe-kun tá zerada.'"),
    "GSEN_0013TA": ("Will you stop it already!?", "Ah, chega, para com isso!!",
                    "あーもういいかげんにしろよ!!; = 1ª frase da fala @37 'Ah, chega, para com isso!! O Akagi não é meu namorado!' "
                    "(decisão tomada: estava como DECISÃO HUMANA em 09/11)"),
    "GSEN_0013TB": ("Is there someone you like?", "Gosta de alguém?",
                    "好きな奴とかいるのか？; a fala reparte a pergunta (@88 '...g-gosta......' / @91 'de alguém?'): o balão traz a "
                    "pergunta inteira em forma curta (decisão tomada: estava como DECISÃO HUMANA em 09/11)"),
    "GSEN_0013TC": ("That's the main part!?", "Essa é a parte principal?", "そこがメインかよ？; = @120"),
    "GSEN_0017TA": ("Calm down", "Calma, calma", "まあまあ; fala @20 'Calma, calma, não fica tão irritada.'"),
    "GSEN_0017TB": ("I'm used to dealing with Akagi", "Tô acostumado com o Akagi",
                    "赤城の扱いには慣れてるからな; fala @47 'Bom, eu tô acostumado a lidar com o Akagi.' (forma curta)"),
    "GSEN_0017TC": ("Kuroneko said the same", "A Kuroneko também disse, né?", "黒猫も言ってただろ？; = 1ª frase de @76"),
    "GSEN_0020TA": ("Aren't they fine?", "Não tem problema, né?", "別にいいんじゃねえの？; fala @32 'Acho que não tem problema, né?'"),
    "GSEN_0020TB": ("Cute, I guess.", "Acho que é fofa", "可愛いんじゃねーかな; falas @55–56 'A Sena é...... bom...... f...... fofa, não......?'"),
    "GSEN_0020TC": ("Why wouldn't it be?", "Claro que pode", "いいに決まってるだろ; fala @87 'Isso...... é claro que pode.'"),
    "IYAM_0003TA": ("Whatever's fine", "Tanto faz", "どっちでもいい; = @33 'Tanto faz. Yamineko ou Kuroneko.'"),
    "IYAM_0003TB": ("I'm worried", "Tô preocupado com você", "おまえが心配; fala @53 'Eu tô preocupado com você.'"),
    "KIFK_0001TA": ("Date", "Encontro", "デート (balão da Kanako); fala @51 '...A Kanako, hoje, tem encontro...'"),
    "KIFK_0001TB": ("A Guy", "Homem", "男; fala @92 'Óbvio que é homem, né? É encontro.'"),
    "KIFK_0001TC": ("Kyousuke", "Kyousuke", "京介; = @121 'O Kyousuke.'"),
    "KIFK_0006TA": ("(laughs)", "(risos)", "（笑） = notação escrita de riso; equivalente escrito em PT '(risos)'; o Kyousuke reage com 'Pff!' (@39)"),
    "KIFK_0006TB": ("Lolicon", "Lolicon",
                    "ロリコン: só o termo, decidido na Fase 13 (L1/L2: 'lolicon'; fala @60 '...despertei como um lolicon.'); "
                    "nenhuma leitura nova de conteúdo"),
    "KIFK_0019TA": ("...Hello", "......E aí", "……ども; = @30 '......E aí.'"),
    "KIFK_0019TB": ("Something like that", "Mais ou menos", "そんなとこ; fala @85 '......Bom, mais ou menos.'"),
    "KIFK_0019TC": ("Teach me how to cook", "Me ensina a cozinhar", "料理教えて; fala @131 'Me ensina...... a cozinhar, por favor!'"),
    "KIFK_0028TA": ("Are you listening?", "Tá me ouvindo?", "聞いてんのか？; fala @28 'Ei, tá me ouvindo?'"),
    "KIFK_0028TB": ("It makes me sad", "Eu fico triste", "俺が哀しい; fala @54 'Porque eu fico triste, ué.'"),
    "KIFK_0028TC": ("That's irrelevant?", "Não tem nada a ver, né?", "関係ないだろ？; @88 (narração) 'Não tem nada a ver, tem?'"),
    "KIFK_0028TD": ("Don't change the subject!", "Não muda de assunto", "話をそらすな; = @98"),
    "KIFK_0030TA": ("Ero game", None, "PENDENTE: fala @59 de escopo OBJETIVA (jogo erótico discutido com a Kanako); critério de conteúdo"),
    "KIFK_0033TA": ("WHAT!?", "O quêêê!", "なにぃ！; fala @67 '｛125：O quêêê! Como assim!?｝'"),
    "KIFK_0033TB": ("Like I care lol", "E eu com isso? kk", "知るかよｗｗ; = @141 'E eu com isso? kk' (ｗｗ → kk, CLAUDE.md)"),
}

if __name__ == "__main__":
    assert len(D) == 91
    (F14 / "_trabalho/baloes_decisoes.json").write_text(
        json.dumps({k: {"en": v[0], "pt": v[1], "fundamento": v[2]} for k, v in D.items()}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(sum(1 for v in D.values() if v[1]), "com PT;", sum(1 for v in D.values() if not v[1]), "pendentes")
