# Lote 018: AKYO_0160A, 0170A, 0183A, 0200A lidas inteiras (fim do bloco AKYO do Disco 1). Partes neutras fiéis.
# FORA DO ESCOPO, sem julgamento semântico: provocação "casal" de Akagi (0160A @35: JP お二人さん, literal "vocês dois";
# PT "o casalzinho" — conferir), piada do "cunhado" com a irmã de Akagi, nervosismo romântico de Kyousuke com Manami no
# encontro noturno, foto de rosto colado, "Lovely My Angel Ayase-tan" e Manami dormindo no ombro.
LOTE = "018_AKYO_0160A_0200A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
R = "romance/intimidade (contexto)"
grupos = {
    ("AKYO_0160A", (35,)): "provocação romântica de Akagi (Kyousuke × Manami, menor de idade); JP お二人さん = literalmente "
                          "'vocês dois', PT 'o casalzinho' — possível acréscimo, conferir",
    ("AKYO_0170A", (29, 39, 40)): "piada de namoro com a irmã de Akagi (menor de idade)",
    ("AKYO_0170A", (69, 70, 71, 82, 83, 84, 87, 88, 89, 90, 107, 108)):
        "atração/nervosismo romântico de Kyousuke por Manami (menor de idade)",
    ("AKYO_0183A", (81,)): "foto de rosto colado com Manami (menor de idade)",
    ("AKYO_0200A", (33,)): "atração declarada de Kyousuke por Ayase (menor de idade)",
    ("AKYO_0200A", (38, 39)): "intimidade/afeto romântico com Manami (menor de idade)",
}
DECISOES = {(c, i): (FORA, R, m) for (c, ids), m in grupos.items() for i in ids}
VERIFICADAS = [(c, None) for c in ("AKYO_0160A", "AKYO_0170A", "AKYO_0183A", "AKYO_0200A")]
