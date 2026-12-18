# Métodos reutilizáveis — "Pegou!" limpo, refino localizado do pequeno e lettering com regiões protegidas (ORN149, 02–04/12; revisto nas consolidações da J, da K3.2, da A27m2, da A27m3 e da A27m4)

Documentado para reuso nos demais Records **sem aplicação retroativa**: nenhum outro ORN foi alterado. Aplicar a outro Record só com
pedido e aprovação do Mike, Record a Record, gerando candidata própria.

> **Consolidação da A27m4 (04/12):** §1–§6.11 sem alteração (cópia do documento da consolidação A27m3). Novo: **§6.12**, correção de um px
> de canal que não é defeito pela régua, por pedido explícito do Mike. Passo 4 da A27m4: `scripts/conferir_ORN149_definitivos_A27m4_04dez.py`;
> passo 5: `scripts/folha_ORN149_definitivos_A27m4_04dez.py` (`A27m4_m4_1`–`_10`).

> **Consolidação da A27m3 (04/12):** §1–§6.10 sem alteração (cópia do documento da consolidação A27m2). Novo: **§6.11**, correção pontual de
> canais numa matriz já aprovada artisticamente. Passo 4 da A27m3: `scripts/conferir_ORN149_definitivos_A27m3_04dez.py`; passo 5:
> `scripts/folha_ORN149_definitivos_A27m3_04dez.py` (`A27m3_m3_1`–`_10`).

> **Consolidação da A27m2 (04/12):** §1–§5 sem alteração de conteúdo (cópia do documento da consolidação K3.2). Novo: **§6**, métodos das
> rodadas de 04/12 — translação de posição com controle nulo, objeto protegido movido dentro da cena do compositor, registro de capturas
> pintadas pelo Mike, transferência do terminal de uma letra de referência, render aceito só na área local, recomposição de retoque
> deslocado sobre o fundo limpo, piso de contorno por distância, auditoria de linhagem e a lição dos canais depois de qualquer re-render.
> Na sequência do §3, o passo 4 da A27m2 usa `scripts/conferir_ORN149_definitivos_A27m2_04dez.py` e o 5,
> `scripts/folha_ORN149_definitivos_A27m2_04dez.py` (`A27m2_def_1`–`_11`).

> **Consolidação da K3.2 (03/12):** §1–§4 sem alteração de conteúdo (cópia do documento da consolidação J). Novo: **§5**, métodos da
> rodada K — preenchimento do miolo (`layout_miolo`), classificação e correção dos canais pela régua da referência, leitura correta e
> perfil completo da métrica de vãos do pequeno, auditoria de derivados com canais. Na sequência do §3, o passo 4 da K3.2 usa
> `scripts/conferir_ORN149_definitivos_K3_2_03dez.py` e o 5, `scripts/folha_podre_derivados_K3_2_03dez.py` (`K3.2_deriv_1`–`_11`).

## 1. Composição limpa do "Pegou!" no cut-in

### Problema que resolve
O cut-in aprovado de cada Record (`PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORNk.png`) foi composto
sobre o ícone ANTIGO. Quando o ícone muda, "tirar" o fundo antigo do cut aprovado (operador "sobre" invertido, pixel a pixel) deixa
resíduos nos pixels semitransparentes: pontos rosados ou vermelhos do fundo antigo, cinzas soltos e sombra irregular. O ruído de
quantização do cut aprovado chega a 20 por canal e é amplificado. Foi o que aconteceu com o ORN149 (rascunhos
`_RASCUNHO_podre_derivados_definitivos_02dez_*` e a folha `ORN149_PODRE_pegou_limpo_E_isolado_02dez.png`).

### Princípio
A camada do "Pegou!" é **a mesma em todos os Records do D2**: as `camadas_polidas_k.npz` (forma, letra) são idênticas nos 54. Ela
pode ser reconstruída **sem olhar o fundo antigo**:

