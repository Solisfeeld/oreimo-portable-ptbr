# Auditoria de fidelidade (04/11). Nas rotas _FAYA/_IYAM/_LTAM/_KIFK, as falas longas foram lidas truncadas (cut por bytes);
# conferidas 124 unidades JP × PT inteiras. Correções de omissão/sentido abaixo (substituem o PT dos lotes de origem).
# Reservada: _FAYA_0000A @321 (a PT suavizava デートのセンス; PT retirada antes deste lote).
RA = "romance envolvendo personagem menor de idade (Ayase, 3º ano do fundamental); PT suavizada retirada na auditoria"
RESERVADAS = {"_FAYA_0000A": {321: RA}}
T = {
    "_FAYA_0001A": {"pt": {43: "E Masch...... Maschera, era? Tem muitos fãs fanáticos que, mesmo com a exibição encerrada, ainda não desistiram de uma segunda temporada—"},
                    "nt": {43: "auditoria 04/11: faltava 多くて ('muitos')."}},
    "_FAYA_0020B": {"pt": {29: "De agora em diante, vamos chamá-la de Anjo das Trevas da Matança, \"Thanatos\"."},
                    "nt": {29: "auditoria 04/11: 'Thanatos' (padrão do Disco 1 e das cenas da rota)."}},
    "_FAYA_0024A": {"pt": {80: "De fato, a culpa é dela—mas esse estado é dó demais. Bom, do jeito dela, parece arrependida, então, por esta vez, vamos resolver na boa......"},
                    "nt": {80: "auditoria 04/11: faltava 穏便に."}},
    "_FAYA_0029A": {"pt": {66: "Resumindo: conseguimos um quarto. ......Sinceramente, a pousada era tão caindo aos pedaços que eu tive medo de o tufão levar tudo."},
                    "nt": {66: "auditoria 04/11: faltava ボロい旅館."}},
    "_FAYA_0030A": {"pt": {63: "E também...... eu sou sempre séria demais...... a ponto de eu mesma pensar: por que sou tão inflexível......"},
                    "nt": {63: "auditoria 04/11: faltava って思うくらい."}},
    "_IYAM_0004A": {"pt": {33: "｛125：Para｝aaaa｛110：a｝a｛105：a｝｛110：a｝｛125：a｝｛120：a｝｛115：a｝a————!!"},
                    "nt": {33: "auditoria 04/11: faltavam ―――― e !!."}},
    "_KIFK_0005A": {"pt": {155: "Me poupa, sério! O quê? Outro dia e agora: é hobby seu destruir a minha reputação?"},
                    "nt": {155: "auditoria 04/11: 世間体を破壊するのが趣味 (antes 'arruinar a minha vida')."}},
    "_KIFK_0006T": {"pt": {80: "Mas aí contradiz a \"irmã mais velha da Kanako\", então acho que, no mínimo, ela já está no ensino médio."},
                    "nt": {80: "auditoria 04/11: 高校生以上だとは思う (antes 'vamos dizer que parece')."}},
    "_KIFK_0011A": {"pt": {88: "Por que você me trata tão normal......? Você acabou de dizer que era nojento!",
                           98: "Aaah, ultimamente eu achava suspeito o jeito que a Kirino me olhava. E ela vivia grudando em mim de um jeito esquisito.",
                           100: "Agora entendi que era isso. Nojento, sério. Se fosse outra pessoa e não a Kirino, eu cortava a amizade, pô."},
                    "nt": {88: "auditoria 04/11: faltava いま.", 98: "auditoria 04/11: faltava 妙にベタベタしてくる.",
                           100: "auditoria 04/11: a PT estava truncada (faltava 他のやつだったら絶交)."}},
    "_KIFK_0014A": {"pt": {66: "Isso...... tendo aceitado a \"corrosão\" e renascido como anjo negro, ela já não é nenhuma superbitch."},
                    "nt": {66: "auditoria 04/11: スーパービッチ (antes 'supermodelo', erro de sentido)."}},
    "_LTAM_0002A": {"pt": {246: "É verdade que a animação das cenas de luta é divina em partes, mas não pretendo mudar de opinião sobre o roteiro ser um lixo."},
                    "nt": {246: "auditoria 04/11: 意見を曲げるつもりはない (antes 'quero dar a minha opinião', sentido trocado)."}},
}
