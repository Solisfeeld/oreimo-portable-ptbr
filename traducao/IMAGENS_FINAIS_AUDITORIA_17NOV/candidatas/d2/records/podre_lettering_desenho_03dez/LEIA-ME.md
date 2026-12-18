# ORN149 PODRE — exploração de desenho das letras (03/12, "liberdade criativa e tipográfica integral") — CANDIDATAS, nada aprovado

Esta rodada trata só do ícone 128×128. O pequeno e o cut-in aparecem apenas como **simulação**, com o método aprovado e a camada limpa do
Pegou (3ea7cb81…).

Nada foi tocado:
- a F1, a consolidação `../ORN149_definitivos_F1_03dez/` e a rodada `../podre_lettering_composicao_03dez/` (H e I);
- o 22NOV_an, a A3, o ORN120, os demais Records, o D1, as ISOs e os builds.

| | O que é | sha256 |
|---|---|---|
| **F1** | controle, cópia byte a byte | 0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a |
| **I** | controle da rodada anterior, re-renderizado (assert de identidade com a I apresentada) | 8b4b11209d2813eb4e3c61cde008325428be0e5859f1ef33d21713fbb7714385 |
| **J** | **nova:** família condensada | cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40 |

## O que a F1 e a I ainda não tinham

Proporção largura ÷ altura, medida nas máscaras 8×:

| | 1ª | 2ª | 3ª | 4ª | 5ª | 6ª |
|---|---|---|---|---|---|---|
| EN (ROTTEN) | R 0,55 | O 0,74 | T 0,71 | T 0,71 | E 0,55 | N 0,87 |
| F1 / I | P 0,58 | O 0,86 | D 0,82 | R 0,76 | E 0,81 | |
| **J** | P 0,58 | **O 0,73** | **D 0,71** | **R 0,72** | **E 0,70** | |

O ROTTEN é uma família **condensada**. Na F1 e na I, só o P é condensado como ele. O, D, R e E são largos e arredondados e parecem
de outra fonte. A I resolveu o ritmo (tamanho, peso e raio), mas não a forma.

## J — o que mudou no desenho

As letras saem das mesmas máscaras de origem da F1: O, R e E cc4b corrigidas, D da referência. Cada letra passa por **uma única
reamostragem**, com estreitamento, rotação e ajuste de peso por distância. O render usa o mesmo compositor e a mesma base do anexo 25,
sem render em cadeia.

| | J | F1 | ROTTEN |
|---|---|---|---|
| **O** | 20,6 de altura, traço 4,0, em pé (24,6°) | inclinado 37,6°, "caía" | |
| **D** | coluna da palavra: 28,0 de altura, traço 4,5 | 24,0, igual ao E | papel do T1 |
| **R** | leve, traço 3,8; estreitado menos (1,06), contraforma 14,5 px² | 16,3 px² | |
| **E** | fecha a palavra: 26,5 de altura, levemente aberto (−2°), 5,5 px da borda | | |

- No R, estreitar 1,15 como as outras letras fecharia a contraforma no pequeno (12,9 px²).
- Hierarquia: P 32,8 > D 28,0 > E 26,5 > R 21,8 > O 20,6.
- D/P = 0,85, menos contraste que o T1/R do ROTTEN (0,77): não fica mais exagerada que ele.
- Raios em volta do centro do vórtice: 45,8 / 37,4 (dentro) / 47,4 (fora) / 44,7 / 51,5 (fora). Alternam como no EN.

**P: examinado e mantido.**
- Já tem a proporção do R do ROTTEN (0,58 × 0,55), o topo e a altura dele.
- A tabela de deslocamentos (`medidas.json`, folha 7) mostra:
  - à esquerda, invade a personagem;
  - à direita ou para baixo, fecha o P–O;
  - para cima, obriga a mover o pé e a fumaça aprovados do anexo 22.
- Estreitá-lo ainda mais o afastaria do ROTTEN.

**Furo de alfa (achado nesta rodada).**
- Com o P–O mais aberto, o fundo transparente de fora da arte "vaza" por 1 px no fio vermelho entre o P e o O: (y 26, x 67), alfa 8.
- **A H da rodada anterior tem o mesmo furo, no mesmo pixel.** A F1 e a I não têm.
- Na J ele foi tapado:
  - o pixel recebe a média dos 8 vizinhos, levada à cor mais próxima já existente: (243,25,25,208);
  - só vale para pixels com alfa < 64 e os 8 vizinhos opacos;
  - nenhum outro pixel se enquadra;
  - registrado em `medidas.json` → `furos_tapados`.
- Os alfas parciais naturais do contorno (91–127) também existem na F1 e não foram mexidos.
- Se a H voltar a ser considerada, precisa da mesma correção.

## Avaliação crítica

