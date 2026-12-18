# _FAYA_0026E e _FAYA_0027A — rev1, do JP. Rota Ayase (3º ano do fundamental): final ruim "yandere" (0026E, traduzido; sem
# romance) e a cena do óleo na praia (0027A, sexualizada: reservada, exceto as falas neutras do fim).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

MS = "conteúdo sugestivo/sexual envolvendo menor (Ayase, 3º ano do fundamental: cena do óleo)"
NEUTRAS_27A = {103, 105, 107, 108, 110, 119, 120, 122, 137, 140}
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_FAYA_0027A.txt")
RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
RESERVADAS = {"_FAYA_0027A": {e.idx: MS for e in _E if not e.pt and e.idx not in NEUTRAS_27A},
              "_FAYA_0026E": {20: RA, 23: RA}}
A = {
    1: "Luz que atrai mariposas",
    21: "Ayase, calma!",
    24: "｛125：Ayase!｝",
    25: "Quando chamei com mais força, a Ayase finalmente levantou o rosto.",
    27: "—Ah, já sei. Então é só não deixar que me deixem pra trás.",
    28: "Uma voz animada—mas sem emoção nenhuma corta as minhas palavras.",
    44: "A visão escurece. A lateral da cabeça arde estranhamente. Isso no rosto é areia? Respirar, difí——",
    46: "......se eu quebrar as pernas, você não vai mais a lugar nenhum, né?",
    47: "Na visão, que, escureceu, ecoa, uma voz, animada.",
    48: "｛85：Já sei! Se a Kirino também estiver junto, será que você não vai mais pensar em fugir?｝",
    49: "Uma voz, que não, combina, com a situação, toda alegre.",
    50: "｛70：Mas ir atrás dela agora dá trabalho—então, primeiro, vou guardar você, Onii-san.｝",
    51: "Não entendo, o que, a Ayase, está dizendo. ——Talvez, seja, mais feliz, não entender.",
    52: "｛55：Assim, a Kirino vai vir me ver por conta própria; hihi, matei dois coelhos com uma cajadada só——｝",
    53: "Pro fundo de uma escuridão bem escura. A minha consciência caiu, em silêncio——",
}
B = {
    103: "E aí, o que fazemos?",
    105: "Ei, Ayase?",
    107: "......Ah, sim. Aconteceu alguma coisa?",
    108: "Eu é que pergunto. Tá passando mal?",
    110: "N-não, tô bem!",
    119: "E-então, vamos?",
    120: "Hã? Vamos aonde?",
    122: "Poxa, é óbvio. Já que viemos à praia——",
    137: "Arrastado à força por uma Ayase mais animada que de costume, fui direto pra beira d'água.",
    140: "——e pulamos juntos no mar. Bom, isso de vez em quando também é bom.",
}
T = {
    "_FAYA_0026E": {"pt": espelhar("_FAYA_0026E", A), "nt": {
        1: "Final ruim cômico-sombrio (Ayase 'yandere'); 誘蛾灯 = armadilha luminosa para mariposas.",
        46: "……しを落としちゃえば: o início da palavra (あ'し', pernas) some de propósito; PT 'se eu quebrar as pernas'.",
    }},
    "_FAYA_0027A": {"pt": espelhar("_FAYA_0027A", B), "nt": {}},
}
