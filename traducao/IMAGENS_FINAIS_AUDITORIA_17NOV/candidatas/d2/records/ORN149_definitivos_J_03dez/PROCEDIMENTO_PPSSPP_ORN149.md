# ORN149 PODRE — procedimento de teste no PPSSPP (03/12) — PREPARADO, NÃO REALIZADO

**Estado: o teste no PPSSPP não foi feito.** Não existe ISO de teste com o ORN149 definitivo. A coluna `ppsspp` do 22NOV_ao continua
"não testado no jogo (só textura)" nas três linhas (482, 550, 551).

## 1. Onde o ORN149 aparece no jogo

O ponto foi achado por **leitura do script**: OBJ JP de `_GSEN_0011A` no `build/extraido/disco2_jp/RES.DAT`, lido com
`ferramentas/oreimo_script.py`. Ainda falta confirmar no jogo.

### Caminho até a cena

1. **Prólogo do D2** (`_AKYO_0000A`):
   - Na escolha de destino, durante a narração @946 「ゲー研にでも行くか？」 / PT "Ou dou uma passada no clube de games?", há uma
     janela de 3 linhas para usar um Record (bloco 945, tipo 1301, Record nº 10 = ORN110).
   - Usar o Record nº 10 com □ salta para o bloco 1072, @1072 "......Acho que vou dar as caras no clube de games, pra variar.".
   - O bloco 1091 (703) vai para `_GSEN_0000A`.
   - O próprio prólogo concede o Record 10 nos blocos 344, 430 e 742.
2. **Rota da Sena**: `_GSEN_0000A` → `0001T` → `0002A` → … → `0010A` → **`_GSEN_0011A`** "O mar de fujoshis de Akiba × a minha sanidade".
   - É uma cadeia linear: cada cena tem um único destino 703.
   - O único outro caminho para a cena é o `_AASTARTPOINT`, ponto de início de depuração, que não é acessível no jogo normal.

### Dentro de `_GSEN_0011A` (447 blocos)

| bloco | tipo | o que faz |
|---|---|---|
| @139, @140 | 100 (narração) | 「だってこいつ、腐ってるんだもの。」 / PT "Afinal, ela é fujoshi até o osso." |
| 141, 142 | 604, 202 | efeito sonoro e efeito de tela antes do cut-in |
| **143** | **1000, valor 0x31 = 49, posição (0x80, 0x80)** | **exibe o cut-in "Pegou!" do Record 49 = `CUT_ORN149.gim`** (pasta da cena `000/002image_cutin/`, cópia em `image_cutin/`) |
| **144** | **1300, valor 49** | **concede o Record ORN149**: o ícone e o pequeno passam a existir na lista |
| 145–148 | 704, 704, 1003, 202 | esperas e saída do cut-in |
| 172 | 1301: 1 Record, nº 49, destino 0xC1 = 193, janela de 7 linhas | **janela de uso do ORN149 (□)** durante @173–@175 "N-não quero ir pra esse mundo de homens......" / "Será que pergunto pro Akagi…" / "......Ué, chegou e-mail justo do Akagi." |
| 192 | 702 → 283 | caminho sem usar o Record |
| 193–282 | | ramo de quem usa o PODRE: Sena, @198 "Olha só o corpo musculoso deste personagem!" e seguintes |
| 48, 177 | 1000, valor 56 | outro cut-in da cena, provavelmente `CUT_PCUT01.gim` (o celular/e-mail); **não é o ORN149** |

Notas:
- Entre o início da cena e o bloco 144 **não há salto condicional**: quem joga a cena sempre vê o cut-in e ganha o Record.
- O @437 (腐ったブツ) **não** é o ponto de obtenção: não tem 1000/1300 perto.
- O único 1300 com valor 49 no D2, fora o `_AASTARTPOINT`, é este bloco 144.

## 2. ISO a usar (ainda não existe; gerar só com autorização)

