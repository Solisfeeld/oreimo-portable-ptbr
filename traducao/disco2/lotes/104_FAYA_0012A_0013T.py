# _FAYA_0012A e _FAYA_0013T — rev1, do JP. Rota Ayase (3º ano do fundamental): o almoço no parque à beira-mar. Traduzida a
# parte neutra do almoço; reservados o "dá na boquinha", o colo e toda a Conversa a Dois do colo (0013T).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_FAYA_0013T.txt")
RESERVADAS = {
    "_FAYA_0012A": {i: RA for i in (63, 69, 70, 73, 74, 81, 83, 84, 85, 91, 93, 95, 96, 97, 110, 111, 129, 137, 138, 139)},
    "_FAYA_0013T": {e.idx: RA for e in _E if not e.pt},
}
P = {
    1: "Marmita com vista pro mar",
    13: "Depois do chá no café, o lugar aonde a Ayase me levou foi um parque à beira-mar.",
    14: "Já que ela falou em almoço, achei que a gente ia entrar em algum restaurante, mas......",
    20: "O banco está livre, que sorte. Vamos ficar aqui.",
    21: "Ei, Ayase.",
    27: "O quê?",
    28: "Parece que não tem restaurante por aqui; e o almoço?",
    30: "É que......",
    31: "A Ayase estufou um pouco o peito e me estendeu a cesta que trazia na mão.",
    33: "Abra.",
    34: "? Tá bom...... ｛150：Uou!｝",
    35: "Dentro da cesta, sanduíches arrumados com capricho e vários tipos de acompanhamento.",
    37: "Pode comer.",
    38: "Então, com licença.",
    39: "Peguei um sanduíche e dei uma mordida.",
    40: "Q-que delícia......",
    41: "Isto aqui, será que foi você?",
    47: "Claro. Bom, a minha mãe me ajudou um pouquinho, mas.",
    48: "Mesmo assim, isto aqui é incrível.",
    50: "É? Ah, vou pegar os hashis.",
    51: "Tá.",
    52: "Peguei os hashis da Ayase e ataquei os acompanhamentos também.",
    53: "｛125：Ugh｝——cof.",
    60: "Ah...... poxa, não precisa ter tanta pressa. Tome, chá.",
    61: "Às pressas, desci o frango frito que entalou com o chá da garrafinha que a Ayase me deu.",
    62: "Foi mal. Tava mais gostoso do que eu imaginava.",
    65: "......Já sei.",
    66: "Vendo como eu estava, a Ayase bateu as mãos, como quem teve uma ideia.",
    67: "O que foi?",
    71: "Hã? O quê?",
    75: "E-ei?",
    82: "Isso pode até ser, mas......",
    92: "A-ah, tá.",
    99: "E-então, que tal?",
    100: "Gostoso.",
    106: "E-então, agora——",
    123: "Ufa, comi bem. Obrigado pela comida.",
    125: "Não foi nada.",
    128: "A Ayase disse, contente, e começou a arrumar tudo depressa.",
    135: "O que foi, Onii-san?",
    136: "Ah, não......",
}
T = {"_FAYA_0012A": {"pt": espelhar("_FAYA_0012A", P), "nt": {}}}
