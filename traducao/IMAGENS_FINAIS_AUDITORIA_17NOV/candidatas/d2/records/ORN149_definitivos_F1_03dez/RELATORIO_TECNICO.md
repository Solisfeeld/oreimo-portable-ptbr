# ORN149 PODRE — relatório técnico da consolidação da matriz final F1 (03/12)

**Matriz (ícone 128×128):** F1, **aprovada definitivamente pelo Mike em 03/12**. O trabalho artístico do ícone está encerrado.
**Pequeno 64×48 e cut-in 128×128:** derivados CANDIDATOS. Aguardam a aprovação do Mike; nenhuma aprovação deles foi registrada.
**Não formalizado.** Ficam intocados:
- o manifesto 22NOV_an (sha256 6767f39f…) e a A3 (`PADRAO = "22NOV_an"`);
- o ORN120 e os demais Records;
- o D1, as ISOs e os builds;
- as consolidações anteriores `../ORN149_definitivos_03dez/` e `../ORN149_definitivos_anexo24_03dez/` e todas as pastas de candidatas.

Conferência por `scripts/conferir_ORN149_definitivos_F1_03dez.py`, só leitura (`conferencia_tecnica.json`, `resumo_ok = true`).

## 1. Arquivos (0444)

| Arquivo | Estado | Origem | sha256 | md5 | bytes |
|---|---|---|---|---|---|
| `ORN149_ornament.png` | matriz final APROVADA | `../podre_lettering_F1_03dez/ORN149_ornament_F1.png`, cópia byte a byte | 0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a | e063d6939ba237588f2124bb437bb9de | 23132 |
| `ORN149_main.png` | candidato | `../podre_derivados_F1_03dez/ORN149_main.png` | b43d0b1c38a5dc722c5d465e96de577deb576dc7c14390616ef3c419e1939ea2 | 5b8ec1f5ee4662e4c939b08b2a11d8b7 | 5500 |
| `CUT_ORN149.png` (A) | candidato, recomendado | `../podre_derivados_F1_03dez/A/CUT_ORN149.png` | ce085b813bdffec8c8416eb2fdbfaaabd883beba5e3885f4088f8b17bb6c743c | 9e457e95f17774ed164c9b5f5e64b4d7 | 22751 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | `../podre_derivados_F1_03dez/B/CUT_ORN149.png` | d12203bcd831b09331f71e1fd1a78a994b9e233210c8ab49cf59642ff9612733 | cdfc246c0031697a75635594b4994cc0 | 22751 |

Gerados por `scripts/podre_derivados_F1_03dez.py`, o mesmo pipeline dos derivados do anexo 24. Só mudaram a matriz, as máscaras das
letras (as da F1) e a consolidação usada como "anterior" nas comparações.
- **F1 preservada byte a byte.** Não foi regerada, requantizada, redesenhada, reposicionada nem filtrada. O script confere sha256 e
  md5 antes de começar e compara os bytes depois da cópia. A conferência confere de novo.
- Os outros arquivos da pasta estão listados em `SHA256SUMS` e `MD5SUMS`.

## 2. Conferência técnica

| Item | Ícone | Pequeno | Cut-in A | Cut-in B |
|---|---|---|---|---|
| Dimensões | 128×128 | 64×48 (colunas 48–63 transparentes) | 128×128 | 128×128 |
| Cores (≤ 256) | 256 | 236 (subconjunto da paleta do pequeno EN) | 256 | 256 (paleta de A) |
| Transparentes | 2917 | 1096 | 2256 | 2256 |
| Cor transparente (única, canônica) | (255,255,255,0) | (238,0,0,0) | (221,0,0,0) | (221,0,0,0) |
| Ciclo GIM (formato 5 = P8 da textura JP) | idêntico | idêntico | idêntico | idêntico |

**Transparência canônica.** É a mesma convenção das consolidações anteriores:

| Formato | Referência |
|---|---|
| ícone | ORN102 formalizado |
| pequeno | pequeno EN |
| cut-in | cut aprovado do `lote_final_c_30nov` |

**Integridade do alfa:**
- Ícone: idêntico à F1.
- Pequeno: só usa valores de alfa do pequeno EN.
- Cut-in:
  - os opacos do "Pegou!" são idênticos byte a byte aos do cut aprovado;
  - fora da zona do Pegou, o cut-in difere da matriz em no máximo 17,0 (pré-mult.), só pelo limite de 256 cores.

