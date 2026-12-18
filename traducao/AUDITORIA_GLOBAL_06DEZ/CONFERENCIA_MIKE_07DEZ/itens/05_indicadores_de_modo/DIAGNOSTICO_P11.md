# P11 — "modo pular" alto demais na faixa (e demais indicadores de modo) — DIAGNÓSTICO (06/12/2026, etapa D)

Estado: **CONFIRMADO por medida (D2 e D1)**; **candidatas prontas, NÃO formalizadas**; teste no PPSSPP **não realizado** (exige
ISO nova). Inclui o item 3 do complemento do Mike (todos os indicadores, D1 e D2, sem centralizar automaticamente).

## 1. Recursos
* `image_main/sg_auto_skip.gim` (128×56, P8): 3 faixas — "modo pular" (0–17), "modo auto" (18–36), "pular e auto" (37–55), cada
  uma com ■ amarelo + texto. JP = EN em cada disco (o original já é em inglês). D2 vigente = `RECURSOS_CORRIGIDOS/imagens/
  d2_sg_auto_skip_v1.png` (manifesto 22NOV_ap linha 344; = ISO de teste). D1: só o entregue (não está no manifesto).
* `image_main/sg_systex.gim` (Autossalvar / Pular / Auto, letras com contorno vermelho): **sem linha de base de referência
  com ■** e sem desalinhamento medido nesta etapa (o PT D1 = PT D2, md5 86f1ff3f…). Não faz parte do P11.

## 2. Medidas (linhas da textura; miolo = altura-x, base = última linha do miolo)
| versão | faixa 0 (■ 8–13) | faixa 1 (■ 26–31) | faixa 2 (■ 44–49) |
|---|---|---|---|
| EN D1 = EN D2 | miolo 8–13, **base 13** | 26–31, **base 31** | 44–49, **base 49** |
| D2 vigente v1 (ISO 22NOV_ap) | 6–12, base 12 (**1 px acima**) | 26–32, base 32 (**1 px abaixo**) | 42–48, base 48 (**1 px acima**) |
| D1 ENTREGUE | 6–12 / base 12 | 26–32 / base 32 | 42–48 / base 48 — **mesmo desalinhamento** |
| **candidatas** (D1 e D2) | 7–13, **base 13** | 25–31, **base 31** | 43–49, **base 49** |

* A base do texto EN coincide com a **base do ■** nas três faixas — é a "linha vermelha" da referência 10 do Mike (parte de baixo do
  quadro amarelo). A correção alinha a **base** (não o centro): sem centralização automática.
* O miolo PT tem 7 linhas e o EN 6 (fonte PT 1 px mais alta na altura-x); com a base alinhada o topo do miolo fica 1 px acima do topo do
  ■ — característica da fonte, não desalinhamento.
* A geometria do D1 entregue (aprovada no PPSSPP em 23/10) é a mesma do D2: o D2 herdou o deslocamento do D1. Nenhuma solução de
  alinhamento existia no D1.

## 3. Candidatas (NÃO formalizadas)
| arquivo | método | verificação |
|---|---|---|
| `sg_auto_skip_CANDIDATA_P11_v2_texto_dy+1-1+1.png` (D2) | `scripts/candidata_sg_auto_skip_base.py` = método aprovado do v1 (base JP pixel a pixel + cobertura PT da F14) com o **texto** transladado +1/−1/+1 por faixa; ■ parado | dy=0 reproduz o v1 com 0 px de diferença; ■ em 8–13/26–31/44–49 (= EN) |
| `d1_sg_auto_skip_CANDIDATA_P11_recomposta_JP_texto_dy+1-1+1.png` (D1, **recomendada**) | `scripts/candidata_sg_auto_skip_d1.py --base-jp`: recomposta sobre o JP do D1 (mesmo método do D2), letras PT medidas no entregue | x<29 e bordas = JP; ■ = EN; corrige também o degradê da faixa (§4) |
| `d1_sg_auto_skip_CANDIDATA_P11_texto_dy+1-1+1.png` (D1, mínima) | sobre o entregue, só os px cuja cobertura muda | dy=0 reproduz o entregue com 0 px de diferença |
| `_descartada_quadrado_movido/` | 1ª candidata do D2 (06/12): movia o ■ junto com o texto — **erro, descartada** | — |
| `_descartada_base_gerador/` | candidata pelo gerador (não reproduzia o v1) — descartada | — |

Folhas: `FOLHA_P11_D2_EN_vigente_candidata_v2_6x.png`, `FOLHA_P11_D1_EN_entregue_candidatas_6x.png` (×6, régua de linhas, guias ciano =
base 13/31/49, magenta = topo do ■; 1:1 e 2× sobre o azul da HUD).

## 4. Achado no D1 (auditoria, item 4 do complemento)
No D1 entregue o degradê de alfa da faixa verde (JP: 198 → 170, uma linha por nível) virou **2 degraus** (195 nas linhas 1–5 e 178
nas linhas 6–17) em toda a largura (x 3–107): um "degrau" horizontal visível no meio de cada faixa (quantização do acabamento antigo).
O D2 não tem isso (recomposto sobre o JP). A candidata D1 recomposta corrige.

## 5. Pendente (Mike)
Escolher as candidatas; autorizar ISO de teste (D2) e reabertura do D1; conferir no PPSSPP: SELECT (modo pular), modo auto e os dois
juntos, olhando a base do texto contra a base do ■.

## 6. Suavização, antisserrilhado e integração com as faixas (item 6 do complemento de 06/12)
* **Antisserrilhado:** as candidatas usam a mesma cobertura PT da F14 do D2 v1 aprovado (letras antisserrilhadas, com bordas
  amarelo-escuras de meio-tom). Nas folhas a 6× a natureza das bordas é a mesma do EN. O texto foi só transladado por linhas inteiras
  (+1/−1/+1), sem reamostragem: nenhum meio-tom novo, nenhum borrão.
* **Integração:**
  - o ■ continua em x 31–36 e nas linhas do EN;
  - o texto começa em x 38 (1 px de respiro, igual ao EN);
  - no D1 recomposto, a tinta fica em y 5–15 / 23–31 / 41–51, com a descendente do "p" dentro da faixa (limites 17/36/55); nada é
    cortado pela borda da faixa;
  - fora do texto, os pixels são os do JP (D1 recomposto) ou do v1 (D2), então o **degradê da faixa** fica preservado. No D1 a
    candidata recomposta recupera o degradê verde contínuo do JP (o entregue tinha 2 degraus, §4).
* **Altura-x:** o miolo PT tem 7 linhas e o EN 6. Com a base alinhada, o topo do miolo fica 1 px acima do topo do ■. É característica
  da fonte da F14 (aprovada), registrada sem correção.
* **Família `sg_systex`** (Autossalvar / Pular / Auto; referência própria = JP, sem ■). Medido em 06/12 (PT D1 = PT D2,
  md5 b084553f…; JP = EN, 6f10c3ab…):

  | faixa | tinta branca JP (linhas) | tinta branca PT | contorno vermelho JP | contorno PT |
  |---|---|---|---|---|
  | 0 (Autossalvar) | 4–13 | 4–13 | 1–16 | 2–16 |
  | 1 (Pular) | 22–31 | 22–31 | 19–34 | 20–34 |
  | 2 (Auto) | 39–48 | 40–49 | 37–52 | 38–52 |

  O PT mantém o mesmo deslocamento (4 px) nas três faixas. O JP tem a 3ª faixa 1 px mais alta que as outras, irregularidade do
  original. Sem descendentes, sem corte, contorno e sombra com a mesma construção. **Sem defeito; nenhuma candidata necessária.**
