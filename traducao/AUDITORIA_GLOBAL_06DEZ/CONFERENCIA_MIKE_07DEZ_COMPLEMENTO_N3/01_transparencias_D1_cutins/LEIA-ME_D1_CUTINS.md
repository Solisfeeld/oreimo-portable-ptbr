# D1 — transparências dos cut-ins e balões no jogo (07/12/2026, pedido "continuidade pós-ISO EXP do D1", item 2)

O objetivo era comparar **JP × PT entregue × PT experimental** no jogo do D1, em software 1× e em OpenGL 2×, e confirmar duas coisas:
que a franja escura sumiu e que não apareceu halo claro novo. Também era preciso confirmar que geometria, letreiro e px visíveis
ficaram preservados. Os testes de Extras e Álbum (s45–s47) não foram repetidos.

## 1. Método
- **ISOs de inspeção com a pasta inteira da cena.** O script é `AG/scripts/iso_inspecao_pasta_07dez.py`.
  - Ele copia a pasta inteira da cena para o lugar do prólogo `AKYO_0000A` sobre a ISO base: OBJ, voicepack, `image_cutin`,
    `image_tukkomi`, fundo, SE e motions. O seekmap é refeito.
  - Não é só a troca do OBJ.
  - Isso é inspeção (mecanismo de teste), e não jogo normal.
- **3 ISOs por cena**, sobre as bases:
  - JP original;
  - entrega `entrega/Oreimo_Disco1_PTBR.iso` (53eab298…, só leitura);
  - EXP `build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso` (1ea0b2ba…).
  - md5 em `MD5_INSP_*.txt`; logs em `construir_insp_*.log`.
  - **As 6 ISOs foram apagadas** depois dos testes: `REMOCAO_ISOS_INSP_*.txt`. A reconstrução da EXP de cada cena deu o mesmo md5.
- **Rotas:** `rota_AKYO0030A_{JP,PT}.txt` e `rota_AKYO0020T_{JP,PT}.txt` para software 1×, com capturas. As versões `*_gl.txt` são
  para OpenGL 2×, gravadas em vídeo e sem capturas.
- **Sessões** (`testes/visuais/etapaE_07dez/`): s60/s62 (sw1x) e s61/s63 (OpenGL 2×, vídeo; o nome do AVI está em `VIDEO.txt`).
  Em todas, 0 erro de comando.
- A config isolada voltou a software 1× e o cartão isolado foi conferido: 12/12 SUCESSO.

## 2. AKYO_0030A — cut-in "Pegou!" do O.R.E. 01 (bloco 96)
- **Software 1×:** o cut-in é desenhado 1:1 em (176,52) nas três versões, com casamento exato (erro 0) entre a textura da ISO e a
  tela. Geometria e posição estão preservadas.
  - Em 1× não há filtragem, e não há franja em nenhuma das três: `sw1x/ZOOM_CUT_ORN01_c02_JP_ENTREGA_EXP_sw1x_x4.png`.
  - O "Pegou!" da EXP é o do lote final aprovado de 30/11 (22NOV_ap), diferente do da entrega, que é anterior a ele.
- **OpenGL 2×** (vídeo real; mediana de 30 quadros do cut-in parado). Script: `AG/scripts/d1_cutin_franja_video_07dez.py`.
  - Método: a faixa medida são os px da tela sobre texels de alfa 0 vizinhos da arte. A franja escura conta px mais escuros que o
    fundo e a borda (−16); o halo claro conta px mais claros que os dois (+16).