**Resíduos do fundo antigo no cut-in:**
- 0 px do vermelho do vórtice antigo fora da forma.
- Fora da zona, 2 px ficam mais perto do ícone antigo do que da matriz. É quantização, em pontos onde os dois quase coincidem. O
  número é o mesmo da consolidação anterior.

**Camada do "Pegou!"** (`camada_pegou.npz`, sha256 3ea7cb81…, sem alteração):
- 1 componente visível e 0 px soltos.
- 0 px rosados ou vermelhos; tom R−GB no máximo 2,42.
- 22 px de contraforma (u, e) neutralizados.
- `camadas/pegou_isolado_A.png` é idêntico à camada.

**Erro de quantização do cut-in em relação à composição exata:** médio 0,69, máximo 18,4. No anexo 24 era 0,68 / 18,4.

## 3. Matriz final F1: medidas tipográficas definitivas

Coordenadas em px do ícone 128×128, origem no canto superior esquerdo. "Peso" é a espessura do traço nas cristas (p10/p50/p90). A
contraforma é a área interna, em px².

| Letra | Centro (y, x) | Altura | Largura | Inclinação | Peso p10/p50/p90 | Topo–base | Contraforma |
|---|---|---|---|---|---|---|---|
| P | 20,73 / 60,83 | 32,75 | 19,00 | 21,1° | 3,55 / 4,78 / 6,97 | 7,25–40,0 | 45,8 |
| O | 30,86 / 74,04 | 19,38 | 16,62 | 37,6° | 2,75 / 3,95 / 5,29 | 21,62–41,0 | 53,9 |
| D | 30,56 / 90,09 | 24,00 | 19,62 | 25,4° | 3,18 / 4,19 / 4,47 | 18,5–42,5 | 68,0 |
| R | 45,03 / 100,52 | 22,38 | 17,12 | 15,3° | 2,87 / 4,03 / 4,50 | 34,12–56,5 | 16,3 |
| E | 51,97 / 112,94 | 24,00 | 19,38 | 23,1° | 2,53 / 4,14 / 4,67 | 40,0–64,0 | — |

**Vãos ópticos.** Menor distância entre as máscaras 8× e vão médio por linha, limitado a 5 px. O alvo é 3,55, a média do ROTTEN.

| Par | Menor | Vão médio |
|---|---|---|
| P–O | 1,33 | 4,53 |
| O–D | 2,02 | 3,59 |
| D–R | 1,51 | 3,54 |
| R–E | 1,38 | 3,77 |

- O E fica a 5,12 px da borda direita.
- **Ondulação:** as bases 40,0 / 41,0 / 42,5 / 56,5 / 64,0 repetem a estrutura do ROTTEN: três letras na base, depois a descida (ROT/TEN).

**P × personagem:**
- sobreposição 0 px²;
- folga de 0,88 px, igual à da C;
- borda vermelha preservada.

Na F havia 3,08 px² de sobreposição em y 33–38 e folga 0. A F1 difere da F em 34 px do ícone (928 px na grade 8×), todos na haste
junto da cabeça.

**Regiões protegidas:** personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 ficaram byte a byte.
- A personagem tem 4585/4585 px iguais aos da C.
- Desses, 4448 são iguais ao EN original. Os outros 137 são as correções de vermelho aprovadas antes.

**Anel da fumaça do anexo 22** (2 px em volta): 16 px mudam em relação à C. Os 4 acima de 20 níveis são todos vermelho (239,0,0)
translúcido, e só o alfa muda:

| px (y, x) | alfa C → F1 |
|---|---|
| (2, 71) | 44 → 69 |
| (3, 72) | 66 → 44 |
| (4, 72) | 57 → 91 |
| (11, 72) | 178 → 131 |

**Paleta da F1:**
- 234 cores fixas + 22 vagas, erro médio 1,66;
- 147 opacos levados à cor opaca mais próxima, para não abrir alfa;
- brilho vermelho forte no raio 36: 1556 px;
- vermelho (239,0,0): 6128 px.

**Limpeza:** 0 brancos soltos, 0 buracos de 1 px, 0 componentes < 6 px (`parametros/auditoria_defeitos_F1.json`).

## 4. Pequeno 64×48 (candidato)

**Método:** refino localizado aprovado em 02/12 (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2), sem nenhum ajuste novo:
- pequeno base dos Records, com base, paleta e enquadramento do pequeno EN;
- valores da redução linear BICUBIC só no miolo dos traços das letras (cobertura ≥ 0,65, caixa [0:80, 50:128]).

