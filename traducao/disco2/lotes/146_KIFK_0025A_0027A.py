# _KIFK_0025A a _KIFK_0027A — rev1, do JP. Rota Kanako (3º ano do fundamental): aula de culinária com a Manami (0025A,
# traduzida); mensagens carinhosas à noite (0026A, reservada salvo o neutro); o despertar com beijo (0027A, reservado) e o
# café da manhã/a faxina (traduzidos).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
import tradfile  # noqa: E402
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kanako, 3º ano do fundamental)"
_, _E26 = tradfile.parse(Path(__file__).resolve().parents[1] / "cenas" / "_KIFK_0026A.txt")
RESERVADAS = {
    "_KIFK_0026A": {e.idx: RA for e in _E26 if not e.pt and e.idx not in (23, 25, 26, 35, 56)},
    "_KIFK_0027A": {i: RA for i in (14, 15, 16, 20, 21, 22, 27, 28, 29, 33, 37, 41, 42, 43, 44, 45, 47, 64, 66, 67, 68)},
}
A = {
    1: "Na metade do caminho",
    30: "Mestraaa, não deu certo.",
    31: "Ah, é...... ânimo, Kanako-chan.",
    33: "Vamos treinar mais? Eu te ensino de novo.",
    34: "Tá.",
    44: "Muito bem, bora lá!",
    45: "K-Kanako-chan. Um pouquinho mais de cuidado......",
    46: "Deixa comigo, mestra!",
    47: "......Será que vai dar certo?",
    50: "｛150：Ah!｝",
    51: "Ah.",
    52: "Ahaha...... cortou um pouco demais, né~",
    53: "Esta faca não corta demais, não?",
    54: "Não ponha a culpa no utensílio.",
    55: "Táaa.",
    56: "Aliás, por que nikujaga de novo?",
    57: "Fazer sempre a mesma coisa não adianta, né?",
    58: "｛110：Não pode. Assim não dá.｝",
    59: "Primeiro aprenda a fazer um prato gostoso direitinho; depois você fala essas coisas.",
    60: "Ah, olha, cortou demais de novo.",
    61: "Eca.",
    62: "......Será que eu não levo jeito pra cozinhar?",
    63: "Pra dizer isso, ainda faltam dez anos~",
    64: "Mestraaa.",
    65: "Hmm. Isto é só uma suposição, mas...... Kanako-chan,",
    66: "se eu dissesse \"eu sou desajeitada; será que não levo jeito pra cantar e dançar\", o que você ia achar?",
    67: "Hmm, deixa eu ver.",
    68: "Desculpa, mestra, mas eu ia dizer \"tá maluca?\".",
    69: "Isso é coisa pra dizer depois de treinar cem vezes mais que os outros.",
    70: "Viu?",
    72: "É-é...... então, sabe?",
    73: "É igual pra tudo. Se você quer de verdade, treina calada.",
    74: "Táaa.",
    75: "｛125：Ai! Cortei o dedo!｝",
    78: "Precisa começar mais do básico, né. Espera, vou pegar a caixa de primeiros socorros.",
    79: "Uuh...... droga~",
    80: "Quando terminar esta parte, depois eu te dou uma aulinha de limpeza.",
    81: "Amanhã você vai na casa do Kyou-chan de novo, né?",
    83: "V-vou mandar ver!",
    84: "Isso, boa resposta.",
}
B = {
    23: "......Já é essa hora?",
    25: "Já jantei e tomei banho; agora é só dormir.",
    26: "......Vou dormir.",
    35: "......Cadê o celular.",
    56: "......Mensagem?",
}
C = {
    1: "O dia a dia começa a mudar",
    79: "Itadakimaaasu.",
    80: "Ué, nikujaga de novo?",
    81: "E aí? O nikujaga de hoje?",
    82: "Hum, hoje não desmanchou.",
    83: "Né?",
    84: "A carne tá dura demais.",
    85: "......Hmph.",
    118: "É......",
    119: "O que foi, Kanako-chan?",
    120: "Posso ajudar na faxina?",
    121: "Ora~, pode mesmo?",
    122: "Claro.",
    123: "Hmm, deixa eu ver...... então",
    124: "vou te pedir o quarto do Kyousuke.",
    125: "Hihi, deixa comigo.",
    126: "Vou deixar tudo limpinho!",
    161: "Então, posso entrar no quarto?",
    162: "Pode.",
    163: "Mas não precisa fazer faxina, viu?",
    165: "Deixa eu fazer, vai. Tá?",
    166: "Bom, ajuda, mas......",
    167: "......Será que ela......",
    178: "Fica olhando!! Eu vou dar o troco naqueles lá, com certeza!!",
    191: "——Tá bom, conto com você.",
    193: "Isso! Vou deixar brilhando de ponta a ponta!",
    197: "A Kanako saiu da sala com um baita sorriso.",
    198: "Em compensação......",
    210: "......Ei, tá olhando o quê?",
    211: "Essa daqui, com o mau humor dos últimos dias.",
}
T = {
    "_KIFK_0025A": {"pt": espelhar("_KIFK_0025A", A), "nt": {}},
    "_KIFK_0026A": {"pt": B, "nt": {}},
    "_KIFK_0027A": {"pt": {k: v for k, v in espelhar("_KIFK_0027A", C).items() if k not in RESERVADAS["_KIFK_0027A"]},
                    "nt": {79: "Fala conjunta (全員).", 178: "Lembrança (_KIFK_0015A @115)."}},
}
