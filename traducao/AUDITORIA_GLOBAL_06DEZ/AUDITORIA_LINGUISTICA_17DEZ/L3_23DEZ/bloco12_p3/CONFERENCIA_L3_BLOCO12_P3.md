# L3, bloco 12, parte 3: rota Kanako (`_KIFK_0010A` a `_KIFK_0016A`) — 24/12/2026

**Estado: 17 propostas (L3-952 a L3-968) APROVADAS (autonomia editorial, sem ajuste) e APLICADAS ao fonte em 24/12 (item `L3_B12_P3`, `--sem-obj`; 0 recusadas). OBJ em memória pendente na etapa local.** Bloco 12 encerrado no fonte: 12 + 27 + 17 = 56 unidades.

* Cobertura: 324 falas L3 (MAPA_L3) + 7 títulos = 331 registros. Cenas: 0010A 28, 0011A 40, 0012A 75, 0013A 34, 0014A 52, 0015A 46, 0016A 49. O `COBERTURA_L3_BLOCO12_P3.tsv` tem 336 linhas: os 331 registros e mais 5 "EXCLUÍDA" (T-5). Não há avisos de interface. Bate com o pedido.
* **Alcance real da leitura:** das 324 falas, 105 estão no `revisao_humana/` e foram só identificadas pelo script; o texto delas não foi exibido nem avaliado (na cobertura, linhas "SEPARADA"). As outras 219 foram lidas contra JP, EN e ES (onde há), sem o contexto das linhas mascaradas. O texto das T-5 também não foi exibido. Em `_KIFK_0013A` só 5 falas curtas eram elegíveis.
* **Divergência de contagem das reservadas:** o `MAPA_L3.tsv` conta 0, mas os arquivos `traducao/disco2/revisao_humana/_KIFK_0010A` a `_KIFK_0016A.tsv` listam 107 unidades (15 + 1 + 10 + 31 + 9 + 22 + 19): o título `_KIFK_0013A`@1, a T-5 `_KIFK_0013A`@37 e 105 falas L3 importadas na A6, sem aprovação humana registrada. Nenhuma recebeu proposta.
* T-5, intocadas (5): `_KIFK_0013A` @37; `_KIFK_0015A` @108, @110, @112; `_KIFK_0016A` @70.
* Separadas por critério desta leitura, sem proposta (32):
  * falas curtas de reação, vizinhas do `revisao_humana/`: `_KIFK_0013A` @20, @25, @26, @28, @64; `_KIFK_0014A` @121, @126; `_KIFK_0015A` @20, @21, @37, @97, @128;
  * contexto de namoro ou fala sugestiva com personagem menor de idade, ou fala vizinha: `_KIFK_0010A` @23, @27, @28, @29, @48, @49; `_KIFK_0011A` @88, @90, @92, @98, @100, @102; `_KIFK_0012A` @48, @385, @386, @387; `_KIFK_0014A` @118, @128; `_KIFK_0016A` @83, @84.
* Propostas: 17 (0 graves, 11 médias, 6 leves): 0010A 2, 0011A 3, 0012A 4, 0013A 0, 0014A 2, 0015A 3, 0016A 3. `ST: rev1` preservado.
* Pontuação: reticências, travessões, aspas e sinal final iguais aos vigentes em todas (conferido por script).
* Títulos: os 7 são iguais no `envpsp.tsv` (`_KIFK_0010A` 5813; `_KIFK_0011A` 5817; `_KIFK_0012A` 5821; `_KIFK_0013A` 5825; `_KIFK_0014A` 5829; `_KIFK_0015A` 5833; `_KIFK_0016A` 5837); nenhuma proposta. O `_KIFK_0013A`@1 está no `revisao_humana/` e foi só comparado por script.
* Fila humana (título/`envpsp.tsv`, gráfico/UI, máquina local): nenhum item novo.
* Layout: cada proposta medida com `construir.layout` (mesmo número de caixas do PT vigente, até 3 linhas, até 480 u; maior: 480). O medidor reproduziu 27 dos 27 valores registrados na parte 2.
* Na rodada de leitura não foram rodados o aplicador nem os testes da nuvem. Os 6 testes da nuvem e a conferência das cenas foram rodados na aplicação, antes do commit.

