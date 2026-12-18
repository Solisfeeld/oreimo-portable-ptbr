# ORN149 PODRE — relatório técnico da consolidação da matriz final J (03/12)

> **Atualização de 03/12 — APROVADO DEFINITIVO E FORMALIZADO.**
> - O Mike aprovou definitivamente os três formatos (ícone J, pequeno 64×48 e cut-in A); a variante B fica como alternativa experimental.
> - Manifesto **22NOV_ao** (fbe8a97b…), A3 `PADRAO = "22NOV_ao"`, testes e simulações OK; detalhes no §11 e em `FORMALIZACAO_22NOV_ao.md`.
> - PPSSPP não realizado.
> - As seções 1–10 abaixo ficam como foram escritas antes da aprovação dos derivados ("candidato", "não formalizado").

**Matriz (ícone 128×128):** J, "família condensada", **aprovada definitivamente pelo Mike em 03/12**. O trabalho artístico do ícone
está encerrado.
**Pequeno 64×48 e cut-in 128×128:** derivados CANDIDATOS. Aguardam a aprovação do Mike; nenhuma aprovação deles foi registrada.
**Não formalizado.** Ficam intocados:
- o manifesto 22NOV_an (sha256 6767f39f…) e a A3 (`PADRAO = "22NOV_an"`);
- o ORN120 e os demais Records;
- o D1, as ISOs e os builds;
- as consolidações anteriores (`../ORN149_definitivos_03dez/`, `../ORN149_definitivos_anexo24_03dez/`, `../ORN149_definitivos_F1_03dez/`)
  e todas as pastas de candidatas.

Conferência por `scripts/conferir_ORN149_definitivos_J_03dez.py`, só leitura (`conferencia_tecnica.json`, `resumo_ok = true`).

## 1. Arquivos (0444)

| Arquivo | Estado | Origem | sha256 | md5 | bytes |
|---|---|---|---|---|---|
| `ORN149_ornament.png` | matriz final APROVADA | `../podre_lettering_desenho_03dez/J/ORN149_ornament_J.png`, cópia byte a byte | cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40 | 8582ff1100e9c6888ec4dfb19e163815 | 23201 |
| `ORN149_main.png` | candidato | `../podre_derivados_J_03dez/ORN149_main.png` | b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739 | f033d37106bf91d52a93c9bdf23d1ef1 | 5507 |
| `CUT_ORN149.png` (A) | candidato, recomendado | `../podre_derivados_J_03dez/A/CUT_ORN149.png` | 9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a | ea513fb45f0d530cb6281b604c6bfa51 | 22737 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | `../podre_derivados_J_03dez/B/CUT_ORN149.png` | 04a9d55f19582c6add661d06a7e48cb70e323bfc96e66ca738af8e7022dbb4e5 | 38188cd043e9c32945f572404bbba4c4 | 22738 |

Gerados por `scripts/podre_derivados_J_03dez.py`, que **reusa o código** de `podre_derivados_F1_03dez.py` sem alteração. Só mudam
quatro constantes: a matriz, as máscaras das letras (as da J), a consolidação usada como "anterior" (a da F1) e a pasta de saída.
- **J preservada byte a byte.** Não foi regerada, requantizada, redesenhada, reamostrada nem filtrada. O script confere sha256 e md5
  antes de começar e compara os bytes depois da cópia. A conferência confere de novo.
- **Simulações.** O pequeno e o cut-in A são **idênticos pixel a pixel às simulações** da J que o Mike viu na rodada de desenho
  (`SIMULACAO_*_nao_e_derivado.png`; 0 px diferentes).
- Os outros arquivos da pasta estão listados em `SHA256SUMS` e `MD5SUMS`.

## 2. Conferência técnica

| Item | Ícone | Pequeno | Cut-in A | Cut-in B |
|---|---|---|---|---|
| Dimensões | 128×128 | 64×48 (colunas 48–63 transparentes) | 128×128 | 128×128 |
| Cores (≤ 256) | 256 | 235 (subconjunto da paleta do pequeno EN) | 256 | 256 (paleta de A) |
| Transparentes | 2892 | 1094 | 2200 | 2200 |
| Cor transparente (única, canônica) | (255,255,255,0) | (238,0,0,0) | (221,0,0,0) | (221,0,0,0) |
| Ciclo GIM (formato 5 = P8 da textura JP) | idêntico | idêntico | idêntico | idêntico |

