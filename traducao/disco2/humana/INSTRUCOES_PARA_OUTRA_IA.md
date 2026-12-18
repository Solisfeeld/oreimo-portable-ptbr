# Instruções para quem vai traduzir o Disco 2 (outra IA ou tradutor humano)

Este documento basta para começar o trabalho sem o histórico das conversas anteriores. O procedimento técnico completo
(validar, importar, reconstruir a ISO) está em `traducao/disco2/humana/GUIA_DE_INTEGRACAO.md`.

## 1. O projeto

* **Jogo**: *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai* (PSP, 2012, NBGI), visual
  novel em 2 UMDs. Comédia romântica do cotidiano: Kyousuke Kousaka (3º ano do ensino médio) e a irmã mais nova,
  Kirino (estudante do fundamental, modelo, otaku escondida), mais as amigas (Kuroneko, Saori, Manami, Ayase, Kanako,
  Sena…).
* **Objetivo**: tradução brasileira nova, **a partir do japonês**, entregue como ISO completa que abre no PPSSPP já em
  PT-BR. Projeto de fãs, sem fins comerciais; os textos do jogo não são publicados nem versionados.
* **Disco 1**: concluído e aprovado (`entrega/Oreimo_Disco1_PTBR.iso`). **É a referência de qualidade e de método.**
  Não altere nada dele.
* **Disco 2**: em andamento. 269 cenas, 18.986 unidades de texto (falas, títulos de cena, avisos de sistema).

## 2. Situação em 06/11/2026 (fase textual do Claude concluída)

| | unidades |
|---|---|
| traduzidas pelo Claude e integradas nas cenas (estado técnico REVISADA E INTEGRADA, ST rev1 — não é aprovação do Mike) | 16.376 |
| reservadas para tradução externa (`PENDENTE DE TRADUÇÃO EXTERNA`) — **o trabalho principal de quem recebe este pacote** | 2.610 |
| ainda não avaliadas (`PENDENTE DE TRADUÇÃO`) | 0 |

As 269 cenas foram percorridas; toda unidade tem PT ou está reservada. Para cada reservada,
`humana/reservadas.tsv` traz MOTIVO, JP, EN, ES, FALANTE e OUVINTE (com gênero confirmado: MASCULINO/FEMININO, ou
NÃO DETERMINADO / NÃO SE APLICA) e CONTEXTO (ver GUIA_DE_INTEGRACAO §B.5). Além disso, `humana/auditoria_fidelidade.tsv`
lista 438 traduções do Claude **preservadas, mas não aprovadas**, para conferência externa (§B.6).

Desde 04/11 o Claude traduz e integra direto (fluxo do Disco 1). A tradução externa (outra IA ou humano) continua
passando pela revisão do Mike: entrega em `revisao_humana/` com `AGUARDANDO REVISÃO`, importação só com `APROVADA`.
`python3 ferramentas/humana_disco2.py situacao` mostra os números atuais.

Já concluídos (não refazer): rotas Kirino e Kuroneko (exceto as reservadas), interface (2.633 textos do `envpsp`, incluindo os 34 reaproveitados do Disco 1,
conferidos), menu do título, Records Sim/Não, os 56 cut-ins "Pegou!", minijogo (faixas de missão, menus, título),
ícones de Record, pular/auto, aviso de ficção, painéis "Informações", cabeçalho dos Extras, escolha automática de
Record no PPSSPP, leitura dos saves do Disco 1 (Conexão de dados), comparação de áudio e sincronia (idênticos ao JP).

## 3. O que traduzir e onde

* **Arquivos de trabalho**: `traducao/disco2/revisao_humana/<CENA>.tsv` — um por cena, UTF-8, separado por
  tabulação, uma linha por unidade, **sem aspas de CSV**. Cada linha já traz o japonês, o inglês, o espanhol (quando
  existe), o estado do alinhamento, as falas vizinhas, o locutor e os códigos a preservar.
* **Edite só**: `pt` (a tradução), `estado` (`AGUARDANDO REVISÃO` quando terminar) e `observacoes` (dúvidas, notas).
* **Não edite**: `cena`, `idx`, `jp` (o importador recusa JP alterado), as outras colunas, os arquivos de cena
  (`traducao/disco2/cenas/*.txt`), o glossário (proponha termos em `observacoes`), nada fora de `revisao_humana/`.
* **Nunca** marque `APROVADA`: a aprovação é do Mike.
* Ordem sugerida: a rota que for pedida; dentro da cena, de cima para baixo (o contexto importa).

## 3b. Como usar o contexto de cada linha

Cada linha traz, além do texto: `genero_locutor`, `destinatario`, `genero_destinatario`, `evidencia_destinatario`,
`relacao`, `personagens_cena`, `situacao_cena`, `forma_enunciado`, `notas_linguisticas` e as 3 falas antes e depois
(`contexto_antes`/`contexto_depois`, com o `@idx` de cada uma). Use assim:

