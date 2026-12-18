# P07 — nomes e falas em japonês no Histórico (D2) — DIAGNÓSTICO (06/12/2026)

Estado: **CAUSA COMPROVADA por leitura** (scripts JP/EN e RES.DAT da ISO de teste). Proposta de tradução pronta, **não aplicada**.
Teste no jogo da ramificação: não realizado (depende de save do jogo anterior no cartão isolado; ver §5).

## 1. Onde estão as falas

- Disco 2, cena `_AKYO_0000A` (prólogo com Kiririn e Kuronyan), blocos JP **240–304**.
- São **18 falas do tipo de bloco 104**, uma variante de fala com o mesmo leiaute do tipo 100 (campo de texto no offset 11, mesmo
  cabeçalho, id de mensagem na mesma sequência dos blocos 100 vizinhos: 0x16, 0x17 nos blocos 221/223 → 0x18 no 240 …; ou seja,
  falas normais, com voz).
- O nome do locutor faz parte do texto do bloco (`きりりん「…」`), como nos blocos 100; por isso o Histórico mostra o nome em japonês.

## 2. Causa

`ferramentas/oreimo_script.py` define `GAME_TEXT_TYPES = (100, 700, 302)`. O `alinhar.py` (extração para os arquivos de cena) e o
`construir.py` (linha 156: `if b.type not in osc.GAME_TEXT_TYPES`) só tratam esses tipos. **O tipo 104 nunca foi extraído**, então
essas 18 falas não existem em `traducao/disco2/cenas/_AKYO_0000A.txt`, nem no inventário das 2.567 unidades sem PT, e passam
intactas (JP) para o build. O patch EN traduziu as 18 (o EN tem os mesmos 18 blocos 104 em inglês).

No Disco 1 o tipo 104 só existe em `AASTARTPOINT` (113 blocos de depuração: "DEBUG", "テスト終了", "NODE_000" …), cena que o
jogador não acessa — **o D1 não tem essa lacuna** (verificado nos OBJ JP e EN do D1). No D2 há também 2 blocos 104 em
`_AASTARTPOINT` (depuração, não traduzir).

## 3. Ramificação (lida no OBJ JP)

Depois de @217 "você já jogou o anterior?" / @218 "já completou tudo?" (janela de Record do bloco 215) e de @221 "Aham, aham, claro
que sim, né～." / @223 "Então tá, é isso aí.", os blocos 1900 (224/225) consultam os dados salvos dos jogos anteriores (flags 0x0d e
0x0e) e os condicionais 226–237 escolhem:

| ramo | condição | blocos | volta para |
|---|---|---|---|
| A — sem dados salvos | flags = 0 | 240, 242, 248, 249, 251, 258 | 305 |
| B — dados salvos encontrados | flag = 1 | 261, 263, 266 | 305 |
| C — jogo anterior completo | flag = 2 | 271, 277, 279, 281, 287, 289, 295, 302, 304 | 373 (salto 0x174) |

A captura do Mike (@221 → @223 → 261 → 263 → 266) é o **ramo B**: o PPSSPP do Mike tem dados salvos do jogo anterior.
Quem não tem save vê o ramo A (também em japonês); quem tem o jogo completo vê o ramo C (9 falas em japonês, incluindo
「ありがとね、兄貴」).

## 4. Integração conferida

RES.DAT extraído da ISO de teste `Oreimo_D2_teste_ORN149_22NOV_ap.iso` (sha256 do RES.DAT 96b89c34…1394), todos os blocos
100/104/700/302 de todas as cenas (menos `_AASTARTPOINT`) com caracteres japoneses: **só estas 18 falas** + 2 falas com kaomoji
legítimos (`_FAYA_0002A` @105 "|ω・`)", `_KIFK_0026A` @135 "ヽ(`Д´)ﾉ"). Ou seja: no D2 integrado não há outra fala com japonês
remanescente. (Verificação por caractere; não prova que todas as falas estão corretas — só que não sobrou japonês.)

## 5. Proposta (arquivo separado, NÃO aplicada)

