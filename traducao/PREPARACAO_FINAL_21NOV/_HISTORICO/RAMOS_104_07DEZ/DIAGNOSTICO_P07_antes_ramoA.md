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