* **Concordância de quem fala**: `genero_locutor` decide "cansado/cansada", "obrigado/obrigada", "eu mesmo/mesma". Na
  narração, vale o gênero do narrador (a maioria das cenas é narrada pelo Kyousuke; algumas, pela Kirino — veja
  `situacao_cena`). Se for `NÃO DETERMINADO`, prefira construções sem marca de gênero e anote a dúvida.
* **Concordância e tratamento de quem ouve**: `destinatario` + `genero_destinatario` decidem "você está cansado/cansada",
  vocativos e o grau de intimidade. `relacao` mostra o registro: irmãos brigam com "você" seco; Kuroneko trata o Kyousuke
  por 先輩 ("senpai"); a Kuronyan chama o jogador de "macho". Destinatário "provável" é inferência: confira nas falas
  vizinhas; `NÃO DETERMINADO` + "mais de dois locutores" = conversa em grupo, decida pela cena.
* **Sujeito omitido**: `notas_linguisticas` avisa quando a fala não tem pronome nem nome. Tire o sujeito do contexto
  (quem fez o quê na fala anterior); sem certeza, use sujeito oculto ou voz passiva — nunca chute "ele/ela".
* **Registro**: as partículas femininas (かしら, わよ, ですわ) ou masculinas (ぜ, ぞ) e os pronomes (俺, あたし, 拙者,
  わたくし…) mostram o jeito de falar; reproduza em PT pelo registro, não traduzindo a partícula.
* **Pergunta × exclamação × reação**: `forma_enunciado` só olha a pontuação; a intenção (provocação, ironia, ternura)
  vem do resumo e das falas vizinhas.
* `situacao_cena` só tem resumo nas 22 cenas já lidas; nas outras, leia a cena inteira (planilha, de cima para baixo)
  antes de traduzir.

## 4. Fontes e referências

* **O japonês é a fonte.** Hierarquia: JP > EN > ES. O EN (patch de fãs) é a referência auxiliar de maior peso, mas
  cortou conteúdo e mudou a estrutura de algumas cenas; o ES (projeto espanhol `oreimo-es-main`) foi feito a partir do
  EN e herda os erros dele. Duas referências concordando não provam nada: confira no JP. Não copie expressões do EN/ES.
* Cobertura: EN em todas as unidades (`alinhamento_en`: `id de voz (confiável)` 11.978; `sequência (…)` 4.891;
  `ALINHAMENTO INCERTO` 6); ES em 10.693 (`NÃO DISPONÍVEL` em 6.182). Não existe a tradução da HanabiWorks para o Disco 2.
* Áudio JP: as falas com voz têm o id de voz no arquivo de cena (`id=`), útil para tirar dúvida de entonação.
* Pesquisa externa (wikis, vídeos de gameplay JP) é permitida só para dúvidas concretas e só vale a cena exata;
  registre link + minuto em `observacoes`.

## 5. Padrão de qualidade (o do Disco 1)

* **Fidelidade**: não omitir nem acrescentar informação; preservar humor, ironia, registro e o jeito de falar de cada
  personagem (GLOSSARIO §4: Kirino ríspida e coloquial; Kuroneko chuunibyou, formal e teatral; Saori com ～でござる
  arcaico; Manami gentil; Ayase educada e explosiva…).
* **Naturalidade**: PT-BR natural, sem formalidade artificial e sem gíria/meme brasileiro inventado. Memes só quando
  equivalem à piada original. Otakus, sarcasmo e comentários de internet do original ficam.
* **Pronomes e sujeitos (prioridade máxima)**: o japonês omite sujeito e objeto. Quem faz cada ação, quem sente e a
  quem se refere tem de sair do JP e do contexto — nunca de palpite. Sem evidência, use construção que preserve a
  ambiguidade (sujeito oculto, voz passiva) e registre `dúvida:` em `observacoes`. Atenção a gênero de adjetivos e
  particípios (cansado/cansada) conforme quem fala.
* **Sem cortar para caber**: o construtor cria caixas de continuação sozinho.
* **Nenhuma substituição global**: cada termo é decidido pelo JP, por quem fala, pela relação entre os personagens.

## 6. Glossário

* `traducao/disco2/humana/glossario_consolidado.tsv`: 323 termos (nomes comuns e do Disco 2, todas as tabelas do
  `GLOSSARIO.md` e os nomes de Record do Disco 2). Regerar: `python3 ferramentas/humana_disco2.py glossario`.
* `GLOSSARIO.md` (raiz) é a fonte, com as justificativas. Seções úteis: §1 convenções, §1b risadas/gírias, §2 termos
  recorrentes, §4 modo de falar, §6 erros do EN a não copiar, §7 interface, §8 Disco 2.
