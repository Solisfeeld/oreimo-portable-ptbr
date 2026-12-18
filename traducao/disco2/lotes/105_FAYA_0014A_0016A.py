# _FAYA_0014A a _FAYA_0016A — rev1, do JP. Rota Ayase (3º ano do fundamental): o colo e os beijos (0014A, reservada quase
# inteira), o e-mail da Kanako e o sorvete dividido (0015A), a escolha da roda-gigante (0016A).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental)"
_, _E = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_FAYA_0014A.txt")
RESERVADAS = {
    "_FAYA_0014A": {e.idx: RA for e in _E if not e.pt and e.idx not in (99, 101, 102)},
    "_FAYA_0015A": {i: RA for i in (22, 144, 145, 146, 152, 154, 159, 165, 166, 168, 169, 170, 171, 172, 173, 175, 176,
                                    177, 178, 189, 197, 198)},
}
A = {
    99: "Ai, ai......",
    101: "Ah, desculpe! Você está bem?",
    102: "A-ah, tô.",
}
B = {
    1: "Grito por dentro (I scream)",
    27: "Ah...... agora a Ayase ficou irritada, né.",
    33: "......Onii-san, o seu celular tocou.",
    34: "A-ah......",
    41: "Pressionado pelo jeito da Ayase, confiro o e-mail. ......Da Kanako!?",
    42: "A falta de timing foi tanta que me deu dor de cabeça. Aliás, a mensagem era——",
    43: "Empresário, tá livre agora? Claro que tá, né? Tenho um negócio pra te pedir.",
    44: "——isto.",
    45: "Como dizer, será que ela não me confunde com um faz-tudo, não?",
    46: "Por enquanto, respondi que agora tava ocupado e que depois a gente conversava, e guardei o celular.",
    76: "......E então, de quem era o e-mail?",
    83: "Nessa hora, eu ouvi claramente o som do ar congelando.",
    84: "É...... Ayase-san......?",
    86: "Escute, Onii-san. Não vai me contar?",
    87: "Por isso, para de ficar de mau humor sorrindo! Dá medo!",
    88: "......Bom, não é nada pra esconder.",
    89: "É da Kanako. Quer ver?",
    90: "Dizendo isso, tirei o celular que tinha acabado de guardar e estendi pra Ayase.",
    96: "Ah, não, não precisa......",
    97: "Aí a Ayase, agora com cara de sem jeito, empurrou o celular de volta.",
    98: "......Tem certeza?",
    99: "Se ela tá curiosa, acho melhor resolver logo, na hora.",
    105: "Não, tudo bem. Eu confio em você, Onii-san.",
    106: "Dá pra dizer isso pra você mesma de pouco tempo atrás?",
    107: "Bom, se a Ayase diz isso, tudo bem.",
    108: "Guardei o celular e resolvi mudar de ares.",
    110: "Ah, é! Tem uma sorveteria deliciosa aqui perto!",
    111: "......Então, quer que eu vá comprar?",
    117: "Não, eu vou. Espere aqui, Onii-san.",
    118: "Não, então eu vou junto——",
    119: "A Ayase me cortou só com um dedo levantado e sorriu.",
    121: "Tudo bem. Em troca—quando eu voltar, me receba com um sorriso, tá?",
    122: "Dizendo isso, a Ayase saiu correndo pra fora do parque sem esperar a minha resposta.",
    127: "Bom, a Ayase conhece Odaiba muito melhor do que eu. Melhor deixar com ela.",
    128: "......Mas, como homem, isso me incomoda; depois, em casa, eu devo pesquisar um monte de coisa.",
    140: "Desculpe a demora!",
    141: "Opa, foi rápida...... ué, por quê?",
    142: "Percebi que a Ayase voltou com uma casquinha só e perguntei sem querer.",
    156: "Ué? Onii-san?",
    157: "Não, nada. E aí, o que foi?",
    184: "? O que foi?",
    185: "Não, é que tem sorvete na sua bochecha......",
    187: "Hã? Ah......",
    188: "Quando eu falei, a Ayase limpou a bochecha com o lenço, meio afobada.",
    195: "F-fale logo, poxa.",
    196: "A-ah, foi mal......",
}
C = {
    1: "O próximo destino",
    17: "E aí, o que fazemos? Tem algum outro lugar aonde você queira ir?",
    23: "Sobre isso...... os lugares aonde eu queria ir são todos meio longe.",
    24: "Por mim, não tem problema nenhum.",
    30: "Mas o horário......",
    31: "Ah......",
    32: "Conferi e já passava das três da tarde.",
    33: "......É verdade.",
    34: "De fato, agora, pra qualquer lugar que a gente fosse, ia escurecer......",
    35: "Então, que tal ir ali?",
    37: "Hã? Ali......?",
    38: "Apontei pra roda-gigante, que a gente via desde que entrou neste parque.",
}
T = {
    "_FAYA_0014A": {"pt": espelhar("_FAYA_0014A", A), "nt": {}},
    "_FAYA_0015A": {"pt": espelhar("_FAYA_0015A", B), "nt": {
        1: "アイ・スクリーム: trocadilho com 'ice cream'; mantido o inglês 'I scream'.",
        43: "マネージャー → 'Empresário' (GLOSSARIO: o Kyousuke como agente da Kanako).",
    }},
    "_FAYA_0016A": {"pt": espelhar("_FAYA_0016A", C), "nt": {}},
}
