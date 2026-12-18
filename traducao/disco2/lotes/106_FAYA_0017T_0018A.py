# _FAYA_0017T e _FAYA_0018A — rev1, do JP. Rota Ayase (3º ano do fundamental): a roda-gigante (Conversa a Dois) e a volta
# (o chute alto). Traduzido o neutro e o cômico; reservados o flerte, o dar as mãos, o abraço e a mão na cintura.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
RESERVADAS = {
    "_FAYA_0017T": {i: RA for i in (37, 40, 41, 43, 63, 65, 66, 68, 69, 72, 75, 78, 80, 83, 87, 105, 107, 108, 111, 114, 115,
                                    118, 129, 130, 132, 133, 135, 143, 144, 147)},
    "_FAYA_0018A": {i: RA for i in (16, 52, 59, 102, 108)},
}
A = {
    1: "Paleta do céu",
    24: "Onii-san! Olhe, olhe!",
    25: "Agora a gente tava a cem metros do chão—dentro de uma cabine da roda-gigante.",
    27: "Olhe, o parque onde a gente tava é ali, viu?",
    28: "Visto daqui, parece bem pequeno, né?",
    30: "É mesmo......",
    34: "Você não vai olhar lá fora, Onii-san?",
    48: "Venha, chegue aqui. Dá pra ver Odaiba inteira.",
    49: "Tá.",
    50: "Puxado com força pela mão da Ayase, fui ficar do lado dela pra olhar pela janela——",
    54: "Uou!",
    55: "Kyaa!?",
    56: "......É......",
    58: "É-é melhor não se mexer muito......",
    59: "É-é mesmo......",
    60: "Ei, Ayase.",
    62: "O quê?",
    90: "O que será que a Kirino tá fazendo agora......",
    91: "Bom, dá pra imaginar.",
    92: "Quando eu saí hoje, ela parecia ainda estar em casa; deve tá no quarto jogando galge.",
    95: "......Ah, é. É verdade.",
    97: "......Que alto, né.",
    98: "Será que você tem medo de altura?",
    102: "Ah, não, não tenho. Mas—alto assim, dá um pouco de medo, sim.",
    124: "E você, Onii-san?",
    125: "Eu? Bom, eu também tenho um pouco de medo.",
    126: "Afinal, se cair dessa altura, não sobra nada.",
    140: "Ver a paisagem do céu foi bem interessante, né?",
    141: "É, foi.",
    159: "O que foi, Ayase? ......Será que foi chato?",
    161: "Não, foi divertido. Foi divertido, mas......",
    163: "Como dizer? Eu fiquei um pouquinho cansada.",
}
B = {
    1: "E continua no \"espere\"",
    13: "Vamos indo pra casa, Onii-san?",
    14: "Vamos...... então, bora.",
    15: "Sim.",
    33: "Muito obrigada por hoje, de verdade.",
    34: "Q-que é isso, toda formal?",
    40: "Não, é que eu achei que tinha que dizer direito.",
    42: "Hoje o dia todo foi muito divertido.",
    43: "Pra mim também.",
    44: "Eu já saí algumas vezes com a Ayase, mas, pensando bem, até agora quase sempre tinha o hobby da Kirino no meio.",
    45: "Foi divertido. De verdade.",
    51: "Então, que bom.",
    58: "Onii-san?",
    68: "Hii!",
    79: "｛150：O que pensa que está fazendo, do nada!? Seu tarado!｝",
    81: "｛125：Pera, perigo!?｝",
    93: "O quê!? Desviou......?",
    94: "Depois de tanto chute, até eu aprendo! Não foi à toa que levei chute tantas vezes!",
    100: "É que você fez uma coisa safada do nada, Onii-san......",
    101: "Mesmo assim, tem limite!?",
    109: "Isso...... pode até ser, mas......",
    110: "Mas, olha, num clima desses, vem um chute alto? Normalmente?",
    112: "Isto é...... a-amor! É o chicote do amor, então pode!",
    113: "Isto é amor......!?",
    119: "Se desviar de novo, nunca mais saio com você!",
    120: "｛125：O quê!!｝",
    121: "Espera. Espera, espera, espera! Que teoria maravilhosa é essa!?",
    122: "E, aliás, f-fazer os encontros de refém, que crueldade. Então o jeito é levar o chute quietinho...... não, não, não é isso!",
    128: "｛200：Então, prepare-se——!!｝",
    145: "｛200：Gy｝｛195：a｝｛190：a｝｛185：a｝｛180：a｝｛175：a｝｛170：a｝｛165：a｝｛160：a｝｛155：h｝｛150：!｝｛145：!｝",
    147: "Desta vez, sem tempo nem de protestar, o chute alto da Ayase levou a minha consciência embora......",
}
T = {
    "_FAYA_0017T": {"pt": espelhar("_FAYA_0017T", A), "nt": {}},
    "_FAYA_0018A": {"pt": espelhar("_FAYA_0018A", B), "nt": {
        1: "オアズケ (ordem de 'espere' dada a um cão antes de comer) → 'continua no \"espere\"'.",
    }},
}