- Tradução: `PROPOSTA_P07_falas_tipo104.tsv` (JP × EN × PT atual × PT proposto, com bloco e ramo). Nomes pelo glossário
  (Kiririn / Kuronyan); "んじゃ、そーゆうことで" = "Então tá, é isso aí." como @223; "セーブデータ" = "dados salvos" (termo do envpsp);
  兄貴 como chamado = "Aniki" (GLOSSARIO l.39); reticências pelo GLOSSARIO l.22.
  Alternativas registradas: 295 "Valeu, Aniki." × "Brigada, Aniki." (marca gênero; o JP ありがとね é neutro-casual);
  261 "tão aqui, ó～" × "tá aí, ó～".
- **Integração (precisa de autorização — muda o pipeline textual):**
  1. `alinhar.py`/`tradfile`: extrair também o tipo 104 **só no D2 e fora de `_AASTARTPOINT`** (ex.: `TEXT_TYPES_D2 = (100, 104, 700, 302)`
     com exclusão explícita da cena de depuração), gerando as 18 entradas `@240 … @304` no `_AKYO_0000A.txt` sem mexer nas demais;
  2. `construir.py` linha 156: aceitar 104 com o mesmo tratamento do 100 (leiaute já previsto em `TEXT_LAYOUT[104]`); as falas são curtas
     (sem caixas de continuação, o que evita renumerar blocos);
  3. testes: `teste_roundtrip` do D2, `verificar.py`, `auditar_caixas.py`; conferir no OBJ gerado que só os 18 blocos mudaram;
  4. ISO de teste nova (autorização própria) e PPSSPP: os três ramos precisam de três estados de save diferentes no cartão
     isolado: sem save do jogo anterior (A), com save (B), com save completo (C). Hoje o cartão isolado tem saves de teste do
     D1 (NPJH50568, pouco progresso) e do D2; qual ramo eles produzem (0x0d/0x0e = D1 e/ou jogo de 2010) será conferido no PPSSPP. **Não fabricar save**: o ramo B/C depende de uma cópia de save
     legítimo do Mike (só copiada para o cartão isolado, nunca movida).
  5. Validar na cena e no Histórico (△) que nome e fala aparecem em PT, sem corte.

## 6. Atualização 06/12 (noite) — REPRODUZIDO NO JOGO (ramo B), D2 22NOV_ap, software 1×
Sessões `testes/visuais/etapaD_06dez/s17_…` e `s18_d2_22NOV_ap_sw1x_P07_ramo_tipo104_b`.
- **s17:** passou a janela 215 sem Record, porque um ○ dado durante o @217 conta como "Não". O jogo seguiu para o @309
  ("Ei, peraí, você!…"). Encerrada sem salvar. Aprendizado: a janela 215 fica aberta durante a fala @217 e não segura o avanço.
- **s18:**
  1. Novo jogo → janela-tutorial (@175) → ← □ (SIM) → **salvo No. 05** (checkpoint `build/checkpoints/D2_22NOV_ap_slot05_AKYO0000A_p175_tutorial_SIM_antes_janela215/`);
  2. ○ até o @217 → ← □ (SIM, USOU!!) → @221 "Aham, aham, claro que sim, né～." (PT) → @223 "Então tá, é isso aí." (PT);
  3. mensagens do sistema: **"Não foram encontrados os dados salvos correspondentes no cartão de memória. O processo será interrompido."** e,
     em seguida, **"Leitura dos dados salvos concluída."** (duas consultas, os blocos 1900 224/225; uma encontra o save NPJH50568 do
     cartão isolado, o save de teste do D1);
  4. **ramo B em japonês**: 261 「……おお、マジだ。前作のセーブデータあるじゃーん」, 263 「ちゃんと前作もプレイしてくれたのね。有り難う」,
     266 「んじゃ、そーゆうことで」, com **o nome do locutor em japonês na placa** (きりりん / くろにゃん);
  5. o bloco 305 volta ao PT ("Opa, aqui é…", placa "Kiririn");
  6. **Histórico (△):** as três falas e os nomes em japonês, igual à captura do Mike.
