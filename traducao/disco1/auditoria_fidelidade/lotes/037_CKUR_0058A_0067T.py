# Lote 037: CKUR_0058A, 0060A, 0061A, 0065G, 0067T lidas. Partes neutras fiéis (0058A @78 弘法筆を選ばず aludido como
# "mestre-não-sei-o-quê que não escolhe o pincel": fiel; ênfase de つ・い・て・け・ね・ー・わ e そ・う・い・う・の sem marca
# gráfica em PT — sentido preservado).
# FORA DO ESCOPO, sem julgamento semântico: título 深夜の睦言 ("conversa íntima") e "caloura fofa" (0061A); o sonho de
# conteúdo sexual com Kuroneko (0065G, 0067T inteiras até o despertar) — personagem menor de idade.
LOTE = "037_CKUR_0058A_0067T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
D67 = (1, 32, 33, 37, 40, 43, 44, 45, 50, 51, 55, 56, 57, 63, 66, 70, 71, 72, 77, 81, 82, 85, 86, 92, 93, 97, 100, 105,
       109, 110, 115, 119, 123, 126, 139, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154)
DECISOES = {**{("CKUR_0061A", i): (FORA, "romance/intimidade (contexto)",
                                    "título 睦言/'caloura fofa' — Kyousuke × Kuroneko (menor de idade)") for i in (1, 59)},
            **{("CKUR_0065G", i): (FORA, "conteúdo sexual (contexto)", "sonho sexual com Kuroneko (menor de idade)")
               for i in (1, 16, 27, 33, 35, 36, 37, 38, 40)},
            **{("CKUR_0067T", i): (FORA, "conteúdo sexual (contexto)", "sonho sexual com Kuroneko (menor de idade)")
               for i in D67}}
VERIFICADAS = [(c, None) for c in ("CKUR_0058A", "CKUR_0060A", "CKUR_0061A", "CKUR_0065G", "CKUR_0067T")]
