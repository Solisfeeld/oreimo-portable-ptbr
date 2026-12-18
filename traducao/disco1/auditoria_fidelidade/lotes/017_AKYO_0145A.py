# Lote 017: AKYO_0145A lida inteira (245 unidades a examinar). Partes neutras (roteiro de Kyoto, lembranças, Saori,
# Abe no Seimei, gravação da Ayase) fiéis.
# FORA DO ESCOPO, sem julgamento semântico: flerte Kyousuke × Manami (colegial), a 縁結びの滝 (cachoeira casamenteira), o
# abraço acidental no Kiyomizu-dera; insinuação de interesse por Ayase e por Kuroneko; a lembrança do "beijo/maldição" de
# Kuroneko (@743–@754).
LOTE = "017_AKYO_0145A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
R = "romance/intimidade (contexto)"
grupos = {
    (53, 59, 60, 66, 73, 139, 140): "flerte Kyousuke × Manami (personagem menor de idade)",
    (242, 305, 306, 307, 308, 309, 310, 311, 313): "cachoeira casamenteira (縁結び) — tema romântico com Manami (menor de idade)",
    (263, 264, 270, 271, 273, 274, 275, 276, 278, 279, 280, 282, 283, 289, 290, 291):
        "contato físico acidental/insinuação com Manami (menor de idade)",
    (532, 533, 535): "insinuação de interesse romântico de Kyousuke por Ayase (menor de idade)",
    (732, 733, 734, 737): "insinuação de romance entre Kyousuke e Kuroneko (menor de idade)",
    (743, 744, 751, 752, 754): "lembrança da 'maldição' (beijo) de Kuroneko (menor de idade)",
}
DECISOES = {("AKYO_0145A", i): (FORA, R, m) for ids, m in grupos.items() for i in ids}
VERIFICADAS = [("AKYO_0145A", None)]