## Pontos decididos na aprovação

* **L3-952 ("pelos pais"):** 親 não tem possessivo no JP. O EN lê "my parents"; "pais dos outros" era interpretação do PT. A proposta deixa em aberto de quem são os pais. Aprovada.
* **L3-964:** sincroniza a lembrança com a L3-938, já aplicada. Aprovada; aspas literais preservadas, sem escape CSV na entrada.
* **L3-967:** aprovada com 480 u, no limite.
* **Separadas para revisão humana (32) e as 107 linhas do `revisao_humana/`:** intocadas nesta aplicação; ficam para a auditoria `RH_B12`.

## Lidos e mantidos de propósito

* `_KIFK_0011A`@15: "Ufa." para ふーっ, forma usada no projeto (`AKYO_0084A`@36, `_BKIR_0010A`@155), embora aqui seja suspiro de cansaço. Mesma forma em `_KIFK_0014A`@121.
* `_KIFK_0011A`@124: "por quê." com ponto, como no JP (どうして。).
* `_KIFK_0012A`@138: "conselho de vida" para 人生相談, termo do projeto.
* `_KIFK_0014A`@89: "Ela se rebelou demais." para グレすぎだろ; o Disco 2 usa "virou rebelde" em `_IYAM_0002A`@123, mas o sentido é o mesmo.
* `_KIFK_0014A`@88 e @96: "de vida resolvida" para リア充, padrão registrado na `NT:`.
* `_KIFK_0014A`@158: o "!" final não está no JP, mas a narração anterior diz que ela ergue a voz.
* `_KIFK_0015A`@80: igual a `_KIFK_0008A`@58, que a cena relembra.
* `_KIFK_0015A`@118: "Lembrem-se disto" retoma `_KIFK_0014A`@158.
* `_KIFK_0016A`@15: "frente da estação" para 駅前, padrão do projeto.

**Só registrado, sem proposta:** a risada ククク da Kuroneko é "Hehehe" em `_KIFK_0014A`@49, `_KIFK_0032A`@202 e na rota `_IYAM`, mas "Kukuku" na maioria das falas dos dois discos. スーパービッチ é "superbitch" em `_KIFK_0014A`@66 e "supervadia" em `FAYA_0033A`@95 (Disco 1).

## Propostas

### `_KIFK_0010A`

**L3-952** · MÉDIA · `_KIFK_0010A`@51 · 加奈子

- JP: あたし……いつも、親とか、大人には嫌われてばっかだからさ
- EN: Kanako「I'm always disliked by adults, my parents for example.」
- Atual: Eu... sempre sou detestada pelos pais dos outros, pelos adultos.
- Proposta: **Eu... sempre sou detestada pelos pais, pelos adultos em geral.**
- Layout: 1>1 cx; 2 lin; 357 | Eu... sempre sou detestada pelos pais, / pelos adultos em geral.
- Motivo: 親とか、大人には não fala dos "pais dos outros": o EN traz "my parents for example", e a Kanata diz em `_KIFK_0008A`@57 que as irmãs não se dão bem com os próprios pais. "Pelos pais" não acrescenta a restrição que o JP não tem, e "em geral" traz o とか.

**L3-953** · LEVE · `_KIFK_0010A`@55 · narração (Kyousuke)

- JP: バカのくせに妙にブリッコ演技が上手かったのって。
- EN: So even though she is an idiot, she's surprisingly good at faking the good-girl act.
- Atual: Aquela atuação de boa moça, estranhamente boa pra uma besta como ela,
- Proposta: **Aquela atuação de boa moça, estranhamente convincente pra uma besta como ela,**
- Layout: 1>1 cx; 2 lin; 399 | Aquela atuação de boa moça, estranhamente / convincente pra uma besta como ela,
- Motivo: O PT vigente repete "boa" com dois sentidos ("boa moça, estranhamente boa"). 妙に上手かった = estranhamente bem feita (EN "surprisingly good at faking"). A frase continua na @56, que fica como está.

