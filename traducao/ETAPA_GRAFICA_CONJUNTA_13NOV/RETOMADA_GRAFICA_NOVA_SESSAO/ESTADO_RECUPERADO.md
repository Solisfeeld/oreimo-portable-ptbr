# Estado recuperado da etapa gráfica (14/11/2026)

Ponto de retomada: fim do lote 4. Nada foi integrado; nenhuma imagem tem aprovação visual do Mike nesta etapa.

## Arquivos protegidos conferidos

| Arquivo | Hash | Estado |
|---|---|---|
| `entrega/Oreimo_Disco1_PTBR.iso` | md5 `53eab2987b900657fc51d702f92518aa` | inalterado |
| `build/d1retomada/…/D1_candidata_retomada.iso` | md5 `9158d9c2003ea73898961844be0e41d0` | inalterado |
| `build/fase14/…/F14_candidata_recursos.iso` | sha256 `d731d2ebc596…` | inalterado |

## Relatórios e tabelas encontrados (em `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/`)

`RELATORIO_GRAFICO.md`, `INVENTARIO_DISCO1.tsv`, `INVENTARIO_DISCO2.tsv`, `PROBLEMAS_VISUAIS.tsv` (G01–G21),
`TESTES_PPSSPP.tsv`, `APROVACOES_VISUAIS.tsv`, `PENDENCIAS.tsv`, `REVISAO_TRADUCAO_BALOES.tsv`,
`PREVIAS_PARA_AVALIACAO/LOTE_01`–`LOTE_04` (cada um com `LEIA-ME.md`), `RECURSOS_CORRIGIDOS/`, `PROPOSTAS_TEXTO/`,
`scripts/` (geradores reproduzíveis).

## Versão experimental mais recente de cada recurso

| Recurso | Discos | Versão | Onde | Visto no PPSSPP? | Situação |
|---|---|---|---|---|---|
| Glifo Á da FONTE.PGF | 1 e 2 | v1 | `RECURSOS_CORRIGIDOS/fonte/` | sim (cabeçalho nos dois discos, fala no Disco 2) | aguarda avaliação |
| Aviso de ficção CG200A / CG300A | 1 / 2 | v1 | `…/imagens/d1_CG200A_v1.png`, `d2_CG300A_v1.png` | não (o percurso não o exibiu) | aguarda avaliação |
| Balão "página" `sg_page` | 1 e 2 | v1 | `…/imagens/d1d2_sg_page_v1.png` | não | aguarda avaliação |
| Carimbos dourados `s2_t001–007` | 1 e 2 | v11, P3, Medium, frases 31, nome 26 | `…/imagens/d1d2_s2_t00K_v11M_p3.png` | não (nenhuma cena conhecida os exibe) | aguarda avaliação |
| Balões de réplica: anel laranja | 2 | v1 (61 balões) | `…/imagens/baloes_d2_anel/` | 6 de 61 | aguarda avaliação |
| Balões de réplica: miolo contínuo | 1 e 2 | v1 (323 balões) | `…/imagens/baloes_degrade/d1`, `d2` | 9 de 323 | aguarda avaliação |
| "Era só vir como Bajeena" | 2 | balão v1 + fala @100 | `…/baloes_texto_proposto/`, `PROPOSTAS_TEXTO/` | balão sim; fala não | aguarda decisão de integração |
| Abas "modo pular / auto" `sg_auto_skip` | 2 | v1 | `…/imagens/d2_sg_auto_skip_v1.png` | **sim, lote 5: os três estados, antes × depois** | aguarda avaliação |
| `bd_smenu` (nomes) | 2 | v1A e v1B | `…/imagens/d2_bd_smenu_v1A.png`, `v1B` | não (minijogo sem acesso) | **novo neste lote** |
| `bd_smenu` (nomes) | 1 | v1 (4 pixels) | `…/imagens/d1_bd_smenu_v1.png` | não | **novo neste lote** |

## Decisões do Mike já registradas

- Número 100: manter a renderização anterior, sem modificação adicional.
- Carimbos: ponta P3, peso Medium, frases em 31 e "Kyousuke" em 26, sem exceções.
- Balões: manter o anel laranja; corrigir o miolo nos dois discos em cópia isolada; "Era só vir como Bajeena".

## Ainda sem correção

| Grupo | Recurso | Estado |
|---|---|---|
| C | "Pegou!" nos dois discos (64 + 56 ícones) | não iniciado |
| D | "Missão Cumprida!" / "Missão Fracassada!" do Disco 2 | diagnosticado (G21) |
| E | Botões de menu dos dois discos | diagnosticado (G18) |
| G | ESCOLHA / USAR? / USOU!! dos dois discos | diagnosticado (G20) |

Fatos conferidos contra a candidata, que diferem das imagens antigas: os botões do Disco 2 já usam as cores do Disco 2
japonês; o `bd_smenu` do Disco 2 não tinha sido traduzido (arquivo idêntico ao JP).

## Não testado ou sem confirmação visual

Carimbos v11; aviso de ficção e balão "página"; 55 dos 61 balões com anel; 314 dos 323 balões com o miolo; a fala
"Era só vir como Bajeena, ué." numa ISO reconstruída; os dois `bd_smenu` (o minijogo não é acessível pelos roteiros).

## 15/11 — lote 7 apresentado

Prévias em `LOTE_07/` (cópia de `PREVIAS_PARA_AVALIACAO/LOTE_07/`). Aguardando avaliação do Mike: bd_smenu D1 (P1) e D2 (v3B), ESCOLHA v2, Missão v2 (Bowlby One). Depois, nesta ordem: "Pegou!" (dois discos) e tipografia dos botões de menu.

## 15/11 — etapa gráfica preparada para a avaliação geral

- Modo de trabalho (decisão do Mike): seguir até o fim sem parar a cada lote; nada aprovado em nome dele.
- Lote 8 concluído: "Pegou!" v2, menus v1, HUD v2, rótulos dos Extras v1, letreiros de missão (Disco 2 v5; Disco 1 v1,
  só formatação), CG226B com "Love" do EN (v3), CG312A v1 (provisória), cartões os01–07 com os nomes do EN (v2).
- Critério novo: JP × EN × PT antes de decidir traduzir uma imagem.
- Descoberta: o minijogo do Disco 2 abre pelos Extras desde o título (roteiro `testes/inspecao_grafica/roteiros/minijogo_d2.py`).
- Ponto de entrada: `INDICE.md`. Relatório: `RELATORIO_GRAFICO_FINAL.md`. Escolhas pendentes: `ALTERNATIVAS_PARA_ESCOLHA.md`.
- Próximo passo: avaliação visual geral do Mike; depois, ajustes, escolha das alternativas e integração controlada.
