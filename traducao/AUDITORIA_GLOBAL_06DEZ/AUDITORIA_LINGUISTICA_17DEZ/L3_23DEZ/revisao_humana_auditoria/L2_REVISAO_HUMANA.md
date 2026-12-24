# Auditoria `revisao_humana/` — L2 (Kirino, `_BKIR_0000A` a `_BKIR_0024A`)

- **Item de aplicação:** `RH_L2` (via `ling_aplicar_17dez.py --sem-obj`)
- **Escopo:** 12 cenas `_BKIR_` com falas separadas em `L2_22dez/bloco{1,2,3}/SEPARADAS_REVISAO_HUMANA.tsv` (`_BKIR_0000A`, `_BKIR_0001A`, `_BKIR_0006A`, `_BKIR_0008A`, `_BKIR_0011A`, `_BKIR_0015A`, `_BKIR_0016A`, `_BKIR_0018A`, `_BKIR_0019A`, `_BKIR_0020T`, `_BKIR_0023T`, `_BKIR_0024A`), excluindo `_BKIR_0006A`@78 já auditada e corrigida em `RH_B1` (`RH-B1-01`). As 42 unidades soltas de outras rotas listadas em `L2_22dez/bloco3/SEPARADAS_REVISAO_HUMANA.tsv` já pertencem aos blocos `RH_B2` a `RH_B14`.
- **Falas auditadas:** **231** (0 títulos `@1` no escopo).
- **Resultado:** **8 corrigidas**, **223 mantidas**, **0 recusadas**.
- **Exceções L5 resolvidas e removidas de `testes/pontuacao_l5_excecoes.tsv`:** 4 (`_BKIR_0008A`@205, `_BKIR_0015A`@69, `_BKIR_0020T`@48 e @51).
- **Preservação:** `ST: rev1` mantido em todas; nenhum código `｛N：｝` (T-5) reintroduzido; nenhum título `@1`, `envpsp.tsv` ou arquivo em `traducao/disco2/revisao_humana/*.tsv` alterado. Nota: `_BKIR_0023T`@41 ("Vai querer jantar?...") mantida conforme `NT:` da cena (Kirino recita deliberadamente o clichê da Akane de `_BKIR_0016A`@129, inclusive "Bem-vindo de volta" de manhã cedo).
- **Etapa local:** OBJ em memória pendente (`traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/LING_RH_L2_22DEZ/`).

## Correções aplicadas (8)

### RH-L2-01 · LEVE · `_BKIR_0008A`@141 · 桐乃
- **JP:** な、なに言わせてんの！！　このヘンタイ！！
- **EN:** Kirino「W-What are you making me say!! You pervert!!」
- **ES:** 「P-P-Por qué me haces decir esas cosas!! Pervertido!」
- **Antes:** O-o que você me faz dizer?! Seu pervertido!!
- **Depois:** O-o que você tá me fazendo dizer?! Seu pervertido!!
- **Layout:** 1 cx; [1] lin; 480 u
- **Motivo:** Recupera o progressivo de なに言わせてんの ("tá me fazendo dizer"), alinhado a _BKIR_0015A@153; "me faz dizer" soava habitual.

### RH-L2-02 · LEVE · `_BKIR_0008A`@205 · narração
- **JP:** ぱしん、と軽く頬をはたかれる。
- **EN:** She lightly strikes my cheek.
- **ES:** Golpea ligeramente mi mejilla.
- **Antes:** Paf—ela me dá um tapinha de leve no rosto.
- **Depois:** Paf — ela me dá um tapinha de leve no rosto.
- **Layout:** 1 cx; [1] lin; 405 u
- **Motivo:** Norma L5 V1 ('Paf—ela' colado -> 'Paf — ela'; exceção de reserva separada no L2 resolvida).