### `_KIFK_0011A`

**L3-954** · LEVE · `_KIFK_0011A`@16 · narração (Kyousuke)

- JP: ――俺が誘ったせいで、加奈子にキツい思いをさせちまったな。
- EN: -Kanako had some serious trouble with my inviting her over.
- Atual: —Por ter chamado, eu fiz a Kanako passar por um aperto.
- Proposta: **—Por causa do meu convite, a Kanako acabou passando por um aperto.**
- Layout: 1>1 cx; 2 lin; 409 | —Por causa do meu convite, a Kanako acabou / passando por um aperto.
- Motivo: "Por ter chamado", sem objeto, não diz quem foi chamado nem para quê. 俺が誘ったせいで = por causa do convite dele (EN "my inviting her over"). "Acabou" traz o させちまった. O travessão fica.

**L3-955** · MÉDIA · `_KIFK_0011A`@17 · narração (Kyousuke)

- JP: 彼方さんに、俺がフォローしますって大口叩いておいて。
- EN: I even boldly told Kanata-san that I would back her up.
- Atual: Depois de falar grosso pra Kanata-san que eu ia dar apoio.
- Proposta: **Isso depois de eu me gabar pra Kanata-san de que ia dar uma força pra Kanako.**
- Layout: 1>1 cx; 2 lin; 474 | Isso depois de eu me gabar pra Kanata-san de que ia / dar uma força pra Kanako.
- Motivo: 大口叩く = contar vantagem, prometer com muita confiança (EN "boldly told"). "Falar grosso" em PT é intimidar, outro sentido. "Dar apoio" fica sem objeto; "dar uma força" retoma a promessa de `_KIFK_0008A`@108 (L3-940, aprovada).

**L3-956** · MÉDIA · `_KIFK_0011A`@62 · 桐乃

- JP: 加奈子はあたしの大切な親友だよ
- EN: Kirino「Kanako's one of my precious close friends.」
- ES: 「Kanako es una de mis preciosas amigas cercanas.」
- Atual: A Kanako é a minha melhor amiga.
- Proposta: **A Kanako é uma grande amiga, muito importante pra mim.**
- Layout: 1>1 cx; 2 lin; 457 | A Kanako é uma grande amiga, muito importante / pra mim.
- Motivo: 大切な親友 não diz que ela é a única melhor amiga (EN "one of my precious close friends"), e o projeto dá esse posto à Ayase (`FAYA_0032T`@169, `FAYA_0033A`@198). O PT vigente também omite 大切な. Mesma solução de `AKYO_0010A`@47 (大切な親友).

### `_KIFK_0012A`

**L3-957** · LEVE · `_KIFK_0012A`@14 · narração (Kyousuke)

- JP: 桐乃の様子がおかしいのは、気になる。
- EN: I felt Kirino's behavior was strange, it's bugging me.
- ES: Sentía que el comportamiento de Kirino era extraño, me molesta.
- Atual: fico preocupado com a Kirino estar estranha.
- Proposta: **fico preocupado com o jeito estranho da Kirino.**
- Layout: 1>1 cx; 1 lin; 426
- Motivo: "Preocupado com a Kirino estar estranha" é decalque de 様子がおかしいのは. "O jeito" traduz 様子. Continua a @13 ("Mesmo assim—").

**L3-958** · LEVE · `_KIFK_0012A`@49 · narração (Kyousuke)

- JP: 加奈子には、他に心当たりがないみたいだったし。
- EN: Anyway, it doesn't seem like Kanako has a clue besides that.
- Atual: A Kanako parecia não ter outra ideia.
- Proposta: **A Kanako parecia não fazer ideia de outro motivo.**
- Layout: 1>1 cx; 1 lin; 445
- Motivo: 他に心当たりがない = não lhe ocorre outra causa (EN "has a clue besides that"). "Não ter outra ideia" se lê como falta de sugestão. "Não faço ideia" já traduz 心当たりがない em `CKUR_0038A`@92.

