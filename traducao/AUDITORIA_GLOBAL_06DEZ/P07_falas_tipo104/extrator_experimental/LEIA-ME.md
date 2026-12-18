# E2 — auditoria dos tipos de bloco e extrator experimental com o tipo 104 (06/12/2026)

Escrito para: Mike e para quem retomar. Nada oficial foi alterado. Os scripts vigentes (`alinhar.py`, `construir.py`,
`oreimo_script.py`, `tradfile.py`) e as cenas oficiais continuam os mesmos. O patch foi aplicado só nas cópias de
`build/e2_extrator_104/`.

## 1. Auditoria de todos os tipos de bloco (`../auditoria_tipos/`, script `../../scripts/auditar_tipos_bloco.py`)

* **Alcance:** todos os blocos dos OBJs de cena dos dois discos, JP e EN.
* **O que o extrator trata:** só os tipos 100 (fala/narração), 700 (título) e 302 (aviso). O parser conhece também o layout do 104.
* **Método:** cada bloco de tipo não extraído foi varrido em busca de texto UTF-16 com kana/kanji, inclusive em tipos cujo layout o
  parser não conhece. Tabela: `TIPOS_BLOCO_D1_D2.tsv`; textos: `TEXTO_NAO_EXTRAIDO.tsv`.

| tipo | onde aparece texto JP não extraído | natureza |
|---|---|---|
| **104** | **`_AKYO_0000A` (D2): 18 falas** | falas de Kiririn e Kuronyan que dependem do save do jogo anterior (P07). **Único texto jogável não extraído** |
| 104 | `AASTARTPOINT` (D1, 58) e `_AASTARTPOINT` (D2, 2) | cena de depuração do desenvolvedor |
| 103, 105, 1600, 1700 | só nas cenas `AASTARTPOINT`/`_AASTARTPOINT` | menu de depuração ("obter todos os ornamentos", seleção de rota, poses, testes) |
| 407, 501, 502, 1500 | várias | **falso positivo**: dados binários que a varredura lê como CJK; a versão EN do mesmo bloco tem os mesmos bytes |
| 706 | várias | nome de arquivo de vídeo (OIP_OP.pmf etc.), não é texto exibido |

* **Alcance do `AASTARTPOINT`:** nenhuma cena e nenhum dos EBOOTs decriptados cita o nome. No D1, `osc.DEBUG_SCENES` já exclui a
  cena. A cena do D2 se chama `_AASTARTPOINT`, fica fora dessa exclusão e por isso é extraída, com 0 unidades de texto até hoje.
  * **Classificação:** texto de depuração, provavelmente inalcançável no jogo normal. Não há prova formal.
  * Fica registrado. Não foi traduzido.

Fontes **fora** dos OBJs (texto da interface que não vem do roteiro):
* `envpsp.dat`: tratado pelo `envpsp.tsv`.
* `map.dat` (Fluxograma) e `AlbumList.txt`: tratados pelo `fluxograma.py` e pelo `album.py`.
* imagens: manifesto/A3.
* **EBOOT**: はい/いいえ e datas. Ver o E3 (`AG/P04_sim_nao/`).

## 2. As 18 falas (pendência nova, independente das 2.567)

* **Traduções históricas:** nenhuma em PT. A busca cobriu `traducao/`, `AS 232 FALAS`, `Hanabi_textos.csv` e `docs/`.
  * O projeto espanhol não traduziu o D2: o corpus dele tem só o EN.
  * 「んじゃ、そーゆうことで」 (blocos 258, 266 e 304) já tem PT na mesma cena (`@223`, "Então tá, é isso aí."), e esse texto foi reutilizado.
