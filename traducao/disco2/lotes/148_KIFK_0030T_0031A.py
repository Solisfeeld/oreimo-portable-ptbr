# _KIFK_0030T e _KIFK_0031A — rev1, do JP. Rota Kanako (3º ano do fundamental): a Kanako acha o jogo erótico "de irmãzinha"
# no quarto do Kyousuke. Insinuação sexual e conteúdo sexual com irmã/menor: reservado; traduzidos só o começo neutro de
# 0030T e o final de 0031A (a Kirino pede conselho de vida).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

MS = "conteúdo sexual/sugestivo envolvendo menor e irmãos (jogo erótico de irmãzinha discutido com a Kanako, do fundamental)"
NEUTRAS = {"_KIFK_0030T": {28, 30, 31, 32, 33, 35, 36, 37, 38, 40, 42, 43, 45},
           "_KIFK_0031A": {156, 157, 158, 159, 160, 169, 170, 172, 174}}
RESERVADAS = {}
for _c, _n in NEUTRAS.items():
    _, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / f"{_c}.txt")
    RESERVADAS[_c] = {e.idx: MS for e in _E if not e.pt and e.idx not in _n}
A = {
    28: "——Kanako!",
    30: "｛125：Uhyaa!｝",
    31: "......Haa, haa.",
    32: "——Cheguei a tempo?",
    33: "K-Kanako...... p-pera um pouco.",
    35: "Q-que foi?",
    36: "......Ufa, pelo jeito não aconteceu o pior.",
    37: "Até eu me admiro da minha sorte.",
    38: "É, eu agradeço você fazer a faxina, mas——",
    40: "E como é que eu faço ela sair?",
    42: "Escuta.",
    43: "Hm?",
    45: "Foi mal interromper, você aí todo desesperado, mas",
}
B = {
    156: "——Pode entrar.",
    157: "......Sou eu.",
    158: "Hã? Kirino?",
    159: "Que raro. Acho que é a primeira vez que essa daí bate na porta.",
    160: "Espera, já vou abrir.",
    169: "O que foi?",
    170: "É......",
    172: "Escuta,",
    174: "————eu preciso de um conselho de vida.",
}
T = {
    "_KIFK_0030T": {"pt": A, "nt": {}},
    "_KIFK_0031A": {"pt": B, "nt": {174: "人生相談 → 'conselho de vida' (bordão da série)."}},
}
