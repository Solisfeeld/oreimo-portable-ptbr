# P07 / E2b — extrator corrigido para o tipo 104 e as 18 falas integradas aos arquivos oficiais (06/12/2026)

Escrito para: Mike e para quem retomar.

* **Autorização:** do Mike, em 06/12 ("COMPLEMENTO — AUTORIZAÇÃO DA IMPORTAÇÃO TEXTUAL"):
  * corrigir a limitação do extrator;
  * garantir que futuras construções não deixem as 18 falas em JP;
  * preservar a revisão editorial antes da integração definitiva.
* **Builds e ISOs:** nenhuma ISO gerada ou alterada, nenhum build executado. Os OBJ foram montados em memória.

## 1. O que mudou

* **Ferramentas oficiais:** receberam o mesmo patch mínimo do E2 (`../extrator_experimental/LEIA-ME.md`).

  | arquivo | mudança |
  |---|---|
  | `ferramentas/oreimo_script.py` | `GAME_TEXT_TYPES = (100, 700, 302, 104)` |
  | `ferramentas/tradfile.py` | `TYPE_NAMES[104] = "fala104"` |
  | `ferramentas/alinhar.py` | 5 pontos: o 104 é tratado como fala (locutor, âncora de id) |
  | `ferramentas/construir.py` | 3 pontos: locutor; quebra; **recusa** um 104 que precise de 2 caixas, para não inserir blocos nem mexer em saltos |

* **`alinhar.py --disco 2`:** acrescentou 20 unidades novas, todas do tipo 104:
  * 18 em `_AKYO_0000A`;
  * 2 na cena de depuração `_AASTARTPOINT`, sem PT e inalcançável no jogo normal.

  Nenhuma unidade existente mudou em nenhum campo. O `alinhamento.csv` ganhou 20 linhas e não perdeu nenhuma; o
  `nomes_aprendidos.tsv` não mudou.
* **As 18 falas em `_AKYO_0000A`:**
  * texto: o da `../PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv`;
  * estado: `ST: rev1`;
  * NT: "P07/E2b 06/12 — … tradução nova revisada pelo Claude …; NÃO é aprovação editorial: revisão do Mike pendente".
* **Backup:** `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/E2B_TIPO104_OFICIAL_06DEZ/`. Contém:
  * as ferramentas antigas (cópia sem fontes, PPSSPP e publicação);
  * as cenas do D2 pós-A6;
  * `alinhamento.csv` e `nomes_aprendidos.tsv`;
  * `SHA256_ANTES.txt`.

## 2. Validação (`../../scripts/e2b_tipo104_oficial.py` → `RESULTADO_E2B_OFICIAL.json`)

| verificação | resultado |
|---|---|
| cenas D2: unidades novas / alteradas / sumidas | 20 (todas 104) / **0** / 0 |
| OBJ D1 (299 cenas), ferramentas novas × antigas | **idênticos** (o patch não muda o D1; 295/299 = entrega, as 4 restantes são a correção M7 já conhecida) |
| OBJ D2 (269 cenas), ferramentas novas × antigas | idênticos, exceto `_AKYO_0000A` |
| OBJ D2 × F14 | 268/269 iguais; o diferente é só `_AKYO_0000A` |
| `_AKYO_0000A` bloco a bloco | 1.128 blocos nos dois; mesmos tipos; **mudam exatamente os 18 blocos 104**; relidos como "Kiririn「…」"/"Kuronyan「…」" em PT; nenhum precisou de 2ª caixa |

## 3. O que falta

* **Revisão editorial do Mike das 18 falas.** A proposta e as justificativas estão no TSV revisado.
* **Ver no jogo** (exige uma ISO autorizada):
  * ramo B, com o save do jogo anterior: checkpoint `D2_22NOV_ap_slot05`;
  * ramo A, sem save: cartão isolado sem NPJH50568;
  * ramo C, jogo anterior completo: exige um save legítimo, sem forjar.
* **`_AASTARTPOINT` (2 unidades de depuração):** ficam em JP. Para tirá-las da contagem, a opção é incluir `_AASTARTPOINT` em
  `DEBUG_SCENES`, o que pede decisão.

## 4. Busca por outros textos ignorados (continuação do E2, 06/12)

* **Entradas do RES.DAT fora de `script/` e `image_*`** (`main_resource`, `omake`, `live2d`):
  * só têm texto JP o `map.dat` (Fluxograma) e o `AlbumList.txt`, nos dois discos, ambos tratados pelo `fluxograma.py` e pelo
    `album.py`;
  * no `live2d` (.moc/.mtn) não há texto JP: o que a varredura acusava era leitura de ASCII como CJK.
* **`fluxograma.construir` em memória:** D1 184 strings trocadas e D2 251, com **0 sem PT** nos dois.
* **`album.construir`:**
  * D1: 87/87;
  * D2: 58/71. Os 13 títulos sem PT são a pendência de conteúdo já registrada na F14 (`PERMANECE_EM_JAPONES.tsv`), não falha do
    extrator.
* **`first.dat`:** só áudio (.hca); os achados são ruído.
* **`PARAM.SFO`:** o título que aparece na lista de jogos do PSP/PPSSPP está em JP nas duas ISOs PT. O EN também o deixou em JP
  (FORMATOS.md §1, "Disco 1 — arquivos que o patch inglês alterou": PARAM.SFO na lista "Iguais"). Não é falha do extrator: é uma decisão pendente, registrada como **AG15** em `../../OCORRENCIAS_06DEZ.tsv`.
* **EBOOT:** inventário no E3 (`../../P04_sim_nao/E3_eboot/`).
