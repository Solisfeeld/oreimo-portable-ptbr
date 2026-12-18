# _KIFK_0034A e _KIFK_0035A — rev1, do JP. Rota Kanako (3º ano do fundamental): a explosão da Kanako diante da Ayase e da
# Kuroneko (0034A) e a conversa do Kyousuke com a Kirino (0035A). Reservados o amor da Kanako pelo Kyousuke, a derrota
# amorosa da Kuroneko, o subtexto do amor da Kirino pelo irmão e o "cuide bem dela"; traduzido o restante do confronto.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagens menores de idade / entre irmãos (Kanako; Kuroneko; Kirino e o irmão)"
RESERVADAS = {
    "_KIFK_0034A": {i: RA for i in (39, 40, 41, 52, 53, 54, 55, 56, 57, 105, 107, 109, 115)},
    "_KIFK_0035A": {i: RA for i in (1, 54, 58, 60, 68, 71, 77, 79)},
}
A = {
    1: "A Kanako explode!",
    21: "Os sentimentos da Kirino?",
    22: "｛150：E eu com isso,｝ ｛155：bes｝｛160：t｝｛165：a｝｛170：a｝｛175：a｝｛180：a｝｛185：!｝｛190：!｝",
    26: "O quê......",
    27: "O mais importante pra mim são os meus próprios sentimentos!!",
    28: "｛150：Não os da Kirino!!｝",
    35: "Então, desde que esteja bom pra você, tanto faz?",
    36: "Hã? Do que você tá falando? Óbvio!",
    37: "Eu também, se a Kirino tá sofrendo, quero dar um jeito.",
    38: "A gente é amiga.",
    42: "As coisas têm ordem de prioridade!",
    48: "Kanako, você é......!",
    49: "｛150：Cala a boca, besta!｝",
    50: "Mentirosas falando, não convence ninguém!!",
    51: "Kirino, Kirino, Kirino, Kirino, para de enrolar!",
    74: "——Admirável, devo dizer.",
    80: "Ela tocou num ponto fraco, \"anjo sombrio\".",
    86: "......Hmph. Do que está falando? Não sei.",
    88: "......Hmph...... é?",
    90: "Sim. Com a Kanako nesse estado, vamos ter que pensar em outro jeito para a questão da Kirino.",
    92: "Pois é.",
    103: "——Kurusu Kanako.",
    104: "......Que foi?",
    116: "......Você......",
    122: "Bom, isso é bem a sua cara, não é?",
    123: "......Ayase.",
    129: "Só pra avisar: não pense que eu esqueci este rancor.",
    133: "A Ayase cruza os braços e vira a cara.",
    134: "Já a mulher, a tal de Yamineko, olhava ao longe, para lugar nenhum——",
    145: "Vamos. Os derrotados devem perecer com dignidade.",
    151: "Tá, tá. ......Sinto que vou ter uma longa convivência com você.",
    157: "Dispenso. Que seja só desta vez.",
    159: "Ora, ora. Eu já entendo um pouquinho você.",
    161: "Hmph, não seja tão íntima.",
    162: "E então.",
    163: "A mulher de preto me olhou bem nos olhos com os seus olhos vermelhos.",
    169: "Kurusu Kanako.",
    170: "Fala.",
    176: "——Até a próxima vida.",
}
B = {
    28: "Disse que era um conselho de vida e, no lugar aonde me trouxe......",
    29: "eu presenciei uma cena absurda.",
    35: "A-aquelas lá...... eu disse pra não fazerem......",
    41: "......O-o que elas tão fazendo......",
    42: "Pelo menos——essa daqui não parece estar diretamente envolvida.",
    43: "Mudamos de lugar pra conversar——e, por acaso, demos de cara com aquilo, é isso.",
    44: "Kirino.",
    50: "｛125：Hã?｝",
    51: "——É uma pergunta importante; responde direito.",
    53: "Hm...... t-tá.",
    62: "Mas não precisa ficar tão pessimista.",
    69: "......Kirino.",
    85: "——Muito bem.",
    87: "Força, mano.",
}
T = {
    "_KIFK_0034A": {"pt": {k: v for k, v in espelhar("_KIFK_0034A", A).items() if k not in RESERVADAS["_KIFK_0034A"]},
                    "nt": {22: "9 comandos de escala mantidos (o grito 'バァァァァカ!!' distribuído).",
                           163: "Narração da Kanako (あたし)."}},
    "_KIFK_0035A": {"pt": {k: v for k, v in espelhar("_KIFK_0035A", B).items() if k not in RESERVADAS["_KIFK_0035A"]},
                    "nt": {87: "兄貴 → 'mano'."}},
}