| Região | Origem |
|---|---|
| Opacos (`forma ≥ 0,999`: miolo laranja + núcleo do contorno) | bytes do cut aprovado do próprio Record (tipografia e degradê intactos) |
| Contorno parcial + sombra | compositor do disco `ferramentas/disco2_imagens._compor_get_d2`, parâmetros exatos de `_referencia()` |
| Contraformas estreitas (fenda do "u", olho do "e") | mediana px a px dos 56 cut-ins do D2 (opacas → o fundo não entra), tom neutralizado |

Fórmulas (pré-multiplicado, 0–255):
```
s        = 0,51228 · GaussianBlur(roll(forma, dy=2, dx=2), σ=0,4) · (1 − forma)
Pegou_pm = forma · C + (1 − forma) · s · S        C = (255,254,254)   S = (128,8; 126,6; 126,1)
alfa     = forma + (1 − forma) · s
cut_pm   = Pegou_pm + (1 − alfa) · ícone_novo_pm  (opacos = bytes do cut aprovado)
```
Contraformas: componentes (8-vizinhança) em que o modelo fica > 25 acima do **limite superior** dado pelos 56 cut-ins, com 3 px ou
mais e alfa mediano ≥ 250. O limite é o mínimo pré-multiplicado entre os cut-ins de alfa mínimo: o Pegou nunca passa do cut em
nenhum fundo. Conferência: modelo × 56 cut-ins, mediana 0,3 a 1,4 na região parcial.

Quantização: `paleta_refinada` (`podre_derivados_definitivos_02dez.py`). As cores dos opacos ficam fixas; as vagas são escolhidas de
forma gulosa e depois trocadas para minimizar Σ n·erro², o que corta o erro máximo. O transparente fica no do cut aprovado
(221,0,0,0).

### Como reutilizar em outro Record k
1. Trocar em `podre_pegou_limpo_02dez.py`: `MATRIZ` (ícone aprovado de k), `DF.CUT_APROVADO`/`DF.CAMADAS` (do Record k), a chave
   GIM e a pasta de saída. As camadas são as mesmas; conferir com sha256.
2. Rodar e conferir `auditoria_camada`: 1 componente, 0 px rosados, tom neutro. Conferir também `vermelho_do_fundo_antigo_px = 0`.
3. Folha "Pegou!" isolado sobre xadrez, branco e preto (`folha_podre_pegou_limpo_02dez.py`) e cut-in JP × EN × PT.
4. Só candidata. Formalização só com aprovação do Mike.

**Atenção:**
- Sombra nas bordas inferior e direita (y ≥ 124, x ≥ 124): o "consenso" 58/110/19 de 6 px, citado na consolidação anterior, foi
  estimado pelo mínimo entre os 56 cut-ins. Ele vem de um subgrupo fixo de 12 Records.
  - Medido só onde o ícone de fundo é vazio (43–48 cut-ins), a mediana é 79 / 124,5 / 124 / 65 / 26 / 25, próxima da camada limpa.
  - O cut aprovado do próprio ORN149 tem 86 / 126 / 126 / 69 / 25 / 25.
  - **A camada limpa fica como está (opção A).** A comparação A × B está em `RELATORIO_TECNICO.md` §5.
- Quantização: a paleta do cut-in pode não ter um cinza-sombra para cada alfa. No ORN149 (matrizes do anexo 24, F1 e J), o px (127,67) fica com
  81 contra 68,5 da camada. É uma diferença isolada de 12 níveis de alfa (≈5%) num px de sombra cinza; só seria tratada com um ajuste de paleta pedido
  pelo Mike.
- No ORN149 as fendas do "u" e do "e" estavam rosadas no cut aprovado (158,143,141). O método as deixa cinza neutro.

## 2. Refino localizado do pequeno 64×48

### Medição (vale para os Records com pequeno EN retocado)
Comparado ao próprio ícone, o pequeno EN do ORN149 é explicado bem melhor por uma **redução bicúbica em luz linear** do que pela
redução sRGB comum. O pequeno JP é a redução sRGB comum.

