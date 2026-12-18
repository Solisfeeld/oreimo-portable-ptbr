# _KIFK_0006T e _KIFK_0007A — rev1, do JP. Rota Kanako (3º ano do fundamental): o ciúme da Kanako e a "prova de amor" (beijo).
# Quase tudo romântico (ciúme, beijo, piadas de "lolicon"): reservado; traduzidas só as falas neutras.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
NEUTRAS = {"_KIFK_0006T": {1, 23, 25, 26, 27, 29, 30, 33, 78, 79, 80, 82, 83, 84, 86},
           "_KIFK_0007A": {98, 109, 117, 119, 127}}
RESERVADAS = {}
for _c, _n in NEUTRAS.items():
    _, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / f"{_c}.txt")
    RESERVADAS[_c] = {e.idx: RA for e in _E if not e.pt and e.idx not in _n}
A = {
    1: "Ciúme × ponto",
    23: "——Valeu por tudo hoje.",
    25: "De nada. Foi mal pela irmã barulhenta.",
    26: "Que nada. É uma irmã legal, ué.",
    27: "Jovem, bonita, talentosa e ainda se preocupa com a irmã; é a melhor.",
    29: "O jeito é meio descolado demais, mas.",
    30: "Eu também queria aprender com ela.",
    33: "? Que foi?",
    78: "Velha? Ela não tem essa idade.",
    79: "Falando sério, ela parece aluna do primário.",
    80: "Mas aí contradiz a \"irmã mais velha da Kanako\", então vamos dizer que ela parece do ensino médio.",
    82: "Hunf, passou dos dezesseis, já é velha.",
    83: "Você acabou de soltar uma grosseria absurda!?",
    84: "Aliás, a sua irmã nem é alta. Tem o mesmo tipo de aparência que você, ué.",
    86: "......Isso é verdade, mas.",
}
B = {
    98: "Pouco depois de me despedir da Kanako, o telefone tocou.",
    109: "Hm? ——Alô.",
    117: "J-já vou desligar, hein!",
    119: "......O quê?",
    127: "Droga......",
}
T = {
    "_KIFK_0006T": {"pt": {k: v for k, v in espelhar("_KIFK_0006T", A).items() if k not in RESERVADAS["_KIFK_0006T"]}, "nt": {}},
    "_KIFK_0007A": {"pt": {k: v for k, v in espelhar("_KIFK_0007A", B).items() if k not in RESERVADAS["_KIFK_0007A"]}, "nt": {}},
}
