# Histórico das artes PT-BR — Disco 1

Arquivo de consulta (pedido do Mike, 25/10/2026). **Nada aqui é usado pelo build** e a ISO de entrega não foi alterada
para montá-lo. Nada foi reconstruído por
aproximação: só entrou o que ainda existia em disco.

## 1. Versões exatas (formato do jogo)

Gerado por `build/venv/bin/python ferramentas/historico_icones.py`, que lê os RES.DAT de builds antigos que sobraram em
`build/saida*` e o RES.DAT da ISO de entrega. Cada gráfico que difere do original (ISO EN) é guardado **uma vez por
versão** (md5 do GIM):

```
<grupo>/<pasta@NOME>/<AAAA-MM-DD_HHMM>_<build>_<md5>.gim   ← bytes exatos do jogo
                                                    .png   ← o mesmo, para ver
indice.tsv  ← uma linha por versão; coluna "na ISO atual" = SIM na versão que está na ISO final
```

A data é a do build de onde a versão saiu (a 1ª vez que aparece). Cópias da mesma imagem dentro das pastas de cena
(`script/...`) não são repetidas.

| fonte | data | o que tinha de PT |
|---|---|---|
| build/saida_img | 19/10 19:22 | 1ª geração dos 242 balões de réplica (TK*) |
| build/saida20, saida21 | 23/10 08:46 / 09:54 | balões refeitos, cut-ins da Conversa a Dois, menu do título, carimbos, minigame, interface |
| build/saida_semnum, _D, _E, _F, _G | 23/10 10:30–11:34 | (testes do Histórico — mesmas artes) |
| build/saida_inspecao | 23/10 16:14 | Extras: fl_info, et_icon, al_new |
| build/saida = ISO de entrega | 25/10 18:57 | versão final de tudo |

Resumo (362 recursos, 619 versões; 346 estão na ISO atual):

| grupo | recursos | versões | com versão anterior guardada |
|---|---|---|---|
| baloes_replica (TK*) | 242 | 484 | 242 (19/10 → final) |
| icones_ore (ORN*, CUT_ORN*, os_icon) | 81 | 145 | 64 cut-ins ("Pegou!" de 25/10 18:57 → 20:16); os 16 ícones de palavra-chave PT só na última versão PT (ver abaixo e §3) |
| interface (sg_*, et_*, fl_*, al_*) | 19 | 23 | 4: fl_info, sg_auto_skip, sg_new, et_icon |
| cutins_conversa (CUT_PCUT03/04/05) | 3 | 6 | 3 (23/10 08:46 → final) |
| carimbos (s2_t001–007) | 7 | 7 | 0 (a de 23/10 é a final) |
| minigame (bd_*) | 9 | 9 | 0 (a de 23/10 é a final) |
| outros (CG200A, aviso de ficção) | 1 | 2 | 1 (23/10 08:46 → final) |

**Versão em uso na ISO final** = a linha com "SIM" em `indice.tsv`.

**Ícones de palavra-chave em PT — ARQUIVADOS, fora da build desde 25/10 (decisão do Mike: na ISO final ficam os originais
JP):** `icones_ore/image_ornament@ORN01|08|19|22|28|29|37.gim`, `icones_ore/image_main@ORN00|07|18|21|27|28|36|66|99.gim`
(última versão PT, de 25/10 18:57, "na ISO atual" = não): TORNEIO, VITÓRIA UP!, KYOTO vertical, Irmão mais velho, não é?,
ORIGINAL, NOVO, Irmã · Kuroneko e CUIDADO!. Folhas JP | referência do Mike | PT dessas versões:
`folhas_comparacao_antigas/referencias_25out_pt_final_antes_de_voltar_ao_JP/`. O código continua gerando-as
(`ornamentos.ICONES_PALAVRA_CHAVE_PT = True`).

## 2. Registros visuais das versões anteriores (cópias)

Não são os arquivos das artes, mas são o único registro de várias versões que se perderam (§3). Copiados com nome e
data originais (as origens continuam onde estavam):

* `folhas_comparacao_antigas/testes_visuais__comparacao_19out` — 1ª geração das imagens, JP × PT no jogo;
* `.../testes_visuais__comparacao_23out` — NEW→NOVO (8×), selo NOVO do Álbum, estrela antes/depois, menu do título por estado;
* `.../testes_visuais__comparacao_23out_ajustes` e `..._23out_final` — ícones O.R.E. (TORNEIO, VITÓRIA, NOVO, ORIGINAL,
  Kuroneko, Irmão, Kyoto horizontal), CUIDADO!, os_icon (USADA!!/USOU!! antigo), aviso de ficção, BOA!!/RUIM!, página,
  modo auto, NOVO da Lista — nas versões de 23/10;