| Critério | F1 | I | J |
|---|---|---|---|
| Parentesco com o ROTTEN | ritmo plano, letras largas | ritmo do ROTTEN, letras largas | **ritmo e forma do ROTTEN** (família condensada coerente com o P) |
| Hierarquia | P, depois plana (D = E) | P > D > E > R ≈ O | P > D > E > R ≈ O, mais nítida (D 28,0) |
| O | 37,6°, "cai" | 33,9° | 24,6°, em pé, traço 4,0 (sem o O fino rejeitado antes) |
| Vãos (menor) P–O / O–D / D–R / R–E | 1,33 / 2,02 / 1,51 / 1,38 | 1,86 / 2,05 / 1,51 / 1,25 | **1,70 / 1,98 / 1,67 / 1,46** |
| Pequeno, brancura P–O / O–D / D–R / R–E (mais alto = mais junto) | **147** / 112 / 108 / 127 | 116 / 104 / 130 / 127 | **95** / 130 / 122 / 108 |
| Pior vão no pequeno | 147 (P e O se tocam) | 130 | 130 |
| Contraforma do R | 16,3 | 14,4 | 14,5 |
| E até a borda direita | 5,1 | 4,1 | 5,5 |
| Limpeza (brancos soltos / buracos 1 px / componentes < 6 px / picos) | 0/0/0/1* | 0/0/0/1* | 0/0/0/0 |
| Paleta (erro médio) | 1,66 | 1,57 | 1,63 |

\* (34,81): alfa parcial natural do contorno, presente na F1 aprovada.

**Recomendação: J.**
- É a única proposta que muda o **desenho** na direção do ROTTEN. As cinco letras passam a ser uma família só, condensada como o P
  já era, em vez de um P condensado seguido de quatro letras redondas.
- Mantém o ritmo da I e a hierarquia fica mais clara.
- Todos os vãos menores ficam ≥ 1,46. No pequeno, o P e o O ficam bem separados (95) e o pior caso empata com a I (130, no O–D).

**I** continua a melhor opção se o Mike preferir as formas largas da F1 com o ritmo novo. **F1 continua válida:** nenhum defeito novo
foi achado nela.

**Pontos de atenção da J:**
- É a mais distante da F1 aprovada: 1460 px diferentes, todos dentro da região das letras.
- O pequeno O–D (130) é o vão mais justo; conferir no PPSSPP.
- O D alto aproxima o vão D–R do topo do R; a menor distância é 1,67, a maior das três.

## Testes descartados (scratch, não guardados)

| Teste | Motivo |
|---|---|
| Condensação 1,20–1,25 em todas (K1–K3) | D e E altos demais (29,5–29,6): competem com o P; R–E 0,79–1,23; no pequeno R–E 169 |
| R estreitado 1,15 (K4–K7) | contraforma 12,9 px²; D–R 148–151 no pequeno |
| D deslocado −0,25 ou O mais leve (K8, K13) | O–D 135 no pequeno |
| D +0,25 (K11) | D–R 140 |
| P mais pesado ou condensado | não há espaço fora das regiões aprovadas (pé, fumaça, oclusão da cabeça); ver P acima |

## Validação (`medidas.json` de cada pasta)

- **Formato:** 128×128, 256 cores, transparente (255,255,255,0), ciclo GIM 5 idêntico nas três.
- **Controles:**
  - o mesmo compositor reproduz a F1 byte a byte;
  - a I sai idêntica à apresentada (asserts).
- **Regiões protegidas** (personagem, caveira, cópia EN, junção, pé do P, fumaça do anexo 22): byte a byte iguais à F1.
- **Fora das regiões de letras:** idêntico à F1.
- **Fundo:** o vórtice, o brilho, o vermelho (239,0,0) e a iluminação não foram redesenhados. O contorno vermelho e os cabinhos de
  fumaça vêm do mesmo compositor e acompanham as letras.
- **P × personagem:** sobreposição 0, folga 0,88; borda vermelha preservada.

## Arquivos

- `F1/`, `I/`, `J/`:
  - PNG;
  - `letras_8x.npz`, `mascaras_letras_8x.png`;
  - `px_alterados_vs_F1.png`, `mascara_regiao.png`;
  - `SIMULACAO_pequeno_64x48_nao_e_derivado.png`, `SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png`;
  - `medidas.json`.
- `medidas.json` geral:
  - EN, com largura ÷ altura;
  - deslocamentos do P;
  - brancura dos vãos no pequeno;
  - furos tapados;
  - resumo.
- Folhas `ORN149_PODRE_desenho_{1..7}_03dez.png`, também copiadas para `IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/`:

| Folha | Conteúdo |
|---|---|
| 1 | ícones 1× nos quatro fundos e 3× (JP, EN, C, H, F1, I, J) |
| 2 | lettering 6× e 12× (EN, F1, I, J) |
| 3 | detalhes 24× |
| 4 | máscaras (cinza = F1), mapas e P × personagem |
| 5 | pequeno simulado |
| 6 | cut-in simulado |
| 7 | tabela |

Reprodução, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` com `build/venv/bin/python`:
1. `podre_lettering_desenho_03dez.py`
2. `folha_podre_lettering_desenho_03dez.py`

Nenhum dos dois sobrescreve nada.

**Plano preservado:** se o Mike escolher J ou I, a candidata vira a nova matriz. Depois vêm os derivados com os mesmos métodos, uma nova
consolidação, a formalização (22NOV_ao) e o PPSSPP, cada passo com aprovação. Se a F1 for mantida, vale `../ORN149_definitivos_F1_03dez/`
como está.
