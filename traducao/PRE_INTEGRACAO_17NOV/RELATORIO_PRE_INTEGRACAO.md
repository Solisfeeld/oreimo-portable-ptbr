# Relatório de pré-integração — Discos 1 e 2 (17/11/2026)

Escrito para: Mike. Consolidação, conferência e plano; **nada foi integrado, nenhuma ISO foi gerada, nada oficial mudou**.
Todo o trabalho está nesta pasta (`traducao/PRE_INTEGRACAO_17NOV/`) e nas cópias descartáveis em `build/pre_integracao_17nov/`.

Integridade conferida: os **21.740 arquivos protegidos** de 13/11 (ISOs JP/EN, entrega do D1, cenas, sistema, `humana/`,
candidatas F10–F14, candidata do D1, ferramentas, SAVEDATA) estão **idênticos** (`integridade/conferencia_vs_13nov.txt`);
`scripts/verificar_pre_integracao.py` → OK.

## 1. Estado do Disco 1

| Item | Estado |
|---|---|
| Tradução | **concluída**: 18.522/18.522 unidades com JP têm PT (ST ok); 0 strings de interface sem PT |
| Revisão semântica | 17.923 com leitura JP×PT registrada; 929 (conteúdo sugestivo com menor) só verificação objetiva |
| Integrado oficialmente | a entrega de 01/11 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…) — intocada |
| Candidata textual | `build/d1retomada/raiz/…/D1_candidata_retomada.iso` (md5 9158d9c2…): **11 correções de texto + 4 Records** (patch do 1301 no `oreimo_script.py`). Difere do oficial em 11 cenas e 1 ferramenta |
| Candidatas gráficas | ver §3 (balões, carimbos, cut-ins, minijogo, menu, fonte…) — escolhidas, **não integradas** |

## 2. Estado do Disco 2

| Item | Estado |
|---|---|
| Tradução | **concluída na candidata F14**: 18.496/18.496 unidades com JP têm PT; envpsp 0 sem PT; Álbum 58/71 (13 reservados); balões 82/91 (9 reservados); Fluxograma 117/117 com o lote 01 |
| Projeto oficial | ainda **sem** as Fases 7–14: faltam 2.560 unidades e 232 títulos — é integração, não tradução |
| Revisão | 1.628 unidades reexaminadas JP×PT na F13; 2.290 das externas só com veredito de IA (sem justificativa individual); **982 sem revisão semântica** (665 sugestivo com menor + 260 reservadas + 43 V4 + 14); aprovação humana registrada: 0 |
| Reservas | **2.610** unidades reservadas (traduzidas externamente), motivos só em `pendentes.tsv/observacoes` — proteção preparada (§6) |

**Por que as contagens antigas diferem:** STATUS (06/11) "16.376/18.986" e F14 "16.419/18.986" contam todas as 18.986
unidades (inclusive as sem texto JP) e momentos diferentes; aqui conto só as 18.496 com texto japonês (a base que o jogo exibe).
"Sem revisão semântica" ≠ "sem tradução": as 982 estão traduzidas.

## 3. Manifesto das imagens escolhidas — `MANIFESTO_IMAGENS_ESCOLHIDAS.tsv` (503 linhas)

Colunas: disco, recurso, grupo, original JP, candidata, caminho completo, md5, sha256, aprovação visual, PPSSPP, destino, obs.
Versão pelo **registro**, não pelo maior número (bd_tmenu v3 e não v4; "Pegou!" v12 e não v13; contador `bd_blno_v4` — o
`_v5` é a v19 recusada; CG312A v10; menu principal v6; os_icon v6; HUD D1 v16/v14, D2 v5/v2; Extras D2 v5; bd_pmenu v3).
As cópias congeladas (tmenu, pmenu, Pegou) conferem por MD5SUMS.