**L3-959** · MÉDIA · `_KIFK_0012A`@96 · 沙織

- JP: もちろんでござるよ。むしろちょうど良かったでござる
- EN: Saori「Not at all. Actually, it's quite fortunate for me that you called.」
- Atual: Claro, deveras. Pelo contrário, veio a calhar.
- Proposta: **Claro, deveras. Aliás, veio bem a calhar.**
- Layout: 1>1 cx; 1 lin; 368
- Motivo: むしろ aqui reforça a resposta (EN "Actually"). "Pelo contrário", logo depois de "Claro", contradiz o que ela acabou de dizer. O projeto já usa "Aliás" para むしろ em `EMAN_0042G`@109.

**L3-960** · MÉDIA · `_KIFK_0012A`@395 · 京介

- JP: おいおい、なーに一人で納得してんだよ
- EN: Kyousuke「Hey, hey, what did you decide on by yourself?」
- ES: 「Oye, oye, qué decidiste por tu cuenta?」
- Atual: Ei, ei, por que você tá concordando sozinha?
- Proposta: **Ei, ei, por que você tá aí entendendo tudo sozinha?**
- Layout: 1>1 cx; 1 lin; 473
- Motivo: 一人で納得してんだよ = ela chegou à conclusão sem explicar a ele. "Concordando sozinha" erra o sentido: não há com o que concordar. A @396 ("é algo que... não queria explicar") responde a isso.

### `_KIFK_0013A`

0 propostas.

### `_KIFK_0014A`

**L3-961** · MÉDIA · `_KIFK_0014A`@96 · 黒猫

- JP: さぁ、《闇天使：ダークエンジェル》……私が許可するわ。リア充どもを八つ裂きにしてしまいなさい
- EN: Kuroneko「Well then, "Dark Angel..." I grant you permission. Tear the normals apart completely, limb from limb.」
- Atual: Vamos, anjo sombrio... eu permito. Despedace em oito pedaços esses de vida resolvida.
- Proposta: **Vamos, anjo sombrio... eu permito. Despedace todos esses de vida resolvida.**
- Layout: 1>1 cx; 2 lin; 387 | Vamos, anjo sombrio... eu permito. / Despedace todos esses de vida resolvida.
- Motivo: 八つ裂き é expressão fixa para "despedaçar". "Despedace em oito pedaços" traduz o 八 ao pé da letra e é pleonasmo. "Todos esses" traz o ども, e a Ayase continua repetindo o verbo na @102 ("que história é essa de despedaçar?").

**L3-962** · MÉDIA · `_KIFK_0014A`@116 · 京介

- JP: お、おう
- EN: Kyousuke「Y-Yeah?」
- ES: 「S-Sí?」
- Atual: C-certo.
- Proposta: **O-oi.**
- Layout: 1>1 cx; 1 lin; 63
- Motivo: A Ayase só o chama ("—Onii-san?", @115), e ele atende, nervoso (EN "Y-Yeah?", ES "S-Sí?"). "C-certo." aceita uma ordem que ninguém deu. O gaguejo e o ponto final ficam.

### `_KIFK_0015A`

**L3-963** · MÉDIA · `_KIFK_0015A`@59 · narração (Kyousuke)

- JP: パッと見たとおりの、軽い絆じゃあ、ない。
- EN: Judging from appearances, their bonds with each other didn't seem that weak.
- Atual: Não é um laço leve, como parece à primeira vista.
- Proposta: **Não é um laço tão leve quanto parece à primeira vista.**
- Layout: 1>1 cx; 2 lin; 338 | Não é um laço tão leve quanto parece / à primeira vista.
- Motivo: Com a vírgula, "Não é um laço leve, como parece à primeira vista" pode ser lido ao contrário: que à primeira vista o laço já não parece leve. No JP, パッと見たとおり qualifica 軽い絆: parece leve e não é.

**L3-964** · MÉDIA · `_KIFK_0015A`@79 · 彼方

