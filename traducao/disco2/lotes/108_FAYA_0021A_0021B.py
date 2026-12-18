# _FAYA_0021A e _FAYA_0021B — rev1, do JP. Rota Ayase (3º ano do fundamental): a Ayase e a Kanako no café (0021A) e a
# conversa das duas com narração da Ayase (0021B, feminina). Reservados: o romance e a conversa sobre "ir até o fim"/maiô.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
MS = "conteúdo sexual envolvendo menores (Ayase e Kanako, do fundamental: 'ir até o fim', sedução, maiô)"
RESERVADAS = {
    "_FAYA_0021A": {i: RA for i in (91, 93, 103, 109, 110)},
    "_FAYA_0021B": {**{i: RA for i in (39, 52, 54, 55, 65, 66, 68, 70, 89, 90, 98, 100, 154, 155)},
                    **{i: MS for i in (103, 104, 114, 117, 118, 119, 121, 122, 157, 158, 159, 160)}},
}
A = {
    1: "Depois da tempestade, a terra firma",
    17: "Quando cheguei em casa, a minha mãe me pediu pra fazer compras......",
    23: "No caminho, vi você e a Kanako conversando, e vocês entraram direto no café......",
    24: "Então ficou curiosa e seguiu a gente. Como dizer, mesmo sendo a minha namorada, que iniciativa absurda......",
    38: "Q-que foi? Podia ter falado com a gente, ué?",
    40: "Kanako...... você tava tentando se esconder, não tava?",
    42: "N-não tava, não?",
    48: "Mentira. Eu ouvi.",
    54: "......Ouvido de tuberculoso.",
    60: "Disse alguma coisa?",
    62: "Nada, não......",
    72: "E você também, Onii-san!",
    74: "......Opa, agora a mira é em mim!? Lá vêm as palavras duras da Ayase...... ué?",
    76: "Poxa! Você é bonzinho demais, Onii-san, e já vai logo ouvir o problema dos outros......",
    82: "E aí me deixa de lado......",
    83: "Ela reclama, resmungando...... mas, ué? Sei lá, as palavras dela tão menos afiadas......",
    84: "Não, pra ouvir direito, não tem jeito, né?",
    90: "Isso é verdade, mas......",
    94: "Hã? Disse alguma coisa?",
    96: "Não. Só que agora, finalmente, eu entendi o que a Onee-san passa.",
}
B = {
    1: "Dúvida, suspeita, contenção, amarras",
    30: "......Francamente.",
    31: "Poxa, Kanako? Por que você tá tão mal-humorada?",
    37: "Nadaaa?",
    38: "Mais ou menos desde que o Onii-san foi embora, sei lá por quê, a Kanako ficou de mau humor de repente.",
    40: "Haa......",
    41: "Um suspiro escapa sem querer.",
    42: "Fiz de novo um sermão...... O Onii-san parecia não ligar, mas isso não é bom, né?",
    43: "Tenho que ter um coração mais aberto......",
    49: "......Aliás~",
    50: "O-o quê?",
    57: "N-não fica brava. Não é isso que a Kanako quer dizer~",
    58: "Quando levantei um pouco a voz, a Kanako fez cara de aflita.",
    59: "Eu...... nem tô brava!",
    67: "Do que essa garota tá falando?",
    71: "......Disse alguma coisa?",
    77: "Não. Nada.",
    80: "A Kanako continuou resmungando alguma coisa depois disso......",
    81: "mas, passado um tempo, pareceu se recompor e se virou pra mim.",
    87: "Mas, olha? ......Tem bastante mulher em volta dele, né? Tudo bem, isso aí?",
    88: "I-isso......",
    91: "Sem saber se a Kanako percebia ou não o que eu sentia, ela começou a falar como quem acertou na mosca.",
    97: "Bom? Eu só dou uma força pra ele como fã número 1~. E as outras, hein?",
    102: "De fato, tem gente assim. Por exemplo, aquela meio vergonha alheia—Kuroneko? -san......",
    107: "Escuta, Ayase?",
    108: "Como quem estende a mão pra mim, que tô aflita, a Kanako fala com carinho.",
    128: "Bom, a Ayase é certinha, então talvez não consiga, né?",
    129: "O \"certinha\" que a Kanako disse se cravou no meu peito.",
    130: "Se o Onii-san pensar que eu sou uma mulher assim, rígida, sem graça......",
    131: "Não, talvez ele já pense......?",
    133: "Ué? Eeei, Ayase? ......N-não fica quieta! Foi mal, vai~",
    134: "......Kanako.",
    143: "Desculpa. Vou embora primeiro.",
    145: "......Hã? Pera!? E a conta daqui......!",
    152: "Levanto da mesa e saio direto da loja. Os pés seguem pra rua de comércio.",
    153: "Tenho que fazer as compras que a minha mãe pediu......",
    156: "Dando voltas e voltas.",
}
T = {
    "_FAYA_0021A": {"pt": espelhar("_FAYA_0021A", A), "nt": {
        54: "地獄耳 → 'ouvido de tuberculoso' (quem ouve tudo).",
        96: "お姉さん = a Manami ('Onee-san', como a Ayase a chama no Disco 1).",
    }},
    "_FAYA_0021B": {"pt": espelhar("_FAYA_0021B", B), "nt": {
        1: "Narração da Ayase (わたし): concordância feminina.",
        102: "黒猫？さん: a Ayase não sabe bem o apelido (interrogação mantida).",
    }},
}