- Evidências: `evidencias_jogo_s18_sw1x/`
  - `P07_s18_janela215_SIM_221_223_leitura_dos_saves.png`
  - `P07_s18_ramo_B_261_263_266_em_japones_e_305_PT.png`
  - `P07_s18_Historico_ramo_B_nomes_e_falas_JP.png`
- **Ramos A e C não vistos.** O A exige um cartão sem o save do D1; o C exige um save de jogo completo, que não será fabricado.
  O A pode ser obtido com um cartão isolado sem NPJH50568 (cópia de trabalho, sem tocar em saves pessoais), numa próxima sessão.
- Estado: **CONFIRMADO NO JOGO**. Proposta textual pronta (`PROPOSTA_P07_falas_tipo104.tsv`), **não aplicada**. A integração muda o
  pipeline textual (§5) e precisa de autorização do Mike.

## 7. Atualização 07/12 (noite) — RAMO A VISTO NO JOGO; requisitos do ramo C
**Ramo A** (autorização do Mike, item 7). Sessão `testes/visuais/etapaE_07dez/s42_d2EXP_sw1x_ramoA_tipo104_cartao_sem_D1/`, ISO EXP do D2
(0f8c3adc…), software 1×, **execução normal do jogo** (save No.05 do D2 carregado pelo menu, sem ISO de inspeção nem escrita na RAM).
Manipulação do AMBIENTE de teste, só no cartão isolado `build/ppsspp/config/ppsspp/PSP/SAVEDATA/`:
1. hashes dos 12 arquivos do cartão (`SHA256_CARTAO_ANTES.txt`); cópia de `NPJH50568` (save do D1) conferida por hash em
   `build/checkpoints/_RAMO_A_07dez_backup_cartao/`;
2. `NPJH50568` retirado do cartão isolado só durante a sessão;
3. sessão: janela 215 → SIM → o jogo mostra **"Não foram encontrados os dados salvos correspondentes no cartão de memória. O processo
   será interrompido."** → ramo A;
4. `NPJH50568` devolvido; **cartão conferido: 12/12 hashes idênticos aos de antes** (`SHA256_CARTAO_DEPOIS.txt`; cópias dos dois
   arquivos de hash em `PF/_HISTORICO/RAMOS_104_07DEZ/`). Saves pessoais do Mike: não tocados.
Resultado: as **6 falas do ramo A em PT**: 240 "Ei～, acabei de dar uma olhada, mas não achei os dados salvos do anterior, hein?",
242 "Você... jogou mesmo, né?", 248 "Concluir que ele não jogou só porque os dados salvos não foram encontrados é precipitado.",
249 "Se ele diz que já jogou, acredite nele.", 251 "Tá bom～.", 258 "Então tá, é isso aí." Todas aparecem no **Histórico** (hist_11–16),
com os nomes Kiririn/Kuronyan; 5 delas também foram capturadas na caixa (a 249 passou entre duas capturas). A cena segue para o 305
e as perguntas seguintes (cut-ins "Pegou!" e "Então vou deixar estes Records com você").
Com a s32 (ramo B, 07/12), os ramos A e B ficam vistos no jogo: **9 das 18 falas**.

**Ramo C — requisitos legítimos** (só investigação; nada fabricado):
- No OBJ JP, os blocos 1900 224/225 consultam dados salvos de dois títulos (índices 0 e 1) e gravam o resultado nas variáveis 0x0d e
  0x0e. Os condicionais 226–237 testam primeiro "= 2" (→ C, bloco 268), depois "= 1" (→ B, 260) e por fim "= 0" (→ A, 239). Valores:
  0 = nenhum save, 1 = save encontrado, 2 = jogo anterior **completo** ("コンプした？").
- O D1 do Tsuzuku pergunta, na Conexão de dados (visto no jogo, s43): "Deseja transferir dados salvos e conectar dados do jogo
  anterior, 'Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable'?". A Kirino do D2 pergunta pelo mesmo 前作 (Portable, 2011). O
  cartão isolado só tem o save do D1 do Tsuzuku (NPJH50568), que dá o valor 1.
- Os IDs dos títulos consultados não aparecem em texto plano no EBOOT decifrado. A regra exata do "completo" (qual flag do save do
  jogo anterior) **não foi localizada**.
