# _IYAM_0007E — rev1, do JP. Rota das irmãs, final: a conversa com a fairy depois do duelo (traduzida) e a declaração do
# Kyousuke à Kuroneko, 1º ano do EM (reservada, com o elogio da roupa e o clima que a precede).
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "ferramentas"))
from lote_util import espelhar  # noqa: E402

RA = "romance envolvendo personagem menor de idade (Kuroneko, 1º ano do EM)"
RESERVADAS = {"_IYAM_0007E": {i: RA for i in (1, 21, 22, 23, 25, 26, 27, 33, 36, 37, 41, 108, 119, 121, 127, 128, 129, 130,
                                             141, 150, 152, 154)}}
P = {
    12: "O duelo com a fairy-san terminou.",
    13: "A Kuroneko disse que ia trocar de roupa e voltou pra casa por um tempo.",
    14: "Combinamos de nos encontrar de novo no pátio dos fundos da escola.",
    42: "Esqueci de dizer. Parabéns. Foi incrível, aquele duelo.",
    44: "......Sim.",
    65: "Hahahaha! Perdi, perdi! Derrota total!",
    67: "Quem diria que eu ia perder. Muito bem. O título de mais forte do mundo é seu, anjinho.",
    68: "Não...... em habilidade, eu estava atrás.",
    70: "Pra falar a verdade, eu também acho. Sinceramente, você está irreconhecível.",
    76: "Quando lutamos antes, você jogava mais preocupada com o jeito de vencer do que com a força.",
    77: "Não parecia você. Veio pra ganhar de qualquer jeito, no braço. Até usou o personagem mais forte, sem dó.",
    78: "Porque eu tinha decidido que ia vencer de qualquer jeito...... só dei tudo de mim.",
    84: "Entendo. Boa determinação. Hehe, não sei que promessa você fez, mas—esforce-se.",
    86: "Já que me venceu, não aceito nada pela metade.",
    89: "——Você \"vence até um deus\", não é?",
    110: "Hã......?",
    111: "Lembra da primeira vez que fomos juntos à Comiket de Verão?",
    117: "......Claro.",
    118: "Você participou do evento de Siscaly pela Kirino, lembra?",
}
T = {"_IYAM_0007E": {"pt": espelhar("_IYAM_0007E", P), "nt": {
    21: "Locutor 瑠璃 (Ruri = a Kuroneko pelo nome verdadeiro).",
}}}
