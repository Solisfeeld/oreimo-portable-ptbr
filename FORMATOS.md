# FORMATOS — documentação técnica (Oreimo Portable ga Tsuzuku, PSP)

Tudo aqui foi verificado nas ISOs locais (ver "Evidências"). Itens não
verificados estão marcados como **[não verificado]**.

## 1. ISOs

| ISO | MD5 | tamanho | serial |
|---|---|---|---|
| Ore no Imouto (Japan) Disc 1.iso | 0bf0132e8a5a6efdcffde355a35a3ff8 | 1.493.139.456 | NPJH-50568 |
| Ore no Imouto (English v1) Disc 1.iso | 0400f6093f9edfc7a0b6e9f54357da08 | 1.405.437.952 | NPJH-50568 |
| Ore no Imouto (Japan) Disc 2.iso | 1b774694d0a93cabf79296c0ddf28a91 | 1.498.316.800 | NPJH-50569 |
| Ore no Imouto (English v1) Disc 2.iso | 03bdd2cd522db608a4a49c5d828213b5 | 1.423.763.456 | NPJH-50569 |

ISO9660 simples, sem Joliet/Rock Ridge. A ISO inglesa foi remasterizada
(arquivos contíguos, sem lacunas) e tem um arquivo a mais: `/font.pgf`.

### Disco 1 — arquivos que o patch inglês alterou

| arquivo | JP | EN | observação |
|---|---|---|---|
| PSP_GAME/SYSDIR/EBOOT.BIN | 3.524.608 | 3.524.608 | conteúdo diferente (ambos com cabeçalho `~PSP`; EN modificado) |
| PSP_GAME/INSDIR/RES.DAT | 203.726.848 | 205.791.232 | scripts traduzidos + imagens (image_main, image_title, main_resource) |
| PSP_GAME/USRDIR/first.dat | 1.742.848 | 1.730.560 | seekmap (+ entradas `text`, `script` etc. — **a investigar**) |
| PSP_GAME/USRDIR/envpsp.dat | 104.164 | 148.734 | provável texto de sistema/menus — **a investigar** |
| PSP_GAME/USRDIR/OIP_GEB01.pmf / GEB02.pmf | — | — | vídeos diferentes (legendas/créditos?) **[não verificado]** |
| PIC1.PNG, INSDIR/ICON0.PNG | — | — | arte do XMB |
| /font.pgf (só EN) | — | 1.476.536 | FTT-NewRodin Pro DB; larguras em `ferramentas/oreimo_core/fontmap.py` |

Iguais: UMD_DATA.BIN, PARAM.SFO, BOOT.BIN, OPNSSMP.BIN, libfont.prx, psmf.prx, áudio (.awb).

A HanabiWorks (segundo `/home/mike/OreimoAnalise/arquivos_alterados.txt`)
alterou, sobre a ISO inglesa: RES.DAT, envpsp.dat, first.dat, PIC1.PNG.

Final do disco: `/PSP_GAME/INSDIR/DUMMY.DAT` (64.356.352 bytes, só zeros) —
enchimento que o `iso_grow` reaproveita para acomodar arquivos maiores.

## 2. GPDA (contêiner de RES.DAT e first.dat)

```
0x00 "GPDA"   0x04 u32 tamanho_total   0x08 u32 0   0x0C u32 n_entradas
0x10 n × {u32 offset_rel, u32 0, u32 tamanho, u32 offset_nome}
tabela de nomes: u32 len + bytes (ASCII/cp932)
```
* dados alinhados em 0x800 a partir do início do GPDA;
* **o tamanho total é sempre múltiplo de 0x800** (zeros no fim) — regra
  descoberta neste projeto; o construtor espanhol não preenchia;
* existem GPDAs vazios (0 entradas);
* nomes podem ter espaços no fim (HanabiWorks: `script `) → usar `strip()`.

Árvore de RES.DAT: `image_bg, image_block, image_charactor, image_cutin,
image_event, image_main, image_ornament, image_title, image_tukkomi, live2d,
main_resource, omake, script`.
Scripts: `script/<CENA>/000/000script<CENA>.obj.gz` (gzip). 300 cenas no Disco 1
(299 + `AASTARTPOINT`, cena de depuração).

## 3. Seekmap (first.dat → seekmap → res.map.gz)

