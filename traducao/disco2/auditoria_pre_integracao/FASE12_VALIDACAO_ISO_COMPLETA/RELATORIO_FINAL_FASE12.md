# Fase 12: validação no PPSSPP da ISO completa de ensaio (relatório final)

Data: 09/11/2026. Validação **técnica** da ISO de ensaio da Fase 11 (2.567 importadas, as 43 da V4 e as 7 restauradas).
**Não é aprovação editorial** das 2.567 traduções. Nada foi aplicado ao projeto oficial.

## Respostas diretas

| Pergunta | Resposta |
|---|---|
| Records e ramos de réplica exercitados | **8 janelas de Record** e **2 janelas de réplica**, com 6 Records usados (20, 47, 49, 51, 54 e 55). São **16 casos**, todos OK, incluindo 2 de controle na ISO JP. Além disso, **19 dos 21 campos de índice** remapeados na Fase 11 foram confirmados por passagem no jogo; 1 foi percorrido sem que o ramo pudesse ser distinguido e 1 não foi alcançado (§2.3) |
| Quantas das 20 falas foram vistas completas | **20/20**, nas duas caixas (40 caixas), com locutor, quebras de linha e continuação da cena conferidos. **17** passaram direto na medição. **3** tinham o fim da linha no limite da tolerância e foram confirmadas por um recorte só da última palavra (§3). A @184 do `_GSEN_0009T` (a do "＝") também foi vista completa. A leitura humana do texto continua pendente (conteúdo reservado) |
| Linhas com escala | **3/3 cabem na tela**: nenhuma tinta passa de x = 425 e não há sobreposição entre linhas. A causa dos valores "> 484 u" foi identificada (§4). Nenhum texto foi alterado |
| Travamento, salto errado, texto cortado ou problema visual | **Nenhum salto errado e nenhum texto cortado.** Houve uma **parada aparente** no fim da rota Sena (`_GSEN_0028A` @288: tela branca e encerramento). O JP original faz a mesma pausa, de 130,6 s, e depois segue; a ISO de ensaio também segue, depois de 132,4 s (§5). Pontos visuais a observar, sem defeito: `_GSEN_0003A` @72 (bloco 76), com 1 px entre as duas linhas a 150%, e `_FAYA_0006G` @73, que termina em x = 424 (§4) |
| O que ficou pendente por falta de estado de jogo | 702@145 do `_GSEN_0013T` (o ramo da condicional @144 que vai a 156 depende da variável 12; nenhum estado testado o produz). O ramo tomado em 702@216 do `_GSEN_0009T` não é distinguível pelo oráculo. Fora do escopo, como antes: a #35 (`_GSEN_0027E` @15, variável 15) |
| A ISO está apta para a próxima etapa de revisão? | **Sim, tecnicamente**: os Records, as réplicas e os saltos testados funcionam, e as caixas novas e as linhas com escala aparecem completas e dentro da área segura. Ressalvas: a aprovação editorial e a leitura humana dos textos reservados ficam por conta da revisão. Os dois ramos não alcançados ficam registrados |

## 1. ISO usada e ambiente

* **ISO de ensaio, sem reconstrução:** `build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso`, com SHA-256
  `89d5c7fe5e9a1f8944926daab7f8020cf184f333daf5543937a18e24b654dcf4` (= o registrado na Fase 11) e 1.499.793.408 bytes.
* **Correspondência com o build** (`evidencias/f12_reconferencia_iso.txt`), feita com uma cópia do verificador da Fase 11:
  * OBJ = build em memória em 269/269 cenas;
  * oráculo de 702, 1400 e 1301 com 0 inconsistências;
  * em relação à ISO da Fase 10, mudam só RES.DAT e first.dat (130 cenas e o fluxograma).
* **ISOs de inspeção:** cada uma tem a pasta inteira de uma cena da ISO de ensaio (ou da JP original) no lugar do prólogo.
  * O OBJ foi conferido como idêntico ao da ISO de base em todas.
  * Todas foram apagadas depois do uso (`evidencias/registro_isos.tsv`).
  * As reconstruções deram sempre o mesmo SHA-256.