**Transparência canônica.** Mesma convenção das consolidações anteriores: ícone = ORN102 formalizado; pequeno = pequeno EN; cut-in = cut
aprovado do `lote_final_c_30nov`.

**Integridade do alfa:**
- Ícone: idêntico à J.
- Pequeno: só usa valores de alfa do pequeno EN.
- Cut-in:
  - os opacos do "Pegou!" são idênticos byte a byte aos do cut aprovado;
  - fora da zona do Pegou, o cut-in difere da matriz em no máximo 17,0 (pré-mult.), só pelo limite de 256 cores.

**Resíduos do fundo antigo no cut-in:**
- 0 px do vermelho do vórtice antigo fora da forma.
- Fora da zona, 2 px ficam mais perto do ícone antigo do que da matriz: quantização, em pontos onde os dois quase coincidem. É o mesmo
  número da F1 e do anexo 24.

**Camada do "Pegou!"** (`camada_pegou.npz`, sha256 3ea7cb81…, sem alteração):
- 1 componente visível e 0 px soltos.
- 0 px rosados ou vermelhos; tom R−GB no máximo 2,42.
- 22 px de contraforma (u, e) neutralizados.
- `camadas/pegou_isolado_A.png` é idêntico à camada.

**Erro de quantização do cut-in em relação à composição exata:** médio 0,74, máximo 18,4. Na F1 era 0,69 / 18,4.

**Auditoria do lettering da matriz** (refeita na conferência a partir dos PNGs):
- Regiões protegidas byte a byte iguais à F1: personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22.
- Fora das regiões de letras, idêntica à F1. O P é idêntico ao da F1 (máscara 8×).
- P × personagem: sobreposição 0 px², folga 0,88 px.
- Limpeza:
  - 0 brancos soltos, 0 buracos de 1 px, 0 picos de luminância, 0 componentes < 6 px;
  - 14 alfas parciais cercados de opacos: 12 brancos com α ≥ 242 e 2 com α 238 (um branco e um vermelho). São do mesmo tipo dos 13 da
    F1, antisserrilhado interno sem efeito visível.

## 3. Matriz final J: medidas tipográficas definitivas

Coordenadas em px do ícone 128×128, origem no canto superior esquerdo. "Peso" é a espessura do traço nas cristas (p10/p50/p90). A
contraforma é a área interna, em px². "Raio" é a distância ao centro do vórtice (66,4; 63,7).

| Letra | Centro (y, x) | Altura | Largura | Larg. ÷ alt. | Inclinação | Peso p10/p50/p90 | Topo–base | Contraforma | Raio |
|---|---|---|---|---|---|---|---|---|---|
| P | 20,73 / 60,83 | 32,75 | 19,00 | 0,58 | 21,1° | 3,55 / 4,78 / 6,97 | 7,25–40,0 | 45,8 | 45,8 |
| O | 30,74 / 74,81 | 20,62 | 15,00 | 0,73 | 24,6° | 2,96 / 4,00 / 4,92 | 20,88–41,5 | 51,8 | 37,4 |
| D | 27,78 / 91,20 | 28,00 | 20,00 | 0,71 | 20,6° | 3,54 / 4,51 / 4,81 | 13,62–41,62 | 74,2 | 47,4 |
| R | 42,78 / 101,64 | 21,75 | 15,62 | 0,72 | 13,1° | 3,01 / 3,76 / 4,03 | 32,25–54,0 | 14,5 | 44,7 |
| E | 51,33 / 112,99 | 26,50 | 18,62 | 0,70 | 20,1° | 2,50 / 4,03 / 4,50 | 38,12–64,62 | — | 51,5 |

**Leitura das medidas:**
- **Hierarquia:** P 32,8 > D 28,0 > E 26,5 > R 21,8 > O 20,6. O D é a coluna da palavra, no papel do T1 do ROTTEN.
- **Família condensada:** O, D, R e E ficam entre 0,70 e 0,73, junto do P (0,58). No ROTTEN: R 0,55, O 0,74, T 0,71, E 0,55, N 0,87.
- **Peso proporcional ao tamanho**, como no ROTTEN: D 4,51, E 4,03, O 4,00, R 3,76.
- **Ondulação radial:** os raios 45,8 / 37,4 (dentro) / 47,4 (fora) / 44,7 / 51,5 (fora) alternam como no EN (43,7 / 37,6 / 50,0 /
  45,2 / 39,4 / 55,1).