### RH-L2-03 · LEVE · `_BKIR_0015A`@69 · narração
- **JP:** どうやって――と、問う前に。
- **EN:** "How can I?" ...Before I could ask that.
- **ES:** «Cómo voy a hacerlo?»... Antes de poder preguntar eso.
- **Antes:** "Como?"—antes que eu pudesse perguntar,
- **Depois:** "Como?" — antes que eu pudesse perguntar,
- **Layout:** 1 cx; [1] lin; 396 u
- **Motivo:** Norma L5 V1 ('"Como?"—antes' colado -> '"Como?" — antes'; exceção de reserva separada no L2 resolvida).

### RH-L2-04 · MÉDIA · `_BKIR_0018A`@343 · 桐乃
- **JP:** ……のこと
- **EN:** Kirino「...ss.」
- **ES:** 「...be.」
- **Antes:** ......de beijinho.
- **Depois:** ......inho.
- **Layout:** 1 cx; [1] lin; 92 u
- **Motivo:** No JP (……のこと; EN "...ss.", ES "...be."), a palavra "ちゅー" fica inaudível até a @347; o PT vigente ("......de beijinho.") antecipava a palavra inteira e esvaziava o "Hã? O quê?" da @344.

### RH-L2-05 · MÉDIA · `_BKIR_0018A`@357 · 京介
- **JP:** す、すまん。俺はそこまで吹っ切れたバカップルにはなれん
- **EN:** Kyousuke「S-Sorry. I'm not going to end up like some idiot＿couple.」
- **Antes:** D-desculpa. Eu não consigo virar um casal de bobos tão sem-vergonha assim.
- **Depois:** D-desculpa. Não consigo fazer papel de casal de bobos tão sem-vergonha assim.
- **Layout:** 1 cx; [2] lin; 422 u
- **Motivo:** Decalque de 俺は…バカップルにはなれん ("Eu não consigo virar um casal" com sujeito singular); "fazer papel de casal de bobos" corrige a concordância lógica e soa natural em PT-BR.

### RH-L2-06 · MÉDIA · `_BKIR_0018A`@366 · 桐乃
- **JP:** ここでするわけあるかーっ！　へ、変態カップルじゃん！
- **EN:** Kirino「As if I meant doing it here! W-We're aren't some＿perverted couple!」
- **Antes:** Como se eu fosse fazer aqui!! A-ia ser casal pervertido!
- **Depois:** Como se eu fosse fazer aqui!! I-ia ser um casal pervertido!
- **Layout:** 1 cx; [2] lin; 344 u
- **Motivo:** Corrige erro de digitação/gagueira "A-ia" -> "I-ia" e inclui o artigo "um" antes de "casal pervertido".

### RH-L2-07 · LEVE · `_BKIR_0020T`@48 · 瀬菜
- **JP:** きゃーっ！　セクハラ先輩に《穢：けが》されるぅ――！
- **EN:** Sena「Kyaaaah! I'm going to be defiled by the sexual＿harassment senpai--!」
- **Antes:** Kyaaa! O Veterano do Assédio vai me desonraaar——!
- **Depois:** Kyaaa! O Veterano do Assédio vai me desonraaar—!
- **Layout:** 1 cx; [1] lin; 478 u
- **Motivo:** Norma L5 V5 ('——!' sem traço longo de 3+ no JP されるぅ――！ -> '—!'; exceção de reserva resolvida).

### RH-L2-08 · LEVE · `_BKIR_0020T`@51 · 瀬菜
- **JP:** 桐乃ちゃんだけじゃ飽き足らず、あたしまで毒牙にかけられるぅ――！
- **EN:** Sena「He isn't satisfied with just Kirino-chan, he's even＿laying his poisonous fangs on me--!」
- **Antes:** Não satisfeito com a Kirino-chan, agora vai me pegar nas garras tambééém——!
- **Depois:** Não satisfeito com a Kirino-chan, agora vai me pegar nas garras tambééém—!
- **Layout:** 1 cx; [2] lin; 401 u
- **Motivo:** Norma L5 V5 ('——!' sem traço longo de 3+ no JP かけられるぅ――！ -> '—!'; exceção de reserva resolvida).