**Resultado:**
- 144 px de miolo; 113 trocam em relação à base.
- 236 cores.
- 404 px diferem do pequeno anterior (anexo 24, f03c208e…). A diferença fica só no lettering; ver `mapas/mapa_pequeno_novo_x_anterior.png`.
- O pequeno é idêntico, byte a byte, à simulação da folha 4a da F1 que o Mike já viu (`SIMULACAO_pequeno_64x48_nao_e_derivado.png`).
- A redução linear integral continua descartada, porque fecha as contraformas do O e do D. Fica em
  `camadas/pequeno_ORN149_main_linear_integral_DESCARTADO.png`, só como referência.

**Vãos entre as letras após a redução.** Brancura G·α (0–255) no ponto médio do menor segmento entre letras vizinhas:

| Par | Vão na matriz | Vão a 48 px | Brancura no vão: novo | Brancura no vão: base sem refino |
|---|---|---|---|---|
| P–O | 1,33 px | 0,50 px | 147 | 139 |
| O–D | 2,02 px | 0,76 px | 112 | 113 |
| D–R | 1,51 px | 0,57 px | 108 | 106 |
| R–E | 1,38 px | 0,52 px | 127 | 121 |

**Leitura (folha `F1_deriv_4`, a 6×, 12× e 24×):**
- As cinco letras se leem, com o O e o D abertos e o R e o E separados.
- O refino não fecha nenhum vão; ele muda no máximo 8 níveis.
- **Ponto de atenção:**
  - O P–O é o par mais justo a 48 px (0,5 px de vão).
  - O ponto mais próximo, entre a barriga do P e o alto do O, vira um meio-tom rosado, e não uma coluna vermelha.
  - O pequeno EN tem o mesmo efeito entre o R e o O do ROTTEN. A leitura não muda.
  - Isso vem da matriz aprovada (vão de 1,33 px), não do método. Mexer exigiria um ajuste artístico novo, fora do pedido.
  - Conferir no PPSSPP.

## 5. Cut-in 128×128 (candidato A) e a pendência técnica dos seis px

**Cut-in A.** Camada limpa do "Pegou!" (`podre_pegou_limpo_02dez/camada_pegou.npz`, sha256 3ea7cb81…), recomposta sobre a F1:
- Composição: `cut_pm = Pegou_pm + (1 − alfa)·F1_pm`.
- Opacos = bytes do cut aprovado.
- Quantização: `paleta_refinada`, com 49 cores fixas (as dos opacos) e 207 vagas, erro médio 0,68.
- Não foi usada a camada antiga contaminada pelo fundo.
- Preservados:
  - tipografia, tamanho, posição, espaçamento e degradê;
  - contorno branco neutro e sombra cinza;
  - contraformas do u e do e neutras;
  - antisserrilhado e o pé limpo do P do "Pegou!".

**Cut-in B.** É A com só os 6 px de sombra pura no alfa experimental. A cor reta cinza (128,8; 126,6; 126,1) foi preservada.
- **Mesma paleta de A**, para a comparação ser justa: o cinza-sombra (129,127,126,α) mais próximo; em caso de empate, mantém o de A.
- A paleta só tem os cinzas α 13 / 25 / 50 / 81 / 93 / 114 / 128 / 131. Por isso B muda só 4 px, e o 58 / 110 / 19 exatos não são
  alcançáveis sem fundir cores de outras regiões.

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

**Origem do valor experimental:**
- O 58/110 vem de um subgrupo fixo de 12 Records: ORN110, 111, 113, 114, 122, 126, 138, 139, 145, 147, 148 e 150. O ORN125 e o
  ORN128 entram só nos dois px de 110.
- O 19 vem de só 4 Records: ORN111, 122, 139 e 145.
- Na maioria dos cut-ins com fundo vazio (43–48 por px), o alfa desses px fica perto da camada limpa.

**Resultado: a pendência fica resolvida com A** (camada limpa sem alteração).
- **Fidelidade.** A é mais fiel ao cut aprovado do ORN149, à mediana dos cut-ins e à camada limpa, em todos os critérios medidos.
- **Quantização.** B mudaria a sombra em degraus (50 em vez de 58, 114 em vez de 110), por limite de paleta. Forçar o valor exato
  mudaria a paleta e ~28–30 px do contorno vermelho; isso já foi rejeitado.
- **Matriz.** Os seis px não dependem da matriz: o ícone é vazio neles nas duas versões. O resultado é o mesmo do anexo 24 e não foi
  forçado.