* `.../build_imagens__comparacao_23out_2139` — JP × PT de todos os recursos de imagens_texto em 23/10 21:39;
* `.../build_imagens__estrela_23out` — estrela dos cut-ins: polígono antigo × restaurada;
* `.../comparacao_rodada_final__antigos` — rodada de 24–25/10: ícones de 23–24/10 (com o "Get!"), estrelas do teste35,
  balão da Kuroneko antigo, comparações do USOU!! v37–v40; `referencias_24out/` = folhas de referência (Frame_2, 29,
  26) com o PT de 24/10; `aprovados/pegou_3_correcoes_antes_depois.png` = ORN47/64/10 antes e depois da correção;
* `capturas_jogo/usou_hud_fuga/` — o "USOU!!" no jogo em cada versão: v36 (1ª), v37 (engrossado + 1ª edição do Mike),
  v38 (S retocado), v39 (2ª edição), v40 (3ª), v41 (4ª = final); `_0` = quadro pequeno, `_1` = grande;
* `capturas_jogo/estrela_fim/` — estrela do "Fim da Conversa a Dois" no jogo: v35 (traçado do Paint) e v36 (final).

As edições do Mike (USOU!! 1ª–4ª, painéis de referência Frame_2/29/26) estão em `traducao/disco1/sistema/ref_mike/`.
Outras capturas do jogo com versões antigas ficaram em `testes/visuais/` (ex.: `titulo_PT16`, `titulo_PT18*`,
`titulo_PT19` — menu do título; `cutin18`, `cutin19` — estrela antiga; `ficcao29`, `v31_ficcao`…`v34_ficcao` — aviso de
ficção; `v31_*` a `v34_*` — NOVO/página/TORNEIO/CUIDADO!; `ore28_*`, `ore29_*` — 1ª versão dos ícones O.R.E.).

## 3. Versões que NÃO estão mais disponíveis como arquivo

Os builds que as continham foram sobrescritos (teste28–teste35, as entregas intermediárias de 24–25/10 e o
`build/saida` de cada rodada). Registradas aqui em vez de recriadas:

| recurso | versões perdidas | o que restou |
|---|---|---|
| ícones O.R.E. traduzidos (ORN01, 08, 19, 22, 28, 29, 37, pequenos, ORN99) | todas as anteriores à final: "É o irmão, não?", Kyoto horizontal, plaquinhas "Kuro-/neko", rodadas do balão da Kuroneko, NOVO/ORIGINAL anteriores, CUIDADO! anterior | folhas de 23/10 e 24/10 (§2) |
| os_icon (ESCOLHA / USAR? / USOU!!) | "USADA!!", USOU!! fino, 1ª–3ª edições do Mike aplicadas | capturas v36–v40 + edições em ref_mike + folhas em comparacao_rodada_final__antigos |
| cut-ins "Get!" → **"Peguei!"** (1ª proposta, 25/10) | arquivo não guardado | nenhum registro visual |
| **"Pegou!" genérico** (um único estilo, 25/10 madrugada) | arquivo não guardado | nenhum registro visual restante |
| **"PEGOU!"** (maiúsculas) | nunca chegou a ser gerado (corrigido para "Pegou!" antes) | — |
| "Pegou!" por ícone, 1ª versão (antes da correção de 47/64/10) | os 64 arquivos | só ORN47, ORN64, ORN10 em `aprovados/pegou_3_correcoes_antes_depois.png` |
| CUT_PCUT04/03 intermediárias (traçado do Paint, ±0,25) | arquivos | `capturas_jogo/estrela_fim/v35_*` e folhas do teste35 |
| menu do título com a "sombra escura" (bug do motor) | arquivo | `testes/visuais/titulo_PT18*` |
| aviso de ficção ExtraBold/contorno | arquivos | folhas de 23/10 e capturas `v31`–`v33_ficcao` |

## 4. Manter o histórico

Rodar `build/venv/bin/python ferramentas/historico_icones.py` **antes** de um novo build sobrescrever `build/saida`
acrescenta as versões novas (as já guardadas não mudam: mesmo nome, mesmo conteúdo). O script só lê as fontes e é acumulativo: versão já guardada (mesmo md5) não é regravada nem removida, e o índice
é refeito com todos os arquivos guardados.
