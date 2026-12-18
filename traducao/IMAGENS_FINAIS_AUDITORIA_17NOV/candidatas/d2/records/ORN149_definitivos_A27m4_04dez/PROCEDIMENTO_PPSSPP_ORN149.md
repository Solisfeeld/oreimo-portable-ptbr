# ORN149 PODRE (A27m4) — procedimento de teste no PPSSPP (atualizado 04/12: ISO de teste gerada) — PREPARADO, NÃO REALIZADO

**Estado.**
- **O teste no PPSSPP NÃO foi feito.** A coluna `ppsspp` das linhas 482, 550 e 551 do 22NOV_ap continua "não testado no jogo (só textura)".
- A A27m4 foi aprovada definitivamente pelo Mike em 04/12 (`APROVACAO_DEFINITIVA_04DEZ.md`) e formalizada no manifesto **22NOV_ap**
  (`FORMALIZACAO_22NOV_ap.md`). **ISO de teste gerada em 04/12** (§2), com autorização do Mike; o teste no jogo é dele.
- Os procedimentos da J, da K3.2, da A27m2 e da A27m3 também não foram realizados. Este substitui todos.

## 1. Onde o ORN149 aparece

### 1.1 Confirmado por leitura do script (OBJ JP de `_GSEN_0011A` e do prólogo no `build/extraido/disco2_jp/RES.DAT`, `ferramentas/oreimo_script.py`)

Detalhe completo no procedimento da J, §1 (`../ORN149_definitivos_J_03dez/PROCEDIMENTO_PPSSPP_ORN149.md`).

1. **Prólogo do D2** (`_AKYO_0000A`): na escolha de destino, durante a narração @946 "Ou dou uma passada no clube de games?", usar o
   **Record nº 10 (ORN110) com □** (bloco 945, janela de 3 linhas). Isso salta para @1072 "......Acho que vou dar as caras no clube de
   games, pra variar." e o bloco 1091 leva a `_GSEN_0000A`. O prólogo concede o Record 10 nos blocos 344, 430 e 742.
2. **Rota da Sena:** `_GSEN_0000A` → `0001T` → `0002A` → … → `0010A` → **`_GSEN_0011A`** "O mar de fujoshis de Akiba × a minha
   sanidade" — cadeia linear (cada cena tem um único destino 703).
