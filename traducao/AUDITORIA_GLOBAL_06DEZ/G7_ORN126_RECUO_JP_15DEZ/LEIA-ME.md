# G-7 — ORN126 (D2, `image_ornament/ORN126.gim`): candidata com o recuo do JP (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G7_ORN126_RECUO_JP.md`. **Estado: ✅ APROVADA pelo Mike em 15/12, 22h13 (`AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_ORN126.md`); G-7 ENCERRADO.** O Mike aprovou ciente de que o "!" fica fora da área visível; não recuperar o "!", não reduzir a fonte nem mudar o espaçamento. Reservada para o 22NOV_aq (linha 546); pasta `candidata/` somente leitura.
Nada no manifesto, nenhuma ISO, nada promovido. O aprovado (texto) e os derivados (pequeno, cut-in "Pegou!") não foram tocados.

## Método
* Mesmo gerador do ícone aprovado (`IF/scripts/records_126.py`, 17/11-E): "Garotas otaku, unidas!", Liberation Sans 11 px, 14,9°,
  cinza 102, mesma linha inclinada do EN, paleta do JP. **Única variável: o início do texto ao longo dessa linha.**
* Prova de base: com o início do aprovado (x 17,0), o gerador reproduz `ORN126_ornament.png` (md5 42c8028a…) pixel a pixel.
* Recuo medido com `IF/scripts/medir_recuo_126.py` (ao longo do eixo inclinado; o mesmo que deu JP 8,7 / EN 9,2 / PT 2,2 em 18/11).
  Busca com passo de 0,05 px: **x 23,4 → recuo 8,70 px** (= JP).
* Fora da área do texto, 0 px diferente do aprovado; 255 cores (todas do JP).
* Tipografia, cor, traço, antisserrilhado e linha de base inclinada são os mesmos. Como o texto anda ao longo da linha inclinada, ele
  desce 1,7 px ao ir 6,4 px para a direita, exatamente como no EN.
* Scripts: `AG/scripts/g7_orn126_recuo_jp_15dez.py` (candidata e `medidas_G7.json`) e `AG/scripts/g7_folha_orn126_15dez.py` (folha).

## Resultado (medido; `corte_direita.log`)
| | recuo | último pixel de texto | "!" visível |
|---|---|---|---|
| JP | 8,7 px | x 114 | — |
| EN | 9,2 px | x 106 | — |
| PT atual (aprovado, x 17) | 2,2 px | x 123 | 100 % |
| **candidata (x 23,4)** | **8,7 px** | x 126 | **0 %** |

**Com o recuo do JP, o "!" sai inteiro da área visível.** A área visível termina em x 126 (a coluna 127 é transparente nessa altura).
O "s" de "unidas" fica inteiro (99,9 %), encostado na borda. Mantida assim para conferência, como pedido.

## Arquivos
* `candidata/ORN126_ornament_G7_CAND_recuo_JP_8.7px_x23.4.png`, somente leitura: md5 b54684eac4ca85f12b707ee2aeb4971b,
  sha256 e33984d7d46b43e2e8dad04b4977a05b94dfc9ffdc62b6af1047306c8170de2d.
* `folhas/G7_ORN126_JP_EN_PTatual_recuoJP.png`: JP × EN × PT atual × candidata; 1:1 sobre cinza e xadrez; ×5 sem suavização com a
  medida do recuo (ciano = faixa verde, magenta = 1ª letra, vermelho = recuo); na candidata, o "!" em laranja na margem, fora da textura.
* Variações anteriores do G-7 (18/11, recuo do EN): `IF/candidatas/d2/records/ORN126_ornament_recuo_EN_x23.8.png` e `…x24.3.png`.

## Depois da aprovação
* 22NOV_aq: a linha 546 passa para esta candidata; o pequeno (l.547, md5 ace03604) e o cut-in "Pegou!" de 30/11 (l.459, md5 bcaa264f)
  ficam sem alteração (somente leitura). Hashes completos em `AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv`.
* PPSSPP na ISO de teste consolidada.
