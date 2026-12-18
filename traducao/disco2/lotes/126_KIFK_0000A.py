# _KIFK_0000A — rev1, do JP. Rota Kanako (Kanako: 3º ano do fundamental, _JDAI_0007A @213). Critério: traduzir só o não
# romântico/não sugestivo; reservar o namoro, a declaração, a expectativa pelo maiô e o "minha namorada fofa".
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
RESERVADAS = {"_KIFK_0000A": {i: RA for i in (21, 22, 37, 38, 39, 40, 41, 42, 43, 44, 56, 57, 59, 60, 61, 74, 83, 84,
                                             111, 124, 144)}}
P = {
    1: "Pra praia com a Kanako!",
    15: "Céu imenso. Areia branca. Mar azul.",
    16: "Num dia em que já restava pouco das férias de verão, viemos à praia.",
    19: "A areia que eu pisava estava quente como uma frigideira; parecia que o chinelo ia derreter.",
    20: "Sob o sol forte, sem nada que o bloqueasse——",
    86: "......Mas que demora da Kanako.",
    87: "......Quantos minutos ela vai me deixar esperando nesse calor danado?",
    95: "......Que calor.",
    101: "............Que demora.",
    109: "......Tô ficando com sede, droga.",
    110: "Não tá demorando demais, não?",
    112: "Não brinca, aquela pirralha.",
    113: "......Chega.",
    114: "Vou comprar alguma coisa pra beber.",
    122: "Duas ramunes, por favor.",
    123: "Obrigado, volte sempre!",
    125: "Ahh, que delícia!",
    126: "Tomando a ramune, olhei a praia em volta.",
    127: "E então——",
    130: "......O quê......",
    135: "dei de cara com uma cena absurda.",
    136: "O que você tá fazendo!?",
    137: "Kyousukeeeeeeeee! Demorou demais! Me tira daqui logo, seu!",
    138: "Por que você tá enterrada? É hobby?",
    140: "Claro que não! Me enterraram!",
    141: "Anda logo! A fulana vai voltar!",
    142: "......Fulana?",
    143: "Quem é \"a fulana\"?",
    158: "——Ora, se não é o Onii-san.",
    160: "Uhiii!?",
    162: "A, a-a-a-Ayase!? Como você tá aqui!?",
    164: "Eu tinha uma sessão de fotos por aqui. Aí, por acaso, vi a Kanako.",
    165: "Ah, é.",
    167: "Que coincidência. Não é, Kanako?",
    168: "......Uuh.",
    170: "......E por que ela tá nesse estado?",
    172: "............Quer saber?",
    174: "Q-quero.",
    176: "......Muito bem.",
    178: "......Aconteceu o seguinte.",
}
T = {"_KIFK_0000A": {"pt": espelhar("_KIFK_0000A", P), "nt": {
    141: "ヤツ = a Ayase (sem nomear, como no JP) → 'a fulana'.",
    160: "Fala conjunta (ふたり: Kyousuke e Kanako).",
}}}