Texto cp932, CRLF, uma linha por entrada de RES.DAT com **offset absoluto**,
tamanho e um hash opaco (copiado). O jogo procura dados por esse índice;
se RES.DAT muda de layout, o seekmap tem de ser regenerado
(`oreimo_core/seekmap.py`). Nome da raiz: `res.dat` (JP) / `resource.dat` (EN)
— preservado. Regenerar a partir do RES.DAT original reproduz o seekmap
byte a byte (JP e EN).

## 4. Script .obj

```
0x00 u32 n_blocos   0x04 u32 0x30 (tamanho do cabeçalho)   ... cabeçalho até 0x30
blocos em sequência: u32 blockLen | u16 tipo | campos   (blockLen % 16 == 0)
```
O motor avança `pos += blockLen`; ao mudar texto, recalcular blockLen.

### Blocos com texto

| tipo | uso | layout | preenchimento original |
|---|---|---|---|
| 100 | fala/narração | u16 tipo, u8 0, **u16 id_msg**, u16 FFFF, u32 n, UTF-16LE | round16(15+2n+4) |
| 700 | título da cena | u16 tipo, u32 n, UTF-16LE | round16(10+2n+6) |
| 302 | aviso ("…foi adicionado às opções") | u16 tipo, u32 n, UTF-16LE | round16(10+2n+2) |
| 104, 105, 103, 1600, 1700 | só em AASTARTPOINT (menu de depuração) | — | — |

* `id_msg` é igual no JP e no EN (âncora de alinhamento). 0xFFFF = sem id
  (403 falas JP; e todas as continuações inseridas pelo EN).
* Falas: `Nome「texto」`; narração: só o texto.
* As escolhas do jogador **não** estão nos OBJ (as 571 "opções" dos CSV antigos
  são todas da cena de depuração). Provavelmente imagens/`envpsp.dat` — Fase 4.

### Marcadores dentro do texto

| marcador | significado |
|---|---|
| `＿` (U+FF3F) | quebra de linha (o EBOOT inglês não quebra sozinho) |
| `《base：leitura》` | rubi (furigana) — 228 ocorrências no JP; o EN não usa |
| `【…】` | destaque (nomes de lugares/eventos) |

### Blocos que guardam índices de bloco (posição na lista)

Descoberto comparando JP×EN (o EN inseriu blocos e corrigiu estes campos):

| tipo | campo (offset no bloco) | significado |
|---|---|---|
| 702 | +6 u32 | destino de salto (índice do bloco) |
| 1301 | +14 u32 início, +18 u32 quantidade | janela (provavelmente reação/"tukkomi") |
| 1400 | +14 u32 destino COM réplica, +18 u32 destino SEM réplica | janela de "réplica" da Conversa a Dois; +22 u32 = prazo em ms (5000, 4000…) |

Exemplo (AKYO_0020T, bloco 46): fala da Kirino (47) → se o jogador dá a réplica
dentro de 5 s, segue em 48 (réplica de Kyousuke, Saori elogia, 702 → 84); senão,
vai para 70 (Kyousuke 「……っ……」, "perdi o momento"). Pular blocos ali é legítimo.
O 407 (+10 u32 = 1000) aparece antes das falas da Conversa a Dois (avanço automático?).

O 703 **não** é índice de bloco (o EN não o alterou): é **salto para outra cena**,
+6 u32 = posição em `first.dat/text/scriptname.txt`. Grafo de cenas:
`python3 ferramentas/fluxo.py` → `traducao/disco1/fluxo_cenas.tsv` (300 cenas, 60 com ramificação). `oreimo_script.build_obj`
remapeia esses campos ao inserir/remover blocos; reversão testada byte a byte.

## 5. Diferenças estruturais JP × EN nos scripts (Disco 1)

* 255 cenas: idênticas fora o texto.
* 45 cenas: o EN dividiu falas longas em blocos de continuação (100 com id
  FFFF), às vezes movendo trechos para o fim do script com rótulos/saltos.
* **BKIR_0125A: o EN removeu ~36 falas** (variante em que Kirino revela ter
  recuperado a memória ao citar a fala da rota da Rinko). A HanabiWorks,
  feita sobre o EN, também não tem esse trecho.
* Por isso o patch PT-BR usa **o OBJ japonês como estrutura** (completo) e
  aplica o PT-BR nele; o resto do disco vem da ISO inglesa.

## 6. Fonte e largura da caixa

* Larguras dos glifos: `fontmap.py` (unidades da tabela). Latin-1 completo
  (ã õ ç â ê ô à á é í ó ú etc.). `… — “ ” ☆ ♪ 「」` têm largura 18 (largura cheia).
