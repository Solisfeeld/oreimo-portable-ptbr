# Lote 079: FAYA_0000A e FAYA_0001A lidas inteiras (início da rota Ayase). Partes neutras fiéis (a lembrancinha, o
# conselho sobre a Kirino e os games de quinta-feira). 0000A @36 オレオレ → "Sou eu, sou eu!" (piada do golpe por
# telefone preservada); 0001A @61 ラブタッチ事件 → "incidente do Love Touch": fiéis.
# FORA DO ESCOPO, sem julgamento semântico: flerte/atração de Kyousuke por Ayase (0000A @23–@25, @62, @94–@102; 0001A
# @117–@121) — personagem menor de idade.
LOTE = "079_FAYA_0000A_0001A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "flerte/atração de Kyousuke por Ayase (personagem menor de idade)"
grupos = {"FAYA_0000A": (23, 24, 25, 62, 94, 95, 96, 98, 99, 100, 101, 102), "FAYA_0001A": (117, 118, 119, 120, 121)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("FAYA_0000A", "FAYA_0001A")]
