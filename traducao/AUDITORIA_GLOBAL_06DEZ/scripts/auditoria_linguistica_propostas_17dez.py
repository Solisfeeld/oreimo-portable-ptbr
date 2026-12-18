#!/usr/bin/env python3
"""Auditoria linguística geral D1+D2 (17/12/2026) — tabela de PROPOSTAS para conferência do Mike. Só leitura: nada é aplicado.

Cada proposta foi conferida contra o JP (unidade, vizinhas e contexto) pelo Claude; o script só busca JP/EN/PT dos arquivos de cena
oficiais, confere que o PT vigente é o que foi analisado e simula o layout do texto proposto com o construtor (caixas, linhas, largura
≤ 480), para garantir que a proposta não cria caixa nova nem corte.
Saída: AG/AUDITORIA_LINGUISTICA_17DEZ/PROPOSTAS.tsv e PROPOSTAS.md
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import tradfile  # noqa: E402

OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ"

# (id, disco, cena, idx, prioridade, classe, PT proposto, justificativa)
P = [
    # --- exemplo do Mike e cena da abertura do D2 (lida inteira, 204 falas)
    ("L01", "2", "_AKYO_0000A", 795, "ALTA", "construção / sentido",
     "Quer dizer que a sua namorada... não é do fundamental nem do ensino médio...?",
     "Exemplo do Mike. JP 「あんたの彼女――中学生でも高校生でもないって……」: o 「って……」 é a Kiririn repetindo, incrédula, o que "
     "acabou de ouvir (\"quer dizer que…?\"). O PT vigente perdeu esse valor e virou uma afirmação seca, com o travessão colado "
     "(\"namorada—não\"), que parece hífen. O EN (\"Your girlfriend is neither…\") também perdeu o 「って」. Termos escolares: seguem "
     "o glossário (中学 = fundamental, 小学 = primário, 高校 = ensino médio) e os nomes dos Records desta pergunta (envpsp 2590 "
     "\"Aluna do fundamental\", 2593 \"Aluna do ensino médio\"). As falas seguintes (@804/@810/@812, \"Pri…\", \"do primário\") "
     "continuam coerentes. Ver §3 do LEIA-ME sobre a sobreposição fundamental × primário."),
    ("L02", "2", "_AKYO_0000A", 585, "MÉDIA", "travessão / naturalidade",
     "A sua namorada é... do fundamental? Ou do ensino médio?",
     "JP 「あんたの彼女は――中学生？　それとも、高校生？」: o 「――」 é uma pausa dramática antes das opções. "
     "\"é—do fundamental\", com o travessão colado, lê como palavra composta. Com reticências, a pausa fica natural."),
    ("L03", "2", "_AKYO_0000A", 625, "MÉDIA", "naturalidade",
     "......Perguntando desse jeito, vai dar margem a um mal-entendido perigoso.",
     "JP 「その聞き方だと危険な誤解をされてしまうわよ」 (\"perguntando assim, vão entender de forma perigosamente errada\"). "
     "\"vão ter um mal-entendido perigoso\" deixa sem referente quem vai ter o mal-entendido e soa traduzido."),
    ("L04", "2", "_AKYO_0000A", 719, "BAIXA", "naturalidade",
     "......Diz o que bem entende, não é? Logo você, uma criancinha.",
     "JP 「……言いたい放題言ってくれるわね。お子様の分際で」: 「分際で」 = \"sendo só…, logo você…\". "
     "\"Justo uma criancinha\" fica truncado; \"Logo você, uma criancinha\" mantém o desdém da Kuronyan."),
    ("L05", "2", "_AKYO_0000A", 911, "BAIXA", "literalidade",
     "Hoje, como sempre, eu aproveitava as férias de verão.",
     "JP 「今日も俺は、いつもどーりの夏休みを満喫していた」. \"Hoje também eu aproveitava… como sempre\" decalca 「今日も」 e "
     "repete a ideia (\"também\" + \"como sempre\"). Sem perda de sentido."),
    ("L06", "2", "_AKYO_0000A", 56, "BAIXA", "coerência (artigo antes de nome)",
     "E esta aqui é a Kuronyan.",
     "O projeto usa artigo antes dos nomes na fala coloquial (D1 171 × 4; D2 88 × 2 em \"com a NOME\"). A Kiririn fala coloquial."),
] + [
    (f"L07{c}", "2", "_AKYO_0000A", i, "MÉDIA", "coerência (artigo + verbo do menu de escolha)", f"Chamo {art} {n}?",
     "Menu de escolha da abertura (誘うか？). \"Convido Kirino?\" está sem o artigo que o resto da tradução usa, e o verbo difere da "
     "confirmação (\"Acho que vou chamar…\", 誘ってみるか). Proposta: \"Chamo a/o NOME?\" + \"Acho que vou chamar a/o NOME.\".")
    for c, (i, art, n) in zip("abcdef", [(916, "a", "Kirino"), (921, "a", "Kuroneko"), (926, "a", "Saori"), (931, "a", "Manami"),
                                          (936, "a", "Ayase"), (941, "a", "Kanako")])
] + [
    (f"L08{c}", "2", "_AKYO_0000A", i, "MÉDIA", "coerência (artigo antes de nome)", f"......Acho que vou chamar a {n}.",
     "Confirmação da escolha (誘ってみるか): mesmo motivo do L07.")
    for c, (i, n) in zip("abcdef", [(952, "Kirino"), (972, "Kuroneko"), (992, "Saori"), (1012, "Manami"), (1032, "Ayase"),
                                    (1052, "Kanako")])
] + [
    ("L09", "2", "_AKYO_0000A", 437, "BAIXA (opcional)", "acréscimo leve",
     "Tomara que você consiga arranjar uma namorada～. Vou torcer por você, pelo menos um pouquinho①",
     "JP 「ちゃんと彼女ができるといいね～」: 「ちゃんと」 = \"conseguir de fato\". \"Uma namorada de verdade\" pode ser lido como "
     "\"real, não virtual\" (alfinetada de otaku que o JP não faz aqui)."),
    # --- espaçamento / pontuação (varredura)
    ("L10", "2", "_FAYA_0019A", 84, "MÉDIA", "espaçamento (efeito do T-5) / sentido", "Não me pede o impossível——!",
     "JP 「無茶言うなよ――　｛200：っ！｝」 (\"não me peça o impossível!\"). O espaço separava o 「っ！」 ampliado a 200 %; com o T-5 "
     "(100 %), sobrou \"né—— !\", com espaço antes do \"!\". \"Não dá, né\" também enfraquece o 「無茶言うな」."),
    ("L11", "2", "_FAYA_0027A", 73, "MÉDIA", "reticências (glossário)", "......Nnh...",
     "Usa o 「……」 largo da fonte; o glossário pede \"......\" no início e \"...\" no fim (JP 「……んっ……」)."),
    ("L12", "2", "_LTAM_0001A", 106, "MÉDIA", "reticências (glossário)", "......Huff... huff...",
     "Mesmo caso do L11 (JP 「……フゥ……フゥ……」)."),
    ("L13", "2", "_FAYA_0020B", 97, "BAIXA", "gagueira", "T-tá tudo bem, tá tudo bem! A-a Ayase, no fundo, é uma garota boa! Sério, sério!",
     "JP 「あ、あやせって」: a gagueira cai no começo da palavra. \"A A-Ayase\" lê como erro de digitação; \"A-a Ayase\" é a forma natural."),
    ("L14", "2", "_FAYA_0021B", 55, "BAIXA", "gagueira / pontuação",
     "Eu e o Onii-san somos, por onde se olhe, um ca-casal que se dá bem...!",
     "JP 「｛80：かっ！｝　カップル」 (gagueira em 「か」). \"um ca! casal\", com ponto de exclamação no meio da frase e minúscula "
     "depois, lê como erro."),
    ("L15", "1", "HKYM_0000E", 496, "BAIXA", "pontuação", "A Kirino é mais assim, tipo: bum! pow! gyaa! Desse jeito!",
     "JP 「ドーン！　バーン！　ぎゃー！　みたいな、そんな感じだろうが！」. \"gyaa!, desse jeito\" junta \"!\" e vírgula."),
    ("L16", "1", "DSAO_0090E", 45, "BAIXA", "ortografia (divisão silábica)", "Já dis-se! Esse seu livro egocêntrico não tem como vender!",
     "JP 「だーかーらー！」 (ênfase sílaba a sílaba). \"di-sse\" divide a palavra errado; o AKYO_0048A@66 já usa \"dis-se\"."),
    ("L17", "2", "_IYAM_0002A", 101, "MÉDIA", "vocabulário", "Depois de muita coisa, ficou desempregada: uma lendária profissional do bico.",
     "JP 「伝説のフリーター」. \"Vivedora\" não é palavra corrente em PT-BR (fora do dicionário). \"Profissional do bico\" mantém o "
     "humor de 「伝説の」 e o sentido de quem vive de trabalhos temporários."),
    ("L18", "2", "_CKUR_0007A", 131, "MÉDIA", "decalque do inglês", "......Vou ali retocar a maquiagem.",
     "JP 「お花を摘みに行ってくるわ」: eufemismo elegante para ir ao banheiro. \"Empoar o nariz\" decalca o inglês \"powder my "
     "nose\" e não é eufemismo corrente no Brasil; \"retocar a maquiagem\" é, e combina com o registro da Kuroneko."),
    ("L19a", "1", "FAYA_0014A", 49, "BAIXA (opcional)", "alongamento", "Aqui está o cardápio～.",
     "Fala arrastada (JP 「でぇす」). A vogal só dobrada (\"cardápioo\") parece erro de digitação; o projeto usa \"～\" para "
     "alongamento (\"Tá bom～\")."),
    ("L19b", "1", "FAYA_0034T", 82, "BAIXA (opcional)", "alongamento", "......é namorado～?", "Mesmo caso (JP 「カレシぃ？」)."),
    ("L19c", "2", "_BKIR_0004T", 125, "BAIXA (opcional)", "alongamento", "A Kirino é otaku～...", "Mesmo caso (JP 「オタでぇ」)."),
    ("L19d", "2", "_BKIR_0004T", 129, "BAIXA (opcional)", "alongamento",
     "Só que a Kirino e o Kyousuke, na verdade, não são irmãos de sangue～...", "Mesmo caso (JP 「なくてぇ」)."),
    ("L20a", "2", "_GSEN_0003A", 89, "BAIXA", "quebra de linha",
     "Hoje o meu estresse tá no MÁXIMO...＿Será que eu fiz algo tão errado assim? Hein?",
     "Com a escala a 100 % (T-5), a quebra automática ficou \"Será que eu | fiz…\", separando o sujeito do verbo. A quebra na pausa "
     "fica natural: linhas de 353 e 412 u."),
    ("L20b", "2", "_JDAI_0007A", 122, "BAIXA", "quebra de linha", "Não pode ser...... conversando com esta menina,＿eu perco o rumo.",
     "Mesmo caso: a quebra automática ficou \"…menina, eu | perco o rumo\". Com a quebra na vírgula: linhas de 449 e 171 u."),
    # --- decalques "Como esperado de" (さすが) e "Mais importante," (それより)
    ("L21a", "1", "AKYO_0020T", 60, "MÉDIA", "decalque do inglês (さすが)", "Não esperava menos de Kyousuke-shi! Que réplica magnífica!",
     "\"Como esperado de…\" decalca o inglês \"As expected of\" (さすが). Em PT-BR: \"não esperava menos de…\", \"isso é que é…\", "
     "\"… não decepciona\". O registro formal da Saori (ござる) se mantém."),
    ("L21b", "1", "AKYO_0020T", 118, "MÉDIA", "decalque do inglês (さすが)",
     "Oh! Isso é que é Kyousuke-shi! Parece que um dos mal-entendidos de Kiririn-shi se desfez!", "Ver L21a."),
    ("L21c", "1", "AKYO_0035A", 90, "MÉDIA", "decalque do inglês (さすが)", "Oh! Não se esperava menos de Kuroneko-shi, de 【Nível nacional】!",
     "Ver L21a. O termo 【Nível nacional】 (O.R.E.) fica intacto."),
    ("L21d", "1", "AKYO_0066A", 245, "MÉDIA", "decalque do inglês (さすが)", "Ohhh! Kyousuke-shi tem mesmo bom gosto!",
     "JP 「さすが京介氏お目が高い」. Ver L21a; 「お目が高い」 = \"tem bom olho/bom gosto\"."),
    ("L21e", "1", "DSAO_0007T", 139, "MÉDIA", "decalque do inglês (さすが)",
     "Kyousuke-shi não decepciona... Então lidar com damas é a sua especialidade?", "Ver L21a."),
    ("L21f", "1", "DSAO_0038T", 67, "MÉDIA", "decalque do inglês (さすが)", "Isso é que é Kyousuke-shi. Entende muito bem, não é?", "Ver L21a."),
    ("L21g", "1", "DSAO_0053T", 142, "MÉDIA", "decalque do inglês (さすが)", "Oh!? Isso é que é Kyousuke-shi!", "Ver L21a."),
    ("L21h", "1", "EMAN_0003A", 84, "MÉDIA", "decalque do inglês (さすが)",
     "Claro! Com certeza ia dizer isso!! Típico da Manami, nunca ia trair o roteiro! Aliás, chega a ser revigorante!!",
     "Ver L21a (aqui com ironia do Kyousuke: \"típico da Manami\")."),
    ("L21i", "2", "_GSEN_0013T", 58, "MÉDIA", "decalque do inglês (さすが)",
     "O senpai não decepciona...... tem até variações de retruque. Não é à toa que treina a habilidade com o Makabe-senpai.", "Ver L21a."),
    ("L22a", "1", "DSAO_0026T", 68, "MÉDIA", "decalque do inglês (それより)", "Mas, deixando isso de lado, veja: este é o material em questão.",
     "\"Mais importante,\" decalca o inglês \"More importantly\" (それより/そんなことより = \"deixando isso de lado\"). Em PT-BR: "
     "\"deixa isso pra lá\", \"enfim\", \"mas, deixando isso de lado\", conforme quem fala."),
    ("L22b", "1", "DSAO_0045A", 182, "MÉDIA", "decalque do inglês (それより)", "Deixa isso pra lá e vamos logo ao que interessa.", "Ver L22a."),
    ("L22c", "1", "EMAN_0003A", 69, "MÉDIA", "decalque do inglês (それより)", "Enfim, voltando ao assunto. E aí, o que era?",
     "Ver L22a. JP 「それより、話の続きだ。で、なんだって？」."),
    ("L22d", "1", "EMAN_0009A", 366, "MÉDIA", "decalque do inglês (それより)",
     "O importante é que não aconteceu nada com você, Kirino-chan. Que bom～.", "Ver L22a. JP 「…よかったぁ」 (alongado)."),
    ("L22e", "2", "_CKUR_0002A", 49, "MÉDIA", "decalque do inglês (それより)", "Deixa isso pra lá, Kousaka-kun, segura este balde pra mim~",
     "Ver L22a."),
    ("L22f", "2", "_CKUR_0025E", 48, "MÉDIA", "decalque do inglês (それより)",
     "Chega disso, vamos começar. O banquete demoníaco, mais escuro que as trevas da noite......", "Ver L22a."),
    ("L22g", "2", "_DSAO_0014A", 122, "MÉDIA", "decalque do inglês (それより)", "Enfim, Saorin-shiii,", "Ver L22a."),
    ("L22h", "2", "_EMAN_0007A", 44, "MÉDIA", "decalque do inglês (それより)", "Esquece isso e vamos lá no terraço de Kiyomizu.", "Ver L22a."),
    ("L22i", "2", "_EMAN_0007A", 181, "MÉDIA", "decalque do inglês (それより)", "Esquece isso e vamos lá no terraço de Kiyomizu.",
     "Ver L22a (mesma fala em outro ramo)."),
    ("L22j", "2", "_FAYA_0027A", 41, "MÉDIA", "decalque do inglês (それより)",
     "Deixa isso pra lá: se não passar o óleo logo, você não vai se queimar de sol?", "Ver L22a."),
    # --- leitura das 368 falas do T-5 (D2, 135 cenas)
    ("L27a", "2", "_KIFK_0005A", 266, "MÉDIA", "coerência de tratamento (姉貴 da Kanako)", "Aneki, vou levar o Kyousuke lá fora.",
     "A Kanako chama a irmã (Kanata) de 「姉貴」. Em 4 falas virou \"Aneki\" (KIFK_0005A@106, KIFK_0006T@36, KIFK_0007A@115/@176) e "
     "em 3 \"Mana\" (esta, KIFK_0017A@120/@240). \"Mana\" pode ser confundido com \"Mana-chan\", o apelido da Manami (glossário), "
     "que aparece na mesma rota. O par 兄貴 → \"Aniki\" do projeto pede 姉貴 → \"Aneki\"."),
    ("L27b", "2", "_KIFK_0017A", 120, "MÉDIA", "coerência de tratamento (姉貴 da Kanako)", "Aneki.", "Ver L27a."),
    ("L27c", "2", "_KIFK_0017A", 240, "MÉDIA", "coerência de tratamento (姉貴 da Kanako)", "Anekiiiiiiiiiiii!", "Ver L27a (JP 「姉貴～～～～～」, alongado)."),
    ("L28", "2", "_DSAO_0012A", 108, "ALTA", "sentido invertido/ambíguo", "Então não é à toa que eu fiquei fascinado.",
     "JP 「なら、俺が魅了されてしまうのも仕方ないってことだな」 (\"então não tem como eu não ficar fascinado\"), depois de @107 "
     "(\"Era uma figure feita por alguém tão incrível assim…\"). \"Não tem jeito de eu ter ficado fascinado\" lê como \"é "
     "impossível que eu tenha ficado fascinado\", o contrário do JP."),
    ("L29", "2", "_DSAO_0005A", 66, "MÉDIA", "sentido", "N-não é nada disso, tá?",
     "Resposta à Saori (@65: \"você não está querendo me levar pra sua casa com a desculpa…\"). JP 「ち、違うよ？」 = \"n-não é "
     "isso\". \"N-não é nada?\" não responde à acusação."),
    ("L30", "2", "_GSEN_0011A", 252, "BAIXA", "naturalidade", "Impossível digo eu! Não dá pra ficar ouvindo isso!",
     "Eco do \"I-Impossível…\" de @249 (JP 「こっちが無理だ！」 = \"quem não aguenta sou eu!\"). \"Impossível sou eu que digo\" "
     "fica truncado; \"Impossível digo eu!\" é a forma idiomática."),
    ("L31", "2", "_CKUR_0013A", 104, "BAIXA", "naturalidade", "Desculpa por ter me metido a besta, sério!",
     "JP 「マジ調子乗ってすんませんでしたっ！」 (\"desculpa por ter ficado convencido\"). \"Por ter me achado\" pode ser lido como "
     "\"por ter me encontrado\"; \"me metido a besta\" é inequívoco e coloquial."),
    ("L32", "2", "_BKIR_0031A", 97, "BAIXA", "pontuação", "Eu amo o Onii-chan... amo o Kyousuke!!",
     "JP 「あたしは、お兄ちゃんが――京介が大好きなの！！」. \"—Amo\", com maiúscula depois do travessão no meio da frase, é erro "
     "de pontuação; as reticências marcam a autocorreção (お兄ちゃん → 京介)."),
    ("L33", "2", "_KIFK_0031A", 132, "BAIXA", "literalidade", "V-você quer pedir desculpa ou não, seu desgraçado—!",
     "JP 「謝る気あんのかてめぇ――っ！」. \"Tem intenção de pedir desculpa\" é decalque de 「気」 e soa formal demais na boca da "
     "Kanako."),
    ("L34", "2", "_GSEN_0025A", 195, "BAIXA", "pontuação", "E qual é o problema de gostar de peitos?!",
     "JP 「おっぱいが好きで悪いかぁ！！」. \"!?!\" não é pontuação padrão; a pergunta retórica fica natural com \"?!\"."),
    # --- pendências da auditoria de fidelidade do D1 (06/11), ainda abertas
    ("L23", "1", "AKYO_0038T", 140, "ALTA", "inversão de sentido (pendência 06/11)",
     "......Não tem. Mas, se você desejar... talvez eu consiga conter a fúria do \"poder das trevas\".",
     "Pergunta anterior (@136, Kyousuke, JP 「……防ぐことは、できないのか？」): \"Não tem como impedir?\". O 「ええ」 do JP confirma a pergunta negativa (= \"não tem\"). \"Tem.\" "
     "inverte a resposta. Registrada como CONFIRMADA na auditoria de fidelidade de 06/11 e nunca decidida."),
    ("L24", "1", "BKIR_0107A", 328, "ALTA", "acréscimo indevido (pendência 06/11)",
     "Isso tudo é você! Uma wannabe de merda que só sabe escrever romancezinho egocêntrico de olho maligno!",
     "JP 「邪気眼まるだしの自己マン小説」: 「自己マン」 = 自己満足 (autocomplacente; EN \"self-satisfying\", ES "
     "\"autocomplacientes\"). \"Pra se masturbar\" acrescenta um sentido sexual que o JP não tem. CONFIRMADA em 06/11, nunca decidida."),
    ("L25", "1", "FAYA_0035A", 288, "BAIXA", "suavização (pendência 06/11)",
     "É. Mas isso tudo também é a Ayase, né? Assustadora, cheia de ideias fixas e, quando o assunto é a Kirino, meio sinistra, mas...",
     "JP 「若干気持ち悪い」 (\"meio repulsiva/bizarra\"; EN \"kind of disturbing\"). \"Meio esquisita\" suaviza. SUSPEITA em 06/11; "
     "proposta da época."),
] + [
    (f"L26{c}", "1", cena, i, "MÉDIA", "interface desatualizada (pendência 06/11)", pt,
     "JP 「『はじめから』を選択すると」. O botão do título é \"Novo jogo\" desde 19/10, e o envpsp do D1 já diz "
     "\"Pode ser usada ao escolher \"Novo jogo\"\" (ex.: token 2720). Estes 4 avisos de O.R.E. ficaram com \"Initial start\".")
    for c, (cena, i, pt) in zip("abcd", [
        ("BKIR_0160E", 371, "A O.R.E. \"Não tem como minha irmã ser tão fofa assim\"_pode ser usada ao escolher \"Novo jogo\"."),
        ("FAYA_0044A", 382, "A O.R.E. \"Não tem como minha irmã ser tão fofa assim\"_pode ser usada ao escolher \"Novo jogo\"."),
        ("LAKA_0000", 607, "A O.R.E. \"Explorar a pousada\"_pode ser usada ao escolher \"Novo jogo\"."),
        ("MGIM_0000", 936, "A O.R.E. \"Face oculta\"_pode ser usada ao escolher \"Novo jogo\".")])
]


def main():
    cache, linhas, prob = {}, [], []
    for pid, d, c, i, pri, cl, novo, just in P:
        if (d, c) not in cache:
            cache[(d, c)] = {e.idx: e for e in tradfile.parse(ROOT / f"traducao/disco{d}/cenas/{c}.txt")[1]}
        e = cache[(d, c)].get(i)
        if e is None:
            prob.append(f"{pid}: unidade inexistente {c}@{i}"); continue
        fala = e.kind != "narracao"
        lay = ""
        if e.type in (100, 104):
            L0, L1 = construir.layout(e.pt, fala), construir.layout(novo, fala)
            w1 = max(construir.width(x, fala) for b in L1 for x in b)
            ok = len(L1) <= len(L0) and all(len(b) <= 3 for b in L1) and w1 <= construir.MAX_WIDTH
            lay = (f"caixas {len(L0)}→{len(L1)}; linhas {'/'.join(str(len(b)) for b in L0)}→{'/'.join(str(len(b)) for b in L1)}; "
                   f"larg. máx. {w1}" + ("" if ok else " ⚠"))
            if not ok:
                prob.append(f"{pid}: layout {lay}")
        if novo == e.pt:
            prob.append(f"{pid}: proposta igual ao vigente")
        linhas.append(dict(id=pid, prioridade=pri, classe=cl, disco=d, cena=c, idx=i, locutor=e.speaker_jp or "(narração/aviso)",
                           ST=e.st, JP=e.jp.replace("\n", "＿"), EN=(e.en[0] if e.en else "").replace("\n", "＿"), PT_vigente=e.pt,
                           PT_proposto=novo, layout_proposto=lay, justificativa=just))
    OUT.mkdir(parents=True, exist_ok=True)
    campos = list(linhas[0].keys())
    with open(OUT / "PROPOSTAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter="\t"); w.writeheader(); w.writerows(linhas)
    md = ["# Auditoria linguística D1+D2 — propostas para conferência (17/12/2026; nada aplicado)", "",
          "Cada item: disco, cena@fala, locutor, JP, EN, PT vigente, PT proposto, contexto/justificativa e simulação do layout do "
          "texto proposto (construtor oficial; limite 480 u, até 3 linhas por caixa).", ""]
    for x in linhas:
        md += [f"## {x['id']} — D{x['disco']} `{x['cena']}`@{x['idx']} — {x['classe']} — prioridade {x['prioridade']}", "",
               f"- Locutor: {x['locutor']} (ST {x['ST'] or '—'})", f"- JP: {x['JP']}", f"- EN: {x['EN']}",
               f"- PT vigente: {x['PT_vigente']}", f"- **PT proposto: {x['PT_proposto']}**",
               f"- Contexto e justificativa: {x['justificativa']}"] + ([f"- Layout do proposto: {x['layout_proposto']}"] if x['layout_proposto'] else []) + [""]
    (OUT / "PROPOSTAS.md").write_text("\n".join(md), encoding="utf-8")
    print(f"propostas: {len(linhas)}; problemas: {prob or 'nenhum'}")


if __name__ == "__main__":
    main()
