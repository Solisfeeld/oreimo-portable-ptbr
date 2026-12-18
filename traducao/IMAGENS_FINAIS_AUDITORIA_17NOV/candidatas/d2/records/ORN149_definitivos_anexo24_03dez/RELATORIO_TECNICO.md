# ORN149 PODRE — relatório técnico da consolidação do anexo 24 (03/12)

**Matriz:** aprovada pelo Mike em 03/12 (candidata do anexo 24).
**Pequeno e cut-in:** derivados CANDIDATOS. Aguardam a aprovação do Mike; nenhuma aprovação deles foi registrada.
**Não formalizado.** Ficam intocados:
- o manifesto 22NOV_an e a A3 (`PADRAO = "22NOV_an"`);
- o ORN120 e os demais Records;
- o D1, as ISOs e os builds;
- a consolidação anterior `../ORN149_definitivos_03dez/`.

Conferência por `scripts/conferir_ORN149_definitivos_anexo24_03dez.py`, só leitura (`conferencia_tecnica.json`, `resumo_ok = true`).

## 1. Arquivos (0444)

| Arquivo | Estado | Origem | sha256 | md5 | bytes |
|---|---|---|---|---|---|
| `ORN149_ornament.png` | matriz APROVADA | `../podre_lettering_anexo24_03dez/ORN149_ornament_anexo24.png`, cópia byte a byte | 96185d67667e882da57a85cd8c041ebc6205175ad8c8ed95505d2218430b3b83 | ea0e32f61f6efc33c8ff2f18af5cdaf1 | 22787 |
| `ORN149_main.png` | candidato | `../podre_derivados_anexo24_03dez/ORN149_main.png` | f03c208e23624e5172f4205fedc67b304194dd2cced2df253d047b453a107c9b | e5a3c684171cf29cc116ec5c0ee4a1d1 | 5498 |
| `CUT_ORN149.png` (A) | candidato, recomendado | `../podre_derivados_anexo24_03dez/A/CUT_ORN149.png` | 9a49fae1a66faf8efec3857244bdc40bf74568d79e7082710cf16fb838784573 | 0c898b1c953b6b5c8838a0a2dfc351d5 | 22126 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | `../podre_derivados_anexo24_03dez/B/CUT_ORN149.png` | b1a8beeaa7e5177c0e1cb8cfc5ed0dce2496b29bd8c03634c0d60115e69439ed | a1c5bd65588c0d458d9892bd1b3f5b01 | 22124 |

Gerados por `scripts/podre_derivados_anexo24_03dez.py`.
- O ícone não foi regerado, requantizado nem filtrado; o script confere o sha256 antes e depois.
- Os outros arquivos da pasta estão listados em `SHA256SUMS` e `MD5SUMS`.

## 2. Conferência técnica

| Item | Ícone | Pequeno | Cut-in A | Cut-in B |
|---|---|---|---|---|
| Dimensões | 128×128 | 64×48 (colunas 48–63 transparentes) | 128×128 | 128×128 |
| Cores (≤ 256) | 256 | 238 (subconjunto da paleta do pequeno EN) | 256 | 256 (paleta de A) |
| Transparentes | 2926 | 1095 | 2067 | 2067 |
| Cor transparente (única) | (255,255,255,0) | (238,0,0,0) | (221,0,0,0) | (221,0,0,0) |
| Ciclo GIM (formato 5 = P8 da textura JP) | idêntico | idêntico | idêntico | idêntico |

**Transparência canônica.** Segue a convenção já aprovada na consolidação anterior. Cada arquivo tem uma única cor transparente, igual
à do arquivo de referência do seu formato:

| Formato | Referência |
|---|---|
| ícone | ORN102 formalizado |
| pequeno | pequeno EN |
| cut-in | cut aprovado do `lote_final_c_30nov` |

**Integridade do alfa:**
- Ícone: idêntico à matriz.
- Pequeno: só usa valores de alfa do pequeno EN.
- Cut-in:
  - os opacos do "Pegou!" são idênticos byte a byte aos do cut aprovado;
  - fora da zona do Pegou, o cut-in difere da matriz em no máximo 17,0 (pré-mult.), só pelo limite de 256 cores. Antes era 18,5.

**Resíduos do fundo antigo no cut-in:**
- 0 px do vermelho do vórtice antigo fora da forma.
- Fora da zona, 2 px ficam mais perto do ícone antigo do que da matriz. É quantização, em pontos onde os dois quase coincidem.

**Camada do "Pegou!":**
- 1 componente visível e 0 px soltos.
- 0 px rosados ou vermelhos; tom R−GB no máximo 2,42.
- 22 px de contraforma (u, e) neutralizados.
- `camadas/pegou_isolado_A.png` é idêntico à camada.

