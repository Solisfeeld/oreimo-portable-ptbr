# _KIFK_0023A e _KIFK_0024A — rev1, do JP. Rota Kanako (3º ano do fundamental): a Kanako acorda o Kyousuke com beijos
# (0023A, romântica: reservada inteira) e o café da manhã em família com o nikujaga (0024A, sem romance: traduzida).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0023A.txt")
RESERVADAS = {"_KIFK_0023A": {e.idx: RA for e in _E if not e.pt}}
P = {
    1: "Feliz sem saber",
    35: "Café da manhã.",
    36: "À mesa, além de mim, estavam a Kirino, o meu pai, a minha mãe——",
    37: "e a Kanako.",
    38: "Ah, então hoje a Kanako também toma café com a gente.",
    44: "Isso! Opa——quer dizer, sim!",
    45: "Sem fingimento, ela não consegue mesmo falar com educação.",
    51: "É......",
    53: "Fui eu que chamei. Disse pra ela tomar café com a gente.",
    55: "Pode, né, querido?",
    57: "Pode.",
    64: "A Kirino ainda parece mal-humorada.",
    65: "Nem olha nos olhos da Kanako.",
    81: "Itadakimaaasu!",
    82: "O cardápio do café de hoje: nikujaga, espinafre com gergelim e sopa de missô.",
    83: "Mais com cara de comida japonesa que de costume.",
    84: "Em silêncio, movo os hashis e levo carne e arroz à boca.",
    91: "..................*olhar fixo*",
    92: "Que foi? Tá olhando pra cá.",
    94: "N-nada.",
    108: "Kyousuke, e aí? Os pratos de hoje?",
    109: "Mudei um pouco o tempero.",
    110: "Ah, pensando bem...... o gosto tá diferente do normal.",
    112: "Tá gostoso, né?",
    113: "Gostoso, não sei. Normal.",
    124: "Quem você pensa que é!?",
    126: "Uou...... mas é que, se não falar a verdade sobre a comida, não adianta, né?",
    128: "N-né, pai?",
    141: "É verdade.",
    142: "E você, querido? O que achou?",
    144: "O gosto do café? Bem, normal.",
    160: "E a Kirino?",
    171: "A batata desmanchou demais.",
    181: "......O que a minha mãe tá tão aflita?",
    200: "......Mas sabe, Kyousuke. Você tem sorte.",
    201: "Hã?",
    203: "Quando nos casamos——a comida da sua mãe era terrivelmente ruim.",
    205: "Nem se comparava a este nikujaga.",
    206: "É-é mesmo?",
    208: "Sim, era intragável.",
    214: "Oraaa~, é mesmo?",
    217: "Querido, quer tanto assim uma briga de casal logo de manhã?",
    222: "Não é isso.",
    224: "Depois disso, a sua mãe treinou e hoje consegue fazer comida que se pode comer normalmente.",
    226: "Pela família.",
    227: "Entendi. Então tenho que comer agradecendo.",
    230: "Você, que pode comer \"isto\" desde o começo, tem muita sorte.",
    232: "Coma agradecendo.",
    250: "Comemos o nikujaga desmanchado, agradecendo a quem o preparou.",
}
T = {"_KIFK_0024A": {"pt": espelhar("_KIFK_0024A", P), "nt": {
    81: "Fala conjunta (全員); いただきます mantido como 'Itadakimaaasu'.",
    230: "『これ』 = o nikujaga feito pela Kanako (revelado depois); 'isto' entre aspas como no JP.",
}}}
