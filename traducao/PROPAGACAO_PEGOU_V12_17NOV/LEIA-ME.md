# Propagação do "Pegou!" v12 — 17/11 (candidatas isoladas; NADA integrado)

Autorização do Mike (17/11): propagar a v12 escolhida a todos os cut-ins dos dois discos, **sem** integração oficial e **sem** ISO
definitiva. Esta pasta é isolada: nenhum arquivo oficial, construtor, manifesto oficial, candidata anterior, ISO ou SAVEDATA foi
alterado (conferido no fim: `verificar_pre_integracao.py` OK, `SHA256SUMS` da pré-integração OK, cópia congelada da v12 OK,
entrega do Disco 1 md5 53eab298…, CUT_ORN47 oficial md5 39829e50…).

## 1. Reconciliação dos números

| Número citado | O que era |
|---|---|
| **3** amostras v12 | D1 CUT_ORN05, D1 CUT_ORN10, D2 CUT_ORN113 (cópia congelada `pegou_ESCOLHIDA_v12_atual/`) |
| **114** "ainda na v4" | 61 do D1 + 53 do D2 = os cut-ins comuns do grupo H do manifesto, menos as 3 amostras |
| **2** emblemas | D2 **CUT_ORN153** (LUTAR) e **CUT_ORN154** (DEFENDER): são cut-ins "Pegou!" como os outros, com a janela do comando de RPG traduzida; estavam no grupo L com o "Pegou!" **v4** → **precisam da v12** (mesmo letreiro) |
| **121** "cut-ins" | contagem de **arquivos PNG**, não de texturas: 63 (`pegou_v4/d1`) + 56 (`pegou_v4/d2`, incluindo 153/154 com o kana JP) + 2 (`emblema/d2_CUT_ORN15{3,4}_v2.png`) → 153/154 contados duas vezes |
| **119** (PENDÊNCIAS antigo) | 3 + 114 + 2 = texturas únicas a ter a v12 |
| **CUT_ORN47** | o 120º CUT_ORN: fica fora (edição do Mike) |

**Total: 120 texturas CUT_ORN** (D1 64 = CUT_ORN01–64; D2 56 = CUT_ORN100–155), cada uma com 2 ou 3 entradas no RES.DAT JP
(global + cópias por cena: D1 131 entradas, D2 112). Lista completa, sem duplicações: `LISTA_CUT_ORN_COMPLETA.tsv`
(disco, recurso, textura, entradas, função, versão anterior, situação, posição, candidata, md5, sha256, validação, PPSSPP).

| | D1 | D2 | Total |
|---|---|---|---|
| CUT_ORN no disco | 64 | 56 | 120 |
| amostras v12 (inalteradas; reproduzidas byte a byte) | 2 | 1 | 3 |
| propagados v12 (novos) | 61 | 55 (53 + 2 emblemas) | 116 |
| exceção preservada (oficial) | 1 (CUT_ORN47) | — | 1 |
| vistos no PPSSPP | 1 (CUT_ORN01) | 2 (153, 154) | 3 |
| conferidos só na textura | 63 | 54 | 117 |

## 2. Como foi gerado (exatamente a v12)

* `scripts/propagar_pegou_v12.py` importa o gerador congelado **sem alteração** (`RETOMADA…/scripts/pegou_v12.py`,
  md5 conferido com `pegou_ESCOLHIDA_v12_atual/MD5SUMS`; idem v9/v10/v11 e `ajuste_ref5.json`) e monta o mesmo desenho-mestre
  (`mestre_1x.npy` md5 d4efdca0… = congelado; 118 × 44 px, c 0,837, hastes 50 %).
* Prova antes de gravar: reproduz **byte a byte** as 3 amostras (md5 8fbe83d4…, af3c9b47…, a7da1765…); senão aborta.
* Em todos os 120: **camada da letra = o mestre transladado (valor a valor)** e **contorno idêntico** ao do 1º cut-in — mesma
  geometria, espessura, proporção, altura, espaçamento, contorno; cor/degradê/sombra/transparência = os do "Get!" de cada cut-in
  (mesmo caminho do gerador: `ornamentos.estilo_get`/`_compor_get`, libimagequant 256 cores). Nenhuma fonte nova, nenhum outro método.
