# Lote 110: KIFK_0003E (rota Kanako: camarim, o figurino da Meruru, o desfecho) lida inteira.
# Fiéis nas partes neutras: @11–@23 (a nova "ordem", a espera no camarim); @26–@34 (série nova, Bridget, camarins
# separados); @36; avisos de opções. Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: praticamente toda a cena a partir de @35 (acusação de "lolicon", exibição do
# corpo, contato físico, declaração e desfecho romântico) e o "é melhor com você aqui" (@24–@25). Personagem menor de
# idade (Kanako; Bridget).
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _fora_resto import restantes
LOTE = "110_KIFK_0003E"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
C = "KIFK_0003E"
todas = restantes(C, set())
F = {24, 25, 35} | {i for i in todas if 46 <= i <= 409}
DECISOES = {(C, i): (FORA, "romance/intimidade (contexto)",
                     "conteúdo romântico/sexualizado com personagem menor de idade (Kanako)") for i in todas if i in F}
VERIFICADAS = [(C, sorted(set(todas) - F))]