| Redução | Erro médio contra o pequeno EN | Só nas letras |
|---|---|---|
| luz linear BICUBIC | 6,44 | 6,90 |
| luz linear LANCZOS | 9,24 | 10,20 |
| sRGB LANCZOS | 10,55 | 14,41 |

Nas letras, isso mantém os traços brancos finos claros: o meio-tom 128 vira 170–180. Antes de reutilizar, medir o mesmo para o Record
em questão. O EN de outro Record pode ter sido feito de outro jeito.

### Método
1. Pequeno base = método dos Records (`records_pequenos.pequeno` + `na_paleta`, base EN), sem mudança.
2. Redução linear: pré-multiplicada, sRGB → linear, BICUBIC 128→48, linear → sRGB. Mesmo método e mesma paleta do EN
   (`pequeno_linear`).
3. **Só no miolo dos traços das letras**: cobertura do branco das letras ≥ 0,65. A cobertura é G/255 dos px opacos da matriz na
   caixa das letras, reduzida por média de área. Nesses px entra o valor da redução linear; o resto fica igual ao pequeno base.
   No ORN149: 113 px com a matriz de 02/12; com a do anexo 24, 135 px de miolo (109 trocam); com a F1, 144 px de miolo (113 trocam); com a J, 145 px de miolo (107 trocam).
4. Não aplicar a redução linear no pequeno inteiro. Ela fecha contraformas (O, D) e engrossa as letras; foi descartada no ORN149.

Para reutilizar: trocar `MATRIZ`, as referências EN e a caixa das letras (`caixa[0:80, 50:128]` no ORN149) em
`podre_pequeno_refino_02dez.py`. Avaliar a folha e só aceitar se houver melhora visual real; senão manter o pequeno base.

**Implementação:** `scripts/podre_derivados_F1_03dez.py`, função `pequeno()`. A J usa o mesmo código, sem cópia nem alteração:
`scripts/podre_derivados_J_03dez.py` só troca as quatro constantes (matriz, máscaras das letras, consolidação anterior, saída).
- Gera a base do zero a partir da matriz nova, em vez de partir do pequeno anterior.
- Usa a mesma redução, o mesmo limiar e a mesma caixa.
- Mede também a brancura no vão entre letras vizinhas, para conferir que o refino não fecha nenhum vão (`vale_entre()`).

## 3. Derivados de uma matriz nova — sequência usada no ORN149 (03/12)

1. Ícone = cópia byte a byte da matriz aprovada, com o sha256 conferido antes e depois. Nunca regerar, requantizar nem filtrar.
2. Pequeno = §2, gerado do zero sobre a matriz.
3. Cut-in = §1 com a camada limpa sem alteração, recomposta sobre a matriz. Opcionalmente, B = variações locais na camada, quantizadas na
   paleta de A; recomendar B só se for mais fiel.
4. Conferência: `scripts/conferir_ORN149_definitivos_J_03dez.py`. Verifica:
   - dimensões;
   - ≤ 256 cores;
   - transparência canônica (ícone = ORN102 formalizado; pequeno = pequeno EN; cut-in = cut do lote_final_c);
   - ciclo GIM formato 5;
   - resíduos do fundo antigo;
   - camada do Pegou;
   - recorte da sombra nas bordas;
   - (J) auditoria do lettering da matriz: regiões protegidas = F1, P × personagem, defeitos;
   - (J) identidade do pequeno e do cut-in A com as simulações já mostradas ao Mike.
5. Folhas: `scripts/folha_podre_derivados_J_03dez.py`, `J_deriv_1` a `J_deriv_10`.
6. Quando a matriz muda, o cut-in difere do anterior também fora da região mudada, só pela escolha das cores vagas da paleta
   (no ORN149: 658 px na F1 e 593 px na J, todos dentro de 18,4 da composição exata). Não é mudança de desenho; conferir pelo erro contra a composição.

