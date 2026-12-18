# Lote 057: DSAO_0040A e DSAO_0045A lidas inteiras (Kuroneko descobre a internação; a pulseira; o relato da Saori sobre
# o noivo). Partes neutras fiéis. 0040A @52 深層意識（アカシックレコード） → "inconsciente profundo, o Registro Akáshico";
# @227 ｗｗｗｗｗ → "kkkkk"; 0045A @322 １６～７の女の子 → "garota de 16, 17 anos": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: Kuroneko chegando perto, o "segredinho só de vocês dois — que indecência" e
# a pulseira que ela "pretendia dar" a Kyousuke (0040A) — insinuação romântica com personagem menor de idade.
LOTE = "057_DSAO_0040A_0045A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("DSAO_0040A", i): (FORA, "romance/intimidade (contexto)",
            "insinuação romântica/ciúme de Kuroneko em relação a Kyousuke (menor de idade)")
            for i in (127, 133, 158, 173, 273, 274, 275, 281)}
VERIFICADAS = [(c, None) for c in ("DSAO_0040A", "DSAO_0045A")]