* Calibração com capturas do projeto espanhol: 1 unidade ≈ 0,75 px de tela
  (480×272); o texto começa em x≈64.
* Caixa de diálogo: cabem 512 unidades (linha termina em x≈448; o EN nunca passa
  de 513). Os 570 do projeto espanhol terminariam em x≈491, fora da tela.
* **Backlog (△) re-quebra cada linha por caractere** (no meio da palavra) quando ela
  passa de ~446–456 unidades (medido: "…numa escola aq|ui do"). O EN tem 17% das
  linhas acima de 450, ou seja, o patch inglês tem esse defeito no Backlog.
* ~~Largura máxima 446~~ (14/10, contornava o Backlog) → **480 unidades desde 19/10**: a linha termina em
  x≈424, antes das estrelas decorativas (x≈448), como no JP (≈427). O Histórico passou a usar escala 0,75 e
  largura 490 (`traducao/disco1/sistema/envpsp_numeros.tsv`, §6b), então nada é re-quebrado. Validado:
  `testes/visuais/exp480_prologo` (121 caixas, nenhuma encosta nas estrelas) e `exp_hist075` (Histórico sem
  palavra cortada). Falas em 2+ caixas: 82 → 50 (todas divididas em fim de frase, sem palavra órfã).
* **ISO inglesa original — Histórico com o mesmo defeito** (`testes/visuais/backlog_EN_original`, AKYO_0000A
  até a caixa 56): "awesom|e?", "Akihabar|a!!", "sister|s?", "'Onii|'". O EN mirou ~470 unidades e não
  mexeu na escala/largura do Histórico (0,8/470), por isso corta as linhas longas.
* 3 linhas por caixa. Excedente vai para blocos de continuação (id FFFF).
* Nas falas, o `「` conta na largura de cada linha (recuo das linhas seguintes).

### 6b. Histórico (Backlog): de onde vêm a escala e a largura (investigação de 19/10)

* **EBOOT**: o PPSSPP grava o EBOOT decifrado com `DumpFileTypes = 1` (bit EBOOT) na config isolada →
  `PSP/SYSTEM/DUMP/NPJH50568_EBOOT.BIN`. Cópias em `build/eboot/` (EN e JP; PRX relocável, texto em vaddr 0,
  offset de arquivo = vaddr + 0xC0; base em RAM **0x08804000**; seg1 em vaddr 0x281358). Desmontador:
  `ferramentas/mipsdis.py`. Diferenças EN × JP (407 bytes): 6× `ori a2/a3,zero,0x1D6` (470) → `0x500`
  (desliga a quebra automática da caixa de diálogo; o EN quebra à mão com ＿) e um gancho que carrega
  `disc0:/font.pgf`. Nada do Histórico foi alterado pelo EN.
* A rotina de layout `0x5AB8C → 0x5B4BC` recebe a largura (em unidades da fonte) e quebra por caractere
  quando `largura < x + glifo` (`0x5C3C0`). No Histórico a largura vem de uma variável global
  (`seg1 + 0x17B90`, RAM 0x08A9CEE8), preenchida na inicialização pelo leitor do envpsp (`0x1CFB78…`).
* **Config do texto do Histórico = envpsp tokens JP 4010–4022** (logo após "SECRET×2"):
  `68` x do texto · `30` · **`0.8` escala da fonte (4012)** · cor · `0` · `14` · `230` · **`470` largura de
  quebra (4017)** · `20 5 30 10 30`. Confirmado lendo a RAM na tela de título (dump em
  `build/experimentos/ram_titulo.bin`). A caixa de diálogo usa escala **0.75** (token 386; área 372 px).
* Consequência: o Histórico desenha ~8% maior (0.8 × 0.75) e corta por caractere acima de ~450–470
  unidades das nossas métricas. Os 470 de 4234–4237 e o 0.8 de 4129 são de outras áreas (rodapé/rótulos):
  experimentos reprovados (`build/experimentos/*_REPROVADO.tsv`).

### 6c. Histórico: medição real da largura de quebra (23/10)

* O motor do Histórico **re-quebra cada linha toda vez que o painel abre**, por caractere, comparando com a variável de
  largura (envpsp 4017 → `seg1+0x17B90`). Confirmado gravando valores na RAM e reabrindo (`cenarios/varrer_largura_historico.py`).