## 4. Lettering sobre arte com regiões protegidas (ORN149, 03/12)

Usado para redesenhar letras sem tocar em partes já aprovadas. Implementação em `scripts/podre_lettering_rodada_final_03dez.py`,
`podre_lettering_revisao_total_03dez.py`, `podre_lettering_F1_03dez.py`, `podre_lettering_composicao_03dez.py` e `podre_lettering_desenho_03dez.py`.

### 4.1 Regiões protegidas e oclusão
- **Máscaras 128×128.** Personagem e caveira são desenhadas por cima das letras. Cópia EN, junção, pé do P e fumaça do anexo 22 ficam
  byte a byte.
- **Render.** O render pré-multiplicado entra só onde a saída muda, fora dessas máscaras.
- **Conferência.** Comparar px a px cada região contra a base (`regioes_protegidas_intactas`).
- **Lição do ORN149 (F → F1).** Toda letra redesenhada precisa respeitar também a silhueta de quem fica **por cima** dela, e não só as
  regiões fixas.
  - Na F, a P entrava 3,08 px² na personagem: a letra ficava escondida e perdia a borda vermelha.
  - Conferir sempre: sobreposição (px²) e folga mínima (px) de cada letra contra cada máscara de oclusão.

### 4.2 Fusão de uma letra nova com a antiga (campo de distância)
- Distância d (px) até o conjunto protegido, na grade 8×.
- Letra = sdf⁻¹((1 − w)·sdf(antiga) + w·sdf(nova)), com w = clip((d − 1,6) / 1,4, 0, 1).
- A menos de 1,6 px vale a letra antiga, e o script verifica por assert que não muda nenhum px. Até 3,0 px há transição. Daí em
  diante vale a letra nova.
- A letra nova vem da referência, adaptada com altura, itálico, rotação, traço e deslocamento (`P_AJUSTE`). O alinhamento é o que
  maximiza a coincidência com a letra antiga, com peso 4× junto das zonas fixas.

### 4.3 Adaptação de letras de referência e espaçamento óptico
- **Letra a letra, sem aplicar uma fonte à palavra:**
  - cisalhamento (itálico), rotação e escala para a altura do papel de cada letra;
  - onda orgânica de baixa frequência de 0,22 px;
  - ajuste de peso para a família, traço p50 de ≈ 4,0–4,3 px; a inicial pode ser mais pesada, como o R do ROTTEN.
- **Kerning óptico:**
  - vão médio por linha, limitado a 5 px, com alvo 3,55 (média do ROTTEN);
  - piso de 1,3 px na menor distância;
  - margem direita mínima de 3,5 px.
- **Medidas a registrar:** altura, largura, inclinação, peso p10/p50/p90, contraforma, base, vãos. Também a auditoria de defeitos:
  brancos soltos, buracos de 1 px, componentes < 6 px e alfa parcial cercado de opacos (`auditoria_podre_C_03dez.defeitos`).
- **Referência de desgaste:** usar só a versão limpa da referência. O desgaste vira ruído a 128 px.

### 4.4 Composição e família pelo princípio da referência (rodadas de composição e de desenho, 03/12)
- **Medir a referência antes de propor.** No ROTTEN, mediu-se nas máscaras 8×:
  - altura e traço p50 de cada letra: o peso acompanha o tamanho;
  - raio ao centro do vórtice: as letras alternam dentro e fora do arco;
  - **largura ÷ altura:** é uma família condensada (O 0,74, T 0,71, E 0,55).
  A F1 tinha só o P nessa proporção (0,58).
- **Compositor irmão.** `layout()` em `podre_lettering_composicao_03dez.py`:
  - piso e alvo por letra, piso contra **todas** as letras já postas, guarda de borda esquerda e deslocamento óptico manual em 1/8 px;
  - peso por letra (ajuste por distância);
  - o mesmo compositor, com a SPEC da F1, reproduz a F1 byte a byte (assert). Toda candidata sai da mesma base do anexo 25, com uma
    única reamostragem por letra e **sem render em cadeia**.
