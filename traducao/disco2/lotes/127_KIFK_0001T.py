# _KIFK_0001T — rev1, do JP. Rota Kanako (3º ano do fundamental): a Kanako se gaba para a Ayase do namorado (o Kyousuke).
# Quase toda romântica: reservada; traduzidas só as falas neutras (encontro na praia, ameaças cômicas da Ayase).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
NEUTRAS = {43, 44, 48, 63, 64, 70, 71, 74, 75, 77, 127, 153, 160, 189}
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0001T.txt")
RESERVADAS = {"_KIFK_0001T": {e.idx: RA for e in _E if not e.pt and e.idx not in NEUTRAS}}
P = {
    43: "Ué? Kanako?",
    44: "Opa, a Ayase! Que que você tá fazendo aqui? Sessão de fotos?",
    48: "É, mais ou menos. E você, Kanako?",
    63: "Não, nem.",
    64: "Ei! Liga um pouco mais, vai!",
    70: "Adeus, Kurusu-san. E não fale mais comigo nem na escola, tá?",
    71: "Não fica brava! Por que você tem o pavio tão curto?",
    74: "Hã? Disse alguma coisa, Kurusu-san? O quê, o quê? Não precisa mais ajudar com a lição de casa?",
    75: "Ayase-sama! Me perdoa! Eu conto! Eu conto!",
    77: "Tá, tá. E então...... o quê?",
    127: "......Hã?",
    153: "Hã?",
    160: "Hm? O quê?",
    189: "......Ka-na-ko♪",
}
T = {"_KIFK_0001T": {"pt": {k: v for k, v in espelhar("_KIFK_0001T", P).items() if k not in RESERVADAS["_KIFK_0001T"]},
                     "nt": {}}}