* A medida do motor **não é** a soma da nossa tabela (`fontmap`, ceil do advance): é maior e depende dos glifos. Limiares
  medidos (largura mínima que não quebra): "…numa escola" (478 u, 50 car.) entre 494 e 496; "…esmalte reluzente." (470 u,
  51 car.) entre 486 e 490; "Cabelo tingido… nas duas" (470 u, 52 car.) já cabe em 470. Sobra máxima observada: +4,3%.
* Por isso 490 ainda cortava ("escol|a"). Largura do Histórico agora **520**.
* **Escala do texto: tem de ficar no valor original 0,8.** Qualquer outra escala testada (0,75 e 0,78) faz o PPSSPP cair para
  ~0,7% de velocidade ao rolar o Histórico para baixo (o jogo fica preso no painel); com 0,8 é normal (variantes C/D/E/F/G,
  23/10). Com 0,8 as letras ficam maiores (0,795 px/u) e as linhas de 480 u iriam até x≈450, sobre a linha da barra de
  rolagem (x=447) → o x inicial do texto (token 4010) passou de 68 para **60**: terminam em x≈440.
* Configuração adotada (envpsp_numeros.tsv): 4010 68→60, 4017 470→520, escala 4012 inalterada (0,8). Caixas normais: 480.
* **Título da cena** (bloco 700) é o cabeçalho de cada cena no Histórico e passa pela mesma re-quebra por caractere:
  títulos > 460 u recebem quebra natural (`＿`) em `construir.py` (74 de 299). As cópias no envpsp (menu/saves) ficam em 1 linha.
* Regressão: `ferramentas/detectar_quebra_historico.py` — segmenta as capturas reais do Histórico em linhas, mede a largura
  de cada uma (0,742 px/u) e acusa as que não correspondem a nenhuma linha produzida pelo construtor (pedaços de uma
  re-quebra, ex.: "a" órfão). Validado contra a varredura: acusa 470–494, nada a partir de 496.

## 7. envpsp.dat (textos de sistema, O.R.E., Barrage, títulos de capítulo)

Fluxo de tokens u32 sem tabela de offsets: número, ou string = u32 n + n×UTF-16LE.
Cabeçalho de 4 bytes (`01 00 01 00`). Registros do tipo *título, contagem, N linhas*
(o EN muda a contagem ao fundir linhas → o leitor do jogo é genérico).
**A seção de interface perde o alinhamento de 4 bytes** (há campos de 1–2 bytes,
p. ex. floats/bytes de cor): strings começam em offsets ímpares. O tokenizador
ressincroniza — se não há string na posição, mas há uma string legível 1–3 bytes
adiante, os bytes do meio viram token `raw`. Com isso JP e EN têm a mesma
estrutura fora da lista O.R.E. (antes, ~1.090 strings de interface ficavam
invisíveis e, ao montar o envpsp com estrutura JP, os rótulos do Backlog voltavam
ao japonês — visto no teste 5, corrigido e revalidado no PPSSPP).
Tokenizador: `ferramentas/envpsp.py` (round-trip byte a byte JP e EN; ambiguidade
"contagem 1 + string" resolvida por lookahead). Exportação: `traducao/disco1/sistema/envpsp.tsv`
(3.511 strings JP, com referência EN alinhada; 3.462 têm EN 1:1, 30 só JP).

| região (token) | conteúdo | EN traduziu? |
|---|---|---|
| 0–14 | IDs, nome do jogo/save, mensagens de erro de instalação, "Pressione um botão" | sim |
| ~15–2480 | comentários do **TwoShot Barrage** (estilo niconico: ｗｗｗ, ktkr, AA) | **não** |
| ~2528–2744 | **lista O.R.E.**: palavra-chave + descrições (`_` = quebra de linha) | sim |
| ~2732–2840 | interface da lista O.R.E. ("O.R.E.リスト", "Ｎｏ．", tips, 戻る, 前へ/次へ) | parcial |
| ~2930–3070 | Fluxograma ("フローチャート", "コンプリート率：", 縮小/拡大), "緊急回避" | sim |
| ~3200–3350 | Galeria (アルバム, 全画面, コメント, スライドショー, CG Commentary) | parcial |
| ~3356–3580 | **menu de sistema** (START): セーブ/ロード/クイックセーブ/クイックロード/オプション/終了 + descrições, confirmações (はい＿いいえ), lista de saves (並び替え, 表示切替) | sim |
| ~3581–3990 | nomes de cenários (código BGxx + "京介の部屋" …), exibidos no menu de sistema | sim |
| ~3993–4009 | nomes das músicas (já em inglês no JP) | — |
| ~4124–4230 | **Backlog** (バックログ, バックジャンプ, 表示切替, 再生, 戻る) | sim |
| ~4300–4530 | **Opções** (velocidade de mensagem, transparência, pular, volumes, Auto Q.Save, TwoShot Barrage/Hint) | quase tudo |
| ~4539–4546 | dados de instalação (caminho `/PSP/SAVEDATA/…` — **não traduzir**) | — |
| ~8447–12243 | por cena (`AKYO_0025A.txt` …): títulos de capítulo por rota ("桐乃編・…") | sim |