| Conferência | Resultado |
|---|---|
| Recursos gráficos tratados (disco × recurso) | **503** (323 balões, 117 cut-ins, 14 carimbos, 23 minijogo, 7 cartões, 6 emblema, 4 menu/Extras, 9 outros) |
| Com escolha explícita registrada | 21 |
| Com a aprovação geral de 17/11 ("todas as pendências visuais resolvidas e aprovadas") | 359 |
| **Desenho escolhido mas arquivo não existe na versão escolhida** | **114 cut-ins "Pegou!"**: a v12 só existe nas 3 amostras (D1 05/10, D2 113); os outros estão na v4 — e 2 emblemas com o "Pegou!" v4 |
| Candidatas provisórias sem escolha explícita | 9: letreiros de missão D2 v5 (4) e D1 v1 (4), acento do Á (2 px) |
| Permanecem em JP intencionalmente | D2: 23 (12 ícones de Record, CG301A/306A não usados, 9 balões reservados); D1: ícones ORN01–64; logotipo do minijogo, marca-d'água e cartões '???' |
| Vistas no jogo | 23 recursos (+13 balões por amostragem); 6 por simulação (HUD do D1 no minijogo do D2) |
| Sem teste real no PPSSPP | 474 (balões/cut-ins/carimbos em imagem; 21 inacessíveis aos roteiros) |
| Ensaio de integração (codificar na textura JP e decodificar) | **502/502 OK, 0 px de diferença, 0 avisos de quantização** (`ENSAIO_CODIFICACAO_IMAGENS.tsv`) |
| Esquecidas / sem decisão | nenhuma imagem com texto ficou sem tratamento; as decisões abertas estão em `DIVERGENCIAS_IMAGENS.tsv` (125 linhas: 114 + 2 do Pegou, 9 provisórias) |

Patches binários que acompanham as imagens: `PATCHES_BINARIOS.tsv` (`envpsp.dat` do HUD nos dois discos, `FONTE.PGF`, `map.dat`).

## 4. Manifesto das traduções textuais — `MANIFESTO_TEXTO.tsv` (31 componentes, todos com sha256)

* D1: entrega (base); 11 cenas corrigidas; 4 Records (efeito do patch); patch do construtor; ISO candidata de referência.
* D2: arquivo de motivos (proteção); importação das 2.567 (F11); proteção das 43 + 7; 7 falas restauradas (F10); 30 trocas
  editoriais + 3 do envpsp (F13); cenas candidatas F13/F14; `album.tsv` e `envpsp.tsv` (F14); **fala @100 de `_DSAO_0003T`
  "Era só vir como Bajeena, ué."** (sua preferência de 14/11 — **não está na F14**, acompanha o balão DSAO_0003TB do manifesto);
  `_FAYA_0014A @32` (na F14, aguarda sua confirmação); nó do Fluxograma (17/11); ISO F14 de referência.

## 5. Correções técnicas ainda não incorporadas ao oficial

1. Patch dos Records (bloco 1301, todas as opções, contagem em falas) — `oreimo_script.py` sha256 d6850aa5…, o mesmo nos dois discos.
2. Patch das 7 falas restauradas (D2).
3. `envpsp.dat`: largura das vidas 16→24 e x do contador azul 422→423 (D1 e D2).
4. `FONTE.PGF`: acento do Á.
5. Fluxograma do D2: `fluxograma.py` não lê o nó novo (precisa ler `fluxograma_extra.tsv` ou sobrepor o `map.dat`).
6. Mecanismo de imagens: o construtor só lê PNGs gerados em `build/imagens/(disco2/)pt_ui/`; as escolhidas entram por
   sobreposição pós-build (ferramenta nova, versionada) ou por mudança no construtor.
7. Linhas de base dos testes que usam a regra antiga do 1301 (C1, M1) e as de `teste_humana_disco2`/`teste_auditoria_d2`.

## 6. Proteções contra perda de dados — ensaio em cópias (`ensaio_2610/RESULTADO_ENSAIO_2610.json`)

| | Estratégia A (Fase 11: `reservadas.tsv` com coluna `motivo`) | **Estratégia B (arquivo próprio de motivos)** |
|---|---|---|
| Respeita a retirada da coluna feita por você em 07/11 | não (recria a coluna) | **sim** (`reservadas.tsv` intacto) |
| Motivos depois de `exportar` + `revisao` + `validar` + `reservadas` | **0/2.610** (o comando `reservadas` regrava o arquivo sem a coluna) | **2.610/2.610 idênticos** |
| Chaves das 2.610 | iguais | iguais |
| PT das 2.610 nas cenas | 2.610 = F14 | 2.610 = F14 |
| Arquivos oficiais | intactos (290 conferidos) | intactos |

Achado do ensaio: **`reservadas` e `integrar` regravam `reservadas.tsv`** (contexto de 2.544 linhas regenerado, 47 EN + 5 ES
reescritos); `exportar`, `revisao`, `validar` e `importar` não. Regras: estratégia B **antes** de qualquer passo; nunca rodar
`reservadas`/`integrar` na integração; `exportar` só depois do arquivo de motivos (ele esvazia `pendentes.tsv`, como esperado).
Arquivo preparado: `ensaio_2610/motivos_reservas_2610.tsv` (2.610 linhas; mesmos motivos da proposta da F11, decodificados
pela própria ferramenta).

