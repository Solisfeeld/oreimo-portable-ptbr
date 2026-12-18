# _IYAM_0005A — rev1, do JP. Rota das irmãs: a volta para casa com a Kuroneko e o desafio ao gamer forte. Traduzido o não
# romântico; reservados a dedução da Hinata (ciúme = paixão), o quase pedido de namoro e as falas de "se apaixonar"/"babar"
# envolvendo as meninas do primário.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagens menores de idade (Kuroneko, 1º ano do EM; Hinata e Tamaki, do primário)"
RESERVADAS = {"_IYAM_0005A": {i: RA for i in (
    89, 94, 95, 101, 153, 158, 172, 174, 175, 181, 183, 189, 196, 199, 201, 205, 219, 220, 242, 267, 268)}}
P = {
    1: "Só ele não sabe",
    13: "Cheguei.",
    24: "Bem-vindo de voltaaa! E aí?",
    25: "Isso aí, trouxe a sua irmã de volta.",
    34: "............Cheguei.",
    38: "Uau, é verdade.",
    44: "Nee-sama.",
    46: "Já está bem?",
    52: "......Sim, o meu coração foi purificado. ......Desculpe a preocupação.",
    58: "Uaah.",
    59: "É uma cena bonitinha, mas......",
    60: "a conversa continua parecendo má influência pra educação.",
    66: "......Que",
    67: "｛110：Kousaka-kun, que DEMAAAAAAAAAAAAAAAAAAIS!｝",
    70: "Não passou nem meio dia desde que a gente pediu!? Que resolução mais rápida é essa!?",
    76: "O senpai é um mestre em conselhos de vida.",
    82: "Uaau~",
    83: "Hahaha, que é isso.",
    85: "Valeu, Kousaka-kun.",
    86: "De nada.",
    87: "Eu não disse que podia deixar comigo?",
    91: "Que incrível, Onii-chan.",
    92: "Não~, hahaha.",
    102: "......Que bom. Pelo jeito, é a Kuroneko de sempre, totalmente.",
    104: "Em vez de ficar conversando em pé, entra aí.",
    125: "E então——",
    126: "qual era a história, afinal?",
    128: "Hã?",
    129: "\"Hã\" nada. Por que você tinha virado rebelde?",
    135: "E-esse assunto já se resolveu, então tanto faz, não?",
    136: "Hm, é algo que ela não quer contar?",
    137: "Então talvez seja chato ficar insistindo.",
    138: "Tanto faz nada. E se o coração dela for corroído pelas trevas de novo?",
    139: "......É mesmo.",
    140: "A Hinata-chan quer saber direitinho por que a irmã ficou daquele jeito.",
    147: "Mas a Kuroneko parece não querer contar.",
    148: "Nessa hora, a Tamaki-chan disse:",
    149: "Onii-chan, como foi que você libertou o coração da Nee-sama das trevas?",
    150: "Hm? É......",
    151: "Pensando bem, eu não disse nada de mais, na verdade.",
    152: "E mesmo assim o humor da Kuroneko melhorou sozinho.",
    215: "Senpai.",
    216: "C-certo.",
    217: "Tenho um pedido a lhe fazer.",
    218: "O quê?",
    226: "......É que",
    228: "você sabe? O boato de que um gamer muito forte está vindo a esta cidade......",
    229: "Hã?",
    230: "Sei, sim. A Sena me contou.",
    236: "Então fica mais fácil.",
    248: "Silêncio, Hinata. Fique quieta.",
    260: "Bem, então...... é",
    261: "se eu conseguir vencer essa pessoa......",
    269: "você ouve...... o que eu tenho a dizer?",
    271: "Ela estava séria demais.",
    272: "Será uma espécie de promessa pra dar sorte?",
    273: "Seja como for, a minha resposta já tá decidida.",
    274: "Tá, pode ser.",
}
T = {"_IYAM_0005A": {"pt": {k: v for k, v in espelhar("_IYAM_0005A", P).items() if k not in RESERVADAS["_IYAM_0005A"]},
                     "nt": {67: "ＳＵＧＥＥＥ (gíria) → 'que DEMAAAIS'."}}}
