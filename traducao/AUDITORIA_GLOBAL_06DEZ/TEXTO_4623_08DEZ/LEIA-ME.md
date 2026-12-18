# Texto 4623 「切り替えが完了しました。」 — contexto (item 9 do pedido de 08/12/2026). NADA ALTERADO

**Onde:** `traducao/disco2/sistema/envpsp.tsv` token 4623 (D2) e `traducao/disco1/sistema/envpsp.tsv` token 4572 (D1, mesma mensagem;
D1 entregue não se altera). PT atual nos dois: **"Troca concluída."** EN: D2 "Selection has been changed.", D1 "Finished changing read
data.".

**Quando aparece** (tela Instalar, menu do título): é a confirmação de que o jogo **mudou a fonte de leitura** dos dados (UMD ↔ dados
instalados no cartão). Sequência vista no jogo, sessão s78 (D2 EXP, software 1×, 07/12):

| # | ação do jogador | texto na tela | captura |
|---|---|---|---|
| 1 | Instalar → "Salvar os dados de instalação?" → Sim; termina a cópia | 4620 "Instalação concluída. / "Usar dados de instalação" foi ligado." + "Pressione um botão" | `1_antes_4620_instalacao_concluida.png` |
| 2 | ○ (o jogo passa a ler do cartão; 4621 "Passando a ler do cartão. / Não remova o cartão." é a mensagem de espera dessa troca) | **4623 "Troca concluída."** + "Pressione um botão" | `2_4623_troca_concluida.png` |
| 3 | ○ | volta ao menu Instalar, com "Usar dados de instalação" em ON | `3_depois_menu_instalar.png` |

Pela tabela de mensagens, o mesmo par também aparece quando o jogador muda "Usar dados de instalação" à mão: ON → 4621 (cartão) → 4623;
OFF → 4622 "Passando a ler do UMD®." → 4623. Esse caminho não foi refeito no jogo (o Instalar já foi conferido na s78).

**Análise.** 切り替え = mudança/comutação (de uma coisa para outra); aqui, a fonte de leitura. "Troca concluída." é correto, mas "troca"
sugere permuta (trocar uma coisa por outra), e o par com "Passando a ler do…" fica mais claro com:
- **"Alteração concluída."** (sugestão do Mike; neutra, padrão de interface);
- "Mudança concluída." (alternativa, mais próxima de 切り替え);
- se quiser explicitar: "Fonte de leitura alterada." (acrescenta informação que o JP não diz; não recomendado).
**Recomendação:** "Alteração concluída." nos dois discos, para os textos do D1 e do D2 ficarem iguais (o D1 só num build futuro
autorizado). **Decisão do Mike; não aplicado.** Largura: qualquer opção cabe na faixa (texto curto, 1 linha).
