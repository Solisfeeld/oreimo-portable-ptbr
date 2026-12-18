# _FAYA_0009T e _FAYA_0010A — rev1, do JP. Rota Ayase (3º ano do fundamental): Conversa a Dois de declarações (quase toda
# reservada) e o combinado do próximo passeio. Traduzidas só as falas neutras.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
NEUTRAS_9T = {25, 85, 88, 89, 91, 94, 99, 122, 141, 145}
TODAS_9T = (1, 24, 25, 28, 29, 31, 34, 37, 40, 43, 44, 46, 52, 53, 55, 56, 59, 60, 63, 66, 67, 68, 71, 72, 74, 75, 81, 82,
            84, 85, 88, 89, 91, 92, 94, 95, 98, 99, 103, 106, 108, 109, 111, 114, 115, 121, 122, 124, 125, 127, 132, 133,
            136, 140, 141, 144, 145, 147)
RESERVADAS = {
    "_FAYA_0009T": {i: RA for i in TODAS_9T if i not in NEUTRAS_9T},
    "_FAYA_0010A": {i: RA for i in (22, 23, 43, 61, 63, 64, 65, 66, 77, 86, 95, 96, 107, 108)},
}
A = {
    25: "Hã? Por quê?",
    85: "Hm? Disse alguma coisa?",
    88: "Nada, não, Onii-san.",
    89: "Ei, Ayase.",
    91: "Sim, o quê?",
    94: "Hã? Por quê?",
    99: "Por quê?",
    122: "Hã? Isso é......",
    141: "Isso é elogio?",
    145: "Que exigência alta, hein.",
}
B = {
    1: "A próxima promessa",
    20: "Então, vamos indo?",
    21: "......É, vamos.",
    42: "Hoje eu fiquei um pouco nervosa, mas foi divertido!",
    44: "Com um sorriso assim, a Ayase sorriu pra mim.",
    45: "Que bom.",
    51: "Mas, ficar num lugar diferente do de sempre cansa, né?",
    52: "Pode ser.",
    54: "Por isso, da próxima vez......",
    55: "Dizendo isso, a Ayase olhou pro meu rosto de baixo pra cima.",
    62: "......Hã?",
    68: "Sério?",
    69: "Homem não volta atrás.",
    71: "Então——",
    79: "｛125：......Hã?｝",
    92: "Hã, não pode?",
    94: "Não, pode, sim.",
    102: "Então, o horário e tal eu te aviso depois.",
    103: "Entendido.",
    105: "......Bom, tudo bem.",
    106: "Passear por Akiba com a Ayase foi mais divertido do que eu imaginava......",
}
T = {
    "_FAYA_0009T": {"pt": espelhar("_FAYA_0009T", A), "nt": {}},
    "_FAYA_0010A": {"pt": espelhar("_FAYA_0010A", B), "nt": {}},
}
