# Pré-integração — relatório ATUALIZADO (17/11/2026, depois das aprovações finais do "Pegou!" e do "LOVE")

Escrito para: Mike. Complementa `traducao/PRE_INTEGRACAO_17NOV/RELATORIO_PRE_INTEGRACAO.md` (que continua intacto, com os
manifestos oficiais). **Nada foi integrado, nenhuma ISO definitiva foi gerada, nada oficial mudou** (verificador: OK; entrega
do Disco 1 md5 53eab298…; SAVEDATA do projeto inalterado nos 2 testes).

## 1. Etapa gráfica — ENCERRADA (salvo a confirmação formal das 9 provisórias, §3-C)

### "Pegou!" final (aprovado 17/11) — `traducao/PROPAGACAO_PEGOU_V12_17NOV/final/`

| | D1 | D2 | Total |
|---|---|---|---|
| texturas CUT_ORN no disco | 64 | 56 | 120 |
| com o "Pegou!" final (v12 + descendente do g 60 % + vertical ×1,077) | 63 | 56 (incl. 2 emblemas e o 118) | **119** |
| exceção: edição manual preservada | CUT_ORN47 | — | 1 |
| entradas no RES.DAT cobertas (global + cópias por cena) | 131 | 112 | 243 |
| vistos no PPSSPP (ISO temporária, apagada) | CUT_ORN01 | CUT_ORN153, CUT_ORN154 | 3 |
| conferidos **só na textura** | 62 | 54 | 116 |

* Mesmo gerador congelado (prova antes de gerar: as 3 amostras de 16/11 reproduzidas byte a byte; o mestre novo = só a
  transformação vertical aprovada). Camada da letra e contorno idênticos ao mestre nos 120.
* Posições = as aprovadas (rodada 1 + ajuste): 59 D1 em X 1 Y 75; **D1 23/28/29/57 em X 2 Y 79** (topo no topo do "Get!",
  correção mantida); 56 D2 em X 2 Y 78; nenhuma posição mudou.
* Emblemas: LUTAR/DEFENDER com 14 px (cut-ins + ícones 128 e 64×48). Cartão dos abraçados: **"LOVE" EN original** (ícone e ícone
  pequeno = texturas EN, 0 px; cut-in = "Pegou!" final sobre o ícone EN) — decisão definitiva registrada.
* **CUT_ORN47**: o "Pegou!" final alteraria 138 dos 138 px editados por você e cobriria +2.186 px da arte → **conflito: a sua
  edição fica** (oficial md5 39829e50…); candidata final só isolada (`final/candidatas/excecoes/CUT_ORN47/`).
* Validação por recurso (`final/candidatas/VALIDACAO_D{1,2}.tsv`): 120/120 aprovados — dimensões 128×128, ≤ 256 cores, fundo =
  base (só quantização), transparência preservada, **ciclo no formato do jogo (P8) 0 px em todos**. Notas: D1 23/28/29/57 — a
  última linha da sombra encosta na borda, como a do "Get!" JP; 3 com ruído de quantização igual ao da v4.
* Rejeitados (guardados só como registro): "Amor/AMOR"; "LOVE" girado para a inclinação JP; v4; rodada 1 da v12.

### Manifestos (cópias atualizadas nesta pasta; os oficiais de `PRE_INTEGRACAO_17NOV/` não mudaram)

| Arquivo | Conteúdo |
|---|---|
| `MANIFESTO_IMAGENS_ESCOLHIDAS.tsv` | **506** linhas = 503 oficiais com os 119 CUT_ORN no "Pegou!" final e os ícones ORN153/154 em 14 px; + ORN118 (ícone e ícone pequeno EN originais); + CUT_ORN47 (informativa: nenhuma troca). Nenhuma linha aponta para versão rejeitada (conferido) |
| `ENSAIO_CODIFICACAO_IMAGENS.tsv` | **505/505** codificadas no formato da textura JP e decodificadas: 0 px de diferença, 0 avisos |
| `DIVERGENCIAS_IMAGENS.tsv` | **10** abertas (eram 125): as 9 provisórias + a exceção CUT_ORN47 (registrada, sem decisão pendente) |
| `DIVERGENCIAS_RESOLVIDAS_17NOV.tsv` | as 116 resolvidas (114 + 2 emblemas), com o arquivo final e sha256 |
| `MATRIZ_TESTES.tsv` | linha do "Pegou!" atualizada (3 vistos no jogo; 116 só textura) |
| `scripts/verificar_pre_integracao.py` | verificador para este manifesto (imagens daqui; textos e motivos = os oficiais) → **OK** |

## 2. Estado conferido hoje (nada mudou desde o relatório de 17/11)

| Item | Estado no projeto oficial | Pronto para integrar? |
|---|---|---|
| D1 — 11 correções de texto | candidata de 13/11 (11 cenas diferem do oficial) | sim, falta a sua decisão (A1) |
| Patch dos Records (1301) | oficial sha256 e9319c24…; patch d6850aa5… pronto e testado | sim, falta autorização (A2) |
| D2 — 2.610 motivos | arquivo de proteção pronto (2.610/2.610 no ensaio); ainda não copiado para `humana/` | sim, falta autorização (A5) |
| D2 — traduções F11→F14 | 138 cenas candidatas diferem do oficial; importação das 2.567 ensaiada | falta o critério de aprovação (A6) |
| D2 — `_FAYA_0014A @32` | na F14 "Eu sou uma garota séria......" | falta a sua confirmação (A7) |
| D2 — fala @100 de `_DSAO_0003T` "Era só vir como Bajeena, ué." | sua preferência (14/11); só em `PROPOSTAS_TEXTO/` | decidida — entra no passo D2-5 |
| Fluxograma do D2 | `fluxograma.py` não lê o nó novo; `map_lote01.dat` (md5 6353fa57…) pronto | falta escolher o mecanismo (A8) |
| Imagens + `envpsp.dat` (HUD) + `FONTE.PGF` | manifesto atualizado; 505/505 codificam sem perda | falta autorizar a ferramenta de sobreposição (A3) |

