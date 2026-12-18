# Mecanismos de omissão/perda de dados — auditoria e correção (17/11/2026)

Escrito para: Mike. Autorização: corrigir os mecanismos, inclusive construtores. Processo seguido para cada um: backup com hash
(`build/backup_correcoes_mecanismos_17nov/`, conferido) → função responsável identificada → correção numa cópia isolada → teste em
raízes descartáveis (antigo × novo) → comparação → incorporação ao oficial, com a versão anterior em `versoes_anteriores/` e o
diff em `diffs/` (reversível: basta copiar de volta). Nenhuma tradução, chave, reserva ou motivo foi apagado.

## Mecanismos encontrados e o que causavam

| # | Onde | Mecanismo | Efeito real |
|---|---|---|---|
| M1 | `humana_disco2.py` › `linha()` | `pt = ""` para toda unidade reservada | toda planilha/índice mostrava as reservas como vazias, mesmo traduzidas; com `revisao CENA --tirar-da-cena` a tradução saía da cena e **não** ia para a planilha (ensaio: **71 de 71** traduções de `_BKIR_0026A` perdidas). O `preparar_importacao_d2.py` já contornava isso com `reserv={}` — o bug foi contornado, não corrigido |
| M2 | `_gravar_reservadas()` | gravava sempre as 9 colunas fixas | qualquer outra coluna (ex.: `motivo`) sumia sem aviso (ensaio: 2.610 → 0) |
| M3 | `enriquecer_reservadas()` (`reservadas`, `integrar`) | recalculava e **sobrescrevia** EN/ES/contexto | 47 EN, 5 ES e 2.544 contextos reescritos a cada execução |
| M4 | `integrar` | "motivo fica só no lote" | o motivo de toda reserva nova se perdia |
| M5 | `_reservadas()` | motivo só da coluna ou de `pendentes.tsv` | depois da importação, `exportar` esvazia `pendentes.tsv` → os 2.610 motivos ficariam irrecuperáveis |
| M6 | importação (`_conferir`) | nenhuma conferência de trecho cortado | causa das **7 falas truncadas** do D2: uma tabela de aprovação mostrava só o trecho alterado com "..." e esse trecho foi integrado como fala inteira |
| M7 | `oreimo_script.py` (construtor) | o bloco 1301 (janela de Record) só tinha a 1ª opção remapeada | Records com destino/contagem errados quando havia caixas de continuação (BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A no D1; os do D2) |
| M8 | `fluxograma.py` | só lia cenas e `envpsp` | o rótulo 「彼方のマンション。」 (D2) ficava em JP sem fonte possível de tradução |
| M9 | `construir.py` | sem PT → JP, só contado | uma fala esquecida podia passar despercebida no build (só o número aparecia) |
| — | importador (por desenho) | só importa linhas `APROVADA` | na Fase 11 o importador oficial importaria **0** das 2.567 (nenhuma aprovação humana registrada). Não é bug: a integração vai marcar a SUA autorização de 17/11 em cada linha ("importação autorizada — não é revisão editorial"), mantendo identificadas as 982 sem revisão semântica |

**Não encontrei** filtro de conteúdo no construtor nem no alinhador: nenhuma fala é omitida por classificação de conteúdo. As
"reservas" eram um mecanismo de fluxo de trabalho (quem traduz cada unidade); as 2.610 estão traduzidas na F14.

## Correções (incorporadas ao oficial)

* **`ferramentas/humana_disco2.py`**: M1 — o PT recebido é mantido (a reserva continua no estado e na observação; PT de lote do
  Claude não entra em unidade reservada); M2 — grava o cabeçalho que o arquivo já tem e aborta se uma chave ou célula se perderia;
  M3 — só completa campos vazios, e **não regrava o arquivo** se não há nada a completar; M4 — o motivo de reserva nova vai para o
  arquivo de motivos (só acréscimo); M5 — lê os motivos de `humana/motivos_reservas_2610.tsv`; **guarda de integridade** antes/
  depois de `exportar`, `revisao`, `reservadas`, `integrar` e `importar` (chaves de reservadas = chaves de motivos, nenhum motivo
  vazio, nenhum motivo alterado ou perdido; senão aborta sem gravar); M6 — recusa PT que pareça trecho cortado.
* **`ferramentas/oreimo_script.py`**: M7 — o patch dos Records (Fase 9, usado nas candidatas D1 de 13/11 e F11–F14), agora oficial.
* **`ferramentas/fluxograma.py`**: M8 — lê também `traducao/discoN/sistema/fluxograma_extra.tsv`, se existir.
* **`ferramentas/construir.py`**: M9 — o relatório registra QUAIS unidades caíram para JP (`fallback_jp_idx`).
* **`testes/verificar_recursos_finais.py`**: a verificação C1 confere TODAS as opções do 1301 (antes acusava erro falso no construtor
  corrigido).
* **`traducao/disco2/humana/motivos_reservas_2610.tsv`**: instalado (estratégia B aprovada); sha256 = o preparado (51cd63de…);
  `reservadas.tsv` intacto (63110047…).

## Testes que comprovam (raízes descartáveis; oficiais conferidos por sha256: intactos)

| teste | ferramenta antiga | ferramenta nova |
|---|---|---|
| T1 `reservadas` | 2.596 células reescritas | arquivo **byte a byte igual** |
| T2 `reservadas` com coluna `motivo` | coluna apagada (0/2.610) | **2.610/2.610** preservados |
| T3 `revisao --tirar-da-cena` (71 reservas traduzidas) | **71 perdidas** | **0** |
| T4 `exportar` + `revisao --todas` + `validar todas` | cenas/motivos intactos | idem + guarda OK |
| T5 importação das 2.567 (com a autorização) sobre as cenas oficiais | — | **0 erros**; 2.555 = F14; as 12 restantes = as trocas editoriais da F13 (passo seguinte) |
| T6 as 7 truncadas conhecidas | aceitas | **7/7 recusadas**; as 7 completas aceitas; 0 falsos positivos em 18.986 unidades da F14 |
| T7 `integrar` com reserva nova | motivo perdido | motivo gravado |
| `teste_humana_disco2` | 27/29 | 27/29 (as mesmas 2 falhas preexistentes, documentadas desde a F10) |
| `teste_auditoria_d2` | 3 falhas preexistentes | as mesmas 3 |
| `teste_roundtrip_disco1` / `teste_quebra` | — | **35/35** / **73.916/73.916** |
| C1 na candidata D1 | **erro falso** (BKIR_0107A 1301) | **OK** (16/17; falta só M1 = linha de base da entrega, que muda com as 11 correções aprovadas) |
| Fluxograma D2 (cópia com cenas F14) | — | com o arquivo extra = `map_lote01.dat` (md5 6353fa57…); sem ele = F14 byte a byte |

## O que continua exigindo revisão específica (não é erro técnico — mantido como está)

* **22 itens**: 13 títulos do Álbum e 9 balões de réplica reservados por critério de conteúdo (D2) — continuam em JP e listados.
* **982 unidades do D2 sem revisão semântica humana** (entram pela importação autorizada; continuam marcadas como tal) — entre elas
  665 com conteúdo sugestivo envolvendo personagens menores, que tiveram só verificação objetiva; no D1 são 929 nessa situação.