**Rodapés de comando** (faixa inferior com os botões; 30 rodapés e 78 comandos por disco, a mesma estrutura nos dois):
* Cada comando ocupa 7 tokens: `[id do botão, texto, 1, 7, 0xFFFFFFFF, 0xFF000000, escala]`. O token da escala é o do texto + 5.
* Depois dos comandos vem a posição `[x da margem direita, y 254, alinhamento 2]`. O Fluxograma tem 3 valores de x e o Histórico, 4 (um por
  variante). São 23 tokens de x por disco.
* **Padrão único desde 26/12/2026 (aprovado pelo Mike): escala 0,600 e x 476** (JP: 0,70 e 470), nos `envpsp_numeros.tsv` dos dois discos.
  O ícone do botão tem tamanho fixo e não acompanha a escala.
* O texto termina cerca de 6,3 px antes do x, e a faixa começa em x ≈ 228–230 na altura do texto. Um rótulo novo precisa caber nesse espaço.

Strings técnicas que **nunca** se traduzem: IDs (ULJS00358, NPJH5056x), caminhos,
códigos BGxx, nomes de arquivo `*.txt`, dígitos de fonte (０１２３…).

As escolhas do jogador aparentam ser as palavras-chave O.R.E. desenhadas sobre as
barras `sg_3sentaku`/`sg_6sentaku` (3 ou 6 opções) — **a confirmar no jogo**.
Plano: manter a estrutura JP e trocar string por string (sem mudar contagens).

## 8. Gráficos de interface (RES.DAT image_main / image_title, first.dat)

**Atualização 19/10 — imagens com texto traduzidas (entram no build por `ferramentas/imagens_pt.py`):**
* Inventário completo: `python3 ferramentas/imagens.py inventario` → `build/imagens/inventario.tsv` (13.649 GIMs
  JP / 13.650 EN; caminho, formato, md5 JP/EN) e PNGs em `build/imagens/{jp,en}/`.
* **Balões de réplica** (`image_tukkomi/TK*.gim` + cópia por cena `script/<CENA>/000/003image_tukkomi/`,
  512×128 P8): 241 usados + TKD0080H (só global). O bloco 1400 tem em +6 (u16) um **id global** de balão:
  id k = k-ésimo nome da lista ordenada de `image_tukkomi` (conferido nas 250 janelas do Disco 1; ids
  reaproveitados entre cenas, p.ex. 197 = TKE0056C 「アホか！」). Texto PT em
  `traducao/disco1/sistema/tukkomi.tsv` (coerente com a fala de réplica do Kyousuke); `ferramentas/tukkomi.py`
  desenha sobre moldes limpos (oval/espinhos) no estilo JP (preto, contorno branco, halo verde).
* **Interface/cut-ins/minigame/aviso** (`ferramentas/imagens_texto.py`, 25 imagens): menu da tela de título
  (sg_title_select: Continuar/Novo jogo/Instalar/Extras/Opções/Conexão de dados — 4 estados), início/fim da
  Conversa a Dois e 「緊急回避!?」 (CUT_PCUT03/04/05, 60/60/26 cópias por cena), carimbos do Kyousuke
  (s2_t001–007), notificações (sg_systex), painel do fluxograma (fl_info), extras (et_bg, et_icon), minigame
  de blocos (menus, missões, nomes, ajuda, linha em romaji do logotipo) e o **aviso de ficção CG200A** (34
  cópias; o EN tinha posto ali os créditos da equipe inglesa).