- **Não é mais exagerada que o ROTTEN:** D/P = 0,85, contra T1/R = 0,77 no EN.

**Vãos ópticos.** Menor distância entre as máscaras 8× e vão médio por linha, limitado a 5 px:

| Par | Menor | Vão médio |
|---|---|---|
| P–O | 1,70 | 4,57 |
| O–D | 1,98 | 3,41 |
| D–R | 1,67 | 3,57 |
| R–E | 1,46 | 3,89 |

- Não adjacentes: P–D 15,97; O–R 16,94; D–E 16,48.
- Margens: E a 5,5 px da borda direita; O a 3,62 px da caveira; D a 6,82.

**P × personagem:** sobreposição 0 px², folga 0,88 px, borda vermelha preservada. É o mesmo P da F1, intacto.

**Construção** (detalhes em `parametros/parametros_composicao_J.json`):
- **Fonte das letras.** São as mesmas máscaras de origem da F1:
  - O, R e E: redesenho cc4b da rodada final;
  - D: referência;
  - P: o da F1.
- **Colocação.** Uma única reamostragem afim por letra (σ = 1/8 px): escala, proporção vertical, rotação e posição. Depois, ajuste de
  peso por distância e kerning óptico.

  | Letra | Escala | Proporção vertical | Rotação | Base | Peso |
  |---|---|---|---|---|---|
  | O | 0,98 | 1,15 | +2° | 41,5 | 3,95 |
  | D | 1,08 | 1,15 | 0° | 41,5 | 4,6 |
  | R | 0,96 | 1,06 | +5,43° | 54,0 | 3,8 |
  | E | 0,96 | 1,20 | −2° | 64,5 | 4,1 |

  O E tem ainda um ajuste óptico de +0,25 px.
- **Render.** O compositor da F1, a partir da **mesma base do anexo 25**, sem render em cadeia.
- **Paleta.** 235 cores fixas + 21 vagas, erro médio 1,63; 139 opacos levados à cor opaca mais próxima.
- **Furo de alfa tapado.** Um pixel: (26,67), o fio vermelho entre o P e o O. Ia de (239,0,0,8) para (243,25,25,208), a cor existente
  mais próxima da média dos 8 vizinhos opacos. Regra e motivo em `METODO_…` §4.4.
- **Diferença para a F1:** 1460 px, todos na região das letras.

## 4. Pequeno 64×48 (candidato)

**Método:** o refino localizado aprovado em 02/12 (`METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` §2), sem nenhum ajuste novo:
- pequeno base dos Records, com base, paleta e enquadramento do pequeno EN;
- valores da redução linear BICUBIC só no miolo dos traços das letras (cobertura ≥ 0,65, caixa [0:80, 50:128]).

**Resultado:**
- 145 px de miolo; 107 trocam em relação à base.
- 235 cores, todas da paleta do pequeno EN.
- 323 px diferem do pequeno anterior (F1, b43d0b1c…), todos no lettering (x 18–47, y ≤ 26). Ver `mapas/mapa_pequeno_novo_x_anterior.png`.
- **Idêntico pixel a pixel à simulação da J** já mostrada ao Mike. Não há divergência a documentar.
- A redução linear integral continua descartada, porque fecha as contraformas do O e do D. Fica em
  `camadas/pequeno_ORN149_main_linear_integral_DESCARTADO.png`, só como referência.

**Vãos entre as letras após a redução.** Brancura G·α (0–255) no ponto médio do menor segmento entre letras vizinhas; mais alto quer
dizer mais junto:

| Par | Vão na matriz | Vão a 48 px | Brancura J (novo) | J base sem refino | F1 (derivado) | I (simulação) |
|---|---|---|---|---|---|---|
| P–O | 1,70 px | 0,64 px | **95** | 95 | 147 | 116 |
| O–D | 1,98 px | 0,74 px | 130 | 126 | 112 | 104 |
| D–R | 1,67 px | 0,63 px | 122 | 113 | 108 | 130 |
| R–E | 1,46 px | 0,55 px | 108 | 104 | 127 | 127 |