**Limitação de A, sem alteração.** Em (127,67), A fica com 81 contra 68,5 da camada.
- A paleta não tem cinza entre 50 e 81.
- São 12 níveis num único px de sombra a 27–32 % de opacidade, na última linha da textura. Não se vê nas folhas.

**Cut A × cut anterior (anexo 24):** 2631 px diferentes.
- **1973 estão na região que a matriz mudou** (lettering da rodada final e P da F1).
- **658 estão fora dela.** É só a escolha das 207 cores vagas da paleta, que muda quando a imagem muda. Os dois ficam dentro de 18,4
  da composição exata, mas, como erram em sentidos opostos, a diferença entre eles chega a 31,6 em poucos px (47 acima de 8). Não
  há mudança de desenho.

## 6. Auditoria final dos três formatos (folhas em `folhas/`, `F1_deriv_1` a `F1_deriv_8`)

| Item | Resultado |
|---|---|
| Fidelidade ao JP/EN | PODRE (腐 / ROTTEN) com a mesma composição: personagem, caveira, vórtice, brilho, fumaça; vermelho (239,0,0) igual ao JP/EN em todos os formatos |
| Identidade da F1 | ícone byte a byte (sha256 e md5 conferidos duas vezes) |
| Legibilidade do PODRE | ícone a 1× nos quatro fundos; pequeno a 1× (P–O justo, §4); cut-in com PODRE e "Pegou!" legíveis |
| P × personagem | folga de 0,88 px; borda vermelha entre a cabeça e a haste nos três formatos (`F1_deriv_7`, `F1_deriv_8`) |
| "Pegou!" | integrado sobre a F1, limpo, sem rosa nem vermelho, contraformas cinza neutro, pé do P limpo (`F1_deriv_5`, `F1_deriv_6a`) |
| Contornos e sombras | contorno vermelho contínuo e cabinhos ancorados; sombra do Pegou sem pontos soltos (`F1_deriv_6b`) |
| Transparências | uma cor transparente por formato, a canônica; xadrez sem halo nos três formatos |
| Resíduos e halos | 0 px do vórtice antigo; nenhum halo branco ou vermelho nos quatro fundos |
| Quantização | sem bandas novas a 6×; erro do cut-in médio 0,69 |
| Técnica | dimensões, ≤ 256 cores, alfa, GIM 5, hashes: §2 |

## 7. O que muda no manifesto vigente (22NOV_an) — só depois da aprovação dos derivados

| Linha | Hoje no manifesto | Consolidação da F1 |
|---|---|---|
| 550 `image_ornament/ORN149.gim` | `candidatas/d2/records/ORN149_ornament.png` (md5 7ec0669a…) | `ORN149_ornament.png` (md5 e063d693…) |
| 551 `image_main/ORN149.gim` | `candidatas/d2/records/ORN149_main.png` (md5 2e7e3e0d…) | `ORN149_main.png` (md5 5b8ec1f5…) |
| 482 `CUT_ORN149.gim` | `lote_final_c_30nov/D2/CUT_ORN149.png` (md5 f1cc52eb…) | `CUT_ORN149.png` A (md5 9e457e95…) |

As consolidações anteriores (`ORN149_definitivos_03dez/`, `ORN149_definitivos_anexo24_03dez/`) ficam substituídas por esta. Elas não
entram no manifesto e não foram apagadas.

## 8. Evolução completa do ORN149 (01/12 → 03/12)

### 8.1 Base, fundo e vórtice (01–02/12) — detalhes em `../ORN149_definitivos_03dez/` e no tar daquela pasta

**Ponto de partida:**
- a arte PT aprovada em 18/11, editada pelo Mike;
- `podre_preenchimento_01dez` e `podre_contorno_02dez`: letras com mais branco, porque o contorno estava mais grosso que o do ROTTEN.

**Lettering refeito do zero e fundo reconstruído:**
- `podre_reconstrucao_02dez` reconstruiu o lettering do zero sobre a arte limpa do Mike. Foi descartada como direção artística.
- Seguiram-se as propostas por peças do ROTTEN (`podre_composicao_02dez`) e pelas letras da referência do Mike (`podre_referencia_02dez`).
- `podre_fundo_definitivo_02dez` montou sobre o fundo definitivo do Mike, em camadas independentes: fundo ← contorno + fumaça ← letras.
- `podre_fundo_reconstruido_02dez` **reconstruiu o fundo do zero** a partir da arte limpa, em alta resolução (972 px, ≈ 7,13 px por
  px do ícone), com uma única redução para 128 e uma única quantização.

