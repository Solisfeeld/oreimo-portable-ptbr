# _KIFK_0010A e _KIFK_0011A — rev1, do JP. Rota Kanako (3º ano do fundamental): a saída da casa dos Kousaka (0010A) e a
# conversa do Kyousuke com a Kirino sobre a amizade dela com a Kanako (0011A). Reservados o namoro e o consolo afetuoso.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RESERVADAS = {
    "_KIFK_0010A": {i: RA for i in (24, 25, 35, 36, 38, 39, 40, 42, 57, 58, 59, 60, 61, 62, 65)},
    "_KIFK_0011A": {50: RA},
}
A = {
    1: "Liga, desliga",
    20: "————Que raiva.",
    21: "Assim que saímos de casa, a Kanako resmungou baixinho.",
    23: "Resumindo. O que o seu pai quer dizer é",
    27: "N-não fala assim, como se fosse pouca coisa!",
    28: "Ferrou, né!",
    29: "Por quê?",
    48: "......Mas não dá.",
    49: "Por quê?",
    51: "Eu...... sempre sou detestada pelos pais dos outros, pelos adultos.",
    53: "Senão—eu nem atuaria sem estar num palco.",
    54: "Ah...... entendi.",
    55: "Aquela atuação de boa moça, estranhamente boa pra uma besta como ela,",
    56: "não era só treino pra virar idol.",
}
B = {
    1: "A irmã e a amiga dela",
    15: "......Ufa.",
    16: "——Por ter chamado, eu fiz a Kanako passar por um aperto.",
    17: "Depois de falar grosso pra Kanata-san que eu ia dar apoio.",
    18: "Apresentar à família.",
    19: "É um caminho que não dá pra evitar, mas eu me sinto responsável.",
    20: "Achei que ia dar um pouco mais certo——",
    21: "......Aliás.",
    22: "Por que a Kirino não ficou do nosso lado?",
    23: "Se nós dois tivéssemos ajudado, talvez——",
    32: "——Falando no diabo.",
    34: "Ei.",
    40: "O quê?",
    41: "O que foi aquilo agora há pouco?",
    43: "Hã?",
    44: "Na hora em que eu apresentei a Kanako. Por que você não ajudou?",
    51: "É sua amiga, ué.",
    54: "Não é?",
    56: "É.",
    62: "A Kanako é a minha melhor amiga.",
    63: "Ela disse com todas as letras.",
    64: "Pois é......",
    88: "Por que você me trata tão normal......? Você tinha dito que era nojento——",
    90: "Ué, a gente é amiga.",
    92: "————Kanako.",
    98: "Aaah, ultimamente eu achava suspeito o jeito que a Kirino me olhava.",
    100: "Agora entendi que era isso. Nojento, sério. Essa é a Kirino",
    102: "......Só isso.",
    123: "A amizade dessas duas é de verdade.",
    124: "Mas, se é assim...... por quê.",
    126: "——Eu também tenho os meus motivos.",
    127: "Motivos?",
    133: "Motivos são motivos. Não posso te contar, nem pretendo.",
    134: "Desculpa, mas eu não posso ficar do lado de vocês.",
    136: "............Desculpa.",
    142: "......Ah, é.",
    143: "Não entendi direito, mas, se você diz isso, deve ter os seus motivos.",
    144: "Por ora, não vou insistir.",
}
T = {
    "_KIFK_0010A": {"pt": espelhar("_KIFK_0010A", A), "nt": {}},
    "_KIFK_0011A": {"pt": espelhar("_KIFK_0011A", B), "nt": {
        88: "@88–@102: lembrança do jogo anterior (a Kanako descobre o hobby da Kirino).",
    }},
}