* Emblemas 153/154: mesma camada e posição; base = ícone LUTAR/DEFENDER aprovado (`recursos/emblema/d2_ORN15x_ornament_v2.png`).
* Reprodutível: segunda execução do zero → os 122 PNGs idênticos (md5).

**Posição** (só translação inteira): o "Get!" JP é o mesmo desenho na mesma caixa em 59/63 (D1) e 56/56 (D2) cut-ins → mesma
posição da amostra aprovada do disco: **D1 X 1, Y 75** (como 05/10), **D2 X 2, Y 78** (como 113). D1 23/28/57 ("Get!" +1, +4 px):
X 2, Y 78; D1 29 (sombra dy 3): X 2, Y 77 — limite do quadro da v12. **D2 117/118/137**: a medição automática do "Get!" estava
contaminada pela arte (a 1ª passada pôs 117/118 8 px acima — `validacao/D2_117_118_137_posicao_pela_mascara_contaminada_ANTES.png`);
conferido visualmente que o "Get!" é o padrão → posição padrão. A medida pixel a pixel do centro visual PT − JP fica registrada
(−0,99…+0,19 px): varia com a arte atrás das letras, não com o "Get!", por isso não decide a posição.

## 3. Exceção: CUT_ORN47 (D1) — OFICIAL PRESERVADA

* Oficial = `build/imagens/pt_ui/CUT_ORN47.gim.png` (md5 39829e50…, na entrega do Disco 1): fonte condensada + edição pixel a pixel do
  Mike de 25/10 (miolos abertos, 138 px — `traducao/disco1/sistema/ref_mike/pegou_ORN47_marcas_mike_1x1.png`). **Não tocada.**
* Candidata v12 isolada: `candidatas/excecoes/CUT_ORN47/CUT_ORN47_v12_candidata.png` (md5 b742aaeb…; X 2, Y 76; "Get!" próprio,
  87 px de largura → regra da v12 + medida pixel a pixel).
* **Conflito comprovado** (`EXCECAO_CUT_ORN47.json`, folha `CUT_ORN47_comparacao_3x.png`): a v12 altera **137 dos 138 px** editados
  pelo Mike (a edição está dentro das letras antigas, que a v12 redesenha) e cobre **+2.105 px** da arte JP (a pulseira de caveiras),
  porque o "Pegou!" v12 tem 118 px e o "Get!" deste ícone 87 px. Não é possível manter a edição e aplicar a v12 ao mesmo tempo →
  **sem substituição automática; decisão do Mike** (manter a oficial / adotar a candidata v12).

## 4. Validação (`validacao/VALIDACAO_D1.tsv`, `VALIDACAO_D2.tsv`)

Por recurso: geometria (camada e contorno idênticos; 118 × 44 medido na PNG — 119 em alguns = 1 px de borda do "!" contado pela cor,
fenômeno já registrado em 16/11), sem corte (contorno e sombra no quadro), fundo fora do letreiro = base (diferença só de quantização:
máx 57 D1 / 51 D2, p99 ≤ 20; a v4 tinha até 40), transparentes continuam transparentes, paleta ≤ 256 cores, **ciclo no formato do jogo
(P8, formato 5 da textura JP) → 0 px diferentes em todos**, entradas no RES.DAT, md5/sha256, comparação com a anterior.
**Resultado: 120/120 aprovados** — 114 "OK" e 6 "OK (nota)": D1 05/20/58 (diferença para a v4 fora dos letreiros = soma das duas
quantizações), D1 14 e D2 144/152 (1–5 px opacos com alfa 226–239, artefato do quantizador do gerador aprovado — a v4 do 152 tinha 12).

