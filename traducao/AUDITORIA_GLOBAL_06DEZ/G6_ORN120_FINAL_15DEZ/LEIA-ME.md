# G-6 — ORN120 (RAZÃO / INSTINTO), D2: recursos finais (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G6_APROVACAO_ORN120.md`. **Estado: ✅ APROVADO pelo Mike em 15/12, 21h44.** Reservado para o 22NOV_aq
(`AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`); nada no manifesto, nenhuma ISO. PPSSPP na ISO de teste consolidada.

| recurso | linha 22NOV_ap | arquivo | md5 | sha256 |
|---|---|---|---|---|
| ícone principal `image_ornament/ORN120.gim` (aprovado 18/11 + raio corrigido) | 540 | `IF/candidatas/d2/records/ORN120_ornament.png` | 08ed7840bfe90ec983ad4989183466ce | 7dc30fc113b59096297a4758f728e561757b4019ac42150b5157a915d9e539d2 |
| ícone pequeno `image_main/ORN120.gim` (traduzido, da conferência) | 541 | `IF/candidatas/d2/records/ORN120_main.png` | 1378d50c1834fcdc02588cbc4de809a3 | 617e3be773039ac7067519c61b85934534b1fa5cc6408a2aab3db01c3713f861 |
| cut-in `image_cutin/CUT_ORN120.gim` (traduzido 30/11 + E5 A) | 453 | `texturas_finais/CUT_ORN120_G6_FINAL_traduzido_30nov_E5A.png` | fe450e7859a6fa1420278e2ebfa13322 | 410162893913d890f8cdd07ab6614683d7055dddd680b5bd3cd623cad203bfd9 |

Os três arquivos ficam somente leitura. Os dois ícones não mudaram: são os arquivos do 22NOV_ap, com os mesmos hashes.

## Cut-in: o que foi feito
* Base: a versão traduzida do lote de 30/11 (4ª coluna da conferência de 07/12; manifesto 22NOV_ap, linha 453; md5 6aa646f2…).
  A 5ª coluna (vigente da ISO 22NOV_ap + E5, ainda com 本能/理性) **não** é usada.
* E5 A (a mesma técnica das 53 do G-1): os 1.776 texels de alfa 0 tinham RGB (71,112,76) e passam para (255,255,255), a cor dos
  transparentes do JP (100 %). Script: `AG/scripts/g6_orn120_cutin_e5_15dez.py`; saída em `geracao.log`.
* Conferência (medida):
  - os 14.608 texels visíveis e o alfa inteiro são idênticos à versão de 30/11 (RGBA); só os 1.776 texels de alfa 0 mudaram;
  - o codificador da A3 (encode_to_gim P8) decodifica idêntico; 256 cores.
* Simulação OpenGL 2× (a do E5; neste cut-in o resultado é o mesmo em qualquer fundo):

  | | franja escura (px) | franja clara (px, ΔL máx) |
  |---|---|---|
  | JP | 7 | 74 (28,0) |
  | traduzido 30/11 | 85 | 104 (27,3) |
  | final G-6 | 3 | 133 (30,5) |

  A franja escura do lote some. A clara (o mesmo comportamento do JP, que também usa branco nos transparentes) passa de 104 para 133 px,
  acima dos 74 do JP: a arte traduzida tem mais borda em contato com transparência, e a proporção por texel de borda é 0,095 (JP 0,051).
  É o único caso do E5 em que a candidata A fica com franja clara acima do JP; a B (sangramento) não cabe porque a paleta já tem 256 cores.
  Folha: `folhas/G6_CUT_ORN120_JP_30nov_FINAL.png` (JP / 30/11 / final; 1:1, 3× e simulação 2× sobre cinza, preto, vermelho e branco).

## Pendente
* 22NOV_aq: linhas 540 e 541 ficam como estão (aprovação registrada); a linha 453 passa para o PNG final acima.
* PPSSPP na ISO de teste consolidada: ícone e pequeno na lista O.R.E./álbum; cut-in "Pegou!" do ORN120 (franjas em OpenGL 2×).
