# ORN149 PODRE (A27m4) — procedimento de teste no PPSSPP (atualizado 04/12, após a formalização no 22NOV_ap) — PREPARADO, NÃO REALIZADO

**Estado.**
- **O teste no PPSSPP NÃO foi feito.** A coluna `ppsspp` das linhas 482, 550 e 551 do 22NOV_ap continua "não testado no jogo (só textura)".
- A A27m4 foi aprovada definitivamente pelo Mike em 04/12 (`APROVACAO_DEFINITIVA_04DEZ.md`) e formalizada no manifesto **22NOV_ap**
  (`FORMALIZACAO_22NOV_ap.md`). **Não existe ISO de teste** com ela: gerar a ISO exige autorização própria do Mike.
- Os procedimentos da J, da K3.2, da A27m2 e da A27m3 também não foram realizados. Este substitui todos.

## 1. Onde o ORN149 aparece

### 1.1 Confirmado por leitura do script (OBJ JP de `_GSEN_0011A` e do prólogo no `build/extraido/disco2_jp/RES.DAT`, `ferramentas/oreimo_script.py`)

Detalhe completo no procedimento da J, §1 (`../ORN149_definitivos_J_03dez/PROCEDIMENTO_PPSSPP_ORN149.md`).

1. **Prólogo do D2** (`_AKYO_0000A`): na escolha de destino, durante a narração @946 "Ou dou uma passada no clube de games?", usar o
   **Record nº 10 (ORN110) com □** (bloco 945, janela de 3 linhas). Isso salta para @1072 "......Acho que vou dar as caras no clube de
   games, pra variar." e o bloco 1091 leva a `_GSEN_0000A`. O prólogo concede o Record 10 nos blocos 344, 430 e 742.
2. **Rota da Sena:** `_GSEN_0000A` → `0001T` → `0002A` → … → `0010A` → **`_GSEN_0011A`** "O mar de fujoshis de Akiba × a minha
   sanidade" — cadeia linear (cada cena tem um único destino 703).
3. **Dentro de `_GSEN_0011A`:**
   - **Bloco 143** (1000, valor 49): **cut-in "Pegou!"** `CUT_ORN149.gim`, logo depois do @140 "Afinal, ela é fujoshi até o osso.";
   - **Bloco 144** (1300, valor 49): **concede o Record ORN149** (ícone e pequeno passam a existir);
   - **Bloco 172** (1301): **janela da Réplica/Record (□)** durante @173–@175; usar o PODRE leva ao ramo 193 (@198 "Olha só o corpo
     musculoso deste personagem!"); sem usar, o bloco 192 vai para 283;
   - não há salto condicional antes do 144: quem joga a cena sempre vê o cut-in e ganha o Record.
4. **Ícone principal 128×128:** menu de Records / O.R.E., entrada 腐 / PODRE (disponível depois do bloco 144).
5. **Pequeno 64×48:** aparece na janela de escolha de Record (bloco 172).

### 1.2 Ainda NÃO verificado no jogo

- Que o percurso acima chega de fato a `_GSEN_0011A` jogando (não há checkpoint do D2; ninguém jogou esse caminho com a ISO PT).
- Que o cut-in exibido no bloco 143 é a cópia da pasta da cena (`script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim`) ou a global
  (`image_cutin/CUT_ORN149.gim`) — a A3 troca as duas, então ambas mostram a A27m4.
- A aparência real dos três formatos no PPSSPP (escala, filtragem, transparência sobre os fundos do jogo).
- Em que tela o pequeno 64×48 aparece além da janela do bloco 172 (por exemplo, lista de Records na Réplica).

## 2. ISO a usar (gerar só com autorização)

```
build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud \
    --iso-base build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso \
    --aplicar --saida build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso --relatorio <pasta nova em execucoes/>
python3 testes/verificar_recursos_finais.py build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso
```

- A A3 já usa o 22NOV_ap como padrão (`PADRAO = "22NOV_ap"`); o comando acima aplica a A27m4 nas 4 entradas do RES.DAT.
- **Pedir autorização ao Mike antes de gerar a ISO** (1,4 GB; espaço livre ~7,9 GB em 04/12).
- Não existem checkpoints do D2. Convém salvar um antes do @139: `--salvar-checkpoint D2_GSEN_0011A_antes_ORN149`.
- Antes do Mike, rodar o teste automático sem janela (`teste_cena.py` até o bloco 143) e revisar as capturas na folha de contato. Isso
  confere só que o cut-in aparece; não substitui o teste visual.

## 3. O que conferir (Mike, resolução nativa 480×272, 1×)

| # | Onde | Conferir |
|---|---|---|
| 1 | `_GSEN_0011A`, logo depois do @140 | **Cut-in "Pegou!"** (bloco 143). "Pegou!" idêntico ao da J: contorno branco limpo, sombra cinza, sem rosado em volta, fenda do "u" e olho do "e" neutros. PODRE na posição nova (3 px mais baixo que na J): o E termina acima do "Pegou!" sem tocar (folga 11 px). Animação como no JP. |
| 2 | Janela do bloco 172 (□) | **Pequeno 64×48** na escolha de Record. P, O, D, R e E legíveis e com ritmo uniforme. O P–O fica um pouco mais fechado que na J, mas não deve fechar. Borda vermelha contínua e enquadramento igual ao EN. |
| 3 | Menu de Records / O.R.E., entrada 腐 / PODRE | **Ícone 128×128.** O PODRE e a caveira ocupam o centro, como no Paint do Mike. Pé do P arredondado. Luz branca na lateral da haste do P junto da cabeça. Borda vermelha contínua entre a cabeça e o P. Fundo limpo acima do P. Caveira com respiro do O. Sem halo nas bordas. |
| 3a | Idem, de perto | **Canais entre as letras** (os 6 px corrigidos: 5 na A27m3 e o (39,98) na A27m4): o vermelho entre o D e o R, entre o P e o O e entre o O e o D deve ser contínuo, sem risco nem ponto escuro. |
| 4 | O mesmo percurso | **Sem regressões**: o cut-in do e-mail (`CUT_PCUT01`, blocos 48 e 177), os balões, o HUD e os Records ORN102 e ORN103. |

**Registro.**
- O que foi visto, onde (cena e bloco) e o resultado vão para a coluna `ppsspp` das linhas 482, 550 e 551 no manifesto seguinte e para o
  `INDICE_PENDENCIAS_01DEZ.md`.
- Sem teste real, nada é declarado validado.