- **Condensar sem perder a letra.** `asp` (proporção vertical) aplicado à máscara de origem na mesma reamostragem da colocação:
  - O, D 1,15 e E 1,20;
  - R só 1,06: com 1,15 a contraforma cai para 12,9 px² e fecha no pequeno;
  - a condensação reduz a inclinação medida; conferir e compensar com `th` se for preciso.
- **Critério de aceitação.** Cada candidata é medida em:
  - vãos (menor e médio);
  - contraformas;
  - margem direita;
  - folga da caveira;
  - **brancura nos vãos do pequeno simulado** (`vale_entre`): pior caso ≤ ~130. É o que decidiu entre K1–K13.
- **Furo de alfa no contorno.** Quando um vão entre letras abre junto da borda da arte, o fundo transparente de fora pode "vazar"
  por 1 px no fio vermelho.
  - Detectar: alfa < 64 com os 8 vizinhos ≥ 150 (`tapa_furos` em `podre_lettering_desenho_03dez.py`).
  - Corrigir só esse px: média dos vizinhos levada à cor mais próxima já existente na imagem.
  - Os alfas parciais naturais do contorno (91–127, presentes na F1) não são furos.
  - A H (rodada de composição) tem esse furo sem correção.

## 5. Métodos da rodada K (03/12, noite) — K3.2

Estes métodos também ficam **sem aplicação retroativa**. Não foram aplicados à J, ao D1 nem a outros Records.

### 5.1 Preencher um vazio da composição sem perder o espaçamento da referência (`layout_miolo`, `podre_lettering_K3_2_03dez.py`)
1. **Medir o vazio:** caixa fixa (no ORN149, y 42–77 × x 82–114) e massa de letra dentro dela, em px² das máscaras 8×.
2. **Restrições duras:**
   - folga ≥ 1,25 px da personagem e da caveira;
   - nenhuma letra abaixo da linha da camada do Pegou (y 77);
   - P e regiões protegidas intocados.
3. **Pontuação de cada colocação:** |vão médio − alvo| + 1,5·|menor distância − alvo_menor|, com `alvo_menor` por letra (default 1,85;
   o D do ORN149 usou 2,1).
4. **Faixa aceitável** pela referência (ROTTEN): menores 1,59–2,02 px; amplitude dos menores pequena (ORN149: 0,31).
5. **Checar sempre o pequeno simulado** antes de escolher. No ORN149, o alvo 1,85 fechava o O–D do pequeno (144,8).
6. **Hierarquia:** comparar altura, traço e área da 3ª letra com as da 1ª. No ROTTEN, T/R = 0,77; no ORN149, D/P = 0,91 depois do ajuste.

### 5.2 Canais de contorno entre letras: classificar antes de corrigir (`canais_podre_03dez.py`)
1. **Régua da referência na mesma geometria.** Largura do canal = distância à letra mais próxima + à 2ª, medidas do centro do px nas
   máscaras 8×. Para cada faixa de largura, o alfa mínimo que a referência tem. ROTTEN: < 3 px → 191; 3–4 → 104; ≥ 4 → fios naturais.
2. **Classes, nesta ordem:**
   - antisserrilhado (cobertura de letra > 0,02);
   - quantização (|α − α calculado pelo render| > 16);
   - boca do canal (o componente de α < 128, **8-conexo**, chega a w ≥ 4,5 ou à 2ª letra a > 4 px);
   - fio largo (w ≥ 4);
   - transição de contorno (α ≥ mínimo − **24**);
   - descontinuidade (há filete);
   - furo (não há filete).
3. **Corrigir só** descontinuidade, furo e quantização. Usar a média ponderada por alfa dos vizinhos de contorno **vermelho puro**
   (R ≥ 200, G e B ≤ 16, α ≥ 128), sem letra e sem outro defeito, levada à cor **já existente** mais próxima. Lista explícita px a px no JSON.
