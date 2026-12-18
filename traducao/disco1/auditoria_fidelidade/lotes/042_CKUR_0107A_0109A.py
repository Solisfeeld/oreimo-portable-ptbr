# Lote 042: CKUR_0107A e CKUR_0109A lidas inteiras (enfermaria; Kuroneko pede um "conselho de vida"). Partes neutras
# fiéis. 0109A @151 自慢げな口調 → "num tom todo orgulhoso": fiel.
# FORA DO ESCOPO, sem julgamento semântico: Kyousuke observando o rosto de Kuroneko de perto (0107A @36–@38) e o flerte
# "pelo menos o rosto fica perto" (0109A @87/@93) — personagem menor de idade.
LOTE = "042_CKUR_0107A_0109A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "insinuação romântica Kyousuke × Kuroneko (personagem menor de idade)"
grupos = {"CKUR_0107A": (36, 37, 38), "CKUR_0109A": (87, 93)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("CKUR_0107A", "CKUR_0109A")]
