# P02 (altura USAR × SET) e P03 (ESCOLHA × ESCOLHER) — DIAGNÓSTICO (06/12/2026, etapa D)

Estado: **P02 medido — sem diferença de altura no D2** (diferença existe só no D1 entregue, que é aprovado e intocado).
**P03 — análise feita; recomendação textual registrada; candidatas gráficas ESCOLHA e ESCOLHER preparadas (06/12, complemento
item 2) em `../P03_P02_lettering_os_icon/`** (ver §3.4). Nada formalizado.

## 1. Recurso
- `image_main/os_icon.gim` (RES.DAT), 64×240, P8 + paleta RGBA8888; 6 células de 40 linhas: 0–1 SELECT/ESCOLHA (laranja, direcional),
  2–3 SET?/USAR? (verde, botão □), 4 SET!!/USOU!! pequeno, 5 SET!!/USOU!! grande. JP D2 = EN D2 (idênticos).
- No jogo (D2 de teste 22NOV_ap, sessão `testes/visuais/etapaD_06dez/s12_…`, software 1×): janela de Record aberta → ícone ESCOLHA
  nos cantos superiores (`capturas/p214_a.png`, `p946_a.png`); direcional → faixa com o nome do Record + USAR? (`r215_left2_a.png`,
  `r945_usar_a.png`); □ → USOU!! alternando quadros pequeno/grande (`r215_usou0*_a.png`, `r945_usou*_a.png`).

## 2. P02 — medidas em px nativos (linhas da célula; texto = branco opaco)
| recurso | altura do texto | linhas | traço | placa (linhas / largura) |
|---|---|---|---|---|
| SET? JP D2 | **7** | 30–36 | 1 px | 29–37 (9) / x 8–29 (22) |
| USAR? PT D2 (ISO 22NOV_ap) | **7** | 30–36 | 1 px | 29–37 (9) / x 7–32 (26) |
| SET? JP D1 | 7 | 30–36 | 1 px | 29–37 |
| USAR? PT D1 entregue | **6** | 31–36 | 1 px | 29–37 |
| SELECT JP D2 | 6 | 31–36 | 1 px | 30–37 (8) / x 4–30 |
| ESCOLHA PT D2 | 6 | 31–36 | 1 px | 30–37 (8) / x 1–35 |

- **No D2 o USAR? tem a mesma altura, linha de base (36), traço e placa do SET?**; difere só na largura (5 letras × 4 px).
  O "SET" do original usa letras de 4–5 px de largura; USAR usa 4 px — peso visual equivalente (66 px de núcleo branco contra 34 no
  SET?, por ter mais letras; o JP tem sombreado/antisserrilhado interno nas letras, o PT tem letras chapadas).
- **No D1 entregue o USAR? é 1 px mais baixo (6 px) que o SET? (7 px).** O D1 está aprovado e intocado: só registro (ocorrência
  `AG-D1-os_icon-USAR-6px`). Se a percepção do Mike veio do D1, a diferença é real ali.
- Mapa ASCII das linhas 28–38 (JP × PT) reproduzível com o comando do §5.

## 3. P03 — SELECT: ESCOLHA ou ESCOLHER
### 3.1 Função (vista no jogo)
O ícone aparece quando há uma janela de Record aberta: indica que o jogador **pode escolher** um Record com o direcional (o
direcional do ícone é animado ← →). Não é o botão físico SELECT. É um rótulo-instrução de controle, do mesmo tipo dos rótulos de
botão do rodapé ("◯ Confirmar  ✕ Voltar  □ Ordenar"), e forma série com o ícone seguinte (USAR? = infinitivo).
### 3.2 Original
- JP e EN usam a palavra inglesa "SELECT" (gráfico idêntico nos dois). Não há texto japonês no ícone. A instrução falada da Kuronyan no
  tutorial do D2 (`_AKYO_0000A`, linha 215 do arquivo de cena) é 「方向キー左右で選択、□ボタンでセットするのよ」 — os dois verbos do
  tutorial são exatamente os dos ícones: **選択 = SELECT** e **セット = SET**. PT atual da fala: "Escolha com o direcional para a
  esquerda e para a direita, e confirme com o botão □." (imperativo, por ser fala dirigida ao jogador; "セット" virou "confirme" — o
  ícone correspondente é "USAR?"; registrar a diferença terminológica fala × ícone para a revisão textual).
### 3.3 Avaliação
- "ESCOLHA" pode ser lido como imperativo ("escolha!") ou como substantivo ("a escolha"); a leitura como substantivo é ambígua num rótulo.
- "ESCOLHER" é infinitivo, a forma usada em todos os rótulos de comando da interface traduzida (Confirmar, Voltar, Ordenar, Salvar,
  Carregar) e no par seguinte (USAR?). **Recomendação: ESCOLHER** (coerência terminológica com os rótulos de comando).
- O GLOSSARIO registra "SELECT → ESCOLHA" como termo herdado do D1 (linha 288). Mudar no D2 cria divergência com o D1 aprovado —
  **decisão do Mike** (opções: A = manter ESCOLHA nos dois discos; B = ESCOLHER só no D2; C = ESCOLHER nos dois, com reabertura
  autorizada do D1).
### 3.4 Viabilidade gráfica (sem candidata ainda)
- ESCOLHER = 8 letras de 4 px + 7 espaços = 39 px + 2 px de placa = **41 px** (x 0–40), contra 35 px do ESCOLHA. A célula tem 64 px
  de largura e o USOU grande já ocupa x 0–40, mas a placa ficaria 2 px à direita do centro do círculo (centro do JP ≈ x 17–18).
- Falta um "R" de 6 linhas na família (o R existente é do USAR?, com 7 linhas). **Atualização 06/12:** R de 6 linhas desenhado
  na candidata `../P03_P02_lettering_os_icon/candidatas/d{1,2}_os_icon_CANDIDATA_lettering_ESCOLHER_USAR.png` (miolo x 1–37, placa
  x 0–38, ~1 px à direita do centro do SELECT). Continua dependente da decisão do §3.3.

## 4. Ocorrências compartilhadas
- `os_icon` existe só em `image_main/` (RES.DAT) em cada disco. **Correção (06/12):** as células 0/1 e 2/3 NÃO são cópias — o
  círculo difere (quadros da animação do direcional/botão); a faixa do texto é a mesma nas duas.

## 5. Reprodução
`build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/folha_texturas.py SAIDA.png 6 <dir_texturas> image_main__os_icon.gim.png d2jp d2pt d1pt --recorte 0,0,64,160`
(texturas extraídas com `scripts/extrair_texturas.py` a partir do RES.DAT JP e do RES.DAT da ISO 22NOV_ap).
