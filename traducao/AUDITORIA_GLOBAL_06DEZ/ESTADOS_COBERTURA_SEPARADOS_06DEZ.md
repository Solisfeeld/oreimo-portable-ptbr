# Estados de cobertura, contados em separado (item 4 do pedido "continuidade após a importação oficial da A6", 06/12)

Contagens feitas em 06/12 (noite), depois da importação oficial da A6 e da correção do tipo 104, a partir dos arquivos oficiais
(`traducao/disco{1,2}/cenas/*.txt`, `sistema/envpsp.tsv`, `sistema/album.tsv`), do manifesto vigente 22NOV_ap e dos relatórios
de fase. Matriz por cena: `COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` (PARTE 3 = indicadores textuais).
"PT preenchido" não significa que todo o conteúdo jogável foi visto no jogo: a cobertura de jogo está na PARTE 1/2 da matriz.

## 1. Unidades de texto das cenas (diálogo, narração, escolhas, títulos de cena, falas tipo 104)

| estado | D1 | D2 | observação |
|---|---|---|---|
| extraídas pelo extrator | 18.852 | 19.006 | D2 inclui as 20 unidades do tipo 104 desde 06/12 (18 jogáveis + 2 de depuração) |
| com PT nos arquivos oficiais | 18.852 | 19.004 | |
| sem PT | 0 | 2 | as 2 de depuração em `_AASTARTPOINT` (@8, @19) |
| importadas oficialmente em 06/12 | 0 | 2.567 (A6) + 18 (tipo 104) | autorização de importação; NÃO é aprovação editorial |
| integradas só de forma experimental (fora dos arquivos oficiais) | 0 | 0 | depois da A6 nada textual de cena fica só em candidata |
| revisadas (ST ok) | 18.852 | 0 | o D2 não usa ST ok; ver linha seguinte |
| revisões documentadas em relatórios (D2) | — | G1 1.628 (JP×PT pela IA, F13) · G2 665 (só verificação objetiva) · G3 260 (reservadas a revisão humana) · G4 14 (aguardam o Mike) · 18 tipo 104 (revisadas pelo Claude, aguardam o Mike) | |
| ST rev1 | 0 | 18.961 | inclui as 2.567 da A6 e as 18 do tipo 104 |
| PT sem ST | 0 | 43 | as "43 da V4" (decisões objetivas de 07/11); já estavam assim antes da A6 (conferido no backup) e foram preservadas |
| aprovadas editorialmente pelo Mike | D1 entregue (ISO md5 53eab298) | sem registro por unidade | |
| ainda em JP no jogo | 0 | 2 (depuração, provavelmente inacessíveis) | |

## 2. Textos fora dos arquivos de cena

| fonte | D1 | D2 | ainda em JP | observação |
|---|---|---|---|---|
| envpsp (interface, Dicas, títulos, termos O.R.E.) | 3.511 tokens; 2.916 com PT | 3.449 tokens; 2.865 com PT | 0 em ambos | os sem PT (595 / 584) não têm japonês: códigos de imagem, nomes de arquivo, números, latim (FORMATOS §7). Dicas: proposta E4 de redação/quebra **não aplicada** (aguarda o Mike) |
| Álbum (`AlbumList`, `album.tsv`) | 87/87 | 58/71 | D2: 13 | os 13 estão reservados para revisão humana especializada (conferência textual §3); nenhuma PT proposta |
| Fluxograma (`map.dat`) | 0 faltando | 0 faltando | 0 | D2 usa `fluxograma_extra.tsv` para a string que não está em cena nem no envpsp |
| balões de réplica (`tukkomi`) | aprovados (D1 entregue) | 90 linhas no manifesto 22NOV_ap | D2: 9 | os 9 são conteúdo reservado (PERMANECE_EM_JAPONES da F14) |
| imagens com texto | manifesto D1 | 236 linhas D2 no 22NOV_ap: 232 entram pela A3, 5 fora | D2: ORN120 (2 formatos) e ORN126 (3 formatos) fora por estado PENDENTE; P01/P05/P06 (sg_start, sg_new NOVO/NEW, sg_go) em investigação | as 92 imagens/balões que a F14 tinha a mais que `build/imagens/disco2/pt_ui/` oficial estão todas no manifesto e entram pela A3; et_bg2, fl_info, fl_info2 também (linhas APROVADO) |
| EBOOT | tabela SJIS PT (Álbum) | idem | はい/いいえ (P04, ambos os discos) | proposta Sim/Não em E5–E13; は/い desenhados pelo EBOOT |
| PARAM.SFO (título no menu do PSP) | JP | JP | intencional | AG15: **decisão de localização** do Mike (06/12): manter o original, como a tradução inglesa |
| vídeos | OIP_GEB01/02 legendados; OIP_OP, OIP_ED originais | OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA originais | créditos/logotipo em JP, intencional | **decisão do Mike (30/11)**: os vídeos de abertura/créditos permanecem originais (o EN também não traduziu nem legendou) |

## 3. Integrado só experimentalmente (existe em candidata ou ISO de teste, não nos arquivos oficiais)

* **Imagens/recursos gráficos**: entram só pela sobreposição A3 (manifesto 22NOV_ap) sobre uma ISO; os PNGs aprovados ficam nas
  pastas de candidatas, não em `build/imagens/disco2/pt_ui/` (74 PNGs oficiais contra 169 na raiz da F14). É o mecanismo previsto
  (A3), não uma lacuna; para a ISO final é preciso que o build oficial + A3 reproduza a 22NOV_ap (plano da ISO de teste, item 5).
* **Candidatas da etapa D/E não aplicadas**: lettering os_icon CAND3 (P02/P03/P09/AG05/AG07/AG09), paleta P05/P10, sg_auto_skip
  D1/D2 (P11/AG03), P08 textual, proposta das Dicas (AG06/E4: `revisao_E4/envpsp_D{1,2}_PROPOSTA.tsv`).
* **ORN149 A27m4**: aprovada e formalizada no 22NOV_ap; está na ISO 22NOV_ap (teste no PPSSPP pelo Mike não realizado).

## 4. Correção do tipo 104 no pipeline oficial (verificação pedida)

* `ferramentas/oreimo_script.py` (GAME_TEXT_TYPES inclui 104), `tradfile.py` (tipo "fala104"), `alinhar.py`, `construir.py` (o 104 é
  construído como fala; erro explícito se precisar de 2 caixas) e `sincronizar_envpsp.py` (o 104 nunca é tratado como título de cena)
  estão corrigidos nos arquivos oficiais. Backup das versões anteriores: `PF/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/`.
* Validação em memória: D1 com OBJ idênticos aos anteriores; D2 com só `_AKYO_0000A` diferente, exatamente nos 18 blocos.
  **Não validado em ISO nem no PPSSPP** (sem build autorizado).
