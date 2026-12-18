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

## Atualização 07/12 (noite 2) — sessões s39–s51 (pasta `testes/visuais/etapaE_07dez/`)
Evidência por função; "inspeção" = a cena no lugar do prólogo (mecanismo de teste, não execução normal).

| conteúdo | disco | ISO / modo | sessão | resultado |
|---|---|---|---|---|
| AG19 oficial: `_KIFK_0015A`@108, `_BKIR_0018A`@111, `_FAYA_0006G`@73 | 2 | inspeção das cenas oficiais, sw1x | s39, s40, s41/s41b | as 3 linhas completas dentro da caixa |
| prólogo, janela 215 → SIM → **ramo A do tipo 104** (cartão isolado sem o save do D1; restaurado 12/12) | 2 | EXP, sw1x, execução normal (save No.05) | s42 | 6/6 falas em PT no Histórico; a cena segue normalmente |
| título, Extras, **Álbum com 3 CGs desbloqueadas** (selo NOVO, CG em tela cheia, comentário), Músicas (lista de 5 faixas), Lista de cenas, Fluxograma ("Minha irmã", "if · A Kirino malvada", Progresso 1%), Lista O.R.E. (vazia neste save), Carregar, Conexão de dados (pergunta pelo jogo anterior) | 1 | **ISO EXP do D1**, sw1x | s43, s44 | PT; nenhuma regressão visível |
| título (Extras selecionado), Extras, Álbum (2 telas), CG | 1 | JP × entrega × EXP, **OpenGL 2× (vídeo)** | s45, s46, s47 | sem franja nova; NOVO EXP = entrega; diferenças só das texturas aprovadas do 22NOV_ap |
| minijogo: Extras → Troca-roupa → Iniciar → Kirino → fase 1 → pausa (3 rótulos, normal e selecionado) | 2 | candidata AG20 / EXP / JP, sw1x | s48, s49, s50 | vigente "ersonagens"; candidata "Personagens" inteiro |
| AG19b: `_GSEN_0003A` (2 linhas de 485/487 u) | 2 | inspeção, sw1x | s51 | ver `AG19_linhas_largas_07dez/AG19b_inspecao/` |

**Álbum:** no D1, o Álbum foi visto **com conteúdo desbloqueado** (3 CGs, legenda, tela cheia). Isso não valida o Álbum inteiro: as
outras CGs, a apresentação de slides e os comentários de cada CG não foram percorridos. No D2 o cartão de teste não tem CG desbloqueada.
**Ainda não percorrido:** Músicas (reprodução), Instalar, rotas e finais, Conversa a Dois e Réplicas, vídeos, Records, fases 2+ do
minijogo, Músicas/Cenas/Fluxograma do D2 no jogo (as capturas `e_*`/`f_*` da s38 saíram em outras telas por causa da memória do
cursor), cut-ins "Pegou!"/TK/Início da Conversa a Dois do D1. Vozes, áudio e animações: conferência do Mike.