3. **Dentro de `_GSEN_0011A`:**
   - **Bloco 143** (1000, valor 49): **cut-in "Pegou!"** `CUT_ORN149.gim`, logo depois do @140 "Afinal, ela é fujoshi até o osso.";
   - **Bloco 144** (1300, valor 49): **concede o Record ORN149** (ícone e pequeno passam a existir);
   - **Bloco 172** (1301): **janela da Réplica/Record (□)** durante @173–@175; usar o PODRE leva ao ramo 193 (@198 "Olha só o corpo
     musculoso deste personagem!"); sem usar, o bloco 192 vai para 283;
   - não há salto condicional antes do 144: quem joga a cena sempre vê o cut-in e ganha o Record.
4. **Ícone principal 128×128:** menu de Records / O.R.E., entrada 腐 / PODRE (disponível depois do bloco 144).
5. **Pequeno 64×48:** aparece na janela de escolha de Record (bloco 172).

### 1.2 Ainda NÃO verificado no jogo

- Que o percurso acima chega de fato a `_GSEN_0011A` jogando (não há checkpoint do D2; ninguém jogou esse caminho com a ISO PT).
- Que o cut-in exibido no bloco 143 é a cópia da pasta da cena (`script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim`) ou a global
  (`image_cutin/CUT_ORN149.gim`) — a A3 troca as duas, então ambas mostram a A27m4.
- A aparência real dos três formatos no PPSSPP (escala, filtragem, transparência sobre os fundos do jogo).
- Em que tela o pequeno 64×48 aparece além da janela do bloco 172 (por exemplo, lista de Records na Réplica).

## 2. ISO de teste (GERADA em 04/12 com autorização do Mike)

- **Abrir no PPSSPP:** `/home/mike/Documentos/Oreimo/build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso`
  (1.705.205.760 bytes; md5 0bd94f1dc7af0ccd9188523ae30e639b; sha256 a7e03d510409fdec897e9a9704b532838e0d377d053e38e3aeb6a396310a02f7).
- Gerada pela A3 com o manifesto completo **22NOV_ap** + `--hud` sobre a F14 (232 linhas aplicadas, 5 fora por estado, 371 entradas
  RES.DAT, 4 first.dat). Validação técnica: `traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes/04dez_validacao_ISO_D2_22NOV_ap_v2.md`.
- É a tradução completa e atual do D2 (a mesma F14 de antes + todas as imagens aprovadas), não uma aplicação isolada do ORN149.
- Falas do D2 ainda sem PT (cerca de 2.567 unidades no projeto) aparecem como estavam na F14; isso não faz parte deste teste.

### 2.1 Configuração recomendada do PPSSPP (avaliação gráfica)

Use a sua instalação normal do PPSSPP (nenhuma configuração foi alterada por mim). Recomendado para julgar as texturas:
- **Gráficos › Resolução de renderização: 1× PSP** (480×272), para ver os px como o jogo os desenha. Se quiser, repita depois em 2×.
- **Upscaling/escalonamento de texturas: desligado** (tipo "nenhum", nível 1×); **shaders de pós-processamento: desligados**.
- **Filtragem de texturas: "Auto"** (padrão; é o que o jogador vê). Para conferir px individuais, uma segunda passada em **"Nearest/Mais
  próximo"** ajuda.
- Janela ou tela cheia com **escala inteira** (2×, 3×…), se a sua versão tiver a opção, para não deformar os px.
- **Capturas:** a tecla padrão de captura do PPSSPP (normalmente F12; confira em Configurações › Controles) grava em
  `memstick/PSP/SCREENSHOT/`. Se houver opção de salvar como PNG, prefira PNG (sem perda).
- **Save states:** teclas padrão de salvar/carregar estado (normalmente F2 / F4; F3 troca o slot — confira em Controles).
  Não carregue save states feitos com ISOs antigas: o estado guarda a memória com as texturas já carregadas e pode mostrar a arte antiga.
  Saves do jogo (memory stick) de ISOs anteriores do D2 podem ser usados.

### 2.2 Roteiro cronológico

Legenda: **[script]** = confirmado pela leitura do OBJ JP (`build/extraido/disco2_jp/RES.DAT`); **[jogo?]** = ainda não visto no jogo.

1. **Início do D2.** Abrir a ISO, começar um jogo novo do D2 (ou carregar um save do início do D2). [jogo?: as opções exatas da tela
   de título do D2 e se há exigências de dados do D1]
2. **Prólogo `_AKYO_0000A`** (1.128 blocos). Jogar normalmente. [script] O próprio prólogo concede o **Record nº 10 (ORN110)** três
   vezes (blocos 343–344, 429–430, 741–742, sempre com cut-in "Pegou!" do ORN110). As janelas de Record anteriores (blocos 157, 166, 215,
   399, 567, 623) só mudam falas dentro do prólogo. **Não usar Record na janela do bloco 793** (pede o Record 46; [script] o ramo leva a um
   salto para outra cena no bloco 825).
3. **Escolha do destino** [script], depois de @910 "Lá fora, um dia de pleno verão, quente pra caramba." e @914 "O que eu faço hoje?":
   a narração percorre as opções, cada uma com uma janela de Record de 3 linhas ("Convido Kirino?", "Convido Kuroneko?", "Convido
   Saori?", "Convido Manami?", "Convido Ayase?", "Convido Kanako?"). **Deixar todas passarem sem usar Record.**
4. **Usar o Record nº 10** [script] quando aparecer **@946 "Ou dou uma passada no clube de games?"** (janela do bloco 945, válida durante
   @946–@949, as reticências de Kyousuke): apertar **□** e escolher o Record do clube de games (ORN110). Se a janela passar, o jogo segue
   para @950 "Não, pensando bem..." e vai para outra rota (bloco 1127) — nesse caso, recarregar.
5. **Confirmação** [script]: @1072 "......Acho que vou dar as caras no clube de games, pra variar."; o bloco 1091 leva a `_GSEN_0000A`.
6. **Rota da Sena** [script]: `_GSEN_0000A` → `0001T` → `0002A` → `0003A` → `0004A` → `0005T` → `0006A` → `0007A` → `0008A` → `0009T` →
   `0010A` → `_GSEN_0011A` (cadeia linear: cada cena termina num único salto para a seguinte). Pelo caminho o jogo concede os Records 47
   (`0000A`) e 48 (`0007A`); janelas de Record e Réplicas no caminho não desviam da cadeia. "T" = cenas de Conversa a Dois.
7. **Chegada a `_GSEN_0011A`** [script]: título de capítulo "O mar de fujoshis de Akiba × a minha sanidade". No bloco 48 aparece o cut-in
   do e-mail (`CUT_PCUT01`), que não é o ORN149.
8. **Fala anterior à obtenção** [script]: @139 "É isso, é claro...... No momento em que eu vim pra Akiba com ela, …" e **@140 "Afinal, ela
   é fujoshi até o osso."** — fazer **save state aqui** (antes de avançar o @140).
9. **Bloco 143 — cut-in "Pegou!" do PODRE** [script] (`CUT_ORN149.gim`, logo depois do @140; blocos 141–142 = efeito sonoro e de tela).
   **Captura 1** com o cut-in parado na tela. [jogo?: duração da animação e se dá para pausar — use a pausa do emulador, se precisar]
10. **Bloco 144 — concessão do Record 49 (PODRE)** [script]. A partir daqui o ícone e o pequeno existem na lista.
11. **Bloco 172 — janela de Réplica/Record** [script], durante **@173 "N-não quero ir pra esse mundo de homens......"**, @174 "Será que
    pergunto pro Akagi se tem um jeito de segurar a Sena nessas horas?" e @175 "......Ué, chegou e-mail justo do Akagi.". **Save state
    antes do @173.** Apertar **□** para abrir a escolha de Record.
12. **Pequeno 64×48** [script: o pequeno é `image_main/ORN149.gim`; jogo?: em que tela exatamente ele aparece] — na lista de Records
    aberta com □. **Captura 2** com o PODRE selecionado/visível; se o ícone grande aparecer junto, **Captura 3**.
13. Usar o PODRE leva ao ramo do bloco 193 (@198 "Olha só o corpo musculoso deste personagem!"); não usar segue pelo bloco 192 → 283
    (@283 "Mesmo assim, quando chegamos perto da seção, eu amarelei na hora."). Os dois caminhos são válidos para o teste.
14. **Ícone principal 128×128** [jogo?: caminho exato do menu] — no menu de Records / O.R.E. (entrada 腐 / PODRE), depois do bloco 144.
    **Captura 4** do ícone na tela de Records (de preferência sobre fundo claro e escuro, se o menu tiver os dois).
15. Opcional: **Captura 5** do cut-in do e-mail no bloco 177 e de um balão/HUD no caminho, só para conferir que nada regrediu.

### 2.3 Save states recomendados

| slot | onde | para quê |
|---|---|---|
| 1 | @910 (início da escolha de destino no prólogo) | refazer o uso do Record 10 |
| 2 | início de `_GSEN_0000A` (logo depois do @1072) | entrada na rota da Sena |
| 3 | início de `_GSEN_0011A` (título do capítulo) | voltar à cena do PODRE |
| 4 | @139/@140, antes do cut-in | repetir o cut-in quantas vezes quiser |
| 5 | antes do @173 (janela do bloco 172) | repetir a janela e o pequeno |

Além dos save states, um save normal do jogo antes de `_GSEN_0011A` deixa o ponto reutilizável em ISOs futuras.

### 2.4 Capturas necessárias para a avaliação

1. Cut-in "Pegou!" do PODRE (bloco 143), em 1×.
2. Lista de Records da janela do bloco 172, com o pequeno do PODRE visível.
3. (se aparecer) ícone grande na mesma tela.
4. Ícone principal 128×128 no menu de Records.
5. (opcional) cut-in do e-mail / balão / HUD no mesmo percurso.
Guardar com nomes que digam o ponto (ex.: `ORN149_cutin_bloco143.png`) e me passar as capturas ou os caminhos.

## 3. O que conferir (Mike, resolução nativa 480×272, 1×)

| # | Onde | Conferir |
|---|---|---|
| 1 | `_GSEN_0011A`, logo depois do @140 | **Cut-in "Pegou!"** (bloco 143). "Pegou!" idêntico ao da J: contorno branco limpo, sombra cinza, sem rosado em volta, fenda do "u" e olho do "e" neutros. PODRE na posição nova (3 px mais baixo que na J): o E termina acima do "Pegou!" sem tocar (folga 11 px). Animação como no JP. |
| 2 | Janela do bloco 172 (□) | **Pequeno 64×48** na escolha de Record. P, O, D, R e E legíveis e com ritmo uniforme. O P–O fica um pouco mais fechado que na J, mas não deve fechar. Borda vermelha contínua e enquadramento igual ao EN. |
| 3 | Menu de Records / O.R.E., entrada 腐 / PODRE | **Ícone 128×128.** O PODRE e a caveira ocupam o centro, como no Paint do Mike. Pé do P arredondado. Luz branca na lateral da haste do P junto da cabeça. Borda vermelha contínua entre a cabeça e o P. Fundo limpo acima do P. Caveira com respiro do O. Sem halo nas bordas. |
| 3a | Idem, de perto | **Canais entre as letras** (os 6 px corrigidos: 5 na A27m3 e o (39,98) na A27m4): o vermelho entre o D e o R, entre o P e o O e entre o O e o D deve ser contínuo, sem risco nem ponto escuro. |
| 4 | O mesmo percurso | **Sem regressões**: o cut-in do e-mail (`CUT_PCUT01`, blocos 48 e 177), os balões, o HUD e os Records ORN102 e ORN103. |

**Registro.**
- O que foi visto, onde (cena e bloco) e o resultado vão para a coluna `ppsspp` das linhas 482, 550 e 551 no manifesto seguinte e para o
  `INDICE_PENDENCIAS_01DEZ.md`.
- Sem teste real, nada é declarado validado.
