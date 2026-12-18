# _GSEN_0018A: lembrança das falas da Sena (@283/@289/@291 = mesmo JP de @142/@148/@150).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402
T = {"_GSEN_0018A": {"pt": espelhar("_GSEN_0018A", {
    142: "É...... não é isso. É que você aceita o meu gosto, sabe......",
    148: "Que você me vê com gosto e tudo, sabe......",
    150: "Não sei explicar direito, mas com o senpai...... é divertido."}), "nt": {}}}
