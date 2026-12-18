# Lote 091: FAYA_0040A (fim do verão; relato da saída Ayase/Kirino; telefonema interrompido pela Kirino) e FAYA_0041A
# (a Kirino pede conselho sobre a Ayase) lidas inteiras. Fiéis: @0040A@1 修羅場編 → "O barraco"; @114 調子こいて
# オタクパワーを全開 → "se empolgou e ligou o poder otaku no máximo"; @121 我が妹ながら → "Por mais que seja minha irmã";
# @235 leitura da Ayase do recado da Kirino completa; @0041A@58 "dá inveja de tão amigas"; @61 fala longa completa;
# @71 completa. Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: falas de namoro do Kyousuke com a Ayase (@0040A@57, @70, @76, @163, @165;
# @0041A@40). Personagem menor de idade.
LOTE = "091_FAYA_0040A_0041A"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "namoro com Ayase (menor de idade)"
IDS = {"FAYA_0040A": (57, 70, 76, 163, 165), "FAYA_0041A": (40,)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
