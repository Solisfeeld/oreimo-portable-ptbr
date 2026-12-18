"""Ajudas para os lotes de tradução do Disco 2 (traducao/disco2/lotes/*.py)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402


def espelhar(cena, P):
    """Completa P (idx → PT) com as unidades da cena cujo JP é IDÊNTICO ao de uma unidade já em P (ramos repetidos da
    mesma cena: Conversa a Dois, variantes). Só preenche unidades ainda sem PT no arquivo de cena. Devolve P."""
    _, E = tradfile.parse(ROOT / "traducao" / "disco2" / "cenas" / f"{cena}.txt")
    por_jp = {}
    jp = {e.idx: e.jp for e in E}
    for k, v in P.items():
        por_jp.setdefault(jp[k], v)
    for e in E:
        if e.idx not in P and not e.pt and e.jp in por_jp:
            P[e.idx] = por_jp[e.jp]
    return P
