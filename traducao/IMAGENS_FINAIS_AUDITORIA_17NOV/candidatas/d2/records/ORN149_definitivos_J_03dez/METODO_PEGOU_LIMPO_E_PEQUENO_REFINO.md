# Métodos reutilizáveis — "Pegou!" limpo, refino localizado do pequeno e lettering com regiões protegidas (ORN149, 02–03/12; revisto na consolidação da J)

Documentado para reuso nos demais Records **sem aplicação retroativa**: nenhum outro ORN foi alterado. Aplicar a outro Record só com
pedido e aprovação do Mike, Record a Record, gerando candidata própria.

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