- Caminho legítimo: um save real de jogo completo (do Portable de 2011, ou do D1 com a conexão feita a partir dele). Não existe no
  ambiente isolado. **Não será fabricado nem simulado por escrita na RAM.** Se o Mike tiver esse save no PPSSPP pessoal, uma CÓPIA
  dele (sem alterar o original) no cartão isolado seria progresso legítimo; isso exige autorização, porque fica fora do projeto.

## 8. Ramo C — o que o jogo consulta (07/12/2026, noite 3; só leitura de arquivos, nada fabricado)
**Tabela de títulos de save** (achada no `envpsp.dat` JP, igual nos dois discos, entradas 0–7 de `traducao/disco1/sistema/envpsp.tsv`):
| entrada | texto | significado |
|---|---|---|
| 0–3 | `ULJS00358`, 「俺の妹がこんなに可愛いわけがない　ポータブル」, 「セーブデータ」, 「…ポータブルのセーブデータです。」 | **Ore no Imouto … Portable (2011, UMD, ULJS-00358)** — o 前作 da fala 217 |
| 5 | `NPJH50568` | **Tsuzuku, Disc 1** (o DISC_ID do PARAM.SFO do D1 é NPJH50568) |
| 6 | `NPJH50569` | Tsuzuku, Disc 2 |
| 7 | `NPJH50568` (D1) / `NPJH50569` (D2) | o próprio disco (nome da pasta de save) |
Os IDs não estão no EBOOT em texto: o EBOOT lê esta tabela. Arquivos de save do jogo: `SYSTEM.DAT`, `SAVE0.DAT`, `SAVE1.DAT`
(strings do EBOOT decifrado, D1 e D2).

**Lógica do prólogo do D2** (`_AKYO_0000A`, OBJ JP):
- fala 217: 「前作『俺の妹がこんなに可愛いわけがないポータブル』もうプレイした？」; fala 218: 「ていうか、コンプした？」;
- blocos 1900 nº 224 (parâmetro 0 → variável 0x0d) e 225 (parâmetro 1 → variável 0x0e): duas consultas de save;
- condicionais 226–237: se 0x0e **ou** 0x0d = 2 → ramo C (268, 「すごー！？　コンプしてんじゃん！！」); se = 1 → B (260, 「前作のセーブデータあるじゃーん」);
  senão → A (239, 「前作のセーブデータ見あたんないよ？」).
- **Prova no jogo** (sessões s32 e s42, cartão isolado): só com `NPJH50568` (save do **Tsuzuku D1**) no cartão → ramo B; sem ele → A.
  Logo, **uma das duas consultas é o save do D1 do Tsuzuku**, não só o Portable de 2011. A outra, pela tabela e pela fala 217, é
  quase certamente o `ULJS00358` (Portable de 2011). Qual parâmetro (0 ou 1) corresponde a qual não foi provado: o log do PPSSPP não
  registra o nome da pasta lida.
- **Retorno 2 = "completo" (コンプ)**: vem do conteúdo do save consultado. A flag exata (fim de todas as rotas, Álbum completo ou outra
  marca no `SYSTEM.DAT`) **não foi localizada**: exigiria desmontar o tratador do opcode 1900 no EBOOT.
- **Condição para ver o ramo C de forma legítima**: um save real e "completo" de **qualquer um** dos dois títulos consultados, ou seja,
  o Portable de 2011 (ULJS00358) concluído **ou** o D1 do Tsuzuku (NPJH50568) concluído. A expressão é um "ou", não uma combinação.
  O D1 do Tsuzuku não é o jogo de 2011: são títulos diferentes, e o jogo aceita os dois. Isso é coerente com o D1 do Tsuzuku ter a
  própria "Conexão de dados" que pergunta pelo de 2011.
- **Ambientes de teste disponíveis:** o cartão isolado só tem `NPJH50568` e `NPJH50569` de testes curtos. Os backups em
  `build/checkpoints/` são todos do início do jogo. Não existe save completo de nenhum dos dois títulos no ambiente autorizado.
