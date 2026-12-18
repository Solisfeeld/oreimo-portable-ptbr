# _KIFK_0013A e _KIFK_0014A — rev1, do JP. Rota Kanako (3º ano do fundamental): o "dá na boquinha" do sorvete (0013A,
# reservada salvo falas neutras) e a "aliança das trevas" da Ayase com a Kuroneko (0014A). Reservados o namoro, a declaração
# "a Kanako é minha namorada" e os sentimentos da Kirino pelo irmão.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagens menores de idade (Kanako, do fundamental; Kirino; Kuroneko)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0013A.txt")
RESERVADAS = {
    "_KIFK_0013A": {e.idx: RA for e in _E if not e.pt and e.idx not in (20, 25, 26, 28)},
    "_KIFK_0014A": {i: RA for i in (120, 122, 123, 127, 129, 130, 131, 137, 139)},
}
A = {
    20: "Haaa~",
    25: "Desculpa.",
    26: "......Aconteceu uma coisa que me deixou pra baixo.",
    28: "Ah, é......",
}
B = {
    1: "Firmada a aliança das trevas",
    20: "......Eu vi, viu? Tudinho.",
    21: "Hã!?",
    22: "Gyaaah!!",
    24: "A-Ayase!?",
    37: "......Eu também estou aqui.",
    38: "Hããã!? P-por que você também tá aqui!",
    39: "Aliás, por que você tá junto com a Ayase!!",
    40: "Vocês não se davam mal!?",
    47: "......Hmph......",
    49: "......Hehehe.",
    50: "O que é...... essa...... aura maligna......?",
    57: "......Graças à Saori-san, o mal-entendido se desfez. Fizemos uma trégua, Onii-san.",
    63: "Ela e eu firmamos uma aliança das trevas.",
    66: "Isso...... tendo aceitado a \"corrosão\" e renascido como anjo negro, ela já não é uma simples supermodelo.",
    68: "......Chame-a de \"Thanatos\", o anjo sombrio da carnificina.",
    70: "Não me dê nomes estranhos por conta própria!",
    71: "Talvez fosse um título que até combinava.",
    77: "E...... o meu nome é o anjo da vingança, \"Yamineko\".",
    79: "Está me ouvindo?",
    81: "Aliada Thanatos...... você deve sentir o mesmo.",
    82: "Maldito...... maldito...... tudo neste mundo é maldito.",
    88: "......Que a desgraça caia sobre todos esses de vida resolvida que se perdem nessa ilusão chamada amor.",
    89: "Ela se rebelou demais.",
    90: "Piorou ainda mais desde que eu a encontrei na Comiket de Verão.",
    96: "Vamos, anjo sombrio...... eu permito. Despedace em oito pedaços esses de vida resolvida.",
    102: "Poxa...... que história é essa de despedaçar? Haa, francamente, essa pessoa......",
    108: "Mas...... hihi, tem uma certa razão. ——Kanako?",
    109: "Hii.",
    115: "——Onii-san?",
    116: "C-certo.",
    118: "Eu e a Kuroneko-san, tudo bem, mas——",
    121: "......Ufa.",
    128: "Pra começar, deixa eu dizer uma coisa.",
    145: "——Vamos, Kuroneko-san.",
    147: "......Não, a dor que devemos lhes infligir ainda——",
    149: "Voltamos outra hora. ......Já está juntando gente.",
    151: "Ugh......",
    152: "A Kuroneko apontou o dedo pra nós e ergueu a voz bem alto.",
    158: "Lembrem-se disto, humanos tolos...... a minha maldição jamais deixará as suas almas escaparem!",
    165: "Que fala de despedida mais de vilã.",
    166: "——E assim,",
    167: "a Kuroneko e a Ayase foram embora da nossa frente.",
}
T = {
    "_KIFK_0013A": {"pt": espelhar("_KIFK_0013A", A), "nt": {}},
    "_KIFK_0014A": {"pt": espelhar("_KIFK_0014A", B), "nt": {
        21: "Fala conjunta (ふたり: Kyousuke e Kanako).",
        68: "《闇天使：ダークエンジェル》 → 'anjo sombrio'.",
        88: "リア充 → 'de vida resolvida' (padrão do Disco 1).",
    }},
}