**Erro de quantização do cut-in em relação à composição:** médio 0,68, máximo 18,4. Antes era 0,71 / 19,0.

## 3. Matriz aprovada: medidas definitivas das letras

Coordenadas em px do ícone 128×128, origem no canto superior esquerdo, centro de px. θ positivo = anti-horário.

| Letra | Centro (y, x) | Caixa y | Caixa x | Área (px) | Eixo principal |
|---|---|---|---|---|---|
| P | 19,54 / 60,46 | 6,81–39,31 | 51,44–72,56 | 344,2 | 111,5° |
| O | 33,31 / 72,06 | 24,31–43,19 | 64,19–80,19 | 146,9 | 129,9° |
| D | 34,07 / 86,88 | 22,69–43,69 | 77,31–94,81 | 180,9 | 114,2° |
| R | 45,86 / 97,98 | 35,69–56,94 | 89,56–105,69 | 156,5 | 105,9° |
| E | 52,98 / 110,11 | 40,69–65,06 | 100,69–120,31 | 181,6 | 112,8° |

**Espaçamento.** Valores em px: menor distância entre as máscaras 8×, e folga horizontal mínima / mediana.

| Par | Aprovadas (cc4b2865) | Anexo 23 | **Final (anexo 24)** | Folga horizontal final (mín. / mediana) |
|---|---|---|---|---|
| P–O | 2,48 | 2,19 | **2,48** | 3,38 / 6,88 |
| O–D | 2,16 | 2,25 | **1,94** | 2,00 / 3,50 |
| D–R | 1,75 | 0,84 | **1,19** | 1,13 / 3,25 |
| R–E | 1,86 | 1,50 | **1,62** | 1,63 / 4,38 |

- O E fica a 7,1 px da borda direita.
- Áreas 8× (px): P 22029, O 9403, D 11577, R 10018, E 11620. São as mesmas das máscaras aprovadas; o R varia ±1 px 8×.

**Transformação do anexo 24.** Aplicada a partir das máscaras aprovadas, com uma única reamostragem:

| Letra | Transformação |
|---|---|
| P | intacta |
| O | intacta |
| D | translação inteira na grade 8×: dy −0,625 |
| R | rotação +5,43° e translação +0,02 / +0,16 px, com 1 reamostragem |
| E | translação inteira na grade 8×: dx −0,5, dy +1,375 |

- **Limiares:** ângulo 0,75°, translação 0,1 px.
- **Rotações residuais:** as de 0,6–0,7° medidas no O, no D e no E não foram aplicadas, conforme pedido. Estão abaixo do ruído de
  medida: o P, que não foi mexido, mede −0,47°.

## 4. Pequeno 64×48 (candidato)

**Método:** refino localizado aprovado em 02/12 (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2), sem nenhum ajuste novo:
- pequeno base dos Records, com base e paleta do pequeno EN;
- valores da redução linear BICUBIC só no miolo dos traços das letras (cobertura ≥ 0,65, caixa [0:80, 50:128]).

**Resultado:**
- 135 px de miolo; 109 trocam em relação à base. No pequeno anterior eram 113.
- 238 cores.
- 1427 px diferem do pequeno anterior (6a9c9398). É esperado, porque a matriz mudou: vermelho 239, personagem do EN, fumaça, pé do P e
  letras. Ver `mapas/mapa_pequeno_novo_x_anterior.png`.
- A redução linear integral continua descartada. Ela fecha as contraformas do O e do D. Fica em
  `camadas/pequeno_ORN149_main_linear_integral_DESCARTADO.png`, só como referência.

**Vãos entre as letras após a redução.** Brancura G·α (0–255) no ponto médio do menor segmento entre letras vizinhas:

| Par | Vão na matriz | Vão a 48 px | Brancura no vão: novo | Brancura no vão: base sem refino |
|---|---|---|---|---|
| P–O | 2,48 px | 0,93 px | 60 | 60 |
| O–D | 1,94 px | 0,73 px | 147 | 133 |
| D–R | 1,19 px | 0,45 px | 126 | 126 |
| R–E | 1,62 px | 0,61 px | 86 | 85 |

**Leitura:**
- O refino não fecha nenhum vão. Só o O–D clareia um pouco (+14), porque o miolo do D encosta no ponto médio.
- D–R é o par mais justo, como na matriz aprovada. A 48 px, o vão é menor que meio pixel e aparece como um meio-tom vermelho-claro
  entre o D e o R, e não como uma coluna escura.
- R–E fica separado.
- Na folha F4 (6×, 12× e 24×), as cinco letras se leem; o O e o D ficam abertos.

## 5. Cut-in 128×128 (candidato A) e comparação A × B dos seis px