4. **Reclassificar depois da correção** usando o alfa NOVO dos px corrigidos (senão o próprio px corrigido aparece como "quantização").
   Conferir que não sobrou ponto escuro isolado.
5. **Armadilhas medidas:**
   - 4-conexidade corta fios diagonais (o vórtice corre na diagonal);
   - sem a margem, um α 190 contra um mínimo 191 vira "defeito";
   - vizinhos rosados de antisserrilhado puxam a cor.
6. **Auditoria nos derivados:**
   - o ícone × "antes dos canais" difere só nos px corrigidos;
   - as ocorrências preservadas ficam byte a byte iguais;
   - no cut-in recomposto, os px corrigidos continuam contorno e os preservados ficam no erro de quantização.

### 5.3 Métrica de vãos do pequeno: leitura correta e perfil completo
- **Leitura.** "Brancura no vão" (`vale_entre`) = G·α/255 no ponto médio do menor segmento entre duas letras vizinhas.
  - **Maior = mais fechado.**
  - Comparar sempre com o miolo das próprias letras (≈ 185–222) e com o pior vão da referência no jogo (ROTTEN O–T 168,5).
  - Um vão só "fecha" perto do miolo.
- **Ponto único engana.** Quando um vão se destaca, medir o **perfil completo** perpendicular ao vão (folha da conferência,
  `perfis.json`):
  - distância geométrica;
  - largura a meia profundidade;
  - profundidade.
- **Fase da grade.** Se a largura é igual à dos outros vãos e só a profundidade muda, é fase da grade: o vão cai alinhado com uma coluna de
  px e sai como 1 px limpo. Não é espaçamento, e não se corrige mexendo nas letras.

### 5.4 Sequência de derivados de uma matriz nova (reafirmada na K3.2)
- **Mesmo código para matrizes diferentes.** A sequência do §3 vale sem mudança de código: `podre_derivados_F1_03dez.py` é reusado
  trocando só 4 constantes (matriz, máscaras, consolidação anterior, saída).
- **Antes de gerar, conferir o método.** Confirmar que o mesmo código reproduz byte a byte os derivados já aprovados da matriz anterior
  (feito na rodada K3.2 para o main e o CUT da J).
- **Depois de gerar, comparar com as simulações.** Exigir identidade pixel a pixel com as simulações mostradas ao Mike.

## 6. Métodos das rodadas de 04/12 (J reposicionada → A27m2)

### 6.1 Mudar só a posição de um lettering aprovado (`podre_lettering_J_desce_04dez.py`, `_refino_04dez.py`)
- **Translação rígida em px inteiros** das máscaras 8× (dy·8, dx·8). Forma, antisserrilhado, vãos e ritmo ficam idênticos por construção.
- **Controle nulo obrigatório:** com deslocamento 0, o mesmo código deve reproduzir a matriz anterior byte a byte, e os derivados dela.
- **Retoques protegidos que pertencem à letra** (pé do P, fumaça do anexo 22) vão junto com ela. A região antiga recebe o valor do
  compositor, sem "fantasma".
- **Acompanhar a diagonal da arte.** Se o contorno vizinho desce na diagonal (cabeça, ombro), descer só na vertical faz a letra ser
  "mordida" pela região protegida. Medir a folga e a área recortada a cada variante.

### 6.2 Mover um objeto protegido (caveira) dentro da cena do compositor
- Mover o fundo e a máscara **na cena**, não colar depois. Assim o compositor o protege na posição nova e não desbasta as letras perto da
  posição antiga.
- Conferir que o fundo na origem e no destino é o mesmo (vermelho uniforme). O lugar liberado recebe esse fundo, sem inpaint nem cor nova.
- Conferir px a px que o objeto é o original transladado (anel de 1 px incluído).