**Leitura** (folhas `J_deriv_4` e `J_deriv_10`, a 6×, 12× e 24×):
- **P e O separados.** Era o ponto de atenção da F1, que tinha um meio-tom rosado entre a barriga do P e o O (147). Agora 95: a coluna
  vermelha entre eles aparece.
- **O, D, R e E:**
  - O aberto e em pé;
  - D aberto, com a contraforma vertical da coluna;
  - R com a perna separada do E;
  - E com os três braços visíveis.
- **Pior caso: O–D (130), igual ao pior caso da I.** O meio-tom entre o pé do O e a haste do D é mais claro que o do P–O e não junta
  as letras. Conferir no PPSSPP.
- O refino não fecha nenhum vão: no ponto do vão, ele muda a brancura em no máximo 10 níveis (D–R, de 113 para 122).

## 5. Cut-in 128×128 (candidato A) e os seis px da sombra, reavaliados sobre a J

**Cut-in A.** Camada limpa do "Pegou!" (`podre_pegou_limpo_02dez/camada_pegou.npz`, sha256 3ea7cb81…), recomposta sobre a J:
- Composição: `cut_pm = Pegou_pm + (1 − alfa)·J_pm`.
- Opacos = bytes do cut aprovado.
- Quantização: `paleta_refinada`, com 49 cores fixas (as dos opacos) e 207 vagas, erro médio 0,73.
- A camada antiga, contaminada pelo fundo, não foi usada.
- Preservados:
  - tipografia, tamanho, posição, espaçamento e degradê;
  - contorno branco neutro e sombra cinza;
  - contraformas do u e do e neutras;
  - antisserrilhado e o pé limpo do P do "Pegou!";
  - nenhum resíduo do fundo antigo.

**Cut-in A é idêntico pixel a pixel à simulação da J** já mostrada ao Mike.

**Cut-in B.** É A com só os 6 px de sombra pura no alfa experimental, na **mesma paleta de A**, como na F1. A paleta da J tem os mesmos
cinzas-sombra (α 13 / 25 / 50 / 81 / 93 / 114 / 128 / 131). Por isso B muda só 4 px.

| px (y, x) | camada limpa | mediana dos cut-ins com fundo vazio | cut aprovado do ORN149 | A | B | experimental |
|---|---|---|---|---|---|---|
| (127, 57) | 80,7 | 79,0 | 86 | 81 | 50 | 58 |
| (119, 125) | 126,5 | 124,5 | 126 | 128 | 114 | 110 |
| (117, 126) | 125,4 | 124,0 | 126 | 128 | 114 | 110 |
| (127, 67) | 68,5 | 65,0 | 69 | 81 | 50 | 58 |
| (127, 68) | 31,0 | 26,0 | 25 | 25 | 25 | 19 |
| (87, 127) | 29,5 | 25,0 | 25 | 25 | 25 | 19 |

**Soma de |Δα| nos 6 px:**

| Comparado com | A | B |
|---|---|---|
| cut aprovado do próprio ORN149 | **21** | 79 |
| mediana dos cut-ins com fundo vazio | **26,5** | 65,5 |
| camada limpa | **27,4** | 83,6 |

**Bordas** (diferença máxima de alfa contra o cut aprovado, onde o fundo antigo era vazio):

| Borda | A | B |
|---|---|---|
| inferior | 8,3 | 28,0 |
| direita | 10,5 | 16,0 |

**Resultado sobre a J: A continua recomendada, e B fica preservada em `alternativa_B/`.**
- **Fidelidade.** A é mais fiel nos três critérios e nas duas bordas.
- **Origem do valor experimental:**
  - o 58/110 vem de um subgrupo fixo de 12 Records (ORN110, 111, 113, 114, 122, 126, 138, 139, 145, 147, 148, 150);
  - o 19 vem de só 4 Records (ORN111, 122, 139 e 145).
- **Matriz.** Os seis px não dependem dela: o ícone é vazio neles na F1 e na J. Por isso o resultado é o mesmo, e não foi forçado.