| versão | px na faixa | franja escura | halo claro |
|---|---|---|---|
| JP | 4.444 | 12 (0,27 %) | 37 (0,83 %) |
| **entrega** | 4.148 | **75 (1,81 %)** | 24 (0,58 %) |
| **EXP** | 4.092 | **21 (0,51 %)** | **35 (0,86 %)** |

  - Os texels transparentes são (71,112,76) na entrega e branco na EXP e no JP.
  - **A franja escura da entrega cai ao nível do JP na EXP, e o halo claro fica igual ao do JP.** Os px isolados que sobram no JP e
    na EXP são ruído de compressão do vídeo.
  - Folha: `gl2x_AKYO0030A/FOLHA_FRANJA_CUTIN_gl2x.png` (magenta = franja, ciano = halo). Tabela: `gl2x_AKYO0030A/FRANJA_CUTIN_gl2x.tsv`.

## 3. AKYO_0020T — "Início da Conversa a Dois" (PCUT03, bloco 31) e balão de réplica □ (TKA0020A, @47)
- **No jogo, nas 3 versões:** o cut-in entra deslizando e para. O balão aparece reduzido sobre a Kirino quando □ é apertado na
  fala seguinte, e a cena segue.
  - JP: 「ツーショット開始 / Two shot start」 e 「誤解なんだ」.
  - PT: "Início da Conversa a Dois" e "É um mal-entendido".
- **As duas artes são desenhadas com escala ou animação.** O cálculo 1:1 da §2 não se aplica a elas. O ajuste de escala também não
  convergiu, e as capturas da entrega e da EXP não são do mesmo quadro emulado, porque o sprite da Kirino anima.
  - A comparação foi feita assim: folhas lado a lado em sw1x e no quadro do vídeo 2× mais parecido
    (`AG/scripts/d1_folha_0020T_07dez.py`). No PCUT03, que tem a mesma arte visível na entrega e na EXP, foi feita também a
    diferença direta entre entrega e EXP no trecho sem sprite (x 330–476).
  - Folhas: `AKYO0020T/FOLHA_cutin_PCUT03_*.png` e `AKYO0020T/FOLHA_balao_TKA0020A_*.png`.
- **PCUT03 em OpenGL 2×, da entrega para a EXP:**
  - **0 px ficaram mais escuros**;
  - 358 px ficaram mais claros (até +50), **todos na borda externa do contorno branco**, onde a entrega escurecia: os texels
    transparentes são pretos na entrega e, na EXP, levam a cor da borda vizinha (candidata B do E5).
  - Com a cor da borda vizinha, um px de borda não pode ficar mais claro que a própria arte, então não aparece halo claro novo.
  - Arquivo: `AKYO0020T/PCUT03_gl2x_ENTREGA_EXP_DIF_x1.5.png`, com a entrega, a EXP e a diferença (claro = EXP mais clara).
- **TKA0020A:** a EXP leva a versão do 22NOV_ap, diferente da entrega, então a diferença direta misturaria as duas mudanças. Na folha
  (sw1x e 2×) o contorno do balão da EXP não mostra escurecimento nem halo novo em relação ao JP.
- **Observações para você (não são defeitos do E5; a arte é a aprovada e está igual na entrega):**
  - No balão, o texto PT "É um mal-entendido" passa para fora da elipse dos dois lados, sobre uma placa branca. No JP o texto cabe
    dentro.
  - O cut-in PT "Início da Conversa a Dois" vai até x≈470 dos 480 da tela. O JP termina em x≈355.

## 4. Conclusão
Nos três recursos testados no jogo do D1 (Pegou! ORN01, Início da Conversa a Dois e balão TKA0020A), a EXP:
- **tira a franja escura** da entrega no OpenGL 2×, chegando ao nível do JP;
- **não cria halo claro novo**;
- **preserva** geometria, posição, letreiro e px visíveis.

O software 1× não mostra diferença de franja, nem na entrega nem na EXP.

Os ícones de Record (Lista O.R.E.) e o NOVO do D1 já tinham sido vistos em s43–s47. A janela de Record do D1 (AG21) não foi alcançada
no jogo.