* **Perfil PPSSPP descartável:** `build/ppsspp_f12`, com o lançador `testes/inspecao_f12/rodar_ppsspp_f12.sh`.
  * O SAVEDATA descartável é **restaurado ao estado inicial antes de cada execução**, para nenhum Record vazar de um teste
    para o seguinte.
  * O SAVEDATA do projeto (`build/ppsspp`) não foi usado e ficou **INALTERADO em todas as execuções**.
  * Uma execução por vez.
* **Execuções:** 30 no total, 27 na ISO de ensaio e 3 na JP original (`evidencias/trilhas/`). Os jogos foram jogados de verdade:
  ○, □ e ←/→ só com o ícone na tela, e nada escrito na memória.
* **As trocas de cena são as do próprio jogo**, nas cadeias `0000A → 0001T → 0002A → 0003A`, `0008A → 0009T → 0010A`,
  `0011A → 0012A → 0013T`, `0024A → 0025A → 0028A` e `0018B → 0019A`.

### Método de conferência das caixas (conteúdo reservado)

As 20 falas e as 3 linhas com escala são **conteúdo reservado para revisão humana**. Por isso não li os textos. A conferência
foi métrica: a tinta do texto em cada captura foi comparada com a geometria prevista pela tabela de avanço de glifos do
construtor (`scripts/medir_caixa.py`).
* **Linhas presentes:** a tinta aparece nas linhas esperadas e em nenhuma a mais.
* **Fim de cada linha:** tolerância de ±2,5 px, com correção pelo último glifo; o modelo foi calibrado em ~750 linhas da Fase 10.
* **Espaços entre palavras:** cada espaço previsto tem de cair num trecho sem tinta.
* **Área segura:** nenhuma tinta além de x = 425.

Validação do medidor nas capturas da Fase 10:
* uma letra a menos no texto esperado é detectada em **98,5%** dos casos;
* com o texto certo, 89,7% das caixas passam, e as falhas restantes são capturas ruins (texto ainda sendo digitado).

Vi apenas três tipos de imagem:
* as **placas do nome** (`capturas/painel_placas.png`);
* o **ícone de Record**;
* **recortes mínimos** do fim de linha, nos 3 casos no limite da tolerância.

As capturas inteiras estão em `capturas/` para a sua leitura.

## 2. Records e réplicas (`RESULTADOS_RECORDS_REPLICAS.tsv`)

### 2.1 `_CKUR_0018B`: janela 1301@78, contagem 4 → 5 (prioridade)

| Caso | Observado na ISO de ensaio | JP original (controle) |
|---|---|---|
| Disponibilidade | ícone de escolha nas **5 falas** da janela (79–83), inclusive a @83, que só existe com a contagem 5 | ícone nas 4 falas (78–81) |
| Sem escolha | 83 → 702@84 → 116 → 703 → `_CKUR_0019A` | 81 → 702@82 → 114 → 703 → `_CKUR_0019A` |
| Escolha na **última** fala (@83 / JP @81) | aceita; o jogo vai para **@85** (destino remapeado) | aceita; vai para @83 |
| Escolha na 1ª fala (@79) | as falas 80–83 continuam (ícone em estado "usado") e o salto para @85 vem no fim da janela | — |

A janela da ISO de ensaio cobre as mesmas 4 falas do JP, uma delas agora em 2 caixas (@80/@81), e o salto e a saída
correspondem aos do JP. Com o construtor oficial (contagem 4), a 5ª fala ficaria fora da janela. É o defeito previsto na
Fase 11, que o construtor experimental corrige.

Na 1ª execução (A), a captura da @79 saiu antes de o ícone aparecer; nas outras três execuções ele aparece. Uma regra
confirmada no `_GSEN_0011A`: **a contagem do 1301 conta falas**, não blocos. A janela de 7 tem as falas 173, 174, 175, 180,
181, 190 e 191, e os blocos 1000/1003 entre elas não entram. É a mesma regra que o construtor usa ao recontar.

### 2.2 Outras cenas com Record ou réplica remapeados