* **Revisão:** `../PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv` (a proposta v1 continua preservada).
  * **263:** passou a incluir o "também" (前作**も**).
  * **302:** 目指して頂戴 virou pedido, não ordem: "Não deixe de tentar completar este aqui também."
  * As outras 16 ficaram sem alteração.
  * **Nomes e termos conferidos:** Kiririn e Kuronyan (`nomes.tsv`; GLOSSARIO l.270); 前作 = "o anterior" (igual ao PT oficial da mesma
    cena); セーブデータ = "dados salvos"; 兄貴 como tratamento = "Aniki" (GLOSSARIO l.39).
  * **Estado:** PROPOSTA REVISADA, aguardando o Mike. Não foi integrada.

## 3. Extrator experimental e regressão (`RESULTADO_E2.json`, script `../../scripts/e2_extrator_104_experimental.py`)

**Patch mínimo,** só na raiz `t104`:
* `GAME_TEXT_TYPES` inclui o 104;
* o 104 é tratado como fala: locutor, âncora de id com o EN e quebra de linha;
* o `tradfile` passa a conhecer o tipo "fala104";
* o construtor **recusa** quebrar um 104 em mais de uma caixa, para não inserir blocos e não mexer nos saltos.

A raiz `base` usa as ferramentas oficiais sem mudança.

| teste | resultado |
|---|---|
| R1 D1: cenas base × t104 | **0 unidades novas, 0 alteradas, 0 sumidas** |
| R1 D2: cenas base × t104 | **20 unidades novas** (18 do `_AKYO_0000A` + 2 da depuração); **0 alteradas**, 0 sumidas. Âncoras por id: 13.519 → 13.537 (as 18 casam com o EN pelo id) |
| R2: cenas oficiais × base realinhada | 0 diferenças nos dois discos (o alinhador é estável) |
| R3: OBJs t104 × base (299 + 269 cenas, modo `--base-jp`) | D1: nenhuma diferença; D2: só o `_AKYO_0000A` |
| R4: `_AKYO_0000A` bloco a bloco | 1.128 blocos nos dois; mesmos tipos; **mudam exatamente os 18 blocos 104**; cada um relido = "Kiririn「…」"/"Kuronyan「…」" com o texto PT; nenhum precisou de 2ª caixa |
| R5: OBJs base × ISO de referência | D2: 131/269 = 22NOV_ap (as 138 restantes são a A6, ver AG11); **D1: 295/299 = entrega** |

**Diferença do D1 no R5:** `BKIR_0107A`, `CKUR_0178A`, `EMAN_0015A` e `EMAN_0041A` saem diferentes da entrega porque o construtor atual
tem a correção M7 de 17/11 (todas as opções da janela de Record 1301 remapeadas). O D1 entregue é anterior à correção. É o defeito
conhecido "Records com destino/contagem errados quando há caixas de continuação"; ver o E13 (D1).

## 4. Teste no jogo dos ramos A, B e C

| ramo | condição (lida no OBJ) | situação |
|---|---|---|
| A | sem save do jogo anterior | **não visto.** Viável com um cartão isolado sem NPJH50568 (cópia de trabalho do ambiente de teste) |
| B | save do jogo anterior encontrado | **visto em 06/12 (s18)**: falas em JP na cena e no Histórico, checkpoint slot05 |
| C | jogo anterior completo | **não visto.** Exige um save legítimo do 1º jogo completo; não será fabricado (regra do Mike: sem forjar desbloqueios) |

Ver as falas **traduzidas** no jogo exige uma ISO com o construtor experimental, o que depende de autorização. Nas ISOs atuais, o
ramo A mostraria as 5 falas em JP.

## 5. Para integrar (cada passo depende do Mike)

1. Aprovar as 18 traduções.
2. Aplicar o patch ao `oreimo_script.py`, `tradfile.py`, `alinhar.py` e `construir.py` oficiais. O diff é a tabela `PATCHES` do script.
3. Rodar o `alinhar.py --disco 2` (cria as 18 unidades e as 2 de depuração) e colocar o PT.
4. Rodar R1–R5 de novo, o `teste_roundtrip` e o `verificar_recursos_finais`.
5. Fazer uma ISO de teste e percorrer os ramos A e B, mais o C se houver um save legítimo.

O D1 não é afetado: no jogo normal, ele não tem nenhum bloco 104.