**Cut-in A.** Camada limpa do "Pegou!" (`podre_pegou_limpo_02dez/camada_pegou.npz`, sha256 3ea7cb81…), recomposta sobre a matriz:
- Opacos = bytes do cut aprovado.
- Quantização: `paleta_refinada`, com 49 cores fixas (as dos opacos) e 207 vagas.
- Não foi usada a camada antiga contaminada.
- Preservados: tipografia, tamanho, posição, espaçamento, degradê, contorno branco neutro, sombra cinza, contraformas do u/e neutras,
  antisserrilhado e o pé limpo do P do "Pegou!".

**Cut-in B.** É A com só os 6 px de sombra pura no alfa experimental. A cor reta cinza (128,8; 126,6; 126,1) foi preservada.
- Quantização na mesma paleta de A: o cinza-sombra (129,127,126,α) mais próximo; em caso de empate, mantém o valor de A.
- A paleta de A só tem os cinzas α 13 / 25 / 50 / 81 / 93 / 114 / 128 / 131. Por isso B muda só 4 px, e o 58 / 110 / 19 exatos não são
  alcançáveis sem fundir cores de outras regiões. Isso mudaria ~28–30 px do contorno vermelho cada vez e foi rejeitado na rodada
  anterior.

| px (y, x) | camada limpa | mediana dos cut-ins com fundo vazio (n) | cut aprovado do ORN149 | A | B | experimental |
|---|---|---|---|---|---|---|
| (127, 57) | 80,7 | 79,0 (43) | 86 | 81 | 50 | 58 |
| (119, 125) | 126,5 | 124,5 (48) | 126 | 128 | 114 | 110 |
| (117, 126) | 125,4 | 124,0 (47) | 126 | 128 | 114 | 110 |
| (127, 67) | 68,5 | 65,0 (44) | 69 | 81 | 50 | 58 |
| (127, 68) | 31,0 | 26,0 (44) | 25 | 25 | 25 | 19 |
| (87, 127) | 29,5 | 25,0 (46) | 25 | 25 | 25 | 19 |

**Soma de |Δα| nos 6 px:**

| Comparado com | A | B |
|---|---|---|
| cut aprovado do próprio ORN149 | 21 | 79 |
| mediana dos cut-ins com fundo vazio | 26,5 | 65,5 |
| camada limpa | 27,4 | 83,6 |

**Bordas, contra o cut aprovado onde o fundo antigo era vazio** (diferença máxima de alfa):

| Borda | A | B |
|---|---|---|
| inferior | 8,3 | 28,0 |
| direita | 10,5 | 16,0 |

**Origem do valor experimental.** O 58/110 vem de um subgrupo fixo de 12 Records: ORN110, 111, 113, 114, 122, 126, 138, 139, 145, 147,
148 e 150; o ORN125 e o ORN128 entram em dois px. O 19 vem de só 4 Records: ORN111, 122, 139 e 145. Não é o padrão do lettering
aprovado: na maioria dos cut-ins com fundo vazio, o alfa desses px fica perto da camada limpa.

**Recomendação: A.**
- B é menos fiel ao cut aprovado, à maioria dos cut-ins e à própria camada.
- B ainda mudaria a sombra em degraus (50 em vez de 58), por limite de paleta.

**Limitação de A, sem alteração.** Em (127,67), A fica com 81 contra 68,5 da camada.
- A paleta não tem um cinza entre 50 e 81 e quantiza para o mais próximo.
- O cut anterior (43fcc70b) tinha 76 ali.
- É uma diferença de 12 níveis num único px de sombra cinza a 27–32% de opacidade, na última linha da textura. Não se vê nas folhas.
- Não foi tratada, porque exigiria mexer na paleta (ajuste novo, fora do pedido).

## 6. Auditoria visual (folhas em `folhas/`, F1 a F7)

- **Cor:** o vermelho de fundo é (239,0,0), igual ao JP e ao EN, em todos os formatos. O pequeno herda a paleta EN. No cut-in, o
  vermelho da matriz aparece sem o fundo antigo.
- **Personagem, fumaça e iluminação:**
  - a personagem vem do EN (cópia direta, anexo 21);
  - a auréola e a fumaça da cabeça vêm do EN;
  - a fumaça acima do P segue o anexo 22;
  - o brilho vermelho forte no raio 36 tem 1512 px.
- **Junção EN/PT:** costura em x ≈ 47–52, sem degrau visível a 12× (F7: cabeça–P, pescoço, base, mão).
- **Legibilidade:**
  - ícone: PODRE legível a 1×;
  - pequeno: legível a 1×, com D–R justo (§4);
  - cut-in: PODRE e "Pegou!" legíveis.