| Cena | Caso | Resultado |
|---|---|---|
| `_GSEN_0003A` | cadeia real desde `_GSEN_0000A`, com o Record 47 (obtido em `0000A`@86); escolha na última fala da janela (@67) | 67 → **69** … 94 → 702@95 → 112 → 116. OK |
| `_GSEN_0003A` | jogo novo, sem o Record | sem ícone em 66/67; 67 → 702@68 → **96** … 111 → 116. OK |
| `_GSEN_0009T` | réplica □ no 1400@162 (fala 164) | 164 → **167** (+14 → 165) … 174 → 702@175 → 215 → `_GSEN_0010A`, sem passar por 185–187. OK |
| `_GSEN_0009T` | sem réplica (cadeia real `0008A → 0009T`) | 164 → **180** (+18 → 176) … 185 186 187 … 214 → `_GSEN_0010A`. OK |
| `_GSEN_0013T` | réplica □ no 1400@115 (cadeia real `0011A → 0012A → 0013T`) | 117 → 120 … 127 128 … 131 → 702@132 → **143**. OK |
| `_GSEN_0013T` | sem réplica | 117 → **135** (+18 → 133) … 143 → condicional @144 → 702@146 → 147 → `_GSEN_0014G`. OK |
| `_GSEN_0011A` | Record 49 (obtido na própria cena @144) | 191 → 198 (ramo) … 279 280 … 282 → 702@283 → **318**; sem o Record: 191 → 702@192 → **284**. OK |
| `_GSEN_0019A` | Record 51 (obtido na própria cena @22) | 41 → 56 (ramo) … 110 111 … 122 → 702@123 → 199; sem o Record: 44 → 702@45 → **134**. OK |
| `_GSEN_0025A` | cadeia real `0024A → 0025A`: Record 54 na janela @57 e Record 55 na janela @188 | 58 → 96 … → 702@160 → 186; 189 → 194 … 200 201 … 239 → 702@240 → **256**. Sem o Record 55: 192 → 702@193 → **241** … → `_GSEN_0027E`. OK |
| `_CKUR_0000A` | janela 1301@179 (Record 14), sem escolha | ícone em 180–182; 182 → 702@183 → 189 … 195 196. OK |

### 2.3 Os 21 campos de índice remapeados na Fase 11 (linhas C01–C21)

* **19 confirmados** por passagem observada: a última fala antes do salto seguida da primeira fala depois do destino, ou a
  troca de cena certa.
* **C10** (`_GSEN_0009T` 702@216 → 218): percorrido sem erro, mas o bloco pulado (217) é do tipo 0 e não tem efeito na tela.
  O ramo tomado não é distinguível pelo oráculo.
* **C15** (`_GSEN_0013T` 702@145 → 156): **não exercitado**. A condicional @144 (variável 12) levou sempre ao outro ramo
  (702@146 → `_GSEN_0014G`), que foi confirmado (C16). Alcançar o C15 exige gameplay com outro estado da variável.

## 3. As 20 caixas de continuação (`RESULTADOS_20_CAIXAS.tsv`)

* **Caixas vistas:** **20/20 falas**, com as 2 caixas cada (40 caixas), alcançadas por cenas isoladas, cadeias reais, Records
  (47, 49, 51, 55) e réplica (`_GSEN_0013T` @127).
* **Começo e fim, sem perda de caracteres:**
  * 17 passam na medição sem ressalva;
  * em 3, o fim de uma linha ficou fora da tolerância (−2,7, −3,2 e −5,8 px), com todos os espaços alinhados. Um recorte só
    das últimas palavras mostrou a palavra prevista inteira: `_FAYA_0027A` @52, `_GSEN_0015A` @11 e `_GSEN_0009T` @183. A causa
    é a tinta do glifo final; no último caso, o avanço tabelado do "L" maiúsculo é maior que a tinta;
  * as linhas que têm código ｛N：｝ (`_GSEN_0011A` @280, `_GSEN_0012A` @94) ficaram dentro da faixa prevista para escala.
* **Quebras de linha:** o número de linhas de cada caixa é o previsto pelo construtor, e todos os espaços caem nos lugares
  previstos (490/490 nas 20 falas).
