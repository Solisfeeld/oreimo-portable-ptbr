# ORN149 PODRE — J com "PODRE" e caveira descidos (04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Pedido do Mike (04/12):** manter a J praticamente final e só descer, juntos e de leve, o lettering PODRE e a caveira, para ocupar melhor
o centro. Desenho, ângulo, tamanho, peso, espaçamento, posição relativa das letras, personagem, mão, fundo e vórtice ficam como na J.

**Estado.**
- Três variantes candidatas: **J_d2**, **J_d3** e **J_d4**, que descem 2, 3 e 4 px. Nenhuma tem aprovação registrada.
- **Nada formalizado:** o manifesto vigente continua o 22NOV_ao com a J (sha256 cb832959…), e a A3, as ISOs e os builds não mudaram.
- A consolidação K3.2 (`../ORN149_definitivos_K3.2_03dez/`) e a J (`../ORN149_definitivos_J_03dez/`) estão intocadas; os SHA256SUMS
  das duas foram conferidos.
- **Pequeno 64×48 e cut-in:** são **SIMULAÇÕES** pelos métodos aprovados, não derivados.
- **PPSSPP:** não testado.

| Variante | ícone sha256 | md5 |
|---|---|---|
| J_d2 | d79279cdcb5bf51500bc75956540bc3eade83b48789105c0e20e6ea1a8e28449 | 5029200ca2ebd37bc3f698c30e02bcb2 |
| J_d3 | 97af9b74b50e81b6e7f2dd0461dd2835f60e4f3f74e1ecdb769d043386fe68a6 | 6e72223733c404a2f24db94409156bc3 |
| J_d4 | 0adaf4499d92f6f550a6470b1c683a27946bc0ecd85758eb07a305081fca7403 | 76e255eec243804c1a703014cb45dfc1 |

## Método (`scripts/podre_lettering_J_desce_04dez.py`)

O pipeline é o mesmo que gerou a J; só muda a posição.

**Controle.** Com dy = 0, o mesmo código reproduz a J **byte a byte**, e os derivados da J saem iguais aos formalizados.

1. **Letras.** As máscaras 8× da J (5 letras) são transladadas de dy px **inteiros**, ou seja dy·8 na grade 8×. Forma, antisserrilhado,
   vãos e ritmo ficam idênticos aos da J: os vãos mínimos são os mesmos nas quatro (P–O 1,70; O–D 1,98; D–R 1,67; R–E 1,46).
2. **Retoques do P.** O pé do P e a fumaça acima dele são retoques que o render protege. Eles descem junto com o P. A região antiga
   recebe o valor do compositor, sem "fantasma".
3. **Caveira.** Desce junto, rígida.
   - Numa zona de 3 px em volta da caveira antiga e da nova, o resultado é a própria J transladada. A zona fica só no campo vermelho,
     onde o fundo do compositor é o mesmo na origem e no destino, e nunca na personagem nem na cópia EN.
   - Por isso a relação O–caveira e D–caveira é idêntica à da J.
   - O lugar que a caveira deixa recebe o vermelho que ficava acima dela na J. Não há inpaint nem cor nova.
   - Na J_d3, um único px trazido da J passaria das 256 cores; ele foi levado à cor mais próxima, com o mesmo alfa 255.
4. **O resto da arte** (personagem, cópia EN e junção cabeça–P) é idêntico à J nas três variantes, exceto a cópia EN na J_d4 (abaixo).

## Medidas (`medidas.json`; folha `Jdesce_6_tabela`)

| | J | J_d2 | J_d3 | J_d4 |
|---|---|---|---|---|
| topo do P / base do E (px) | 7,25 / 64,62 | 9,25 / 66,62 | 10,25 / 67,62 | 11,25 / 68,62 |
| caveira (linhas) | 45–64 | 47–66 | 48–67 | 49–68 |
| P: folga à personagem / à cópia EN (px) | 0,88 / 2,16 | 0,88 / 1,12 | 0,35 / 0,12 | 0,12 / **0,00** |
| caveira: distância à personagem (px) | 3,61 | 2,83 | 2,24 | 2,00 |
| miolo: massa de letra (px²) | 196,7 | 228,3 | 249,0 | 268,3 |
| folga E–"Pegou!" no cut-in (px) | 14,38 | 12,38 | 11,38 | 10,38 |
| cópia EN idêntica à J | — | sim | sim | **não** (a caveira chega à zona da cópia EN) |
| px ≠ J (ícone) | — | 2234 | 2434 | 2619 |

**Em todas as variantes:**
- 0 brancos soltos e 0 furos de 1 px;
- paleta de 256 cores, com transparente (255,255,255,0);
- ciclo GIM idêntico no ícone, no pequeno e no cut-in;
- o "Pegou!" do cut-in é idêntico ao da J.

## Leitura e recomendação

| Variante | Avaliação |
|---|---|
| **J_d2** | **Recomendada.** A descida é sutil e já visível. O P mantém a mesma folga da J em relação à cabeça (0,88 px). A caveira continua com respiro em relação à mão. |
| **J_d3** | Alternativa: ocupa mais o centro. O P fica a 0,12 px do contorno da cabeça (cópia EN), o que deixa a borda vermelha entre os dois muito fina. Conferir na folha 3. |
| **J_d4** | Não recomendada. O P encosta no contorno da cabeça (0,00 px) e a caveira entra na zona da cópia EN perto da mão. |

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `Jdesce_1` | JP × EN × J × J_d2 × J_d3 × J_d4, ícone 1× nos 4 fundos e 3× |
| `Jdesce_2` | ícone 6× |
| `Jdesce_3` | detalhes 10×: junção cabeça–P, fumaça acima do P, O–caveira–mão, base da caveira |
| `Jdesce_4` | simulações do pequeno e do cut-in |
| `Jdesce_5` | mapas de diferença × J |
| `Jdesce_6` | tabela |

## Reprodução

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_lettering_J_desce_04dez.py` (exige esta pasta ausente);
2. `folha_podre_J_desce_04dez.py`.

O resultado é reproduzível: um ensaio em pasta temporária deu os mesmos bytes.

## Se o Mike escolher uma variante

Só com autorização:
1. consolidar a variante escolhida;
2. gerar os derivados (pequeno e cut-in) pelos métodos aprovados;
3. preparar a troca das 3 linhas do ORN149 no manifesto, no mesmo padrão de `../ORN149_definitivos_K3.2_03dez/PREPARACAO_FORMALIZACAO.md`.
