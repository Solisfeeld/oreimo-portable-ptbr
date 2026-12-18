# _KIFK_0003A — rev1, do JP. Rota Kanako (3º ano do fundamental): no karaokê. Traduzidos a recapitulação da praia (sem o
# protetor solar), o talento da Kanako para cantar e o dueto da Meruru; reservados o namoro, o "chamego", o protetor solar e o
# "vamos fazer algo safado".
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance/conteúdo sugestivo envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RESERVADAS = {"_KIFK_0003A": {i: RA for i in (
    21, 22, 23, 25, 27, 28, 29, 30, 31, 37, 38, 39, 45, 46, 52, 58, 59, 61, 82, 84, 86, 87, 88, 94, 96, 102, 103, 105,
    106, 107, 108, 110, 112, 113, 119, 123, 127, 133, 134, 136, 138, 139, 141, 142, 143, 149, 150, 151, 160, 161, 198, 199,
    201)}}
P = {
    1: "Karaokê com a Kanako",
    62: "O quê?",
    68: "A Ayase atrapalhou, me enterrou na areia......",
    69: "A culpa não é minha. Foi você que provocou a Ayase à toa.",
    71: "Só a minha cara ficou superqueimada!",
    72: "Depois você queimou o corpo também, com um saco de papel na cabeça, pra equilibrar.",
    73: "Aquilo foi uma cena bem engraçada. Tirei foto direitinho, viu?",
    75: "Apaga! Essa foto!",
    76: "O que é que você tá brava faz um tempão? O que não te agrada?",
    167: "Opa, assim é que se fala!",
    168: "Na mesma hora a Kanako fica toda animada.",
    169: "É mesmo...... essa garota......",
    181: "——canta bem pra caramba, né.",
    182: "Mesmo assim...... logo essa música.",
    184: "Bom, é a música que mais tem a cara dela, mas......",
    186: "Heh......",
    187: "Cantando toda contente, hein.",
    188: "Ela gosta muito de cantar, mesmo.",
    189: "Quando vi o show dela pela primeira vez, pensei que talvez ela tivesse talento pra idol, inesperadamente.",
    190: "O meu olho tava certo.",
    191: "Ei! Kyousukeee!",
    192: "Opa, que foi?",
    193: "Vamos fazer dueto♪",
    194: "Hã!?",
    195: "......E-eu...... cantar esta música da Meruru?",
    196: "Isso!",
    197: "Você tá falando sério?",
    200: "Vamos cantar juntos!",
    202: "Ah, que se dane.",
    203: "Tá bom, eu topo!",
    205: "Assim é que se fala! Então, lá vamos nóóós!",
    206: "\"Hoshikuzu ☆ Witch Meruru\", vai comeeeçaaar☆",
    211: "Meeeru-meru-meru-meru-meru-meru-me♪ Meeeru-meru-meru-meru-meru-meru-me♪",
    212: "Meeeru-meru-meru-meru-meru-meru-me! Meeeru-meru-meru-meru-meru-meru-me!!",
    213: "Eu já tava no desespero.",
    214: "De braço dado com a Kanako, cantei a plenos pulmões a abertura de \"Hoshikuzu ☆ Witch Meruru\".",
}
T = {"_KIFK_0003A": {"pt": {k: v for k, v in espelhar("_KIFK_0003A", P).items() if k not in RESERVADAS["_KIFK_0003A"]},
                     "nt": {73: "《絵面：えづら》 → 'cena'."}}}
