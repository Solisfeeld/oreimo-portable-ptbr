# Cobertura REAL no PPSSPP — sessões de 07/12/2026 (E11)

Só o que foi efetivamente percorrido na tela, com capturas ou vídeo. Cena citada em relatório não conta como cena percorrida. ISO EXP =
`build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso`. Sessões em `testes/visuais/etapaE_07dez/`.

| conteúdo | disco | ISO / modo | sessão | o que foi visto | resultado |
|---|---|---|---|---|---|
| tela de título, "pressione start", menu (Conexão de dados, Novo jogo, Continuar, Extras, Opções, Instalar) | 2 | EXP sw1x | s24, s29 | captura | PT; ok |
| Extras (ícones et_icon) | 2 | EXP/22NOV_ap/JP, sw1x e OpenGL 2× | s24–s29 | captura + vídeo | PT; franja corrigida (E5) |
| Lista O.R.E. (No. 01–08, NOVO) | 2 | idem | s24–s29 | captura + vídeo | PT; NOVO corrigido (P05) |
| Dicas No. 01 "Sim" e No. 02 "Não" (ícone grande no fundo, balão "página") | 2 | idem | s24–s29 | captura + vídeo | PT; ícones corrigidos |
| Carregar (lista de saves No. 01–06, "Carregar? Sim / Não") | 2 | EXP sw1x | s31, s32 | captura | PT |
| `_AKYO_0000A` do save No. 05 (@175) → janela 215 (@217) → SIM → **ramo B do tipo 104** (@221–@266) → @382–@430 (parque, perguntas) → 2 cut-ins "Pegou!" → "Boa viagem" → quarto do Kyousuke → escolhas de destino | 2 | EXP sw1x; EXP/22NOV_ap/JP OpenGL 2× | s32, s33–s35 | 14 + 24 capturas, 3 vídeos | todo em PT; 104 em PT; mensagens de sistema de save em PT; cut-ins corrigidos |
| Histórico (△) com o ramo B | 2 | EXP sw1x | s32 | 13 capturas | PT, nomes em PT |
| `_AKYO_0000A` do save No. 01 (@910) → @946 → □ Record 10 → USOU!! | 2 | EXP OpenGL 2× | s20 | vídeo | USOU!! corrigido (P10) |
| prólogo do Novo jogo até o tutorial e o ramo "não jogou" (@309–@331) | 2 | EXP sw1x | s30 | 14 capturas + Histórico | PT |

**Não percorrido nesta rodada:** rotas e finais, Álbum, Fluxograma, Músicas, Cenas, Troca-roupa/minijogo, Opções, Conexão de dados,
Instalação, gravação de save, vídeos, ramos A/C do tipo 104 (exigem saves que não serão fabricados) e o D1. O áudio e as vozes são
conferência do Mike.
Linhas largas a conferir no jogo (já existiam na 22NOV_ap; palavras alongadas sem espaço que o quebrador não divide — AG19): `_KIFK_0015A`@108 (627 px), `_BKIR_0018A`@111/@207 (519), `_FAYA_0006G` (496).

## Atualização 07/12 (noite) — sessões s36–s38
| conteúdo | disco | ISO / modo | sessão | resultado |
|---|---|---|---|---|
| `_KIFK_0015A` do início até @108 (**ISO de inspeção**: a cena no lugar do prólogo — mecanismo de teste, não execução normal) | 2 | inspeção vigente e inspeção candidata, sw1x | s36, s37 | AG19: @108 cortada; com a candidata, completa |
| minijogo Troca-roupa/Quebra-blocos: título, Ajuda, seleção de personagem (Kirino/Kuroneko), seleção de fase, início da fase 1 ("Missão Iniciada!", HUD bloco/vidas), pausa | 2 | EXP sw1x | s38 | PT; **AG20**: na pausa, "ersonagen" (rótulo não selecionado cortado) |
| Álbum (sem nada desbloqueado neste cartão), Opções (8 opções + Padrão/Confirmar/Voltar), Conexão de dados (mensagem de save não encontrado; "Sobre a conexão de dados salvos"), variantes da tela de título | 2 | EXP sw1x | s38 | PT |

**Ainda não percorrido:** Músicas, Cenas, Fluxograma (no jogo), Instalar, rotas e finais, Conversa a Dois, Réplicas, vídeos, o D1.
**Ramos A/C do tipo 104:** o A exige um cartão sem o save do D1 (`NPJH50568`); o C exige um save de jogo completo do anterior. Para
testar o A, seria preciso tirar temporariamente o save do D1 do cartão ISOLADO (manipulação do ambiente de teste, reversível; não
feita sem o seu aval). O C só jogando o D1 inteiro; não será fabricado.
