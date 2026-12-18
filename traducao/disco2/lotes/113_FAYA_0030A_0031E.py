# _FAYA_0030A e _FAYA_0031E — rev1, do JP. Rota Ayase (3º ano do fundamental): o pedido de desculpas na casa da Ayase e o
# final ruim do empurrão (0031E). Traduzido só o neutro; reservados o romance e o assunto sexual.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
MS = "conteúdo sexual envolvendo menor (Ayase, do fundamental: o assunto do 'desejo')"
RESERVADAS = {
    "_FAYA_0030A": {**{i: RA for i in (1, 24, 45, 46, 55, 57, 58, 59, 61, 69, 81, 82, 83, 85)},
                    **{i: MS for i in (116, 119, 121, 130, 142, 148)}},
    "_FAYA_0031E": {**{i: RA for i in (29, 82, 85, 86)},
                    **{i: MS for i in (17, 18, 19, 40, 67, 69, 75, 76, 77, 78, 81)}},
}
A = {
    10: "Alguns dias depois do episódio de Atami, a Ayase me convidou pra ir à casa dela.",
    23: "——até aí, tudo bem, mas a Ayase tá meio estranha.",
    30: "......Desculpe. Te convidei e estou neste estado......",
    31: "Não, tudo bem. Se você não tá bem, não tem jeito, né?",
    32: "Sinceramente, a Ayase agora tá pálida de verdade. Talvez seja melhor eu voltar outro dia.",
    33: "Pensando assim, quando fui me levantar......",
    35: "E-espere!",
    36: "Hm? O que foi?",
    38: "Me desculpe mesmo pela outra vez!",
    39: "A-Ayase?",
    47: "......Não imaginei que ela estivesse tão aflita assim.",
    48: "Não, eu é que peço desculpa.",
    54: "......Hã?",
    63: "E também...... eu sou sempre séria demais...... nem eu sei por que sou tão inflexível......",
    70: "Eu queria conseguir viver mais relaxada......",
    72: "Que nada.",
    78: "......Onii-san?",
    80: "Afinal, essa é a Ayase, né?",
    86: "E eu também errei. Vivo deixando você brava......",
    87: "Achamos graça de nós dois, pedindo desculpas e baixando a cabeça um pro outro, e, quando vimos, estávamos rindo um pouco.",
    88: "Faz um tempão que a gente só fica baixando a cabeça, hein.",
    94: "......É mesmo.",
    95: "Então, desta vez, ficamos quites.",
    97: "É...... ficamos.",
    98: "A Ayase solta um suspiro de alívio. E, de repente, faz cara de quem percebeu alguma coisa.",
    100: "O que foi?",
    106: "Não, é que——",
    107: "A Ayase abaixou a cabeça, aflita. ......Hã? O que deu nela?",
    118: "｛200：Pfff!?｝",
    123: "Escuta, Ayase.",
    129: "S-sim.",
    132: "......Hããã!?",
}
B = {
    1: "Beco sem saída dos desencontros",
    25: "É, é mesmo......",
    26: "Entendeu?",
    28: "S-sim.",
    31: "Ah, desculpe. Posso ir fazer uma ligação?",
    32: "Pode, claro!",
    39: "Haa, por que eu falei aquilo?",
    41: "......Não, não, calma, eu.",
    42: "Mesmo assim, pra onde a Ayase tá ligando?",
    51: "Desculpe a demora.",
    52: "A-ah.",
    58: "......Perguntei.",
    59: "Hã?",
    60: "Pra Onee-san...... e pra Kirino.",
    61: "Ayase? Do que é que você tá falando......",
    68: "｛150：Pfff!?｝",
    92: "｛150：Não quero ouvir!｝",
    104: "Nesse instante, um impacto atravessa o meu corpo. Pelo jeito, a Ayase me empurrou.",
    105: "Eu, que tava me levantando, perdi o equilíbrio com o empurrão e——",
    113: "——com um barulho pesadíssimo, a minha cabeça ficou toda vermelha por dentro.",
    114: "......Hã? N-não! Onii-san!?",
    115: "De longe, ouço a Ayase me chamando. Eu queria responder. Mas......",
    116: "a minha consciência, sem nem ter como resistir, foi engolida por uma escuridão profunda......",
}
T = {
    "_FAYA_0030A": {"pt": espelhar("_FAYA_0030A", A), "nt": {}},
    "_FAYA_0031E": {"pt": espelhar("_FAYA_0031E", B), "nt": {
        1: "Final ruim (acidente após o empurrão).",
        60: "お姉さん = a Manami ('Onee-san').",
    }},
}
