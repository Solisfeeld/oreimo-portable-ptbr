# _FAYA_0006G a _FAYA_0008E — rev1, do JP. Rota Ayase (3º ano do fundamental): a fantasia de Thanatos (0006G), as pazes no
# maid café (0007A) e o final ruim "yandere" (0008E). Reservados: a Ayase com a fantasia reveladora (sexualização) e o carinho.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
MS = "conteúdo sugestivo envolvendo menor (Ayase, do fundamental, com a fantasia reveladora de Thanatos)"
RESERVADAS = {
    "_FAYA_0006G": {i: MS for i in (1, 19, 26, 27, 29, 36, 37, 38, 40, 51, 52, 62, 63, 64, 65, 67, 73, 74, 75, 80, 81, 82,
                                    84, 85, 87)},
    "_FAYA_0007A": {28: MS, 101: RA},
}


def escala(prefixo, texto, inicio, n):
    """Distribui `texto` em n pedaços com comandos de escala decrescentes a partir de `inicio` (como no JP)."""
    partes, resto = [], texto
    for k in range(n, 0, -1):
        corte = max(1, round(len(resto) / k))
        partes.append(resto[:corte])
        resto = resto[corte:]
    return prefixo + "".join(f"｛{inicio - i}：{p}｝" for i, p in enumerate(partes))


A = {
    18: "......Onii-san.",
    20: "......Hã?",
    30: "Não precisa se forçar, viu?",
    41: "Ah, ei......",
    69: "É...... Onii-san?",
    70: "Lin......",
    71: "Lin?",
    79: "Onii-san, a sua voz......",
    83: "É...... você está bem mesmo, Onii-san?",
    86: "Q......!?",
    88: "｛200：Seu tarado!!｝",
    102: "Nesse instante, o chute alto da Ayase, que pelo jeito tinha chegado ao limite da vergonha, ceifou com perfeição a minha consciência.",
}
B = {
    1: "A linha divisória entre otaku e gente comum",
    13: "O maid café que eu tinha apresentado à Ayase da outra vez.",
    14: "Na mesma mesa da outra vez, eu e a Ayase sentamos do mesmo jeito.",
    22: "Francamente......",
    24: "Quando o assunto é safadeza, você não tem seriedade nenhuma, Onii-san.",
    26: "Você se diverte me fazendo passar vergonha?",
    27: "Não~, não é bem isso.",
    34: "Poxa...... lá vem você de novo com essa conversa......",
    35: "Haha...... é, né.",
    36: "De fato, talvez eu tenha me empolgado um pouco demais......",
    38: "Você sempre, sempre me deixa em apuros assim, Onii-san.",
    39: "Por isso, já pedi desculpa.",
    40: "Pra Ayase melhorar o humor, eu só peço desculpas.",
    41: "Vendo isso, a Ayase deu um suspiro baixinho.",
    47: "Haa, tudo bem, chega.",
    48: "Me perdoa?",
    50: "Tá bom. Vamos fazer as pazes.",
    58: "E aí, o que a gente faz depois?",
    64: "Se possível, mais um pouco......",
    65: "A Ayase, por um instante, ia dizer alguma coisa...... e acabou não dizendo nada e sorriu pra mim.",
    71: "......Não, pode ser aonde você quiser ir, Onii-san.",
    75: "Ayase. ......Obrigado.",
    77: "Q-que é isso, de repente......",
    78: "É que hoje você se esforçou bastante, né?",
    80: "Que nada......",
    81: "Não esconde. Agora há pouco, quando a gente foi ver doujinshi, você não tava muito a fim, tava?",
    87: "......Isso......",
    88: "É só pensar um pouco pra entender.",
    89: "A Ayase, que até outro dia detestava otakus, hoje tava estranhamente animada.",
    90: "Ver você rindo com um doujinshi da Meruru na mão me deixou feliz. Mas......",
    91: "Não dá pra aceitar assim tão fácil.",
    92: "Porque, se fosse assim, ela, que adora a Kirino, não teria brigado com a Kirino por isso.",
    93: "Hoje você se esforçou por mim...... pra me deixar tranquilo, né?",
    94: "A Ayase quis mostrar com atitudes que não vai mais brigar com a Kirino por coisas assim.",
    95: "Por isso, obrigado.",
    112: "É? Então vamos até os lugares mais profundos?",
    118: "É-é......",
    119: "Já que tá decidido, vamos aos lugares onde ainda não fomos......",
    120: "Abri o mapa feito pela Saori e comecei, todo animado, a procurar o próximo destino.",
    126: "É...... Onii-san?",
    127: "Hmm?",
    133: "......Não, deixa pra lá.",
    134: "Perguntei sem levantar o rosto, e a Ayase recuou com um sorriso meio sem jeito.",
    135: "......Ah, entendi.",
    136: "Pode ficar tranquila. Não vou te levar a nenhum lugar estranho.",
    142: "......Tá.",
}
C = {
    1: "Olhe para mim",
    13: "Levei a Ayase pra fora do maid café e saí andando pra percorrer o mapa todo.",
    14: "Parece que Akiba ainda tem muito mais pra explorar, Ayase.",
    20: "É-é mesmo?",
    21: "É, segundo este mapa......",
    28: "Opa, achei, achei!",
    29: "Olha só, Ayase. Este é o famoso——",
    35: "......É, Onii-san?",
    42: "Dizem que, nas vielas mais pra frente, ainda ficaram resquícios da Akihabara de antigamente——",
    48: "Onii-san, espere......",
    55: "Ufa, deu pra ver bastante coisa.",
    56: "Depois de tudo isso, ela já deve ter deixado de ser novata em Akiba.",
    57: "Com certeza, a Ayase não vai mais ficar sem assunto com a Kirino......",
    63: "......Escute, Onii-san?",
    64: "Hm? O que foi, Ayase?",
    65: "A Ayase me chamou, e eu me virei.",
    66: "Pensando bem, acho que ela me chamou várias vezes pelo caminho.",
    67: "Será que ela se cansou com a maratona?",
    73: "Me desculpe, Onii-san.",
    75: "Hã?",
    101: "Um impacto repentino. Quando percebo, sinto o chão duro bem ao lado do rosto.",
    102: "......Ué, por que eu......?",
    103: "Me desculpe mesmo. Mas eu me esforcei, sabia?",
    104: "O barulho da multidão tá longe. Mas a voz da Ayase tá bem perto.",
    105: "E mesmo assim, você não olhava pra mim nem um pouco......",
    106: "A voz ecoa na minha cabeça, como se sussurrasse no meu ouvido.",
    107: "Já não ouço outro som......",
    108: escala("I", "sso não pode. Olhe sempre só pra mim, por favor.", 99, 24),
    109: escala("", "Basta você olhar só pra mim——", 75, 21),
    110: "Triste, e feliz. Só o sorriso doentio da Ayase ficou gravado na minha mente......",
}
T = {
    "_FAYA_0006G": {"pt": espelhar("_FAYA_0006G", A), "nt": {}},
    "_FAYA_0007A": {"pt": espelhar("_FAYA_0007A", B), "nt": {}},
    "_FAYA_0008E": {"pt": espelhar("_FAYA_0008E", C), "nt": {
        1: "Final ruim cômico (Ayase 'yandere').",
        108: "Comandos de escala decrescentes (99→76 e 75→55 em @109) redistribuídos pelo texto PT, como no JP.",
    }},
}
