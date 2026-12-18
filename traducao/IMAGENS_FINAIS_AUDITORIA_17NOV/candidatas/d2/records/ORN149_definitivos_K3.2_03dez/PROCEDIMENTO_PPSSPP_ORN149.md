# ORN149 PODRE (K3.2) — procedimento de teste no PPSSPP (03/12) — PREPARADO, NÃO REALIZADO

**Estado.**
- O teste no PPSSPP não foi feito.
- Não existe ISO de teste com a K3.2. Ela só pode existir depois da formalização (`PREPARACAO_FORMALIZACAO.md`) e de autorização própria.
- O procedimento da J (`../ORN149_definitivos_J_03dez/PROCEDIMENTO_PPSSPP_ORN149.md`) também não foi realizado.

O ponto do jogo é o mesmo da J: só a arte mudou.

## 1. Onde o ORN149 aparece

Encontrado por leitura do OBJ JP de `_GSEN_0011A`. O detalhe e o caminho completo estão no procedimento da J, §1.

- **Caminho:**
  1. Prólogo do D2 (`_AKYO_0000A`). Na escolha de destino, usar o Record nº 10 (ORN110) com □ durante a narração @946, o que leva ao
     clube de games.
  2. Rota da Sena: `_GSEN_0000A` → … → **`_GSEN_0011A`**, numa cadeia linear.
- **Bloco 143 (1000, valor 49):** cut-in "Pegou!" `CUT_ORN149.gim`, logo depois do @140 "Afinal, ela é fujoshi até o osso.".
- **Bloco 144 (1300, valor 49):** concede o Record ORN149.
- **Bloco 172 (1301):** janela de uso do PODRE (□) durante @173–@175. Usar o Record leva ao ramo 193 (@198 "Olha só o corpo musculoso…").
- Não há salto condicional antes do 144.

## 2. ISO a usar (gerar só com autorização)

```
build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud \
    --iso-base build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso \
    --aplicar --saida build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso --relatorio <pasta nova em execucoes/>
python3 testes/verificar_recursos_finais.py build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso
```

- O nome do manifesto pode mudar se outro item for formalizado antes; ver `PREPARACAO_FORMALIZACAO.md` §4.
- Não existem checkpoints do D2. Convém salvar um antes do @139: `--salvar-checkpoint D2_GSEN_0011A_antes_ORN149`.

## 3. O que conferir (Mike, resolução nativa 480×272, 1×)

| # | Onde | Conferir |
|---|---|---|
| 1 | `_GSEN_0011A`, logo depois do @140 | **Cut-in "Pegou!"** (bloco 143). O "Pegou!" deve ficar idêntico ao da J: contorno branco limpo, sombra cinza, sem rosado em volta, fenda do "u" e olho do "e" neutros. O PODRE em cascata até perto da mão: o E termina acima do "Pegou!" sem tocar. Caveira com respiro em volta do D. Animação como no JP. |
| 2 | Janela do bloco 172 (□) | **Pequeno 64×48** na escolha de Record. P, O, D, R e E legíveis, com ritmo uniforme. O D–R aparece um pouco mais escuro que os outros vãos (fase da grade, decisão do Mike: não alterar); conferir que não parece mais largo. Borda vermelha contínua e enquadramento igual ao EN. |
| 3 | Menu de Records / O.R.E., entrada 腐 / PODRE | **Ícone 128×128**. Hierarquia: o P é a letra principal. Centro preenchido perto da mão e da caveira. Canais vermelhos entre as letras sem pontos claros ou escuros. Borda vermelha entre a cabeça e o P. Sem halo nas bordas. |
| 4 | O mesmo percurso | **Sem regressões**: o cut-in do e-mail (`CUT_PCUT01`, blocos 48 e 177), os balões, o HUD e os Records ORN102 e ORN103. |

**Registro:**
- o que foi visto, onde (cena e bloco) e o resultado vão para a coluna `ppsspp` das linhas 482, 550 e 551 no manifesto seguinte e no
  `INDICE_PENDENCIAS_01DEZ.md`;
- sem teste real, nada é declarado validado.
