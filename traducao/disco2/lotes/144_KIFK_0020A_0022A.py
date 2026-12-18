# _KIFK_0020A a _KIFK_0022A — rev1, do JP. Rota Kanako (3º ano do fundamental): a Manami vira "mestra" de culinária (0020A);
# a reflexão do Kyousuke sobre o namoro (0021A, reservada salvo o início neutro); o "conselho de vida" com o pai (0022A).
# Reservados: o namoro, a sexualização da Kanako ("heroína lolirori", "olhar com malícia", "quando posso fazer coisas
# safadas", "tocar o peito") e o namoro dos pais na época do colégio (eram menores então).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

MS = "conteúdo sugestivo/romântico envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RP = "romance de personagens quando eram menores (Daisuke e Yoshino no colégio)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0021A.txt")
RESERVADAS = {
    "_KIFK_0021A": {e.idx: MS for e in _E if not e.pt and e.idx not in (20, 21, 22)},
    "_KIFK_0022A": {**{i: MS for i in (38, 39, 42, 48, 49, 51, 52, 54, 55, 56, 57, 58, 60, 61, 63, 64, 149, 150)},
                    **{i: RP for i in (85, 98, 120, 121, 122, 124, 139, 141)}},
}
A = {
    1: "Uma estranha relação de mestra e discípula",
    17: "——Tá bom, entendi.",
    19: "Deixa comigo, Kanako-chan.",
    20: "......Pedi no embalo, mas",
    21: "quem diria que ela fosse aceitar tão fácil.",
    22: "Essa pessoa não é boazinha demais? Não tá tramando alguma coisa?",
    24: "Então, vamos já começar com uma aulinha de como escolher os ingredientes.",
    25: "......Que jeito estranho de falar.",
    26: "Hunf, bom...... se ela vai me ensinar, então vou aprender.",
    27: "Conto com você, mestra!!",
}
B = {
    20: "......Uaah.",
    21: "A Kanako tem compromisso; parece que hoje a gente não se vê.",
    22: "Sem jeito, mergulhei nos estudos pro vestibular.",
}
C = {
    1: "Conselho de vida: o caso de Kousaka Kyousuke",
    12: "......Já deve ser hora do jantar.",
    28: "Na sala, só estava o meu pai.",
    29: "A Kirino não estava, e a minha mãe parecia ainda estar cozinhando.",
    31: "Ei, pai.",
    36: "O que foi, Kyousuke?",
    66: "Nada disso. Eu sempre fui um homem de princípios.",
    67: "O meu pai estufa o peito.",
    68: "Aí a minha mãe deu uma cortada.",
    81: "Princípios, nada. Você era só lerdo demais.",
    83: "......Onde?",
    87: "......Não me lembro.",
    89: "Lá vem você fugindo de novo. Isso aí, no fim, nunca mudou.",
    91: "Já que é uma boa oportunidade, vamos conversar até você lembrar de tudo e se arrepender.",
    92: "......A minha mãe dá medo.",
    94: "..........Kyousuke, a culpa é sua.",
    95: "Problema seu——!",
    97: "Pai, sabe......",
    101: "｛200：Pffft｝",
    106: "Aaaah——!!",
    108: "Seu grande idiota!! O que é que você está perguntando pro seu pai!!",
    109: "É errado querer usar a experiência dos pais como referência!?",
    111: "Aliás, a minha experiência não serve de referência.",
    112: "Serve, sim. A prova é a gente estar aqui.",
    115: "O meu pai faz uma cara de profundo desgosto.",
    116: "Do jeito que ele é, falar de romance não combina nem um pouco com ele.",
    118: "Hmpf, muito bem.",
    119: "Parece que resolveu contar.",
    126: "Prefiro manter o \"sem comentários\".",
    143: "Ugh......",
    146: "Kyousuke, não vá imitar o seu pai, hein.",
    147: "......A-ah, tá.",
    151: "......Entendi bem, pai.",
    154: "Vou tentar pedir conselho pro meu pai.",
    156: "......Por que está calado? Se tem algo a dizer, diga logo.",
    157: "C-certo.",
}
T = {
    "_KIFK_0020A": {"pt": espelhar("_KIFK_0020A", A), "nt": {20: "Narração da Kanako (あたし)."}},
    "_KIFK_0021A": {"pt": B, "nt": {}},
    "_KIFK_0022A": {"pt": {k: v for k, v in espelhar("_KIFK_0022A", C).items() if k not in RESERVADAS["_KIFK_0022A"]},
                    "nt": {66: "硬派 → 'homem de princípios' (o tipo durão que não corre atrás de garotas)."}},
}