- **Recomendada**: a A3 aplicando o 22NOV_ao completo do D2 sobre a F14, com `--hud`. Mesmo conjunto da simulação
  `execucoes/03dez_D2_completo_hud_22NOV_ao_simulacao`: 232 linhas e 371 entradas no RES.DAT.
  ```
  build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud \
      --iso-base build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso \
      --aplicar --saida build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ao.iso --relatorio <pasta nova em execucoes/>
  python3 testes/verificar_recursos_finais.py build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ao.iso
  ```
- **Espaço**: ~9,3 GB livres em 03/12, e cada ISO tem 1,4 GB.
- **Alternativa mais rápida para o cut-in**: ISO de inspeção (`construir.py --disco 2 --inspecao _GSEN_0011A`) e `teste_cena.py --cenas
  _AKYO_0000A --novo-jogo`.
  - **Risco**: a inspeção troca só o OBJ, não a pasta de cut-ins da cena. Se o jogo procurar `CUT_ORN149` na pasta de `_AKYO_0000A`,
    o cut-in pode não aparecer.
  - Por isso essa ISO serve só para o texto e o fluxo. A conferência do cut-in vale **só** na ISO completa.
- Ainda **não existem checkpoints do D2**: `build/checkpoints/` só tem os do D1. Depois do primeiro percurso até `_GSEN_0011A`, convém
  salvar um checkpoint antes do @139 (`--salvar-checkpoint D2_GSEN_0011A_antes_ORN149`).

## 3. O que conferir (Mike, PPSSPP, resolução nativa 480×272, 1×)

| # | Onde | Conferir |
|---|---|---|
| 1 | `_GSEN_0011A`, logo depois do @140 "Afinal, ela é fujoshi até o osso." | **Cut-in "Pegou!"** (bloco 143). "Pegou!" inteiro, com o contorno branco limpo e a sombra cinza à direita e embaixo. Nenhum ponto rosado ou vermelho em volta das letras. Fenda do "u" e olho do "e" em cinza neutro. PODRE, caveira, vórtice e brilho como no ícone. A animação de entrada e saída igual à do JP. |
| 2 | Logo depois, durante @173–@175 (janela do bloco 172), apertando □ | **Pequeno 64×48** na escolha de Record. P, O, D, R e E legíveis. P separado do O. O e D abertos: o vão O–D é o mais justo do pequeno. Borda vermelha contínua. Enquadramento igual ao EN. Escolher o PODRE deve levar ao ramo 193 (@198 "Olha só o corpo musculoso…"). |
| 3 | Menu de Records / O.R.E. do D2, entrada 腐 / PODRE | **Ícone 128×128**. Legibilidade do PODRE à distância normal. Transparência nas bordas, sem halo. Vórtice, fumaça e borda vermelha entre a cabeça e o P. Personagem igual ao EN. Se a lista também mostrar o pequeno, conferir lá. |
| 4 | O mesmo percurso | **Sem regressões**: as outras falas e cut-ins da cena (o `CUT_PCUT01` do e-mail, blocos 48 e 177), os balões e o HUD. Os outros Records já aprovados (ORN102 e ORN103) continuam iguais. |

**Registro**:
- o que foi visto, onde (bloco e cena) e o resultado vão no **próximo manifesto** (22NOV_ap), coluna `ppsspp` das linhas 482, 550 e 551,
  e no `INDICE_PENDENCIAS_01DEZ.md`;
- sem teste real, nada é declarado validado.

## 4. Opcional: gravação JP de referência (com autorização)

`ferramentas/iso_gravacao_jp.py` hoje é só do D1 (`disco1_jp`, `AKYO_0000A`).

Para gravar o cut-in JP do `_GSEN_0011A` como referência lado a lado, é preciso:
- adaptá-lo ao D2: copiar a pasta inteira `script/_GSEN_0011A/` para a posição de `_AKYO_0000A`, cut-ins incluídos;
- depois rodar `OREIMO_GRAVAR=1 rodar_ppsspp.sh … gravar_cena.py --ate-bloco 150`.

Não foi feito.