**Limitação de A, sem alteração.** Em (127,67), A fica com 81 contra 68,5 da camada.
- A paleta não tem cinza entre 50 e 81.
- São 12 níveis num px de sombra a 27–32 % de opacidade, na última linha da textura. Não se vê nas folhas (`J_deriv_6b`).

**Cut A × cut anterior (F1):** 1995 px diferentes.
- **1402 estão na região que a matriz mudou**: O, D, R e E condensados.
- **593 estão fora dela.** É só a escolha das 207 cores vagas da paleta, que muda quando a imagem muda.
  - Os dois cuts ficam dentro de 18,4 da composição exata.
  - Como erram em sentidos opostos, a diferença entre eles chega a 32,2 em poucos px: 72 acima de 8.
  - Não há mudança de desenho.

## 6. Auditoria final dos três formatos (folhas em `folhas/`, `J_deriv_1` a `J_deriv_10`)

| Item | Resultado |
|---|---|
| Fidelidade ao JP/EN | PODRE (腐 / ROTTEN) com a mesma composição: personagem, caveira, vórtice, brilho, fumaça; vermelho (239,0,0) igual ao JP/EN |
| Identidade da J | ícone byte a byte: sha256 e md5 conferidos no derivado, na consolidação e na conferência |
| Coerência do desenho | O, D, R e E condensados como o P (0,70–0,73), peso proporcional ao tamanho, D coluna, R leve, E fechando (`J_deriv_8`, `J_deriv_9`) |
| Legibilidade do PODRE | ícone a 1× nos quatro fundos; pequeno a 1× com P–O separado (§4); cut-in com PODRE e "Pegou!" legíveis (`J_deriv_1`) |
| P × personagem | folga 0,88 px; borda vermelha entre a cabeça e a haste nos três formatos (`J_deriv_7`, `J_deriv_8`) |
| "Pegou!" | integrado sobre a J; limpo; sem rosa nem vermelho; contraformas cinza neutro; pé do P limpo (`J_deriv_5`, `J_deriv_6a`) |
| Contornos e sombras | contorno vermelho contínuo, cabinhos ancorados, furo P–O tapado; sombra do Pegou sem pontos soltos (`J_deriv_6b`) |
| Semitransparências e halos | uma cor transparente por formato (a canônica); xadrez, branco, cinza e preto sem halo; 0 px do vórtice antigo |
| Quantização | sem bandas novas a 6×; erro do cut-in médio 0,74; pequeno só com cores do EN |
| Técnica | dimensões, ≤ 256 cores, alfa, GIM 5, hashes: §2 |

## 7. O que muda no manifesto vigente (22NOV_an) — só depois da aprovação dos derivados

| Linha | Hoje no manifesto | Consolidação da J |
|---|---|---|
| 550 `image_ornament/ORN149.gim` | `candidatas/d2/records/ORN149_ornament.png` (md5 7ec0669a…) | `ORN149_ornament.png` (md5 8582ff11…) |
| 551 `image_main/ORN149.gim` | `candidatas/d2/records/ORN149_main.png` (md5 2e7e3e0d…) | `ORN149_main.png` (md5 f033d371…) |
| 482 `CUT_ORN149.gim` | `lote_final_c_30nov/D2/CUT_ORN149.png` (md5 f1cc52eb…) | `CUT_ORN149.png` A (md5 ea513fb4…) |

As consolidações anteriores ficam substituídas por esta. Elas não entram no manifesto e não foram apagadas.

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

### 8.4 Consolidação da F1 (03/12, tarde) — `../ORN149_definitivos_F1_03dez/`

- **Derivados.** Pequeno, cut-in A e B gerados da F1 com os métodos aprovados.
- **Os seis px.** Resolvidos com a recomendação de A.
- **Ponto de atenção.** No pequeno, o P–O era justo (brancura 147: P e O se tocavam).
- **Pasta.** Consolidada, com documentação completa. Não formalizada.

### 8.5 Reavaliação composicional sobre a F1 — `podre_lettering_composicao_03dez` (F1 / H / I)

**Pedido do Mike:** última reavaliação artística antes da formalização, com tamanho, posição e inclinação livres e o desenho mantido.

