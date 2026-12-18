# _KIFK_0002A — rev1, do JP. Rota Kanako (3º ano do fundamental): a Kanako enterrada, a Ayase furiosa e a lupa. Traduzida a
# comédia; reservados a conversa sobre o namoro, o "lolicon" e a provocação sugestiva com a Kanako imobilizada (beijo na testa).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance/conteúdo sugestivo envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0002A.txt")
RESERVADAS = {"_KIFK_0002A": {**{i: RA for i in (65, 66, 68, 69, 70, 72, 73, 75, 76, 87)},
                              **{e.idx: RA for e in _E if not e.pt and e.idx >= 130}}}
P = {
    1: "Foco de sol",
    33: "......Então foi assim que ela acabou nesse estado.",
    34: "Que pirralha sem medo nenhum......",
    35: "Falar daquele jeito com a Ayase-sama; dava pra imaginar o que ia acontecer.",
    37: "Me tiraaa! Me tira daquiii!",
    38: "Não...... ela não imaginou mesmo.",
    39: "Kanako...... você é idiota, né.",
    40: "E-escuta...... Ayase.",
    41: "......O quê?",
    42: "Posso tirar ela daí?",
    43: "Não pode, Onii-san.",
    45: "Bom, eu entendo muito bem você achar a Kanako irritante.",
    46: "Ei!",
    47: "Não lê o clima, se empolga fácil, e na primeira brecha tira sarro da gente.",
    48: "Vai me trair!? Kyousuke!",
    49: "Cala a boca. Fica quieta um pouco.",
    52: "Não cutuca a minha bochecha! Depois você me paga!",
    53: "Ignorando o barulho—escuta, Ayase, eu também vou dar uma bronca nela. Perdoa ela, vai?",
    63: "......Hmm.",
    77: "Uhi, a onda tá batendo na minha cara!",
    80: "E-ei...... Ayase? O que foi?",
    82: "Onii-san, seu bobo!",
    95: "Ai, ai...... o que deu nela? Por que tá brava......",
    96: "Peguei o objeto que a Ayase atirou em mim.",
    97: "......Eca.",
    98: "............Sério?",
    102: "Kyousuke! Me tira! Me tira logo!",
    103: "Tá quente! A minha cara tá esquentando, tá quente demais!",
    104: "｛150：Uoooooooh!!｝",
    108: "Parece que ela tá tentando sair sozinha.",
    109: "......Ei, Kanako, a fulana foi embora.",
    113: "Hã? Sério!? Quando!",
    114: "Aliás, que demais! Kyousuke, você espantou a Ayase!?",
    115: "Espantar, não; ela ficou furiosa do nada e foi embora.",
    116: "Que é isso? Não faz sentido.",
    117: "Né? ......E deixou cair isto.",
    119: "O rosto da Kanako empalidece na hora.",
    120: "Deve ter imaginado. Pra que este objeto ia ser usado.",
    122: "O que a Ayase atirou em mim foi......",
    126: "uma lupa.",
}
T = {"_KIFK_0002A": {"pt": {k: v for k, v in espelhar("_KIFK_0002A", P).items() if k not in RESERVADAS["_KIFK_0002A"]},
                     "nt": {126: "A lupa: a Ayase ia concentrar o sol no rosto da Kanako enterrada (título 太陽フォーカス)."}}}
