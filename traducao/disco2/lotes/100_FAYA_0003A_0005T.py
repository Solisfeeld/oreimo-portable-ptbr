# _FAYA_0003A a _FAYA_0005T — rev1, do JP. Rota Ayase (3º ano do fundamental): o pedido de desculpas pelo e-mail, o final
# ruim "yandere" (0004E), o teatro das fadas (0004B) e a loja de cosplay (Thanatos). Reservados: o carinho/namoro e a
# insistência para a Ayase vestir a fantasia reveladora.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
MS = "conteúdo sugestivo envolvendo menor (insistir para a Ayase, do fundamental, vestir fantasia reveladora)"
RESERVADAS = {
    "_FAYA_0003A": {39: RA, 48: RA, 51: RA},
    "_FAYA_0005T": {72: MS, 73: MS, 75: MS, 90: MS, 104: MS, 105: MS, 112: MS},
}
A = {
    1: "Bandeira de cosplay levantada",
    20: "P-poxa! Não me faça ler um e-mail daqueles!",
    21: "F-foi mal. Mas quem disse que queria ver foi você!?",
    27: "Isso é verdade, mas...... resista um pouco, né!",
    28: "Não, é que a Ayase tava assustadora demais!",
    30: "Mas, é...... me desculpe.",
    32: "Por ter desconfiado de você, Onii-san......",
    33: "Se o mal-entendido se desfez, tá tudo bem.",
    40: "O quê?",
    42: "É que você me mostrou o celular sem hesitar nem um pouco, Onii-san.",
    49: "C-certo.",
    50: "Ouvir isso tudo só por ter mostrado o celular me deixa meio sem graça.",
    57: "Sim!",
    65: "Mesmo assim, com esse clima, não dava pra ter vontade de ir a lugares ainda mais \"pesados\".",
    66: "Andando pela rua sem rumo......",
    69: "Opa......",
    70: "Vi aquilo e parei sem querer.",
    76: "Onii-san? O que foi?",
    77: "Ayase—tem a fantasia da Thanatos.",
    83: "......Hã?",
    84: "Onde eu apontei, havia uma loja que aluga fantasias de cosplay.",
    85: "Na vitrine, exposta com toda a pompa, a fantasia da Thanatos, a vilã da Meruru......!",
    86: "Ei, Ayase. Vamos entrar um pouco naquela loja.",
}
B = {
    49: "E-enfim! Desta vez a culpa é sua! Era só mostrar o celular, ué!",
    51: "Pois bem, será que você conseguiria dizer a mesma coisa se estivesse nessa situação?",
    85: "Que inveja dessa sua namorada maluca.",
}
C = {
    1: "Fim de quem guarda segredos",
    23: "......Então é traição mesmo......!",
    24: "Ei, Ayase! Calma!?",
    30: "E eu que confiava......",
    31: "E-espera! Por que no passado——",
    43: "A, Ayase?",
    44: "Na mão da Ayase, uma Coisa de brilho prateado......",
    45: "......Por que a Ayase tem uma coisa dessas......?",
    48: "Tudo bem, Onii-san. Eu não vou matar você.",
    49: "Caí de joelhos sem querer, e a Ayase abraçou a minha cabeça com carinho.",
    51: "Mas vou fazer você não conseguir mais trair.",
    53: "Tudo bem mesmo, viu? Aconteça o que acontecer com você, eu vou cuidar de você pra sempre......",
    54: "Por isso, não é traição......",
    55: "Esse protesto não virou palavra, e a minha visão foi escurecendo devagar......",
    57: "Boa noite, Onii-san.",
    58: "Na consciência que se afastava, na minha visão só havia a Ayase sorrindo——",
}
D = {
    1: "Let's Thanatos!",
    25: "Espere aí! No embalo dessa conversa!?",
    26: "Pensando bem, a Kirino também parecia interessada em cosplay.",
    28: "Não fale isso como quem inventa uma desculpa!",
    31: "Por que você é tão pouco sério, Onii-san? Eu estou levando a sério o hobby da Kirino......",
    32: "Não, é sério mesmo.",
    36: "......Hã? É-é mesmo......?",
    39: "Claro. Eu já vi ela de cosplay, de verdade.",
    41: "É-é verdade......",
    43: "A propósito, Onii-san.",
    44: "Hm?",
    46: "Não sobrou nenhuma foto daquela vez?",
    47: "......Às vezes eu acho que você gosta mais da Kirino do que de mim......",
    50: "O que está dizendo, Onii-san? —É claro que eu adoro os dois.",
    51: "Sei lá, não me convence nem um pouco......",
    57: "Viu, é mentira. Poxa......",
    58: "Não é mentira.",
    60: "Então, me mostre uma prova.",
    61: "......Hã?",
    63: "Uma prova, ué. ......Se tiver foto, resolve na hora.",
    64: "......Você não quer só uma foto da Kirino?",
    67: "......Nada disso.",
    76: "Bom, enfim, isso também é parte da cultura otaku.",
    80: "N-não me convence!",
    83: "Escuta, Ayase. Isto também é pela Kirino.",
    86: "......Como assim?",
    87: "Se você fizer cosplay de uma personagem da Meruru, que ela adora, a Kirino vai ficar caidinha por você......",
    97: "É...... Onii-san?",
    98: "Não, foi mal, Ayase.",
    100: "Hã?",
    101: "É verdade. Mesmo que seja pra entender a cultura otaku, você não quer se vestir assim, né.",
    109: "A-aquilo foi! A Saori-san que me forçou......",
    115: "......N-não é não, e pronto.",
    122: "Enfim, eu não visto de jeito nenhum!",
    123: "Tá bom.",
    126: "......Entendeu mesmo?",
    127: "Entendi.",
    133: "Por enquanto, que tal só entrar na loja?",
    135: "Pode ser. Só pra olhar......",
    136: "Hã, sério?",
    138: "......De fato, parece que isto também é parte da cultura otaku......",
    151: "Diz isso, mas......",
    152: "......Você confia tão pouco assim em mim?",
    155: "Lembre-se do que você acabou de dizer e fazer.",
}
T = {
    "_FAYA_0003A": {"pt": espelhar("_FAYA_0003A", A), "nt": {
        77: "タナトス = Thanatos, vilã de Hoshikuzu ☆ Witch Meruru.",
    }},
    "_FAYA_0004E": {"pt": espelhar("_FAYA_0004E", C), "nt": {
        1: "Final ruim cômico (Ayase 'yandere'); sem conteúdo romântico explícito.",
        44: "ナニカガ (katakana) → 'uma Coisa'.",
    }},
    "_FAYA_0005T": {"pt": espelhar("_FAYA_0005T", D), "nt": {}},
}