* **Texturas na RAM (31/10)**: as 120 de `image_main` ficam num std::vector na ordem do pacote (objeto com vtable 0x08A84180; sg_hint_bad = 104, sg_hint_good = 105, sg_systex = 114). `T[i]` → `*T[i]` → objeto de textura (vtable 0x08A84930; +4 largura, +8 altura, ambas potência de 2; +0xC e +0x10 área útil; +0x14 bytes por linha; +0x18 formato GIM; +0x20 paleta; +0x24 nº de cores). A heap muda entre execuções e na troca de cena: resolver os endereços a partir da tabela (`cenarios/sondar_selos_leitura.py`). Sem nome nem índice imediato no EBOOT: a rotina que exibe sg_hint_*/sg_systex não foi identificada.
* **sg_systex**: borda e halo com degradê vertical por linha da célula (218,16,31 → 0,0,0), letra deslocada para baixo e à direita; células y 0–17, 18–35, 36–55.
* **P4**: só `sg_hint_good/bad` usam (o resto é P8/RGBA8888). Cada byte guarda dois pixels, nibble baixo primeiro. O decodificador vendorizado (`vendor_gim`) lê
  o nibble alto primeiro e troca cada par de pixels: o original é 「GOOD♥」/「BAD!」 limpos (confirmado no PPSSPP em 31/10). O motor aceita P4 e P8 no mesmo espaço.
* Atlas: o jogo recorta cada item por coordenadas fixas → o texto PT fica dentro do retângulo do item JP.
  No bd_pmenu o estado normal é texto **vazado** (transparente) num pincel branco — reproduzido.
* Codificação no formato do JP (P8; quantização para 256 cores quando o PNG tem mais) e gzip quando a entrada
  original é gzip. O EN gravou os balões em RGBA8888 (4× a memória do original).
* **Inglês do próprio JP com função de interface → PT** (23/10, pedido do Mike; como "tips" → "Dicas" no envpsp):
  push start button, skip/auto mode, NEW (sg_new/al_new e o ícone O.R.E. ORN28), Go (cursor do menu Sistema),
  page, Good!!/BAD! (dicas da Conversa a Dois), SELECT/SET?/SET!! (os_icon — instruções do sistema O.R.E.; o
  SELECT é o direcional, não o botão físico), WARNING! (ORN99). Ver imagens_qa.tsv.
* **Ícones O.R.E.** (`ferramentas/ornamentos.py`): cada palavra-chave tem a mesma arte em 3 imagens —
  `image_ornament/ORNk` 128×128 (Lista O.R.E.), `image_cutin/CUT_ORNk` (= ORNk + "Get!", ao obter) e
  `image_main/ORN(k-1)` 64×48 (= ORNk reduzido a 48×48 em (0,0) + barra de cor; canto da tela). Traduz-se o 128 e
  derivam-se os outros dois (redução / camada "Get!" por mínimos quadrados nos 64 pares). Nomes repetidos com
  imagens diferentes (image_main/ORN21 ≠ image_ornament/ORN21): PNG `pasta@NOME.gim.png` em build/imagens/pt_ui
  troca só a pasta raiz indicada (imagens_pt.py). Traduzidos: 兄だろ？, 勝率UP!, ゲーム大会, NEW, 本物 (carimbo),
  京都, 俺／妹・黒猫, WARNING!.
* **Mantidos de propósito** (decisão documentada): "Get!" dos 64 CUT_ORN, marcas d'água Backlog/Save/Option…;
  logotipos (título do jogo, シスカリプス, "着せ替えブロック崩し" — só a linha em romaji foi traduzida), copyright;
  texto diegético da arte: placas e logotipos de lojas/produtos nos ícones O.R.E. (ラジ館, mate, SIS×SIS, Heian
  Animation, メルル, Photobook), título da obra manuscrito (ORN63/64), escrita de objetos religiosos (ema
  合格祈願, amuletos), plaquinha 「桐乃」 da porta (CG020A) e a tela do jogo 「しすしす」 dentro da CG (CG130–135,
  ~6 px), cujas falas o diálogo reproduz e traduz (FAYA_0004A @143–160).

O EN alterou só: `fl_info(2).gim` (fluxograma), `et_bg/et_icon` (lista de finais?),
`main_resource/.../flowmap/map.dat` (fluxograma, strings u32+UTF-16 como o envpsp)
e os ícones de save em `first.dat/save`. Continuam em japonês (texto embutido):
`sg_systex.gim` ("オートセーブ／スキップ／オート"), `s2_t001–007.gim` (carimbos
"京介 嫌だね!!"…), tela de título (`tt_*`, `sg_title_*`) e provavelmente `image_tukkomi`.
Telas Save/Option/Q Load já têm as palavras em inglês no design original.
Decodificação: `oreimo_core/scene_images.py` + `vendor_gim` (Pillow). PNGs em `build/ui_png/`.
`first.dat/text` contém só listas internas (scriptname, loadscriptimage, selist) — nada a traduzir.