- **Bloqueio registrado.** O ramo C fica sem teste de gameplay. Para destravar, existem duas saídas:
  - um save completo do seu PPSSPP pessoal (ULJS00358 ou NPJH50568), copiado com sua autorização;
  - jogar o D1 do Tsuzuku até o fim no ambiente isolado.
  Escrita na RAM ou save fabricado não contam como prova.

## 9. Ramo C — lógica confirmada no jogo e no código (07/12/2026, noite 4; só leitura)
Sessões `testes/visuais/etapaE_07dez/s68_…`, `s69_…` e `s69b_…` (ISO EXP do D2, software 1×, save No.05 carregado pelo menu, janela 215 → SIM).
Só depuração de leitura: pontos de parada, registradores, leitura de memória e desmontagem. **Nada foi escrito na RAM nem no cartão.**
O cartão isolado ficou com 12/12 hashes depois de cada sessão. Evidências (desmontagem, parâmetros, paradas e roteiro) estão em
`ramo_C_logica_07dez/`.

**As duas consultas** (parada em `sceUtilitySavedataInitStart`, parâmetros lidos da memória):
| bloco 1900 | ordem | modo | título consultado (gameName) | save (saveName) | arquivo | verificador | resultado no cartão isolado |
|---|---|---|---|---|---|---|---|
| 224 (parâmetro 0 → var. 0x0d) | 1ª | 15 = READDATASECURE | `ULJS00358` (Portable de 2011, UMD) | `<>` (o primeiro que existir) | `SYSTEM.DAT` | `0x08862e78` | não encontrado → 0 (mensagem "Não foram encontrados os dados salvos…") |
| 225 (parâmetro 1 → var. 0x0e) | 2ª | 15 | `NPJH50568` (Tsuzuku, Disc 1) | `<>` | `SYSTEM.DAT` | `0x08874b68` | encontrado ("Leitura dos dados salvos concluída") → 1 |

**Regra do valor 2** (tarefa `0x088756b0`; depois da leitura, o byte +4 da tarefa escolhe o verificador; 0 = 1ª consulta, 1 = 2ª):
- **D1 do Tsuzuku (`NPJH50568`)**: `0x08874b68` pula o cabeçalho de 8 bytes do `SYSTEM.DAT` (já decifrado) e devolve o **byte 8**.
  O valor é 2 se esse byte for diferente de 0, e 1 se for 0.
  - No jogo, o save do D1 do cartão isolado tem o byte 8 = 00 (`a5a2cf7d 243a0000 | 00 …`, s68).
  - O verificador devolveu 0 e a tarefa gravou 1 (s69 e s69b, parada em `0x08875960`, a0 = 1). Isso dá o **ramo B**, igual ao que se
    viu nas s18/s32.
- **Portable de 2011 (`ULJS00358`)**: `0x08862e78` desserializa o `SYSTEM.DAT` numa lista de valores e testa o elemento 166
  (deslocamento 0x298). O valor é 2 se esse elemento valer 1 ou 2.
  - Não foi visto no jogo: não temos save do jogo de 2011.
- As condicionais 226–237 testam primeiro "= 2" em qualquer das duas variáveis. Portanto o ramo C exige que **qualquer um** dos dois
  saves esteja completo; não é preciso combinar os dois.

**O que significa "completo"** (textos do próprio jogo, `envpsp`):
- D1, entrada 3213: 「イベントＣＧをコンプリートしたので『ＣＧコメンタリーその２』が開放されました。」 (completar as CGs de evento libera os Comentários das CGs 2).
- D1, entrada 3214: 「※この状態で、Ｄｉｓｃ２で『データ連動』すると『データ連動特典』が開放されます。」 (nesse estado, a Conexão de dados no Disc 2 libera o Bônus).
- D2, entrada 4766: 「『データ連動特典』の開放条件を満たしていません。Ｄｉｓｃ１をやり込むと特典が開放……？」 (condição não cumprida: jogar a fundo o Disc 1).
- D2, entradas 4765 e 4768: o Bônus libera os 「ＣＧコメンタリーその２」 e as 「おまけシナリオ」 (= os `_JDAI`, Cenários extras).
- O D2 também lê o mesmo byte 8 na Conexão de dados: função `0x08863bc8` → `0x08863024`, com a mesma sequência de leitura de 8 + 1 bytes.
- **Conclusão:** "completo" é o estado de **CGs de evento completas** (Álbum 100 %) do jogo consultado. Essa mesma condição libera, pela
  Conexão de dados do D2, o Bônus com os Cenários extras.
  - Que o byte 8 seja exatamente a marca "CGs completas" é a leitura coerente com esses textos. A rotina do D1 que grava o byte não foi
    desmontada.

