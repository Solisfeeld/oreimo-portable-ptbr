# _IYAM_0003T e _IYAM_0004A — rev1, do JP. Rota das irmãs: o Kyousuke tira a Kuroneko (1º ano do EM) do fliperama. Traduzido
# o não romântico; reservados o mal-entendido de "namorada" e o alívio/encanto da Kuroneko ("príncipe da luz").
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kuroneko, 1º ano do EM)"
RESERVADAS = {
    "_IYAM_0003T": {i: RA for i in (70, 71, 73, 76, 77, 78, 79, 81, 84, 87, 88, 89, 90, 93, 94, 96, 97, 103)},
    "_IYAM_0004A": {i: RA for i in (1, 12, 13, 14, 15, 21, 22, 23, 28)},
}
A = {
    1: "No fim do mal-entendido e do tiro errado",
    24: "Mas não dá pra ir embora quietinho assim.",
    25: "Não posso deixar a Kuroneko com uma pão-dura autodestrutiva dessas.",
    26: "Chega de brincadeira.",
    27: "Vamos pra casa, Kuroneko.",
    30: "......Parece que você não ouviu o que eu disse. O meu nome é......",
    33: "Tanto faz. Yamineko ou Kuroneko.",
    34: "Vamos conversar. Direito.",
    41: "Sou o anjo da vingança, \"Yamineko\".",
    42: "......Que mulher complicada.",
    43: "Tá bom. Então, \"Yamineko\":",
    44: "vamos conversar, direito.",
    47: "......Hmph.",
    50: "Não tenho nada pra conversar com você.",
    53: "Eu tô preocupado com você.",
    56: "......É-é?",
    60: "As suas irmãs tavam preocupadas.",
    62: "......Ah.",
    64: "Então você não estava preocupado.",
    65: "Não, eu também tava.",
    67: "......Me deixe em paz.",
}
B = {
    16: "Então, vamos pra casa.",
    17: "Sim, vamos, senpai.",
    18: "｛125：P-pera aí! E o meu plano!?｝",
    19: "Hehehe...... Fate, serva das trevas. ......Agora eu já não sou \"Yamineko\".",
    20: "Já não posso colaborar com o seu plano maligno.",
    30: "Como castigo, vou lançar sobre você uma maldição: azar com dinheiro pela vida inteira.",
    33: "｛125：Para｝aaaa｛110：a｝a｛105：a｝｛110：a｝｛125：a｝｛120：a｝｛115：a｝a—",
    36: "Bom...... teve de tudo, mas deu certo...... será?",
}
T = {
    "_IYAM_0003T": {"pt": espelhar("_IYAM_0003T", A), "nt": {}},
    "_IYAM_0004A": {"pt": espelhar("_IYAM_0004A", B), "nt": {
        33: "8 comandos de escala mantidos, distribuídos pelo grito.",
    }},
}