* **Locutor:**
  * as placas das duas caixas da mesma fala são idênticas;
  * o nome na placa (Sena, Kyousuke, Makabe, "Mulher B") é o locutor do OBJ, e a narração aparece sem placa
    (`capturas/painel_placas.png`).
* **Continuação:** depois da 2ª caixa, a cena segue para a fala seguinte certa em todas as 20.
* **Conversa a Dois** (`_GSEN_0009T`, `_GSEN_0013T`): não há captura estável (fundo animado). Valeu o quadro do momento em que
  a caixa está inteira; para isso foram feitas 3 execuções em modo automático da `_GSEN_0009T`.
* **`_GSEN_0009T` @184** (a do aviso da auditoria): a caixa completa aparece aos 5 s. A 2ª linha bate com o modelo
  (−0,4 px), então o "＝" (U+FF1D, 18 u ≈ 13 px) está desenhado; sem ele, o fim da linha cairia uns 13 px antes.

## 4. As três linhas com escala (`RESULTADOS_ESCALA.tsv`)

| Linha | Fim medido | Área segura (x ≤ 425) | Sobreposição |
|---|---|---|---|
| `_FAYA_0006G` @73 (Kyousuke, 1 linha, 140%) | x = **424** (com o 」) | sim, 1–2 px antes da 1ª estrela (x ≈ 426) | não (faixa 213–232) |
| `_GSEN_0003A` @52 (Sena, 3 linhas, 125% na 1ª) | 404 / 397 / 352 | sim | não (4 px entre linhas) |
| `_GSEN_0003A` @72 (Kyousuke, 2 linhas a 150%) | 416 / 354 | sim | não, mas há **1 px** entre as linhas (alturas 21 e 20 px) |

**Causa dos valores "> 484 u":** o construtor mede a escala de dois jeitos, e nenhum é o do jogo.
* **Na quebra de linha:** usa a forma "por palavra", em que cada palavra leva o próprio comando e o espaço entre palavras fica
  sem escala. Com escala acima de 100%, isso **subestima** a largura.
* **Na conferência da Fase 11:** mediu a forma reagrupada, como está no OBJ, com o espaço também escalado. Isso
  **superestima** a largura (496/485/487 u).
* **No jogo:** a largura real fica entre as duas formas. No `_FAYA_0006G` @73, a previsão é de 422 a 431 px, e o medido é 424.

As 3 linhas cabem. **Nenhum texto foi alterado**. Se quiser margem, a correção certa é ajustar o modelo do construtor, não
o texto. A folga de 1 px do @72 vale uma olhada humana: o JP não foi capturado nesse ponto para comparar.

## 5. Parada observada no fim da rota Sena

Na cadeia `0024A → 0025A` com os Records 54 e 55, o ramo do Record 55 termina assim:
* condicional @326 → 702@327 → 353 → 703@360 → **`_GSEN_0028A`**, sem as falas 340/341: é o C21 confirmado;
* a `_GSEN_0028A` vai até a fala @288; depois vêm o 1300@289, o fade branco e os vídeos de encerramento (706@309/312).

O que aconteceu em cada ISO:
* **Ensaio, limite de 120 s:** o oráculo ficou parado na @288 com a tela branca, e a execução parou por limite (P01).
* **Ensaio, limite de 400 s:** a tela branca dura **132,4 s**, e depois o jogo segue (P02).
* **JP original, mesmo caminho, limite de 400 s:** a mesma tela branca dura **130,6 s**, e depois o jogo segue (P03).
* **Os blocos da `_GSEN_0028A` são idênticos aos do JP**, exceto o título da cena.

Conclusão: é a pausa normal de fim de rota, com a mesma duração no JP (diferença de ~2 s, dentro da variação do roteiro), não um travamento.
No modo headless os vídeos de encerramento não puderam ser vistos; som, vídeo e sincronia continuam sendo conferência manual sua.

## 6. Avisos e falhas (`AVISOS_E_FALHAS.tsv`)