- JP: 『――あたしたち、親と仲が悪くてさ。で――いま姉妹で二人暮らししてんだよね』
- EN: Kanata「-We're on bad terms with our parents, see. So, we siblings are living with just the two of us.」
- Atual: "—A gente não se dá bem com os pais. E aí — agora a gente mora só nós duas, irmãs."
- Proposta: **"—A gente não se dá bem com os nossos pais. E aí — agora a gente mora junto, só as duas irmãs."**
- Layout: 1>1 cx; 2 lin; 472 | "—A gente não se dá bem com os nossos pais. E aí / — agora a gente mora junto, só as duas irmãs."
- Motivo: É a lembrança literal de `_KIFK_0008A`@57 (mesmo JP; a `NT:` da cena registra isso), corrigida pela L3-938, aprovada. As duas falas têm de ser iguais. As aspas e os travessões ficam.

**L3-965** · LEVE · `_KIFK_0015A`@127 · narração (Kyousuke)

- JP: 俺は、開き直って胸を張る加奈子を、呆然と見詰め――
- EN: Dumbfounded, I stared at the defiant and proud Kanako and...
- Atual: Olhei, pasmo, pra Kanako, que estufava o peito sem nenhum pudor—
- Proposta: **Olhei, pasmo, pra Kanako, que estufava o peito na maior cara de pau—**
- Layout: 1>1 cx; 2 lin; 421 | Olhei, pasmo, pra Kanako, que estufava o peito / na maior cara de pau—
- Motivo: 開き直って = assumir de vez, sem se abalar (EN "defiant"). "Sem nenhum pudor" em PT fala de recato, o que o JP não diz. "Cara de pau" já traduz 開き直り em `BKIR_0033T`@149, `BKIR_0125A`@270 e `_BKIR_0010A`@348. O travessão fica.

### `_KIFK_0016A`

**L3-966** · LEVE · `_KIFK_0016A`@59 · 加奈子

- JP: は、はぁ。……こちらこそ、よろしくっす
- EN: Kanako「Y-Yeah... please be kind to me as well.」
- ES: 「S-Sí... Por favor sé amable conmigo también.」
- Atual: Ah, tá. ......O prazer é meu.
- Proposta: **A-ah, tá. ......O prazer é meu.**
- Layout: 1>1 cx; 1 lin; 270
- Motivo: O JP gagueja (は、はぁ), e EN e ES mantêm ("Y-Yeah", "S-Sí"). Mesmo texto da L3-944, aprovada, que já tinha anotado esta fala.

**L3-967** · MÉDIA · `_KIFK_0016A`@61 · 麻奈実

- JP: うん、よろしく～。困ったことがあったら、いつでもわたしに相談して
- EN: Manami「Mhmm, I'm glad~. If anything's troubling you, feel free to come talk to me.」
- Atual: Tá bom, conto com você~. Se tiver algum problema, pode me pedir conselho quando quiser.
- Proposta: **Uhum, igualmente~. Se tiver algum problema, pode me pedir conselho quando quiser.**
- Layout: 1>1 cx; 2 lin; 480 | Uhum, igualmente~. Se tiver algum problema, pode / me pedir conselho quando quiser.
- Motivo: うん、よろしく devolve o cumprimento da @59. "Conto com você" diz que a Manami é quem precisa da Kanako, o contrário da oferta que vem em seguida. "Uhum" para うん, como nas L3-439 e L3-519, aprovadas.

**L3-968** · MÉDIA · `_KIFK_0016A`@82 · narração (Kyousuke)

- JP: さすがにそれはないわ。
- EN: There's no way that could be true.
- ES: No hay manera de que eso pudiera ser cierto.
- Atual: Isso já é demais.
- Proposta: **Aí já não dá pra acreditar.**
- Layout: 1>1 cx; 1 lin; 229
- Motivo: さすがにそれはないわ = isso é impossível (EN "There's no way that could be true"). "Isso já é demais" em PT é protesto contra um abuso, e aqui o Kyousuke só descarta a hipótese da @81. Próximo de `BKIR_0058A`@229 ("aí já não dá").