**18/11:** texturas do first.dat (ex.: `logo/tt_cesa.gim`, aviso de créditos, GIM formato 5) e arquivos da raiz da ISO
(`PSP_GAME/ICON0.PNG`, `PIC1.PNG`) podem ser trocados pelo construtor com `--first-png CHAVE=PNG` e `--raiz-iso CAMINHO=ARQ`
(`ferramentas/first_raiz.py`; o first.dat é um GPDA e usa o mesmo `imagens_pt._trocar` do RES.DAT; seekmap preservado).

### 8b. Extras: Álbum e Fluxograma (24/10)
* `omake/omake_cg/data/AlbumList.txt`: texto cp932 pré-processado (#line…), uma linha por CG: `"título",(índices…)`. O jogo
  decodifica com o mbtowc do newlib ("C-SJIS") + **tabela código→Unicode no EBOOT** (offset de arquivo 0x23B870, u16 por
  código; 1 byte = índice 0x00–0xFF, 2 bytes = código JIS). `eboot_pt.py` remapeia 0xA1–0xBA (katakana de meia largura,
  sem uso no jogo) para letras acentuadas; `album.py` grava os títulos PT com esses bytes. A ISO leva o EBOOT EN decifrado.
* `main_resource/main_resource_data/flowmap/map.dat`: fluxo binário com strings `u32 n + n×UTF-16` (títulos dos nós);
  comprimento variável é aceito (o EN reescreveu tudo). Gerado por `ferramentas/fluxograma.py` (JP + strings PT).
  Cabeçalho do Fluxograma: envpsp 2989 (x) / 2990 (y) / 2993 (escala, era 0,7); linha única.
* Painel do Fluxograma: 4 cópias idênticas (image_main/fl_info(2).gim, image_title/fl_info(2).gim.gz); os Extras usam a do image_title.

## 9. Reconstrução (pipeline)

```
ISO EN ─► RES.DAT/first.dat (ferramentas/isofs.py)
OBJ JP + traducao/discoN/cenas/*.txt ─► OBJ PT (construir.py)
RES.DAT EN com OBJ PT ─► GPDA reconstruído (oreimo_script.ResDat.rebuild)
seekmap regenerado ─► first.dat
iso_grow ─► cópia da ISO EN com RES.DAT/first.dat novos (realoca bgm.awb para o
            espaço do DUMMY.DAT se RES.DAT crescer; tamanho da ISO não muda)
```

## 10. Comportamento em execução (observado no PPSSPP)

* Botões: ○ avança/confirma (padrão japonês); × oculta a caixa / volta; START pula vídeos
  e, no jogo, abre o **menu de sistema** (Save, Load, Quick Save, Quick Load, Options,
  Title; ↓ navega; mostra título da cena, cenário e música atuais); △ = **Backlog**
  (□ Backlog Jump, △ alterna exibição, ○ repete a voz, × volta); L = **Lista O.R.E.**;
  SELECT = liga o **modo pular** (cuidado na automação).
* **Save** (START → Save): lista No.01–05; ○ escolhe o espaço; "Will you save? Yes / No" com o
  cursor em **No** (precisa ← antes do ○). Grava em SAVEDATA/NPJH50568 (SAVE0/SAVE1/SYSTEM.DAT).
* **Tela de título**: depois de existir save, o jogo mostra antes uma tela "push start button"
  com personagem sorteado (Meruru, Kirino...) → START → menu (Data Integration / Initial start /
  Continue / Omake / Option / Install). O menu é reconhecido pela região dos botões (direita/baixo)
  da assinatura, que não depende do personagem (`inicializacao.regiao_menu`). **Load** = → (Continue)
  → ○ → espaço → ← (Yes) → ○.
* Conversa a Dois (cenas `*T`): roda em **modo automático** ("auto mode" na tela) — as falas
  avançam sozinhas; **□** dentro da janela do bloco 1400 = réplica (o balão mostra o ícone □ e aparece
  ~1,2 s depois de a fala começar; ○ NÃO dá réplica — confirmado na gravação de 19/10). Nela o texto aparece com o
  `「` no início (estilo do modo).
* As strings de todas as falas da cena ficam na RAM ao carregar a cena: procurar texto na
  RAM só detecta troca de cena; dentro da cena, usar o oráculo (índice do bloco).
* O motor **pré-carrega a próxima fala** na RAM antes de exibi-la; cada fala exibida
  aparece em ~4 cópias na RAM (buffers de renderização) em endereços variáveis.
* Índice do bloco em execução (u32): **0x08B0D1E8** após "Initial start" (heap
  determinístico; vale em todas as cenas testadas). 0x08CE7298 só vale no prólogo.
  O índice muda um pouco antes de o texto novo aparecer na tela.
* O script .obj não fica na RAM no formato do arquivo (convertido em estruturas internas).
* "Initial start" pré-carrega a 1ª fala e toca o vídeo de abertura antes do prólogo.
* AKYO_0010A começa com o vídeo OIP_GEB01.pmf (God Eater) — a versão EN tem
  legenda em inglês **gravada no vídeo** ("Hey! You two!").
* Velocidade de texto padrão: ~10 caracteres/s.

## Evidências (testes automatizados)

`python3 testes/teste_roundtrip_disco1.py` — 35 verificações (identidade GPDA,
OBJ, seekmap; recompressão; inserção/reversão de blocos; RES.DAT ampliado;
gravação na ISO e comparação byte a byte de todos os arquivos).

## 11. Disco 2 — diferenças em relação ao Disco 1 (levantamento de 03/11/2026)

* **ISO JP** `Ore no Imouto (Japan) Disc 2/…iso` (NPJH50569), 1.498.316.800 bytes; 269 cenas, todas novas (prefixo `_`,
  ex. `_AKYO_0000A`, `_BKIR_0000A`); 18.986 unidades (18.663 falas, 269 títulos, 54 avisos 302). A ISO EN tem as mesmas 269 cenas.
* **EBOOT**: outro executável (3.510.944 bytes). Decifrado pelo PPSSPP com `DumpFileTypes = 1` → `build/eboot/disco2/EBOOT_jp_dec.elf`.
  Os pontos do `eboot_pt.py` (6× `ori x,zero,470`, importação de sceFontOpen, lw/bne/or da chamada, mensagem sem uso, tabela
  código→Unicode) foram achados por assinatura (`eboot_pt.DISCOS["2"]`); o patch EN do Disco 2 mudou exatamente as mesmas 6 instruções.
  Validado no PPSSPP: a fonte FTT-NewRodin Pro DB carrega e os acentos aparecem.
* **Fonte do patch EN**: `/PSP_GAME/USRDIR/font.pgf` = Meiryo (1.869.012 bytes), não a FTT-NewRodin. Não usada.
* **Texto EN**: grava `＿` seguido de quebra real (`\n`) em 6.657 falas; o JP só usa `＿`. `tradfile.render` junta numa linha.
* **Comando de escala** `｛N：texto｝` (368 falas; N de 40 a 300): o motor desenha o texto a N%. `construir.width` mede o texto
  interno ×N/100 sem contar o comando; `construir.layout` dá a cada palavra o próprio comando antes da quebra (nenhuma quebra cai
  dentro de um comando aberto) e reagrupa os vizinhos da mesma linha. **Desde 17/12/2026 (T-5, padrão definitivo do Mike) o PT
  não usa escala**: as 368 falas do D2 estão em 100 % (`traducao/AUDITORIA_GLOBAL_06DEZ/T5_APROVADO_17DEZ/`); `verificar.py`,
  `auditoria_pre_integracao_d2.py`, `testes/teste_estado_d2_pos_A6.py` e `testes/teste_dialogos_escala_100.py` acusam qualquer
  ｛N：｝ no PT (antes conferiam que o PT tinha as mesmas escalas do JP). O suporte do construtor fica (não é usado).
* **envpsp.dat**: 3.449 strings. Os 4 números de layout do Disco 1 (fora os dos rodapés, §7) equivalem aos tokens 3029, 3033, 4061 e 4068
  (`traducao/disco2/sistema/envpsp_numeros.tsv`).
* **Vídeos**: sem os OIP_GEB01/02 do Disco 1; tem OIP_OP e dois encerramentos (OreImo_BS_ED2, OreImo_BS_ED_KA) — conteúdo a inventariar.
* **Texturas**: 1.286 conteúdos GIM únicos; 414 idênticos a algum do Disco 1, 872 novos (91 em image_tukkomi, 252 image_event,
  64 image_cutin…). `imagens_pt.aplicar(…, disco)` só aplica uma imagem PT do Disco 1 se todas as entradas de mesmo nome no
  Disco 2 tiverem o mesmo conteúdo (24 imagens); 16 têm o mesmo nome e arte diferente e ficam de fora.
* Reaproveitamentos e motivos: `traducao/disco2/sistema/reuso_disco1.tsv`.

