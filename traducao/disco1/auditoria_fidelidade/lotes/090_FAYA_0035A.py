# Lote 090: FAYA_0035A (fim da Comiket; o show da Kanako; volta; conversa e desfecho da rota) lida inteira.
# Fiéis: @44 comparação com a Kirino no ano anterior; @118–@133; @127 本音で喋ってくれる → "fala o que pensa";
# @228 加奈子のアホ → "a tonta da Kanako"; @235 優しそうなお兄さんでいいな……羨ましいな → "que irmão gentil... que
# inveja"; @243–@244; @284 怖い女 → "mulher assustadora"; @285 piada do pesadelo; @291.
# SUSPEITA nova: @288 若干気持ち悪い → "meio esquisita" (EN "kind of disturbing", ES "un poco perturbadora"): 気持ち悪い
# (= sinistra/perturbadora/nojenta) atenuado para "esquisita" (= estranha); possível suavização leve. Sugestão só registrada:
# "...quando o assunto é a Kirino, meio sinistra, mas...".
# FORA DO ESCOPO, sem julgamento semântico: suor/banho e reação do Kyousuke (@103–@115); "それに——" (@134–@141);
# promessa/conversa romântica (@181–@219); suspeita da Ayase de que o irmão gosta da Kirino (@254); comparação com a
# Manami/Kuroneko (@295–@316); a declaração e o desfecho (@341–@450). Personagens menores de idade / romance entre irmãos.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "090_FAYA_0035A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "FAYA_0035A"
NEUTRAS = {1, 19, 21, 33, 34, 40, 41, 43, 44, 50, 51, 52, 58, 60, 61, 82, 88, 89, 95, 96, 97, 116, 117, 118, 119, 125,
           126, 127, 129, 131, 132, 133, 161, 162, 164, 166, 168, 178, 226, 227, 228, 230, 231, 233, 235, 236, 242, 243,
           244, 245, 247, 255, 257, 258, 259, 263, 265, 266, 272, 278, 284, 285, 287, 288, 290, 291, 318, 319, 325}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "declaração/relacionamento romântico com Ayase (menor de idade); suor/banho; romance entre irmãos")
            for i in restantes(C, NEUTRAS)}
DECISOES[(C, 288)] = ("SUSPEITA — REVISÃO NECESSÁRIA", "SUAVIZAÇÃO (leve)",
                      "JP 若干気持ち悪い (sinistra/perturbadora; EN 'kind of disturbing', ES 'un poco perturbadora') → PT "
                      "'meio esquisita' (= estranha): intensidade atenuada. Sugestão (não aplicada): '...quando o assunto "
                      "é a Kirino, meio sinistra, mas...'")
VERIFICADAS = [(C, sorted(NEUTRAS - {288}))]
