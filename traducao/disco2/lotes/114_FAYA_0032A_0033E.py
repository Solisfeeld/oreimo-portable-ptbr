# _FAYA_0032A e _FAYA_0033E — rev1, do JP. Rota Ayase: a cena final do casal (0032A, romântica com insinuação sexual:
# reservada inteira) e o epílogo de anos depois (0033E): traduzida a comédia familiar (Kirino e a sobrinha na reunião de
# pais); reservados o romance do casal e as falas sobre "casar com o pai"/ciúme da tia (o salto no tempo não muda o critério).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem que é menor de idade na rota (Ayase, 3º ano do fundamental)"
RF = "romance/ciúme envolvendo família (filha × pai, 'amante' tia)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_FAYA_0032A.txt")
RESERVADAS = {
    "_FAYA_0032A": {e.idx: RA for e in _E if not e.pt},
    "_FAYA_0033E": {**{i: RA for i in (89, 90, 91, 92, 95, 96, 108)},
                    **{i: RF for i in (64, 66, 76, 84, 85, 86, 87, 88)}},
}
P = {
    1: "O milagre que continua",
    14: "——Naquele dia, eu enfrentava um dos maiores apuros da minha vida.",
    15: "............Não dá...... eu não aguento mais......",
    16: "Poxa...... crie coragem de uma vez.",
    17: "Você fala isso, mas...... eu fico nervoso.",
    18: "Até hoje você já passou por situações muito mais tensas, não passou?",
    19: "No trabalho, por exemplo.",
    20: "Isso é verdade, mas. Como dizer? O tipo de nervosismo é outro.",
    21: "Eu ando muito ocupado no trabalho...... até hoje nunca consegui ir.",
    22: "......Nervoso assim, só fiquei quando a Chitose nasceu.",
    23: "......Que exagero.",
    24: "E, antes disso, quando fui me apresentar aos seus pais.",
    25: "Naquela hora, achei que ia morrer.",
    26: "Tá, tá. É verdade.",
    27: "——Ei, você ainda tá enrolando?",
    28: "Se não for logo, vou te deixar pra trás! E se a gente não chegar a tempo!?",
    29: "Por que é você a mais animada? De onde você tirou essa filmadora parruda?",
    30: "Comprei uma nova pra este dia, óbvio! Pra filmar o grande momento da Chii-chan!",
    31: "Nossa...... a filmadora deste ano é enorme, hein? Quanto custou?",
    32: "Dois milhões e quinhentos mil ienes.",
    33: "Idiota...... tem uma idiota aqui......",
    34: "Aha...... ahaha...... é bem a sua cara, Kirino.",
    35: "......Francamente.",
    36: "Vamos criar coragem e ir. ——Se a gente se atrasar, ela é capaz de mandar pagar os dois milhões e meio.",
    38: "Isso.",
    39: "Hoje é um dia muito especial.",
    40: "——O dia de aula aberta aos pais da nossa filha.",
    45: "......Haa...... haa",
    46: "......Isso, Chii-chan, isso......",
    47: "Chegou! Chegou a vez da Chii-chan! Uhuuu, é um anjo de verdade♪",
    48: "Ah, com licença. Posso ficar nesse lugar? Queria filmar o perfil da minha menina.",
    49: "Ei! Para com isso! Tá incomodando todo mundo!!",
    55: "——————Ugh.",
    56: "Aquela idiota tomou bronca da sobrinha.",
    57: "D-desculpa, Chii-chan.",
    58: "V-vai pra longe. Hunf.",
    59: "......Uuh.",
    60: "......Ei, Ayase. Por que a Chitose não gosta da Kirino?",
    61: "A Kirino passou uns anos fora do Japão por causa do trabalho, lembra?",
    62: "Nesse tempo, a Chitose esqueceu completamente da Kirino......",
    63: "......Coitada. E ela que é tão coruja.",
    65: "......Que é isso?",
    93: "É verdade.",
    94: "——Desde então, as estações deram muitas voltas.",
    97: "O trabalho pesado do dia a dia, o cansaço acumulado: tudo some quando vejo esta cena.",
    103: "Pois bem.",
    104: "Que tipo de adulta será que a nossa filha vai ser, e que vida vai levar?",
    105: "Tomara que ela tenha um futuro feliz.",
    106: "Um dia a dia tranquilo.",
    107: "E——",
    141: "\"Comentários na Conversa a Dois\" foi adicionado às Opções.",
    143: "\"Dicas da Conversa a Dois\" foi adicionado às Opções.",
    147: "\"Cenários extras · Rota Ayase\" foi adicionado aos Extras.",
}
T = {"_FAYA_0033E": {"pt": espelhar("_FAYA_0033E", P), "nt": {
    1: "Epílogo de anos depois (casados, filha Chitose). Critério: o salto no tempo não libera o romance de quem era menor.",
    30: "ちーちゃん → 'Chii-chan' (Chitose).",
}}}