## 07/12/2026 (noite 3) — continuidade pós-ISO EXP do D1 (sessões em `testes/visuais/etapaE_07dez/`)
| conteúdo | disco | ISO / modo | sessão | resultado |
|---|---|---|---|---|
| AKYO_0030A: fala 「…目的が一致…」/"…normalmente…" → cut-in **Pegou!/Get!** do O.R.E. 01 (bloco 96) | 1 | inspeção pasta inteira JP / entrega / EXP, sw1x (capturas) | s60 (e as 1as tentativas `_TENTATIVA1_sem_avancar`) | cut-in 1:1 em (176,52) nas 3; sem franja em 1× |
| idem | 1 | idem, OpenGL 2× (vídeo) | s61 | franja escura: JP 0,27 %, entrega 1,81 %, EXP 0,51 %; halo claro EXP ≈ JP |
| AKYO_0020T: **Início da Conversa a Dois** (bloco 31) e **balão de réplica □** (TKA0020A) | 1 | inspeção pasta inteira JP / entrega / EXP, sw1x | s62 | os dois aparecem em PT; cena segue |
| idem | 1 | idem, OpenGL 2× (vídeo) | s63 | PCUT03 entrega → EXP: 0 px mais escuros, 358 mais claros só na borda externa |
| `_GSEN_0024A` (AG19b), pasta inteira, com `until` | 2 | inspeção sobre a EXP e sobre o JP, sw1x | s64 | sem erro do emulador; EXP parou em @28 no modo `until` (não se repetiu) |
| `_GSEN_0024A` inteira em série (○ + captura), seguindo para `_GSEN_0025A` … `_GSEN_0027E` (final "Bandai Namco") | 2 | idem, EXP e JP | s65 | as duas percorrem a cena até o fim, nos mesmos passos; AG22: "FIM!!" rente ao pé |
| janela de Record 299: O.R.E. 55 obtido (cut-in "GOLPE ESPECIAL / Pegou!") → ← → □ "USOU!!" → ramo @304–@331 → `_GSEN_0025A` | 2 | EXP | s66, s67 | @329 vista (x≈412); **AG22**: `_GSEN_0025A` bloco 20 cortado |
| prólogo do D2, janela 215 → SIM, com depuração de leitura (pontos de parada e desmontagem) nas consultas de save do jogo anterior | 1 | **execução normal** (save No.05 pelo menu), EXP, sw1x | s68, s69, s69b | 1ª consulta `ULJS00358`/`SYSTEM.DAT` (não encontrado), 2ª `NPJH50568`/`SYSTEM.DAT` (byte 8 = 0 → valor 1 → ramo B); regra do valor 2 lida no código (P07 §9); nada escrito |
| `_GSEN_0000A` → `_GSEN_0001T` (Conversa a Dois) → `_GSEN_0002A` → `_GSEN_0003A` em série; O.R.E. 47 obtido no caminho e usado na janela do bloco 62 ("USOU!!") → @66–@73 | 1 | inspeção com a pasta inteira de `_GSEN_0000A`, EXP, sw1x | s70 | as 4 cenas se encadeiam pelos 703; **`_GSEN_0003A`@72 vista (x≈415), AG19b 4/4** |
| prólogo do D2 até a escolha de rota: janela 215 (SIM) → ramo B → "Então vou deixar estes Records com você" → quarto do Kyousuke → @914 "O que eu faço hoje?" → janela 915: ← "Convidar Kirino" (USAR?) → □ "USOU!!" → @952 "Acho que vou chamar Kirino." → **vídeo de abertura OIP_OP** → `_BKIR_0000A` "......E se eu chamasse Kirino?" | 1 | **execução normal** (save No.05), EXP, sw1x | s71 | a escolha leva à rota certa (bloco 915 → 952 → 703 para `_BKIR_0000A`, igual ao JP); o vídeo toca; cartão 12/12 |
| D1 `AKYO_0030A`: O.R.E. 01 obtido ("Pegou!") → janela de Record do bloco 118 → ← "USAR?"/"SET?" → □ "USOU!!"/"SET!!" → @120 | 3 | inspeção com a pasta inteira, JP/entrega/EXP, sw1x (s72–s74) e OpenGL 2× gravado (s75–s77) | s72–s77 | janela funciona nas 3; ícone do Record idêntico; `os_icon` da EXP = v6 aprovado; sem franja nem halo (`D1_CUTINS_JOGO_07DEZ/` §5) |
| D2 Instalar (título → Instalar → Sim → cópia → ON) e jogo novo com os dados instalados | 1 | execução normal, EXP, sw1x | s78 | tudo em PT; dados instalados = arquivos da ISO EXP; retirados do cartão no fim (`build/checkpoints/_INSTALACAO_s78_07dez/`) |

Evidência estática nova (sem jogo): E11 (`E11_COBERTURA_07DEZ/`), AG21 e verificador (`VERIFICADOR_14_17_D1_07DEZ/`).
**Ainda não percorrido no jogo:** rotas completas e a maioria dos finais (só estática; 1 final do D2 por inspeção, s65), Instalar do D1
nesta etapa (visto antes, v47), Cenários extras e ramo C (bloqueados por save: CGs completas do D1 ou do jogo de 2011), AG21 (condição da 2ª entrada desconhecida).
