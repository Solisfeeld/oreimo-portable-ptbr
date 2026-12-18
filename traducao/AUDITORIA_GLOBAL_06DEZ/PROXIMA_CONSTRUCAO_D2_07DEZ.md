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

## Acréscimo 08/12/2026 (pedido "ROTAS, FINAIS E DESBLOQUEÁVEIS", item 11)
- **Nenhuma alteração oficial nova no D2 desde 07/12.** Conferido por data: depois da ISO EXP só mudaram os 3 arquivos de cena do AG19
  (`_KIFK_0015A`, `_BKIR_0018A`, `_FAYA_0006G`) e ferramentas de teste (`piloto.py`, `servidor_comandos.py`), que não entram na ISO.
- **Decisões novas preparadas, nada aplicado:** texto 4623 "Troca concluída." → "Alteração concluída." (D2 token 4623; no D1 token
  4572, só num build do D1 autorizado) — `AG/TEXTO_4623_08DEZ/LEIA-ME.md`; AG22 — `AG/AG22_altura_escala_07dez/LEIA-ME.md` §5.
- Candidatas continuam separadas (AG20, Dicas, P08, E5 restantes, os_icon, P11, ORN120/126, bd_thelp01, 14 degraus, P04, textos).
- Não há motivo para construir: a ISO EXP continua sendo a referência das partidas de 08/12.

## D1 — o que a EXP do D1 tem e o que ficaria para um build do D1 (08/12/2026)
A entrega do D1 (`entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…) não muda sem autorização. A EXP do D1
(`build/iso_teste/Oreimo_D1_TESTE_EXP_E5_07dez.iso`, md5 1ea0b2ba…) já tem, em relação à entrega: 22NOV_ap (texturas aprovadas
depois da entrega), as 84 correções E5, o `--hud`, ícones do save, glifo Á e a correção M7 das janelas de Record (AG21 e as 3 cenas
de contagem ±1; `AG/AG21_BKIR_0107A_08DEZ/LEIA-ME.md`). Pendentes de decisão para um build do D1: escopo do build (D-D1), as 119
correções de contorno (AG14), os 11 A1, os_icon v6/CAND3, P11, Dicas (6 títulos longos do D1), AG20 v3 do D1, bd_tbg V3, bd_thelp01, token
4572.

## Acréscimo 15/12/2026 (decisões do Mike)
- G-1 aprovado: as 53 linhas E5 do D2 entram no 22NOV_aq.
- G-11: as linhas 368/369 entram com as texturas QUEBRA-BLOCOS TROCA-ROUPA (com E5 A), e não com a E5 A sozinha.
- Lista exata, com md5/sha256: `AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`.
- Na coluna aprovacao_visual, não usar palavras que a A3 lê como pendente (CANDIDATA, aguarda, conferir, pendente, derivado).