## 7. Pendências que realmente permanecem

* **Decisões suas**: as 11 correções do D1; `_FAYA_0014A @32`; propagação do "Pegou!" v12 (114 + 2); 9 candidatas provisórias;
  estratégia de proteção (B recomendada); mecanismo de imagens (sobreposição recomendada).
* **Revisão humana especializada** (critério de conteúdo): 13 títulos do Álbum, 9 balões, 982 unidades do D2 e 929 do D1 sem
  revisão semântica.
* **Padronizações adiadas do D2** (reticências, travessões, "hihi"→"Fufu" 13, "pro maninho") e as 18 decisões de 07/11 — não reabertas.
* **Testes impossíveis com os roteiros atuais**: minijogo do D1, fim de fase do D2, CG312A/CG226B/cartões, Álbum com CGs (§8).

## 8. Matriz de testes — `MATRIZ_TESTES.tsv` (31 linhas)

Separa o que já foi visto no jogo (menu principal T5b, Extras, minijogo/HUD do D2, Record 53 do D1, falas F13), o que é só
simulação (HUD do D1 no minijogo do D2), o que é só textura/binário (balões fora da amostra, carimbos, cut-ins v12, Fluxograma
do D2, confirmação do menu) e o que os roteiros não alcançam — com o teste necessário na ISO consolidada de cada linha.
Nenhuma imagem aparece como "testada" sem captura no jogo.

## 9. Procedimento de integração — `PROCEDIMENTO_INTEGRACAO.md`

Passos C-0/C-1, D1-1…D1-7 e D2-0…D2-13, com conferências por hash/ISO de referência em cada passo e as proibições
(`reservadas`/`integrar`/`--sobrescrever`/consolidados antigos/regenerar imagens).

## 10. O que depende da sua autorização

| | Decisão |
|---|---|
| A1 | aplicar as 11 correções de texto do D1 (todas ou parte) |
| A2 | patch dos Records no construtor + atualização das linhas de base dos testes |
| A3 | mecanismo de integração das imagens (ferramenta de sobreposição pós-build) e dos patches binários |
| A4 | promover ISOs de teste aprovadas a entrega (D1 com nome novo; D2 `Oreimo_Disco2_PTBR.iso`) |
| A5 | proteção das 2.610 pela estratégia B (arquivo de motivos) |
| A6 | importar as 2.567 e o critério de "APROVADA" |
| A7 | texto de `_FAYA_0014A @32` |
| A8 | Fluxograma: mudar `fluxograma.py` ou sobrepor o `map.dat` |
| A9 | propagar o "Pegou!" v12 para os 114 cut-ins (+2 emblemas) — gera imagens novas no desenho escolhido |
| A10 | confirmar as 9 candidatas provisórias (letreiros D1/D2, acento do Á) |
| — | apagar as ISOs de teste antigas de `build/grafica` (13 GB; espaço livre hoje: 16 GB) |

## Respostas finais

* **Todas as imagens estão concluídas?** Quase. Não há imagem esquecida nem texto de imagem sem decisão, mas **o "Pegou!"
  escolhido (v12) só existe em 3 dos 117 cut-ins** (+2 emblemas com o da v4), e 9 candidatas são provisórias. Sem decidir A9 e
  A10 eu **não declaro a etapa gráfica encerrada**.
* **Toda a tradução disponível está consolidada em candidatas?** **Sim**: D1 na candidata de 13/11; D2 na cadeia F11→F13→F14 +
  a fala @100 de `_DSAO_0003T` (preferência sua, ainda só em `PROPOSTAS_TEXTO/`) + o nó do Fluxograma. Fica de fora só o que é
  reservado por critério de conteúdo (13 + 9) e o que depende de revisão humana.
* **Impedimento técnico para preparar as ISOs?** Nenhum bloqueante: as 502 texturas codificam sem perda, o patch dos Records é
  único e testado, a proteção das 2.610 foi validada (B). Faltam só as autorizações acima e a ferramenta de sobreposição.
* **Ordem mais segura:** (1) decisões A1, A5, A7, A9, A10 → (2) patch dos Records + texto do D1, reproduzindo a candidata de
  13/11 → (3) texto do D2, motivos primeiro, reproduzindo a F14 → (4) imagens dos dois discos por sobreposição → (5) testes da
  matriz → (6) entrega.