- **Pé do P (ícone):** cunha lateral curta inspirada no R de ROTTEN, sem gota nem escorrido (F7, 24×).
- **Contornos e cabinhos:** contorno vermelho contínuo e cabinhos ancorados no topo de cada letra, sem halo duplo.
- **Brilho e vórtice:** traços do vórtice contínuos entre as letras, sem restos de letra nas posições antigas.
- **"Pegou!":** limpo, sem rosa nem vermelho, com o pé do P limpo e as contraformas cinza neutro (F6a, F5 a 12×).
- **Regiões semitransparentes:** sombra do Pegou e caudas do contorno sem pontos soltos (F6b).
- **Quantização:** sem bandas novas a 6×.

## 7. O que muda em relação ao manifesto vigente (22NOV_an) — só depois da aprovação dos derivados

| Linha | Hoje no manifesto | Consolidação do anexo 24 |
|---|---|---|
| 550 `image_ornament/ORN149.gim` | `candidatas/d2/records/ORN149_ornament.png` (md5 7ec0669a…) | `ORN149_ornament.png` (md5 ea0e32f6…) |
| 551 `image_main/ORN149.gim` | `candidatas/d2/records/ORN149_main.png` (md5 2e7e3e0d…) | `ORN149_main.png` (md5 e5a3c684…) |
| 482 `CUT_ORN149.gim` | `lote_final_c_30nov/D2/CUT_ORN149.png` (md5 f1cc52eb…) | `CUT_ORN149.png` A (md5 0c898b1c…) |

A consolidação anterior (`ORN149_definitivos_03dez/`, matriz 7bb141d7…) fica substituída por esta e não entra no manifesto.

## 8. Histórico técnico da matriz (02/12 → 03/12)

Matriz de partida: `ORN149_definitivos_03dez/ORN149_ornament.png` (7bb141d7…; R_retoque, aprovada em 02/12). Ela contém:
- a perna do R corrigida pelos anexos 18 e 19 (`podre_R_perna_02dez` → `podre_R_retoque_02dez`): polígono 8× medido no retoque, ponta em
  y ≈ 57,0, bordas retas, erro médio 0,16 px;
- a haste do P;
- as fumaças do D e do R;
- o vórtice com acabamento.

| # | Pasta (candidatas/d2/records/) | Pedido | sha256 | Resultado |
|---|---|---|---|---|
| 1 | `podre_E_posicao_03dez` | anexo 20 | 9d5f15b5… | E: dx −0,75, dy +1,50, sem rotação; R–E 1,57 → 1,86 px. Base do passo seguinte |
| 2 | `podre_vermelho_03dez` | auditoria cromática | 9147d7e1… | vermelho de fundo de (226–228,1,0) para (239,0,0), igual ao JP/EN, alfa idêntico; ΔE76 ao EN de 5,0 para 0,0. Base do passo seguinte |
| 3 | `podre_lado_esquerdo_03dez` | anexo 21 | 60848853… | personagem copiada direto do EN (7217 px, sem reamostrar); máscara de cópia até a costura x ≈ 47–52 (programação dinâmica); junção de 152 px (75/50/25%); a mão também vem do EN (a do PT era 20–25% mais escura); paleta: 366 cores exatas fundidas em 256, com letras, contorno, fumaça e caveira protegidos; primeiro pé do P (base plana). Base do passo seguinte |
| 4 | `podre_fumaca_P_03dez` A/B/C | fumaça acima do P | 09128248… (B) | B = pluma original do R do ROTTEN no lugar da fumaça genérica. B foi a base do anexo 22 |
| 5 | `podre_fumaca_pe_P_anexo22_03dez` | anexo 22 | bdb751b0… | fumaça acima do P retocada (68 px) e cintura do pé do P (17 px). Base do passo seguinte |
| 6 | `podre_pe_P_R_rotten_03dez` | pé do P pelo R de ROTTEN | cc4b2865… | cunha lateral côncava, +1,0 px à direita, sem gota; 8 px. Base dos anexos 23 e 24 |
| 7 | `podre_E_desce_03dez` A–D | E +0 / +0,5 / +1 / +1,5 px | aecbb147… / d7540592… / 3af89ad7… | desconsiderado pelo Mike; preservado |
| 8 | `podre_lettering_anexo23_03dez` | anexo 23 | e93fae7e… | O +9,85°, R +10,17°, E +5,14°; D–R 0,84 px. Substituído pelo anexo 24 |
| 9 | `podre_lettering_anexo24_03dez` | anexo 24 | **96185d67…** | §3. **APROVADA como matriz definitiva** |
| 10 | `ORN149_sombra_borda_03dez` | 6 px de sombra (matriz anterior) | d17e8a06… | não recomendada; refeita aqui como B |
| 11 | `podre_derivados_anexo24_03dez` | derivados do anexo 24 | — | esta consolidação |

O histórico de 01–02/12 (reconstrução, letras v1, híbridas, vórtice, fumaça D/R, P/O, perna do R, Pegou limpo, refino do pequeno) está
em `../ORN149_definitivos_03dez/` e no tar desta pasta.
