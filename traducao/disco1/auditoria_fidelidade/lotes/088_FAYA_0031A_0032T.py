# Lote 088: FAYA_0031A (entrada na Comiket; ilhas; círculo de Maschera) e FAYA_0032T (encontro com a Kuroneko/"Yamineko")
# lidas inteiras. Fiéis: @0031A@82 explicação da desatenção completa; @0031A@135 『みんなで創るお祭り』 → "um festival que
# todo mundo cria junto"; @0032T@41/@206 falas de chuunibyou preservadas; @0032T@140 被害妄想 → "mania de perseguição";
# @0032T@141 やさぐれている → "revoltada"; @0032T@172 あの女 → "daquela mulher". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: oferta de dar as mãos e o "não é que eu não goste" da Ayase (@0031A@86–@95,
# @227–@245); ciúme/subtexto romântico da Kuroneko e a acusação de "dar em cima" da Ayase (@0032T@92–@121, @150, @154,
# @188–@226). Personagens menores de idade.
LOTE = "088_FAYA_0031A_0032T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
M = "subtexto romântico / ciúme envolvendo Ayase e Kuroneko (menores de idade)"
IDS = {"FAYA_0031A": (86, 92, 95, 227, 228, 230, 245),
       "FAYA_0032T": (92, 93, 99, 102, 108, 109, 110, 114, 115, 121, 150, 154, 188, 191, 192, 197, 210, 214, 215, 216,
                      217, 218, 225, 226)}
DECISOES = {(c, i): (FORA, "romance/intimidade (contexto)", M) for c, ids in IDS.items() for i in ids}
VERIFICADAS = [(c, None) for c in IDS]