## 5. Janela de Record do D1 no jogo — `AKYO_0030A` bloco 118 (07/12/2026, noite 4)
- **Recursos afetados:** `os_icon.gim` ("ESCOLHA/USAR?" e "USOU!!"; E5 do D1, candidata B, que só mexe nos texels transparentes) e o
  ícone do Record do O.R.E. 01 ("Torneio de Siscaly"; o ORN99, único ícone de Record do E5 D1, ficou "sem ganho" e não foi alterado).
- **Caminho:** as mesmas 3 ISOs de inspeção da §2, reconstruídas com md5 idêntico ao de antes (`MD5_INSP_AKYO0030A.txt`).
  - Jogo novo e ○ em série até a @117 "Bela ideia, Kiririn-shi!" (JP 「きりりん氏、ナイスアイデア」). O script de sessão é
    `rota_janela118_d1rec.sh`.
  - O O.R.E. 01 é obtido no caminho (cut-in "Pegou!" do bloco 96) e a janela aparece com a @119.
  - Na janela: ← seleciona o Record ("USAR?" no PT, "SET?" no JP) e □ o usa ("USOU!!" no PT, "SET!!" no JP). Em seguida a cena segue
    pela @120.
- **Software 1×** (s72 EXP, s73 entrega, s74 JP; folha `janela118/FOLHA_janela118_sw1x.png`, zoom ×4 `janela118/ZOOM_icones_sw1x_x4.png`):
  - as três versões mostram a janela e seguem a cena igual;
  - o ícone do Record é idêntico na entrega e na EXP (0 px de diferença);
  - o rótulo do `os_icon` difere em 157 px (USAR?) e 25 px (USOU!!) entre a entrega e a EXP. **Isso não vem do E5.** A EXP tem o
    `os_icon` **v6 do manifesto** ("ESCOLHA/USAR? v6 + USOU!! v4", edição do Mike, ESCOLHIDA em 17/11). A entrega é anterior a essa
    escolha: textura com 1.174 texels visíveis e 659 de alfa diferentes. O M1 da EXP confirma que os px visíveis são iguais aos do
    22NOV_ap.
  Nas duas folhas, as linhas (ou colunas, no zoom) são JP, entrega e EXP, nessa ordem. As colunas da folha são w1, wL1, wL2 (USAR?), wQ (USOU!!) e wR1. No zoom, a linha de cima é USAR? e a de baixo USOU!!.
- **OpenGL 2×** (s75 EXP, s76 entrega e s77 JP, gravadas; os vídeos estão em `build/ppsspp/config/ppsspp/PSP/VIDEO/` e os nomes no
  `VIDEO.txt` de cada sessão). Usou-se o quadro mais parecido com a captura sw1x: script `AG/scripts/d1_folha_janela118_07dez.py`.
  - Folhas: `janela118/FOLHA_janela_USAR_…` e `…_USOU_…`.
  - Pixels escuros (luminância < 80) no rótulo do `os_icon` e no botão (`janela118/ESCUROS_rotulo_os_icon.tsv`):

    | estado | JP | entrega | EXP |
    |---|---|---|---|
    | USAR? | 30 | 35 | 35 |
    | USOU!! | 365 | 215 | 213 |

  - Nenhuma das três mostra franja escura em volta dos ícones da janela, e a EXP não cria halo claro.
  - O efeito do E5 no `os_icon` não aparece nesta janela: a diferença visível entre entrega e EXP é o letreiro v6 aprovado.
  - Geometria e posição dos ícones são iguais nas três versões.
- **Conclusão:** a janela de Record do D1 funciona no jogo nas três versões (seleção, uso e continuação da cena).
  - O ícone do Record não muda.
  - O `os_icon` da EXP é o v6 aprovado, com o E5 sem efeito visível.
  - Não há franja nem halo em sw1x nem em OpenGL 2×.
- As 3 ISOs de inspeção foram reconstruídas com md5 idêntico ao registrado (reprodutíveis) e apagadas no fim
  (`REMOCAO_ISOS_INSP_AKYO0030A.txt`, acréscimo de 07/12, noite 4).