**Leitura do ROTTEN**, medida nas máscaras 8× do EN:
- alternância de tamanho: grande, pequeno, ALTO, pequeno, médio, médio-grande;
- o peso acompanha o tamanho;
- ondulação radial em volta do vórtice, e não escada.

**Defeitos da F1 que a medição mostrou:**
- depois do P, hierarquia plana (D = E = 24,0);
- traço uniforme;
- O inclinado 37,6°, "caindo";
- P–O com 1,33 px.

**Compositor irmão:** reproduz a F1 byte a byte (assert); piso e peso por letra.

| Candidata | O que é | sha256 | Pequeno: pior vão |
|---|---|---|---|
| H | conservadora: O em pé e afastado do P, D 1,04×, E +0,25 px | c3d7cf29… | 143 |
| I | ritmo do ROTTEN: D coluna (1,10×, traço 4,6), R menor e leve, E fecha, O em pé | 8b4b1120… | 130 |

- **P examinado e mantido.** A tabela de deslocamentos inteiros mostrou que ele:
  - à esquerda, invade a personagem;
  - à direita ou para baixo, fecha o P–O;
  - para cima, obriga a mover o pé e a fumaça aprovados.
- **Descartados:** D 1,12–1,14× (compete com o P), R 0,92× (fecha a contraforma), R da referência (não cabe com o D alto).
- **Recomendação na época:** I.
- **Achado posterior:** a H tem um furo de alfa de 1 px entre o P e o O, (26,67) com α 8. Ver §8.6.

### 8.6 Desenho das letras — `podre_lettering_desenho_03dez` (F1 / I / J)

**Complemento do Mike:** liberdade criativa e tipográfica integral, nenhuma letra intocável; propostas realmente distintas; manter a
F1 se nada a superasse.

**Leitura nova:**
- O ROTTEN é uma família **condensada**: largura ÷ altura O 0,74, T 0,71, E 0,55.
- Na F1 e na I, só o P era condensado (0,58). O, D, R e E eram largos (0,76–0,86) e pareciam de outra fonte.

**Exploração** (em scratch, não guardada; resultados no LEIA-ME da pasta):

| Teste | Mudança | Resultado |
|---|---|---|
| K1–K3 | condensação 1,20–1,25 em todas | D e E altos demais (29,5) competem com o P; R–E de 169 no pequeno |
| K4–K7 | proporção vertical 1,15 | R com contraforma de 12,9 px²; D–R de 148–151 no pequeno |
| K8–K13 | R menos condensado (1,06) e ajuste fino de D e E | K10 escolhida: pior vão de 130 no pequeno, igual à I |

**J (= K10):**
- **Forma:** O, D, R e E condensados (0,70–0,73), como o P.
- **Papéis:** D coluna (28,0; traço 4,5), R leve (3,8; contraforma 14,5), E fecha (26,5), O em pé (24,6°).
- **Pesos e ritmo:** pesos redistribuídos; raios alternando como no EN.
- **Vãos:** todos os menores ≥ 1,46. No pequeno, o P–O ficou bem separado (95).
- **Furo de alfa entre o P e o O** (o mesmo da H), achado pela auditoria e tapado em 1 px com uma cor existente. É a única intervenção
  local.
- **Controles:** a F1 é uma cópia byte a byte; a I foi re-renderizada e sai idêntica à apresentada (assert).
- **Recomendação:** J. A I ficou como opção, se o Mike preferisse as formas largas. A F1 continuava válida.

### 8.7 Aprovação definitiva da J e esta consolidação (03/12)

- **Aprovação.** O Mike aprovou a J como matriz final (cb832959…, md5 8582ff11…) e encerrou o trabalho artístico.
- **Derivados.** Pequeno, cut-in A e B foram gerados com o mesmo código da F1 (§1, §4, §5). O pequeno e o cut-in A são idênticos às
  simulações já vistas.
- **Os seis px.** Reavaliados sobre a J: A continua recomendada (§5).
- **Nada formalizado.** O plano está em `PREPARACAO_FORMALIZACAO.md`, no estado NÃO EXECUTADO.

## 9. Comparação F1 × I × J

