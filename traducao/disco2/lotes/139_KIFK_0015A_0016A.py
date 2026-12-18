# _KIFK_0015A e _KIFK_0016A — rev1, do JP. Rota Kanako (3º ano do fundamental): a decisão da Kanako de dar o troco (0015A) e o
# encontro com a Manami (0016A). Traduzidas a parte cômica e a neutra; reservados o afeto do casal, a oposição ao namoro, os
# parabéns pelo namoro e o ciúme.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RESERVADAS = {
    "_KIFK_0015A": {i: RA for i in (23, 25, 26, 27, 29, 31, 32, 34, 35, 50, 51, 52, 54, 55, 57, 60, 98, 116, 129, 130, 132,
                                    133)},
    "_KIFK_0016A": {i: RA for i in (14, 38, 39, 45, 46, 47, 49, 50, 56, 85, 93, 94, 95, 96, 97, 98, 99, 101, 102)},
}
A = {
    1: "A decisão da Kanako",
    43: "Agora há pouco, junto com a Ayase, tinha uma lá com a cabeça meio pirada, né?",
    44: "......Que jeito horrível de lembrar dela.",
    45: "Bom, é. ......Sei de quem você tá falando.",
    47: "Aquela é conhecida sua, né?",
    48: "É. Uma amiga em comum, minha e da Kirino.",
    58: "A Kirino e a Ayase são amigas importantes pra ela.",
    59: "Não é um laço leve, como parece à primeira vista.",
    61: "E——",
    79: "\"——A gente não se dá bem com os pais. E aí——agora a gente mora só nós duas, irmãs.\"",
    80: "\"Ahaha, o tal ambiente familiar complicado, sabe?\"",
    99: "Eu ia falar com ela de novo, pra animá-la, mas",
    108: "｛130：Aaaaaah——!＿Drooooooooooooooga～～～～～～～～～～～～～～!｝",
    110: "｛120：Que raiva, que raiva, que raiva, que raiva!!!!＿Que saco, sério, aquelas feiosas!!!!｝",
    112: "｛150：Kyousuke!!｝",
    113: "S-sim!",
    115: "Fica olhando!! Eu vou dar o troco naqueles lá, com certeza!!",
    118: "\"Lembrem-se disto\" quem diz sou eu, pô!",
    120: "Aquele velho, eu vou ver com estes olhos ele morrer de velhice!",
    122: "E a Ayase, quando ela tiver encalhada e desesperada, eu vou tirar sarro dela na reunião de ex-alunos!",
    124: "Hyahyahyahya.",
    126: "Já decidi. Algum problema?",
    127: "Olhei, pasmo, pra Kanako, que estufava o peito sem nenhum pudor——",
    128: "Hahahahaha——",
}
B = {
    1: "A Manami e a Kanako",
    13: "Bom, como a gente vai dar o troco——",
    15: "No caminho pra frente da estação, alguém nos chamou.",
    27: "Ué? Kyou-chan?",
    28: "Hm? Opa, Manami.",
    29: "Quem é?",
    30: "É......",
    31: "Essas duas não se conheciam, né?",
    32: "Deixa eu apresentar. A minha amiga de infância, Tamura Manami.",
    34: "Muito prazer~",
    35: "......E aí.",
    36: "E...... esta é a Kurusu Kanako.",
    58: "Se não se importar, vamos ser amigas também?",
    59: "Ah, tá. ......O prazer é meu.",
    61: "Tá bom, conto com você~. Se tiver algum problema, pode me pedir conselho quando quiser.",
    63: "Acho que com certeza vou poder ajudar.",
    64: "Posso te chamar de Kanako-chan?",
    65: "Pode, mas",
    66: ".........Sei lá, parece boazinha demais; é suspeito.",
    70: "｛125：Hã, hããã?｝",
    71: "Desculpa, Manami, eu também pensei isso agora há pouco.",
    77: "A-até você, Kyou-chan!?",
    78: "Bom, mas, no caso dela, não é fingimento.",
    79: "Sério?",
    80: "Sério, sério.",
    81: "Se ela estivesse fingindo, teria me enganado por mais de dez anos.",
    82: "Isso já é demais.",
    83: "Hmmm.",
    84: "......Sei lá, sem graça.",
    91: "Ahaha...... desculpa, Kanako-chan.",
    108: "Opa. Não quero atrapalhar; já vou indo.",
    109: "Ainda tem muita coisa que eu queria conversar—mas fica pra próxima.",
}
T = {
    "_KIFK_0015A": {"pt": espelhar("_KIFK_0015A", A), "nt": {
        79: "@79–@80: lembrança da fala da Kanata (_KIFK_0008A @57–@58).",
    }},
    "_KIFK_0016A": {"pt": espelhar("_KIFK_0016A", B), "nt": {}},
}