* Termos fixos do Disco 2: `レコード` = **Record** (itens do Sistema O.R.E., Order Record Effect); `運命の記述` =
  **Registro do Destino**; `ツーショット` = **Conversa a Dois**; `きりりん/くろにゃん` = **Kiririn/Kuronyan**;
  `稀人` = **visitante de outro mundo**; `ベルフェゴール` = **Belphegor**; `中学` = fundamental; `高校` = ensino médio.
* Nomes: como em `traducao/nomes.tsv` e `traducao/disco2/nomes.tsv` (romanização igual à do EN; ex. Kyousuke, Kirino,
  Kuroneko, Manami, Ayase, Kanako, Sena, Saori). Honoríficos: conforme GLOSSARIO §2.

## 7. Regras de forma

* `pt` **sem nome e sem 「」** (o jogo coloca). Aspas internas `『』`/`「」` → `"…"`.
* Reticências: cada `…` = `...` (`……` no início da fala = `......`). `――` → `——`. `！？` → `!?`.
* Risadas de internet `ｗ`/`ｗｗｗ` → `k`/`kkk` (não "hahaha"; não acrescentar risada que não existe).
* Quebras: automáticas (480 unidades de largura, 3 linhas por caixa). `＿` força linha, `¶` força caixa — só se a
  automática ficar ruim. O `＿` do JP é opcional no PT.
* **Códigos obrigatórios** (coluna `codigos`):
  * `｛N：texto｝` = **comando de escala** do Disco 2: o motor desenha o trecho a N% (ex. 120 = grito, 75 = resmungo).
    Mantenha `｛N：` e `｝` em volta do trecho equivalente, com o mesmo N e a mesma quantidade do JP. Ex.: JP
    `｛75：……友情が半端なく重いんだケド｝` → PT `｛75：......Que amizade mais pesada｝`.
  * `①` (coração do jogo) e `♪`: manter.
  * `《kanji：rubi》`: não copiar o rubi; traduzir o sentido.

## 8. Exemplo real (unidade sem restrição)

Linha de `traducao/disco2/revisao_humana/_DSAO_0060B.tsv` (colunas principais):

| coluna | valor |
|---|---|
| cena / idx / tipo | `_DSAO_0060B` / `56` / `fala` |
| locutor_jp / locutor_pt | `きりりん` / `Kiririn` |
| jp | `まー、こんなとこかな。ヒントは以上！` |
| en / alinhamento_en | `Kiririn「Well, that's about it. That's the end of our hints!」` / `id de voz (confiável)` |
| es / alinhamento_es | `「Bueno, eso es todo. Fin de nuestras pistas!」` / `pelo texto EN` |
| contexto_antes | `くろにゃん: ええ……彼女との想い出の中に、…` ‖ `きりりん: あ、そうそう。言ってることがコロコロ変わる男とか、…` |
| contexto_depois | `くろにゃん: フ……せいぜい幸福な未来を目指すといいわ` ‖ `きりりん: それじゃ、まったね～` |
| codigos | (vazio) |
| **pt** | `Bom, acho que é isso. Fim das dicas!` |
| **estado** | `AGUARDANDO REVISÃO` |
| observacoes | (vazio) |

Repare: o PT segue o JP (まー = "bom", こんなとこかな = "acho que é isso", ヒントは以上 = "fim das dicas"), no registro
da Kiririn, sem nome nem 「」. Com escala: `_BKIR_0027A` @103, JP `｛75：……友情が半端なく重いんだケド｝` →
`｛75：......Que amizade mais pesada｝` (Kirino comentando a amizade com a Kuroneko).

## 9. Como entregar e como será validado

1. Devolva os arquivos `revisao_humana/<CENA>.tsv` editados (mesmo nome, mesmas colunas, UTF-8, tabulação, sem aspas
   de CSV — no LibreOffice: "delimitador de texto" vazio ao abrir e ao salvar).
2. Antes de entregar, rode (não grava nada):
   `python3 ferramentas/humana_disco2.py validar traducao/disco2/revisao_humana/<CENA>.tsv --provisorias`
   — zero erros; avisos de caixa indicam falas que vão quebrar mal (reformule fielmente se puder).
3. O Mike revisa e marca `APROVADA`; então `humana_disco2.py importar … --simular` e `importar …` gravam nos arquivos de
   cena, e a ISO de teste é reconstruída e conferida no PPSSPP (GUIA_DE_INTEGRACAO §D–§F).

## 10. O que não fazer

* Não inventar, intensificar, suavizar ou censurar falas; não mudar idades nem relações entre personagens.
* Não alterar `jp`, `cena`, `idx`; não editar arquivos de cena, ISOs, `oreimo-es-main/`, nada do Disco 1.
* Não publicar textos do jogo, ISOs ou RES.DAT (direitos autorais). Não usar credenciais nem saves pessoais.
* Não declarar nada "aprovado" ou "concluído": isso é do Mike.