**Vórtice:**
- `podre_refino_vortice_02dez`: refino do vórtice;
- `podre_vortice_acabamento_02dez`: ligação entre o brilho central e os braços;
- `podre_vortice_en_02dez` (vórtice e fumaça pelo ROTTEN): rejeitado;
- `podre_fumaca_P_02dez`: brilho recolhido ao círculo azul e perna do P.

**Lettering de 02/12:**
- borda pelo ROTTEN (`podre_borda_en_02dez`);
- peso do O (`podre_o_peso_02dez`);
- híbridas, com o rabinho do R e o E ajustado (anexo 6);
- rodada P/O/cabelo (anexo 9);
- cabinhos de fumaça (`podre_letras_cabinhos_02dez`) e polimento com P vertical;
- R mais alto (`podre_R_final_02dez`), microacabamento e limpeza da fumaça do D e do R;
- variantes experimentais: a E escolhida;
- desenho das letras da 1ª versão (`podre_letras_v1_02dez`) e haste do P;
- perna do R pelo retoque do Mike (anexos 18–19, `podre_R_retoque_02dez`).

O R_retoque foi a matriz aprovada em 02/12 (7bb141d7…).

**Derivados de 02/12:**
- **"Pegou!" limpo** (`podre_pegou_limpo_02dez`): camada reconstruída sem o fundo antigo;
- **refino localizado do pequeno** (`podre_pequeno_refino_02dez`).

Foram consolidados em `ORN149_definitivos_03dez/`.

### 8.2 Correções sobre a matriz de 02/12 (03/12, manhã) — detalhes em `../ORN149_definitivos_anexo24_03dez/RELATORIO_TECNICO.md` §8

| # | Pasta | Pedido | sha256 | Resultado |
|---|---|---|---|---|
| 1 | `podre_E_posicao_03dez` | anexo 20 | 9d5f15b5… | E reposicionado |
| 2 | `podre_vermelho_03dez` | **correção de cor** | 9147d7e1… | vermelho de fundo de (226–228,1,0) para (239,0,0), igual ao JP/EN; ΔE76 ao EN de 5,0 para 0,0 |
| 3 | `podre_lado_esquerdo_03dez` | anexo 21 | 60848853… | **recuperação da personagem do EN**: cópia direta de 7217 px, sem reamostrar. **Máscara de cópia** até a costura em x ≈ 47–52 (programação dinâmica). **Junção** de 152 px (75/50/25 %). Mão do EN |
| 4 | `podre_fumaca_P_03dez` A/B/C | fumaça acima do P | 09128248… (B) | pluma do R do ROTTEN |
| 5 | `podre_fumaca_pe_P_anexo22_03dez` | anexo 22 | bdb751b0… | **refino da fumaça** acima do P e cintura do pé |
| 6 | `podre_pe_P_R_rotten_03dez` | pé do P | cc4b2865… | cunha lateral pelo R do ROTTEN |
| 7 | `podre_E_desce_03dez` A–D | descer o E | — | desconsiderado pelo Mike |
| 8 | `podre_lettering_anexo23_03dez` | anexo 23 | e93fae7e… | rotação de O, R e E |
| 9 | `podre_lettering_anexo24_03dez` | anexo 24 | 96185d67… | aprovada como matriz e consolidada em `ORN149_definitivos_anexo24_03dez/` |
| 10 | `ORN149_sombra_borda_03dez` | os 6 px (1ª medição) | d17e8a06… | não recomendada |

**Máscaras de oclusão e integração.** Elas vêm desta etapa e foram reaproveitadas em todas as rodadas seguintes, como regiões
protegidas e desenhadas por cima: personagem, caveira, cópia EN (Cc), junção (J), pé do P (regPe) e fumaça do anexo 22 (regF22).
Os contornos estão em `camadas/F1_mascara_oclusao_regioes_protegidas.png`.

### 8.3 Lettering (03/12, tarde) — da matriz do anexo 24 à F1

**1. Anexo 25** (`podre_lettering_anexo25_03dez`, 2ecd399e…):
- O e D mexidos pelo Mike no Paint;
- D ×1,049 e rotação de +5,22°;
- vãos reequilibrados em passos de 1/8 px.

Virou a proposta A da rodada seguinte.

**2. Rodada final, propostas A–E** (`podre_lettering_rodada_final_03dez`). Referências tipográficas do anexo 26: limpa, desgastada e
desenho.

