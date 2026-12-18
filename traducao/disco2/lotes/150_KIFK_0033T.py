# _KIFK_0033T — rev1, do JP. Rota Kanako (3º ano do fundamental), narração da Kanako: o confronto com a Ayase e a Kuroneko no
# parque. Traduzidos a comédia e o relato de que a Kirino e o irmão voltaram a se falar; reservados o "gosta dele", o amor da
# Kirino pelo irmão (romance entre irmãos) e a discussão sobre o namoro.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagens menores de idade / entre irmãos (Kanako; Kirino e o irmão)"
RESERVADAS = {"_KIFK_0033T": {i: RA for i in (80, 81, 82, 107, 108, 135, 138, 141, 142, 144, 148, 149, 151, 152, 154, 155, 156,
                                             161, 162, 163)}}
P = {
    1: "As manobras da Aliança das Trevas",
    30: "......A Ayase.",
    31: "E——",
    34: "......Hmph...... vir mesmo sozinha...... pelo menos a coragem eu elogio.",
    35: "Cala a boca, maluca doida. Solta logo o Kyousuke, anda.",
    37: "......O que você disse?",
    40: "Uma mera pessoa de vida resolvida...... tem coragem de falar assim.",
    42: "O meu verdadeiro nome é \"Yamineko\"...... não erre mais.",
    45: "......Kuroneko-san, pode ficar quieta um pouco?",
    46: "Assim a conversa não anda.",
    49: "......Muito bem. \"Anjo sombrio\"...... deixo a vanguarda com você.",
    52: "A partir de agora, na escola, eu vou te chamar de \"anjo sombrio\".",
    58: "｛150：Não!｝",
    59: "Então para de enrolação e solta o Kyousuke.",
    60: "Ele tá aqui, né?",
    63: "......Ah, aquilo foi mentira.",
    67: "｛125：O quêêê! Como assim!?｝",
    69: "......O Onii-san deve estar agora conversando a sós com a Kirino.",
    70: "Vocês me enganaram!",
    72: "Os planos mudaram. Na verdade, eu queria que o Onii-san também estivesse junto, mas......",
    74: "——a Kirino ficou brava comigo.",
    75: "......A Kirino?",
    76: "Não tô entendendo nada dessa situação.",
    78: "Hmph, que tola. Tão desesperada.",
    89: "......Não ficou surpresa?",
    90: "Eu já imaginava. Não vou cair tantas vezes.",
    99: "O Onii-san não está, mas...... quero continuar a conversa da outra vez.",
    102: "Aqui não vai ter interrupção como no outro dia.",
    103: "——Vamos acertar as contas.",
    104: "Interessante.",
    105: "......Ficar sempre sendo protegida por ele, eu não aceito.",
    106: "Vou nessa!",
    110: "Você sabia...... que a Kirino e o Onii-san viviam brigados até pouco tempo atrás?",
    111: "Hmm, é mesmo?",
    114: "......Nem isso você sabia.",
    115: "Que olhar perigoso.",
    116: "Essa mulher dá medo mesmo.",
    119: "A Kirino...... tava feliz porque finalmente conseguia conversar com o Onii-san.",
    120: "Dizia, rindo, que talvez pudesse ir ficando mais sincera aos poucos.",
    123: "Isso? Aquela mulher?",
    126: "......Sim. Duvida?",
    129: "Não vou negar. ——Que ela pensava assim é verdade, imagino.",
    134: "Isso——",
    158: "Kanako——você é amiga da Kirino, não é?",
    159: "Sou. A melhor amiga, eu acho.",
}
T = {"_KIFK_0033T": {"pt": {k: v for k, v in espelhar("_KIFK_0033T", P).items() if k not in RESERVADAS["_KIFK_0033T"]},
                     "nt": {35: "イカレ電波 → 'maluca doida' (a Kuroneko, 'sintonizada').",
                            40: "リア充 → 'de vida resolvida' (padrão do Disco 1).",
                            103: "《決：け》《着：り》 (escrito 決着, lido けり) → 'acertar as contas'."}}}