**PPSSPP** (`testes/inspecao_grafica/plano_pegou_v12_propagacao.sh`, perfil e SAVEDATA descartáveis, ISOs temporárias feitas das
candidatas D1/F14 só lidas e apagadas; SAVEDATA do projeto INALTERADO): D1 AKYO_0030A → **CUT_ORN01** visto; D2 _GSEN_0024A →
**CUT_ORN153 (LUTAR)** e **CUT_ORN154 (DEFENDER)** vistos — legíveis, sem corte (`validacao/PPSSPP_V12P_*.png`;
entradas trocadas 131 no D1 e 108 no D2, iguais ao R15d; 0 texturas ≠ PNG após decodificar). **Os outros 117 foram conferidos
só na textura — não marcados como testados no jogo.**

## 5. Manifesto (cópia isolada)

`MANIFESTO_IMAGENS_ESCOLHIDAS_v12.tsv` = o oficial (`PRE_INTEGRACAO_17NOV/`, **não alterado**) com: 116 linhas CUT_ORN (114 + 2
emblemas) apontando para a v12 (caminho, md5, sha256, posição, validação, PPSSPP); as 3 amostras inalteradas (só nota de que a
propagação as reproduziu); +1 linha informativa da exceção CUT_ORN47 ("nenhuma troca"). Nenhuma linha fora dos CUT_ORN mudou
(conferido). Contagens: `RESUMO_CONTAGENS.tsv`.

Não mexido nesta rodada: os 9 provisórios, letreiros de missão, acento do Á, CG312A, menus, HUD, traduções, as 2.610 reservadas.

## Arquivos

* `candidatas/D1/` (63), `candidatas/D2/` (56; 153/154 = com o emblema), `candidatas/D2/_sem_emblema/` (153/154 com o kana JP — só
  para a medida), `candidatas/excecoes/CUT_ORN47/`, `candidatas/medidas_d{1,2}.json`, `candidatas/log_d{1,2}.txt`
* `folhas/D{1,2}_2x_NN.png` (JP | anterior | v12, 2×), `folhas/D{1,2}_1x_v12.png` (todas, 1×)
* `scripts/`: `propagar_pegou_v12.py`, `validar_pegou_v12.py`, `excecao_orn47.py`, `folhas_pegou_v12.py`, `manifesto_v12.py`
* `SHA256SUMS` (tudo desta pasta)

Reprodução: `build/venv/bin/python scripts/propagar_pegou_v12.py 1 candidatas` e `… 2 candidatas` (um processo por disco), depois
`validar_pegou_v12.py 1|2`, `excecao_orn47.py`, `folhas_pegou_v12.py`, `python3 manifesto_v12.py`.

## Decisões pendentes do Mike

1. Aprovar (ou não) os 116 propagados (folhas 1× e 2×) para a integração (A9 do procedimento).
2. CUT_ORN47: manter a oficial (recomendado: a edição dele é aprovada e a v12 cobriria a pulseira) ou adotar a candidata v12.
3. Se aprovado: a integração usaria esta cópia do manifesto no passo D1-5/D2-11 (por sobreposição), ainda sem execução.

## Ajuste fino 17/11 (2º pedido do Mike) — ver `ajuste_final/LEIA-ME.md`

LUTAR/DEFENDER com 14 px (altura do kana); posição de D1 23/28/29/57 no topo do "Get!" (os outros 112 intactos, md5 = rodada 1);
ORN118 fica em INGLÊS ("LOVE", decisão do Mike) com acabamento corrigido — a versão "Amor" foi descartada (`ajuste_final/_DESCARTADO_AMOR/`).
O manifesto (oficial e cópia v12) segue apontando para a rodada 1 até a aprovação.

## FINAL (17/11, aprovado pelo Mike) — `final/`

"Pegou!" final (v12 + g 60 % + ×1,077) nos 119 cut-ins; LUTAR/DEFENDER 14 px; ORN118 = "LOVE" EN original; CUT_ORN47 = edição
do Mike (exceção; candidata só isolada em `final/candidatas/excecoes/`). Validação `final/candidatas/VALIDACAO_D{1,2}.tsv`
(120/120); testes `final/TESTES_PPSSPP_FINAL.tsv` (CUT_ORN01, 153, 154 vistos no jogo; demais só textura); folhas `final/folhas/`.
Esta é a versão que o manifesto atualizado (`traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/`) usa. As pastas `candidatas/` (rodada 1),
`ajuste_final/` e `proporcoes/` ficam como histórico.