| Proposta | Disposição e letras | sha256 |
|---|---|---|
| A | anexo 25 | 2ecd399e… |
| B | escada atual com vãos ópticos | 8d5f4d0f… |
| C | "POD" na base do P e "RE" descendo (ROT/TEN); O, R, E corrigidas (O de p50 3,0 para 4,12; contraforma de 68,6 para 54); D novo da referência | 414c0c37… |
| D | ritmo autoral do ROTTEN | 4e3e79b7… |
| E | disposição da C com O, D, R, E da referência | 7bc8ff6a… |

- **Como as letras foram feitas:**
  - letra a letra, sem aplicar uma fonte pronta;
  - cisalhamento, rotação, escala, onda orgânica de 0,22 px e ajuste de peso;
  - kerning óptico com alvo de 3,55 e piso de 1,3.
- **Iterações internas:** duas, não apresentadas e guardadas em `_RASCUNHO_…iteracao1_letras_cc4b` e `…iteracao2_redesenho_cc4b`.
- **Recomendação técnica:** E.

**3. Escolha preliminar da C pelo Mike.** A auditoria (`auditoria_C/AUDITORIA_C.md`) não achou defeito concreto, e a F não foi gerada
naquele momento.

**4. Revisão completa das cinco letras, incluindo a P** (`podre_lettering_revisao_total_03dez`).

| Candidata | O que é | sha256 |
|---|---|---|
| C | controle | 414c0c37… |
| F | C + **P redesenhada** | 40ff51e6… |
| G | família unificada | bdd7c1bf… |

- **Redesenho da P:**
  - P da referência limpa adaptada com altura 32,6, itálico 8°, rotação −3°, traço 5,0 e deslocamento (16, −12) na grade 8×;
  - fusão por campo de distância: P antiga até 1,6 px das regiões protegidas, transição de 1,4 px, P nova além disso;
  - topo (fumaça do anexo 22) e pé byte a byte;
  - largura de 21,25 para 19,5 px; contraforma de 53 para 45,8 px²; sem os calombos nem a cunha da cc4b.
- **Testes descartados:**
  - suavizar a P cc4b, que engorda e continua mole;
  - fusão parcial de 40–70 %, em que os calombos voltam;
  - usar a P sem alinhar, que vira um "ℓ".
- **Recomendação técnica:** G.

**5. Escolha da F pelo Mike.** Ele preferiu a irregularidade de O, R e E da C com a P nova.
- O que a G tinha de melhor era a unidade da família. Mas isso troca justamente essa irregularidade.
- Por isso nenhum traço da G foi incorporado.

**6. Defeito P × personagem e F1** (`podre_lettering_F1_03dez`).
- **O defeito:** a fusão da P não considerava a silhueta da personagem, e em y 33–38 a haste entrava 3,08 px² nela. Ali a P ficava
  atrás da cabeça, sem a borda vermelha.
- **A correção:** a personagem entrou nas zonas de continuidade da fusão.
- **O resultado (F1):**
  - 34 px do ícone corrigidos, todos na haste junto da cabeça;
  - folga de 0,88 px; sobreposição 0;
  - O, D, R e E iguais aos da F (conferido por assert).
- A G tem o mesmo defeito. Ficou registrado e não foi refeita.

**7. Aprovação definitiva da F1 pelo Mike (03/12).**
- sha256 0d41f666…, md5 e063d693…;
- trabalho artístico encerrado;
- medidas definitivas em §3.

### 8.4 Derivados e consolidação (este passo)

- **Pequeno, cut-in A e B:** gerados da F1 com os métodos aprovados, sem ajuste novo (§4, §5).
- **Os seis px:** resolvidos tecnicamente com a recomendação de A (§5).
- **Nada formalizado.** O plano está em `PREPARACAO_FORMALIZACAO.md`.

## 9. Limitações e decisões

- **(127,67) no cut-in A:** alfa 81 contra 68,5 da camada, por limite de paleta (§5). Mantido.
- **P–O no pequeno:** vão de 0,5 px, com meio-tom rosado entre a barriga do P e o O (§4). Vem da matriz aprovada. Mantido; conferir no
  PPSSPP.
- **Cut × cut anterior fora da região mudada:** diferenças só de paleta (§5).
- **B não é recomendado**, mas fica preservado em `alternativa_B/` para decisão do Mike.
- **Métodos não aplicados retroativamente** a nenhum outro Record.
