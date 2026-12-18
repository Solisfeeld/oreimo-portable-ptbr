# AG22 — texto ampliado ｛N：…｝ que passa do pé da caixa (D2; achado no jogo em 07/12/2026, noite 3)

## 1. O que foi visto
- **`_GSEN_0025A` @20 (Akagi), na ISO EXP do D2 (s66, `testes/visuais/etapaE_07dez/`).** A cena foi alcançada em jogo contínuo a
  partir da inspeção do `_GSEN_0024A`.
  - PT: "Pra ninguém...... ｛150：como é que eu vou entregar a Sena-chan pra alguéééém!!｝".
  - O construtor quebra a fala em **3 linhas, todas a 150 %** (a 1ª mistura texto normal e ampliado). **A 3ª linha sai cortada pelo
    pé da tela** ("pra alguéééém!!" pela metade): `AG22_GSEN0025A_bloco20_cortada_EXP_sw1x.png`.
  - JP: 「誰にも……＿｛150：瀬菜ちゃんをやれるわけがあるかあああ！！｝」, em 2 linhas (normal + 150 %), que cabem.
- **`_GSEN_0027E` @80 (fim da rota, s65):** "｛110："Não tem como eu entrar＿na Bandai Namco Games"｝＿｛135：FIM!!｝" fica em 3 linhas
  (110 + 110 + 135). O "FIM!!" termina **rente ao pé da tela** (y≈270): legível, mas sem margem (`AG22_GSEN0027E_FIM_rente_EXP_sw1x.png`).
  O JP tem 2 linhas (110 + 135).

## 2. Causa
O construtor já conta a escala na **largura** (`construir.width`), mas a quebra e a divisão em caixas usam 3 linhas por caixa sem
considerar a **altura** das linhas ampliadas. O EBOOT e o mecanismo de quebra não foram alterados (regra do pedido).

## 3. Varredura (só leitura): `AG/scripts/ag22_altura_escala_07dez.py`
A conta, feita nas caixas finais do OBJ da ISO: altura da caixa = soma, por linha, da maior escala daquela linha. O texto fora de
comando conta 100. A calibração usa o JP do mesmo disco.
- **D2, JP:** 368 caixas com escala. As de 3 linhas chegam no máximo a **330**. O máximo geral é 400 ("９９９" a 300 % em 2 linhas).
- **D2, PT (EXP):** 368 caixas com escala; 16 delas com 3 linhas. **Acima de 330 (o máximo do JP para 3 linhas):**

| cena | bloco PT | altura | linhas | situação |
|---|---|---|---|---|
| `_GSEN_0025A` | 20 | 450 | 150+150+150 | **cortada no jogo** |
| `_JDAI_0003A` | 254 e 528 | 405 | 135+135+135 | só por medida (Cenários extras, bloqueados no jogo); provável corte |
| `_CKUR_0017B` | 84 | 400 | 200+100+100 | só por medida |
| `_GSEN_0027E` | 81 (@80) | 355 | 110+110+135 | **visto no jogo: rente ao pé, legível** |
| `_GSEN_0016A` | 58 | 350 | 150+100+100 | só por medida |
| `_FAYA_0030A` | 130 | 340 | 100+120+120 | só por medida |

- **D1:** só 1 caixa com escala, igual ao JP (200). Não há caso no D1.
- Lista: `AG22_D2_EXP.tsv` (acima do máximo geral do JP, 400) e a tabela acima (acima de 330).

## 4. Estado e decisão
- **ABERTO. Nada foi alterado.** As falas, a quebra e o EBOOT estão intactos.
- A correção pede uma decisão de texto e de formato, que é sua. Opções a preparar, se você quiser:
  1. quebra manual (＿/¶) que leve parte da fala para uma 2ª caixa, como o construtor já faz com as caixas de continuação, sem cortar
     conteúdo;
  2. ampliar só o trecho que o JP amplia, deixando o resto em 100 %;
  3. escala PT um pouco menor, se a fala tiver de ficar numa caixa só.
- A conferência no jogo dos 5 casos "só por medida" precisa de inspeção ou de jogo até as falas. O `_JDAI` depende de save.
