# Lote 045: CKUR_0135A, 0140A, 0150A, 0160A, 0165G lidas inteiras. Partes neutras fiéis (o notebook da Kirino; o
# trabalho de assistente; louça com a mãe).
# FORA DO ESCOPO, sem julgamento semântico: mão segurada/rubor/"nós dois sozinhos" (0140A @93–@105); a mãe falando em
# "namorada" e "não é só uma caloura" (0150A @90–@137); a cena do chuveiro (0165G @45 em diante) — Kuroneko, menor de
# idade.
LOTE = "045_CKUR_0135A_0165G"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
R = "romance/intimidade (contexto)"
grupos = {("CKUR_0140A", (93, 94, 96, 102, 104, 105)): (R, "contato físico/rubor a sós com Kuroneko (menor de idade)"),
          ("CKUR_0150A", (90, 91, 112, 113, 115, 116, 137)): (R, "mãe insinua namoro com Kuroneko (menor de idade)"),
          ("CKUR_0165G", (1, 45, 46, 53, 66, 67, 69, 70, 71, 72, 73, 74, 75, 79, 80, 81, 82, 83, 84, 85, 87, 88, 89, 90, 91,
                          92, 93, 94, 95, 96, 97, 98, 99, 104)):
              ("conteúdo sugestivo (contexto)", "cena do chuveiro / suspeita de voyeurismo (Kuroneko, menor de idade)")}
DECISOES = {(c, i): (FORA, cl, m) for (c, ids), (cl, m) in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0135A", "CKUR_0140A", "CKUR_0150A", "CKUR_0160A", "CKUR_0165G")]
