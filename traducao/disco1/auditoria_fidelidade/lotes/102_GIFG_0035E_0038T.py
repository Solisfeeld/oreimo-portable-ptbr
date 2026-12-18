# Lote 102: GIFG_0035E (BAD END: fotos espalhadas na internet, telefonema do pai), GIFG_0037A (loja de jogos de PC) e
# GIFG_0038T (Conversa a Dois: "otaku de araque") lidas inteiras. Fiéis: @0035E@43 美少女 → "garota linda"; @44
# 『全力でいくか？』 → "Vamos com tudo?"; @74 明日の朝日をまともに拝めると思うな → "não pense que vai ver o sol de
# amanhã em paz"; @0037A@48 ディープ → "barra-pesada"; @71 きわどいＨ表現 → "expressões H no limite"; @112 にわかオタ
# → "otaku de araque"; @121 それはそれ。これはこれ; @0038T@90 日和った → "frouxa"; @133 一期一会 → "oportunidade única"
# + provérbio completo; @166 穿った見方 → "desconfiança". Nenhuma divergência.
# FORA DO ESCOPO, sem julgamento semântico: comentário sobre foto de ângulo baixo de personagem menor de idade
# (@0035E@39) e a acusação de atacar as amigas menores da irmã (@0035E@80).
LOTE = "102_GIFG_0035E_0038T"
FORA = "FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA"
DECISOES = {("GIFG_0035E", i): (FORA, "romance/intimidade (contexto)",
                                "sexualização de personagem menor de idade / acusação de conduta indecente")
            for i in (39, 80)}
VERIFICADAS = [(c, None) for c in ("GIFG_0035E", "GIFG_0037A", "GIFG_0038T")]
