import sys, re
sys.path.insert(0,'ferramentas'); sys.path.insert(0,'traducao/AUDITORIA_GLOBAL_06DEZ/scripts')
import construir as K
ESC = re.compile(r"｛(\d+)：([^｝]*)｝")
def alturas(corpo):
    hs = []
    for ln in corpo.split("＿"):
        fora = ESC.sub("", ln).strip("「」 ")
        esc = [int(m.group(1)) for m in ESC.finditer(ln) if m.group(2).strip()]
        hs.append(max(esc + ([100] if fora else [])) if (esc or fora) else 100)
    return hs
casos = {
 "GSEN_0025A@20 atual": "Pra ninguém...... ｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝",
 "GSEN_0025A@20 op2 (＿ como no JP)": "Pra ninguém......＿｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝",
 "GSEN_0025A@20 op1 (¶ antes do ampliado)": "Pra ninguém......¶｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝",
 "GSEN_0025A@20 op3 (escala 110)": "Pra ninguém...... ｛110：como é que eu vou entregar a Sena-chan pra alguéééém!!｝",
 "JDAI_0003A atual": "｛135：O que é ruim, diga que é ruim.＿O que é importante, diga sempre com palavras!｝",
 "JDAI_0003A op1 (¶ na quebra do JP)": "｛135：O que é ruim, diga que é ruim.¶O que é importante, diga sempre com palavras!｝",
 "JDAI_0003A op3 (escala 110)": "｛110：O que é ruim, diga que é ruim.＿O que é importante, diga sempre com palavras!｝",
 "GSEN_0016A@57 atual": "｛150：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?",
 "GSEN_0016A@57 op1 (¶ na quebra do JP)": "｛150：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......?¶O que te leva tão longe......!?",
 "FAYA_0030A@130 atual": "Eu gosto da Ayase! Quero saber tudo sobre a Ayase! ｛120：E não quero que nenhum outro cara te veja de roupa de banho!｝",
 "GSEN_0016A@57 op2 (¶ depois de Como é!?)": "｛150：Como é!?｝¶Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?",
 "GSEN_0016A@57 op3 (Como é!? a 130)": "｛130：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......? O que te leva tão longe......!?",
 "GSEN_0016A@57 op4 (¶ no JP + Como é!? a 130)": "｛130：Como é!?｝ Nesse jogo, chamado de monumento dos jogos ruins de futebol, você chegou a esse ponto......?¶O que te leva tão longe......!?",
 "FAYA_0030A@130 op3 (escala 110)": "Eu gosto da Ayase! Quero saber tudo sobre a Ayase! ｛110：E não quero que nenhum outro cara te veja de roupa de banho!｝",
 "FAYA_0030A@130 op1 (¶ na quebra do JP)": "Eu gosto da Ayase! Quero saber tudo sobre a Ayase!¶｛120：E não quero que nenhum outro cara te veja de roupa de banho!｝",
}
for k,t in casos.items():
    caixas = K.layout(t, True)
    out=[]
    for c in caixas:
        hs=alturas("＿".join(c)); out.append(f"{'+'.join(map(str,hs))}={sum(hs)}")
    print(f"{k}: {len(caixas)} caixa(s): {' | '.join(out)}")
    for c in caixas: print("     ", " ＿ ".join(c)[:160])
