# Lote 112: MGIM_0000 (if · As circunstâncias de irmão e irmã: o álbum, a revelação dos pais, o convívio com a Kirino e
# o desfecho) lida inteira (@1–@936).
# Fiéis nas partes neutras: @17 絵に描いたような → "de livro didático" (= estereotípico); @31–@32; @44–@46 兄バカ/贔屓目 →
# "irmão babão"/"olhos de coruja"; @106 藪から棒 → "do nada"; @123 親バカ → "mãe coruja"; @155; @166 のれんに腕押し →
# "falar com a parede"; @168 二次元かぶれ → "contaminado pelo 2D"; @192 母さんの兄弟方の子ども → "filho de um dos irmãos
# da sua mãe"; @220–@234; @281/@284/@317/@404 falas de desprezo da Kirino com a mesma intensidade; @304 いづれえ → "clima
# pesado"; @354 毛虫に接する → "encosta numa taturana"; @461 罵詈雑言 → "enxurrada de xingamentos"; @537–@544; @589–@590
# reestruturação sem perda; @698; @725–@726; @746; @757. @936 permanece CONFIRMADA (interface). Nenhuma divergência nova.
# FORA DO ESCOPO, sem julgamento semântico: o olhar do Kyousuke sobre a irmã (pernas) e a entrada acidental (@355–@384,
# @433–@446, @460–@462); a tentativa de carinho e a reação da Kirino (@607–@648); o pedido de dormir juntos e o desfecho
# romântico (@763–@890). Romance entre irmãos não consanguíneos; personagem menor de idade.
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "112_MGIM_0000"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "MGIM_0000"
todas = restantes(C, set())
F = ({i for i in todas if 355 <= i <= 384} | {i for i in todas if 433 <= i <= 446} | {460, 461, 462}
     | {i for i in todas if 607 <= i <= 648} | {i for i in todas if 763 <= i <= 890 and i != 847})
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "romance entre irmãos (não consanguíneos) / sexualização de personagem menor de idade")
            for i in todas if i in F}
VERIFICADAS = [(C, sorted(set(todas) - F))]