### 6.3 Registro de uma captura pintada pelo Mike (Paint)
- **Busca de escala e de posição.** Escalas inteiras e fracionárias; posição pelo erro mínimo no vizinho mais próximo sobre a parte que
  não mudou (por exemplo, a personagem).
- **Escala inteira exata (6×):**
  - px do ícone = média do miolo 4×4 do bloco 6×6, o que evita as bordas do pincel;
  - pintura que cobre só parte do bloco: usar a média do bloco;
  - levar cada px à cor existente mais próxima e registrar o erro.
- **Contar as diferenças** (> 8 níveis) e só então aplicar. Se aparecerem px fora do que foi pedido, perguntar.
- A captura é feita sobre preto: o alfa vem do vizinho opaco (vermelho cheio) quando o px pintado fecha um furo de contorno.

### 6.4 Terminal de letra a partir de uma letra de referência (pé do P pelo pé do R do ROTTEN)
- Medir a largura da referência por linha a partir do fundo, na máscara 8×.
- Achar a **cintura** comum (mesma altura nas duas letras).
- Abaixo dela, transferir as bordas com a razão das cinturas (aqui ×1,43 na horizontal, 1:1 na vertical):
  borda_P(d) = borda_P(cintura) + razão·(borda_R(d) − borda_R(cintura)).
- Preencher em subpixel e suavizar com σ = 1 na grade 8×. Acima da cintura, nada muda.
- Deixar o retoque antigo de ser protegido, para que o compositor gere brilho e contorno vermelho do terminal novo.

### 6.5 Render aceito só na área local
- Quando só uma parte muda, aceitar o render novo **apenas** até 3 px dos px cujo desenho mudou. Fora disso, ficam os bytes da versão
  anterior.
- Sem isso, a requantização da paleta mexe em px distantes (65 px na A27r) e a auditoria de "só a área mudou" falha.
- Encaixar na paleta existente e registrar quantos px foram levados à cor mais próxima.

### 6.6 Retoque deslocado → recomposição sobre o fundo limpo
- Um retoque pintado sobre o fundo (fumaça do anexo 22) que desce junto com a letra fica desencontrado do vórtice da posição nova e vira
  mancha.
- **Solução:**
  - recompor a área do retoque (peso total) e 1 px em volta (meio peso) com o compositor sobre o **fundo limpo** (vórtice sem letras),
    usando as letras da versão;
  - medir a emenda: salto máximo entre vizinhos que cruzam a borda, sem tocar letra, ≤ p99 da variação natural do vórtice.
- **Evitar:** "touca" de cor uniforme com o perfil de alfa antigo (vira mancha, A27r 1ª tentativa).

### 6.7 Piso de contorno por distância à letra
- Onde riscos escuros do vórtice encostam na letra e quebram o contorno vermelho, aplicar um piso de vermelho por distância à letra igual
  ao contorno das letras da própria matriz (240 / 226 / 178 / 136 a 0,5 / 1 / 2 / 3 px).
- Só até 2,5 px, fora da personagem, composto por cima apenas onde estava mais escuro.
- **Conferir:**
  - borda vermelha em todas as linhas em que a letra fica a ≤ 4 px da personagem;
  - 0 px escuros (vermelho pré-mult. < 150) a ≤ 1,5 px da letra.

### 6.8 Auditoria de uma matriz com retoques à mão: linhagem, não render
- Com retoques à mão, comparar com o render não faz sentido. Conferir a **linhagem**:
  - versão N × N−1 = só os px registrados, com os valores registrados;
  - versão × base = só dentro das áreas de correção salvas (`areas_de_correcao.png`);
  - partes herdadas (caveira, pé, O) iguais à origem.
- **Salvar sempre** as áreas de correção e a lista px a px de cada retoque do Mike (`medidas.json`). É o que torna a auditoria possível.

### 6.9 Lição dos canais: reclassificar depois de QUALQUER re-render
- O reposicionamento (A27) recalculou o contorno das letras e criou 4 px de canal abaixo da régua do ROTTEN, inclusive um furo (α 11)
  no D–R onde a J tinha α 190.
