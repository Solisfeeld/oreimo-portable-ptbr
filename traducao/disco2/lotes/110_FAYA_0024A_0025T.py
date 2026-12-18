# _FAYA_0024A e _FAYA_0025T — rev1, do JP. Rota Ayase (3º ano do fundamental): a Kanako enterrada na areia e a Kirino
# fugindo (0024A, comédia); a Conversa a Dois de reconciliação (0025T, quase toda romântica: reservada).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
NEUTRAS_25T = {25, 26, 29, 40, 51, 53, 54, 57, 58, 60, 127, 131, 133, 134, 136}
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_FAYA_0025T.txt")
RESERVADAS = {
    "_FAYA_0024A": {i: RA for i in (13, 14, 15, 61, 171)},
    "_FAYA_0025T": {e.idx: RA for e in _E if not e.pt and e.idx not in NEUTRAS_25T},
}
A = {
    1: "Pior do que levar coice de cavalo",
    16: "......Mesmo assim, que demora.",
    18: "............Que calor.",
    21: "..................Ei, ei, ainda vai demorar?",
    22: "Por mais que garota demore pra se trocar, já tá dando preocupação......",
    25: "......Hm? O que é aquilo?",
    26: "Sem eu perceber, juntou uma multidão na areia, ali pertinho.",
    27: "A Ayase ainda não dá sinal de vir; vou dar só uma espiada......?",
    28: "Levado pela curiosidade, abri caminho pela multidão e——",
    38: "......O quê......",
    43: "......O que você tá fazendo?",
    44: "D-demorou pra perceber! Me tira daqui logo, seu!?",
    45: "Aah, que bom que você tá aproveitando a praia. Tchau.",
    46: "Pera! Vai me largar!? Isso não se faz! A gente é amigo, né?",
    47: "Ei, espera aí. Quem disse que somos amigos? As pessoas em volta vão achar que eu sou igual a você!",
    48: "Anda logo! A fulana vai voltar!",
    49: "......Fulana?",
    50: "Quem é \"a fulana\"? Por mais que seja, não conheço ninguém que faria uma coisa tão cruel——",
    60: "O-Onii-san!? Como você tá aqui......?",
    62: "......Ayase. Que situação caótica é essa......",
    64: "Parece que ela seguiu a gente......",
    65: "......Hã?",
    67: "Parece que veio tirar sarro da gente.",
    68: "Até Atami, só pra isso?",
    70: "Até Atami, só pra isso......",
    71: "Que desperdício de esforço, hein......",
    77: "Me tira daqui!",
    78: "Não, desta vez a culpa é toda sua......",
    79: "V-vai me abandonar? É brincadeira, né~......?",
    80: "De fato, a culpa é dela—mas esse estado é dó demais. Bom, do jeito dela, parece arrependida, então, por esta vez",
    81: "E-escuta...... Ayase.",
    82: "......O quê?",
    83: "Posso tirar ela daí?",
    84: "Não pode, Onii-san.",
    86: "Foi mal, Kanako. Eu sou impotente......",
    87: "E-espera! Então pelo menos faz outra pessoa além de mim passar pela mesma coisa!?",
    88: "Hã?",
    92: "Se quer saber...... já sabe, né?",
    93: "......Tá bom.",
    103: "Onii-san!?",
    104: "Olha, ela parece arrependida. Desta vez, perdoa por consideração a mim, vai?",
    106: "......S-só desta vez, viu?",
    123: "S-salva~......",
    125: "E aí, que história é essa de outra pessoa?",
    126: "......Olha, aquela ali.",
    137: "Ah......",
    138: "Hã......?",
    139: "......K-Kirino?",
    145: "Ferrou, me acharam!?",
    149: "A-aquela ali fugiu!",
    150: "O que ela quer, afinal!?",
    151: "Droga!",
    152: "Ah, Onii-sa——",
    154: "A Kirino sai correndo sem olhar pra nada. Eu vou atrás dela.",
    155: "Mas, claro, não alcanço. Pelo contrário, as costas dela vão ficando cada vez menores......",
    156: "Óbvio: afinal, ela é atleta de corrida.",
    164: "Quando voltei, a Ayase estava sozinha, de pé, isolada.",
    165: "......Ué, e a Kanako?",
    166: "......Ela fugiu.",
    167: "Pelo jeito, a Kanako escapou do perigo de vida.",
    168: "Ah, é?",
    169: "Desculpa, Ayase, mas soltei um suspiro de alívio sem querer. Vendo isso, a Ayase fez um bico ainda mais emburrado.",
}
B = {
    25: "Está me ouvindo, Onii-san?",
    26: "Hã? Ah, claro.",
    29: "Hã? O quê?",
    40: "De fato, eu deixei a Ayase pra trás. Por isso, no fim, ela ficou sozinha......",
    51: "......Mas, naquela hora, a Kanako tava lá.",
    53: "Mas, com aquele jeito dela? Não pensou que ela ia fugir na primeira brecha?",
    54: "Não imaginei que a Ayase fosse deixar ela fugir......",
    57: "......O que você quer dizer com isso?",
    58: "É, isso—foi modo de dizer......",
    60: "......Bom, tudo bem.",
    127: "Ayase?",
    131: "Assim eu fico confiante.",
    133: "......Com a Kirino eu converso depois; agora, vamos nos divertir?",
    134: "Vamos, já que viemos à praia.",
    136: "Ah, é. Antes disso——",
}
T = {
    "_FAYA_0024A": {"pt": espelhar("_FAYA_0024A", A), "nt": {
        1: "馬に蹴られる (provérbio: quem atrapalha casal leva coice de cavalo).",
        48: "ヤツ = a Ayase (sem nomear, como no JP) → 'a fulana'.",
    }},
    "_FAYA_0025T": {"pt": espelhar("_FAYA_0025T", B), "nt": {}},
}