* **19 avisos `REFORMULAR?`: editoriais.** A fala ocupa uma linha além de uma caixa (quebra gulosa = 4 linhas) e o construtor
  a divide em 2 caixas sem cortar nada. O aviso só aponta a possibilidade de uma reformulação fiel que caiba numa caixa. Todas
  as 19 foram vistas completas no jogo (§3); **nenhuma é problema técnico**.
* **A 20ª caixa nova** (`_GSEN_0019A` @110) não tem aviso porque o PT tem um **¶ manual**: a divisão foi escolha da tradução, e
  o importador não calcula `REFORMULAR?` quando há ¶.
* **`teste_auditoria_d2`, rodado numa cópia descartável da raiz da Fase 11** (`evidencias/auditoria_d2/`):
  * **as 3 falhas preexistentes** são "ocorrências técnicas idênticas", "COBERTURA" e "modo trabalho";
  * **a causa é uma só, "a unidade já tem PT no arquivo de cena (não deveria: ainda não integrada)":** a linha de base é de
    07/11, anterior à integração. Isso dá 207 + 2.610 = 2.817 ocorrências (43 da V4 + 2.567 importadas); nenhuma outra
    diferença aparece;
  * **a falha nova, `_GSEN_0009T` @184, tem a mesma causa:** a unidade agora tem PT. O "=" de fato some (não há mais a
    ocorrência de glifo fora da fonte; o texto usa "＝", como o JP), e o estado continua CORRECAO_PENDENTE;
  * **classificação:** linha de base desatualizada, mais uma divergência editorial pendente (a sua decisão de 07/11);
    **nenhum problema estrutural**;
  * **nenhuma linha de base foi alterada** e nenhuma decisão foi marcada como aprovada.

## 7. Integridade

* **Hashes protegidos** (`hashes/`): 9.218 arquivos, que são os da Fase 11 mais a pasta da Fase 11, a raiz isolada
  (cenas, ferramentas, planilhas) e a ISO de ensaio. Resultado antes × depois em `hashes/conferencia.txt`.
* **Nada oficial foi alterado.** Ficaram intactos:
  * as cenas, o construtor, os consolidados, as planilhas e o `pendentes.tsv`;
  * as ISOs (V4 `30f39ef4…`, entrega do Disco 1, Fase 10, Fase 11);
  * o SAVEDATA do projeto.
* **Não foram feitos:** `exportar`, `--sobrescrever`, a migração dos motivos de reserva, nenhuma das 302 propostas, nenhum
  estado APROVADA e nenhuma mudança no construtor oficial.
* **Gravado fora desta pasta:**
  * `testes/inspecao_f12/`: lançador, roteiro, planos e execuções;
  * `build/ppsspp_f12/`: perfil descartável;
  * ISOs temporárias de inspeção, já apagadas;
  * uma cópia descartável da raiz no scratchpad, para o teste da auditoria.

## 8. Entregáveis

| Arquivo | Conteúdo |
|---|---|
| `RESULTADOS_RECORDS_REPLICAS.tsv` | 16 casos de Record/réplica (R01–R15, J01–J02), 21 campos remapeados (C01–C21) e a pausa de fim de rota (P01–P03) |
| `RESULTADOS_20_CAIXAS.tsv` | as 20 falas e a @184: execução, caixas vistas, linhas, desvio, espaços, área segura, locutor, continuação e capturas |
| `RESULTADOS_ESCALA.tsv` | as 3 linhas com escala: fim medido × previsto nos dois modelos, faixas verticais, folga e área segura |
| `AVISOS_E_FALHAS.tsv` | 19 avisos `REFORMULAR?`, a 20ª caixa (¶ manual) e as 4 falhas do `teste_auditoria_d2`, com diagnóstico |
| `capturas/` | capturas por fala (`<cena>_<idx>/`, com `_folha.png`), escala, Records (antes/cursor/depois de cada escolha), `painel_placas.png` e `desempate/` |
| `evidencias/` | reconferência da ISO, alvos, execuções analisadas, trilhas sem texto, registro das ISOs de inspeção, logs dos planos e diagnóstico da auditoria |
| `scripts/` | medidor, analisador, gerador das tabelas, casos e `ppsspp/` (lançador, roteiro, planos) |