- As rodadas seguintes não passaram por esses px, e o defeito só apareceu na auditoria da consolidação.
- **Regra:** depois de toda translação ou re-render do lettering, rodar a classificação do §5.2 na própria rodada (não só a
  `auditoria_estrita_canais` de alfa < 128) e mostrar o resultado na folha da rodada.
- **Na consolidação de uma matriz já aprovada:** só apresentar ao Mike, sem corrigir, como foi feito aqui (`RELATORIO_TECNICO.md` §2.1).

### 6.10 Sequência de derivados (reafirmada na A27m2)
- `podre_derivados_A27m2_04dez.py` = `podre_derivados_F1_03dez.py` com as mesmas 4 constantes trocadas (matriz, máscaras 8× da A27m —
  os retoques do Mike são de px e não mudam as máscaras —, consolidação anterior J e saída).
- **Exigido e obtido:** pequeno e cut-in A **idênticos byte a byte** às simulações mostradas ao Mike na rodada.

### 6.11 Correção pontual de canais numa matriz aprovada artisticamente (A27m3, 04/12)
- **Quando:** a auditoria de consolidação encontra defeitos de canal (§5.2) numa matriz já aprovada, e o Mike autoriza corrigir **só esses
  px**.
- **Como:**
  - copiar a matriz aprovada;
  - classificar os canais pela régua do §5.2 com o alfa da própria imagem;
  - exigir (assert) que os px classificados como defeito sejam **exatamente** os autorizados;
  - aplicar `canais_podre_03dez.corrige` só a eles, com a cor já existente mais próxima.
- O PNG é RGBA, então gravar a cópia com os px trocados não requantiza nada.
- **Travas:** a diferença final tem de ser exatamente a lista autorizada; nenhuma cor nova; reclassificação com 0
  descontinuidade/furo/quantização; ocorrências naturais byte a byte iguais.
- **Depois:**
  - listar os px de canal **isolados** (α < 200 cercado de α ≥ 200). Fechar um risco pode deixar a ponta dele isolada (o (39,98) da A27m3).
    Se ela não é defeito pela régua, não se mexe; apresenta-se ao Mike;
  - repetir **todas** as verificações da auditoria anterior, sem afrouxar;
  - derivados pelo mesmo pipeline, comparados com os anteriores: o cut-in só pode mudar nos px corrigidos, e o pequeno só perto deles.

### 6.12 Px de canal isolado que não é defeito pela régua (A27m4, 04/12)
- **Quando:** depois de uma correção pontual (§6.11), sobra um px de canal isolado (α < 200 cercado de α ≥ 200) que a régua classifica
  como transição de contorno. Ele só é tocado se o Mike autorizar aquele px específico.
- **Como escolher o valor (sem impor 255):**
  - aplicar o mesmo `canais_podre_03dez.corrige`, com o px na lista explícita por autorização, não pela classe;
  - registrar a vizinhança 3×3 antes e depois, a linha e a coluna do canal;
  - comparar com as alternativas (alfa da J transladada; 255) e com a distribuição de alfa do ROTTEN nos canais da mesma largura
    (`rotten_canais` em `podre_lettering_J_A27m4_04dez.py`);
  - preferir o valor que continua a gradação dos vizinhos sem degrau nem afundamento. No (39,98): vizinhos 238 (esquerda), 252 (acima) e
    255 (abaixo); média 245,2 → cor existente α 246; mediana do ROTTEN em canais de 3–3,5 px = 247.
- **Travas:** diferença × versão anterior = exatamente 1 px; × matriz aprovada artisticamente = exatamente a lista acumulada; nenhuma cor
  nova; 0 defeitos; ocorrências naturais byte a byte; nenhum isolado novo.
- **Auditoria:** repetir as mesmas verificações e adaptar as da correção à nova base (1 px × anterior; lista acumulada × aprovada).