**Respostas às perguntas do Mike (item 6):**
- Título anterior consultado: os dois, nesta ordem: o Portable de 2011 (`ULJS00358`) e o D1 do Tsuzuku (`NPJH50568`).
- IDs: `ULJS00358` e `NPJH50568`.
- Arquivo lido: `SYSTEM.DAT` do primeiro save de cada título (`<>`), em leitura segura.
- Retorno 2: no D1, byte 8 do `SYSTEM.DAT` diferente de 0; no jogo de 2011, elemento 166 igual a 1 ou 2.
- "Jogo anterior completo" = CGs de evento completas.
- O que é preciso: **o jogo de 2011 OU o D1 do Tsuzuku** nesse estado. Basta um dos dois. Não é preciso terminar o D2.

**Bloqueio mantido.** Não há save assim no ambiente autorizado. Obtê-lo de forma legítima exige completar as CGs do D1 jogando, ou
uma cópia autorizada de um save seu. Escrever o byte na RAM seria simulação e não conta como teste. O mesmo vale para os `_JDAI`.

## 10. Atualização 11/12/2026 — RAMO C VISTO NO JOGO (jogo normal); os 3 ramos vistos = 18/18 falas
**Pré-condição obtida jogando:** o D1 do cartão isolado (ISO EXP do D1) completou o Álbum de CGs em jogo normal (s94–s98, prêmio
"Completo" aberto, "Salvar os dados do sistema?" → Sim). Checkpoint `build/checkpoints/D1_ROTAS_11dez_album_completo`. O D2 fez a
Conexão de dados (s99). Nenhum save fabricado, nenhuma escrita na RAM.
**Sessão** `testes/visuais/etapaE_09dez/s103_d2_ramoC/` (ISO EXP do D2, software 1×; script `scripts/rotas_sessao/d2_ramoC.sh`;
planos `ROTAS_08DEZ/planos_piloto/d2_ramoC_A_ate_janela215.json` e `d2_ramoC_B_observar.json`):
1. Novo jogo (cena 1 = `_AKYO_0000A` conferida) → tutorial 166 Record 0 → janela 215 Record 0 (SIM);
2. @217 → @221 "Aham, aham, claro que sim, né～." → @223 → **@271 "Caramba!? Você completou tudo!!"** → 277 → 279 → 281 → 287 → 289
   → 295 → 302 → 304 → 305 (salto para 372; o trecho 306–371 é o caminho do "Não"). O piloto parou no bloco 382.
3. As **9 falas do ramo C** aparecem **em PT, com placas em PT** (Kiririn/Kuronyan), na caixa (capturas `f__AKYO_0000A_0271…0304`; a de
   @287 pegou a transição sem caixa) e no **Histórico** (todas as 9, @287 em 2 linhas, sem corte).
4. Cartão: idêntico antes/depois (`cartao_antes.sha256` = `cartao_depois.sha256`); saída sem salvar.
- Evidências: `evidencias_jogo_s103_ramoC_11dez/folha_ramoC_falas.png` (caixas) e `folha_ramoC_historico.png` (Histórico).
- **Situação:** ramos A (s42), B (s18/s32) e C (s103) vistos no jogo = **18/18 falas do tipo 104**. As falas estão com `ST: rev1`
  (revisão do Mike pendente; nada aprovado).
- Observação: a regra do valor 2 (byte 8 do `SYSTEM.DAT` do D1 ≠ 0 com as CGs completas, §9) fica confirmada pelo resultado no jogo.
