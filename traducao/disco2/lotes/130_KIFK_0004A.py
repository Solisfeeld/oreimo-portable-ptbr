# _KIFK_0004A — rev1, do JP. Rota Kanako (3º ano do fundamental): saída do karaokê e o convite para a casa dela. Reservados a
# tentativa de beijo, a insinuação sexual (あんなコトまで) e as provocações de casal; traduzida a parte neutra.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance/conteúdo sugestivo envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RESERVADAS = {"_KIFK_0004A": {i: RA for i in (30, 32, 33, 34, 40, 41, 42, 43, 54, 55, 57, 59, 65, 66, 67, 68, 74, 78, 79,
                                             81, 121, 122)}}
P = {
    1: "Apresentação repentina",
    20: "Aaah, foi divertido!",
    21: "Satisfeita?",
    27: "Isso!",
    28: "Que bom.",
    82: "Tá, tá. ——Então, vamos embora.",
    84: "Bora.",
    85: "Quer que eu te leve em casa?",
    87: "Hmm...... será?",
    88: "Pensando bem, eu ainda não fui na sua casa. É por aqui?",
    94: "Mais ou menos.",
    96: "Quer vir? Eu te apresento pra minha família.",
    97: "......A-apresentar pra família?",
    103: "É. Na verdade, eu tava com essa ideia desde o começo, hoje.",
    104: "Era pra eu falar disso no café.",
    105: "Ah...... é mesmo.",
    133: "......Aquilo era a introdução?",
    135: "Isso, isso.",
    136: "..................C-certo. Vamos.",
    138: "Beleza. Então, a minha casa é por aqui.",
}
T = {"_KIFK_0004A": {"pt": {k: v for k, v in espelhar("_KIFK_0004A", P).items() if k not in RESERVADAS["_KIFK_0004A"]},
                     "nt": {121: "@121–@122 repetem falas de _KIFK_0003A (lembrança; reservadas como lá)."}}}
