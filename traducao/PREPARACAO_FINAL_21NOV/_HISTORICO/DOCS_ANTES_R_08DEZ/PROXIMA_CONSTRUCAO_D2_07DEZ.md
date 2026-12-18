# D2 — o que a ISO experimental NÃO tem e o que entra na próxima construção consolidada (07/12/2026, noite 3)

Pedido do Mike (item 9): registrar as alterações posteriores à ISO experimental e preparar a lista para UMA construção coerente.
**Nenhuma reconstrução foi feita.**

ISO de referência: `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (md5 0f8c3adc…, 07/12 13:46). Conteúdo:
- cenas oficiais (A6, 18 falas do tipo 104 e 43 regularizadas, só ST/NT, que não mudam o OBJ);
- 22NOV_ap;
- 53 correções E5 (manifesto experimental `ISO_EXP_D2_07DEZ/MANIFESTO_EXP_E5_D2_07DEZ.tsv`).

## 1. Alterações OFICIAIS posteriores à ISO (já aprovadas; faltam só na ISO)
Conferido por data de modificação: em `traducao/disco2/`, ferramentas, manifesto 22NOV_ap e A3, só estes arquivos mudaram depois
da ISO.

| arquivo | mudança | autorização | validação | confirmação de que falta na ISO |
|---|---|---|---|---|
| `traducao/disco2/cenas/_KIFK_0015A.txt` @108 | só quebra ＿ | Mike, item 1 (07/12) | no jogo, ISO de inspeção (s39) | `teste_area_segura_caixas.py --iso` acusa 627 u na ISO EXP |
| `traducao/disco2/cenas/_BKIR_0018A.txt` @111 | só quebra ＿ | idem | s40 | idem (519 u) |
| `traducao/disco2/cenas/_FAYA_0006G.txt` @73 | só quebra ＿ | idem | s41b | idem (496 u) |

Efeito esperado no build: só os 3 OBJ mudam (texto igual, quebra nova). O `teste_area_segura_caixas.py --iso` na ISO nova tem de
dar 0 FALHA, com as exceções registradas.

## 2. Candidatas prontas que dependem de decisão do Mike (entram só se aprovadas)
| item | recurso | estado | onde |
|---|---|---|---|
| AG20 | `image_block/game_sharing/bd_pmenu.gim` (mancha alongada do "Personagens") | candidata validada no jogo (D2) | `AG20_bd_pmenu_07dez/` |
| E5 restantes | CUT_ORN120, CUT_ORN126 (correção de transparência junto da decisão estética); ORN118 fica sem alteração (decisão); ORN149 protegido | pendentes | `ISO_EXP_D2_07DEZ/CORRESPONDENCIA_57_53.tsv` |
| E5 (53) | as 53 já na ISO EXP | aguardam o item 1 da conferência | `CONFERENCIA_MIKE_07DEZ/` item 1 |
| ESCOLHER/USAR? | os_icon v6 × CAND3 N1/N2/N4 | escolha | item 3 |
| indicadores de modo (P11) | sg_auto_skip | aprovar | item 5 |
| ORN120 / ORN126 | pequeno + cut-in / posição | decisão | itens 6–7 |
| bd_thelp01 | PT atual × corrigida | escolher | item 9 |
| 14 degraus | balões | aplicar ou não | item 10 |
| P04 | Sim/Não do EBOOT | decisão (cópia experimental pronta) | item 18 |
| textos | Dicas O.R.E. (AG06), P08, 13 títulos do Álbum, 2 linhas de depuração, revisão editorial (G2/G3/G4, 43, 18 do tipo 104) | decisão/revisão | itens 12–16 |

## 3. Como montar a próxima ISO (quando houver decisões)
1. Aplicar nos arquivos oficiais só o que o Mike aprovar (cenas, envpsp/álbum, manifesto novo 22NOV_aq, com o E5 aprovado entrando
   no manifesto oficial em vez do experimental).
2. `construir.py --disco 2 --base-jp` → A3 (`--hud`) com o manifesto novo → validação:
   - comparação folha a folha com a ISO EXP: as diferenças têm de ser exatamente as desta lista;
   - roundtrip e quebra;
   - A3 32/32 e as 5 regressões;
   - `teste_estado_d2_pos_A6.py`;
   - `teste_area_segura_caixas.py --iso`.
3. Reprodutibilidade (md5) e conferência no jogo do que mudou.
Até lá, a ISO EXP continua sendo a referência. As 3 quebras do AG19 não justificam um build sozinhas: já foram vistas no jogo por
inspeção.

## Acréscimo 07/12/2026 (noite 3)
- **AG22** (texto ampliado ｛N：｝ que passa do pé da caixa; `AG/AG22_altura_escala_07dez/LEIA-ME.md`): se você decidir corrigir, as falas
  afetadas entram nesta construção. Nada preparado ainda.
- AG19b: nenhuma mudança (as falas cabem).