## 3. O que ainda depende de você (só isto)

**A. A1 — as 11 correções de texto do Disco 1** (`traducao/RETOMADA_13NOV/CORRECOES_DISCO1.tsv`)
* 4 × "Initial start" → "Novo jogo" (nome real do botão); AKYO_0038T @140 "Tem." → "Não." (inverte o sentido); BKIR_0107A @328
  "pra se masturbar" → "autoindulgente" (自己満); FAYA_0035A @288 "esquisita" → "sinistra"; CKUR_0085G @12 "que tal?" → "onde já
  se viu?" (crítica irônica); AKYO_0160A @35 "o casalzinho" → "olha só vocês dois"; DSAO_0026T @431 "desejo oculto" → "verdade
  íntima" (本音); AKYO_0145A @750 "me lançou... um beijo" → "recebi da Kuroneko... um beijo" (passiva).
* Alternativas: **(1) todas** — o build tem de reproduzir a candidata de 13/11 byte a byte (md5 9158d9c2…), prova de que nada
  mais mudou; **(2) só parte** — nova candidata e novo teste das cenas; **(3) nenhuma** — o D1 continua como a entrega (com
  "Initial start" e os 7 erros de sentido). Recomendação: (1).

**B. A7 — `_FAYA_0014A @32`** (JP 「わたしは、真面目なんですから……」)
* (1) **"Eu sou uma garota séria......"** (está na F14) — Ayase afirma o próprio caráter (真面目 = séria/direita), que é o sentido
  do JP; (2) "Eu estou levando isto a sério......" — fala de atitude, não de caráter (erro de sentido registrado em 07/11).
  Recomendação: (1).

**C. A10 — confirmação formal das 9 provisórias** (feitas seguindo as suas orientações de 15/11 e cobertas pela aprovação geral
de 17/11, mas sem escolha explícita registrada): letreiros de missão D2 v5 (4), D1 v1 (4), acento do Á deslocado 2 px (3 px
guardado). (1) **confirmar** → etapa gráfica encerrada; (2) apontar a alternativa guardada de algum. Recomendação: (1).

**D. A6 — critério de "APROVADA" para importar as 2.567 traduções externas do D2**
* (1) **importar as 2.567 como estão na F14** (só chaves vazias, sem `--sobrescrever`), registrando que 982 unidades seguem sem
  revisão semântica humana (para revisão futura) → o D2 fica completo (18.496/18.496); (2) importar só as revisadas → o D2 sai
  com centenas de falas sem PT. Recomendação: (1).

**E. Autorizações técnicas** (nenhuma muda tradução; todas reversíveis e conferidas por hash)
* **A5** — copiar o arquivo de motivos para `traducao/disco2/humana/` (estratégia B) **antes** de qualquer passo do D2: protege as
  2.610 (a A perde todos). Recomendado: sim.
* **A2** — aplicar o patch dos Records ao `ferramentas/oreimo_script.py` oficial (muda o construtor) e atualizar as linhas de base
  dos testes que usam a regra antiga do 1301. Sem ele, os Records corrigidos (53 do D1 e os do D2) não entram. Recomendado: sim.
* **A3** — criar a ferramenta versionada de sobreposição pós-build (imagens do manifesto + `envpsp.dat` + `FONTE.PGF`), a
  generalização do `iso_teste_texturas.py` já usado nos testes; alternativa: mudar o construtor. Recomendado: a ferramenta.
* **A8** — Fluxograma: (1) **sobrepor o `map_lote01.dat`** pela mesma ferramenta (sem mudar ferramenta oficial) ou (2) fazer o
  `fluxograma.py` ler `fluxograma_extra.tsv`. Recomendado: (1).
* Espaço: apagar as 9 ISOs de teste antigas de `build/grafica` (13/11; 13 GB; reprodutíveis). Hoje há 16 GB livres — dá para
  construir, mas com folga pequena. Opcional.

## 4. Próxima etapa técnica segura (depois das respostas acima), sem gerar ISO definitiva

1. **C-0** backup (`traducao/`, `ferramentas/`, `testes/`) com sha256; `verificar_pre_integracao.py --completo`.
2. **Disco 1** (base = entrega intocada): patch dos Records (A2) + as correções escolhidas (A1) → build de **teste** em
   `build/iso_teste/` → comparação com a candidata de 13/11 (tem de ser idêntica se A1 = todas) → imagens/HUD/fonte por
   sobreposição (A3) → testes da matriz.
3. **Disco 2**: motivos primeiro (A5) → patch das 7 falas → importação (A6) → trocas da F13 + @100 + @32 (A7) → envpsp/Álbum →
   conferência com a F14 (só `_DSAO_0003T` e `map.dat` podem diferir) → build de **teste** → imagens e Fluxograma por sobreposição
   (A3/A8) → testes da matriz.
4. Só depois, com a sua aprovação das ISOs de teste: **A4** (entrega; a do D1 com outro nome, a de 01/11 nunca sobrescrita).