| Critério | F1 | I | J (final) |
|---|---|---|---|
| Proporção O / D / R / E (larg. ÷ alt.) | 0,86 / 0,82 / 0,76 / 0,81 | 0,81 / 0,82 / 0,76 / 0,81 | **0,73 / 0,71 / 0,72 / 0,70** |
| Alturas P / O / D / R / E | 32,8 / 19,4 / 24,0 / 22,4 / 24,0 | 32,8 / 19,1 / 26,4 / 21,1 / 25,0 | 32,8 / 20,6 / 28,0 / 21,8 / 26,5 |
| Traço p50 P / O / D / R / E | 4,78 / 3,95 / 4,19 / 4,03 / 4,14 | 4,78 / 3,82 / 4,60 / 3,81 / 4,25 | 4,78 / 4,00 / 4,51 / 3,76 / 4,03 |
| Inclinação do O | 37,6° | 33,9° | 24,6° |
| Menor vão P–O / O–D / D–R / R–E | 1,33 / 2,02 / 1,51 / 1,38 | 1,86 / 2,05 / 1,51 / 1,25 | 1,70 / 1,98 / 1,67 / 1,46 |
| Pequeno: brancura P–O / O–D / D–R / R–E | 147 / 112 / 108 / 127 | 116 / 104 / 130 / 127 | 95 / 130 / 122 / 108 |
| Contraforma do R | 16,3 | 14,4 | 14,5 |
| Px diferentes da F1 | 0 | 1395 | 1460 |

**Motivos da escolha da J** (Mike, 03/12):
- É a única proposta em que o **desenho** segue o ROTTEN, e não só o ritmo. As cinco letras passam a ser uma família.
- A hierarquia fica clara e o O, em pé.
- No pequeno, o P e o O ficam separados.
- Não é mais exagerada que o ROTTEN.

## 10. Limitações e decisões

- **(127,67) no cut-in A:** alfa 81 contra 68,5 da camada, por limite de paleta (§5). Mantido.
- **O–D no pequeno:** é o vão mais justo da J (130). Vem da matriz aprovada, não do método. Conferir no PPSSPP.
- **Cut × cut anterior fora da região mudada:** 593 px, só de paleta (§5).
- **Furo de alfa tapado na matriz:** 1 px, documentado (§3). Faz parte da J aprovada.
- **B não é recomendado**, mas fica preservado em `alternativa_B/` para decisão do Mike.
- **H não corrigida:** o furo de alfa dela fica registrado; ela não foi escolhida.
- **Métodos não aplicados retroativamente** a nenhum outro Record.

## 11. Aprovação definitiva e formalização (03/12)

- **Aprovação (Mike, 03/12):** os três formatos da J (ícone cb832959…, pequeno b29dd4ae…, cut-in A 9bc76ba4…) e a escolha do
  **cut-in A**. A B (04a9d55f…) fica como alternativa experimental documentada.
- **Também aprovados:** a família condensada J, a hierarquia e a composição; o P atrás da cabeça e a borda vermelha; fundo, vórtice,
  brilho e cor; a recuperação da personagem do EN; o método do pequeno; o Pegou limpo; a não aplicação dos 6 px; as limitações de paleta.
- **Última conferência (somente leitura):** `conferencia_final/conferencia_final.json`, `ok = true`, sem defeito concreto.
  - Os 593 px fora do lettering e os 72 px > 8 são ruído simétrico de requantização, a ≤ 18,4 do exato.
  - Personagem, vórtice e Pegou sem deterioração; borda vermelha com 0 falhas.
  - Pequeno: pior vão O–D 130,5 (EN 168,5).
  - Glossário das métricas no JSON.
- **Manifesto 22NOV_ao:** fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d. Só as linhas 482, 550 e 551 mudaram, em
  19 células (`IF/COMPARACAO_MANIFESTOS_22NOV_an_x_ao.md`). O 22NOV_an está intocado.
- **A3:** `PADRAO = "22NOV_ao"`.
- **Testes:** 32/32; 5 regressões OK; isolada 3 linhas / 4 entradas; D2 `--hud` com 232 linhas e 371 entradas. O 233 previsto antes
  estava errado: a linha 550 já entrava no an. Nenhum outro Record mudou.
- **PPSSPP:** não realizado; procedimento em `PROCEDIMENTO_PPSSPP_ORN149.md`.
