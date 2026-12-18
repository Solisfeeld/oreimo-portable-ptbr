# ORN149 PODRE — reavaliação artística e composicional sobre a F1 (03/12) — CANDIDATAS, nada aprovado

Só o ícone 128×128. O pequeno e o cut-in aparecem apenas como **simulação**: o mesmo método aprovado e a mesma camada limpa do Pegou,
3ea7cb81…. Nada foi formalizado.
- A F1 e os derivados consolidados (`../ORN149_definitivos_F1_03dez/`) ficam intactos.
- O manifesto 22NOV_an, a A3, o ORN120, os demais Records, o D1, as ISOs e os builds não foram tocados.

| | O que é | sha256 |
|---|---|---|
| **F1** | controle, cópia byte a byte | 0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a |
| **H** | refinamento conservador | c3d7cf297e1200a90d78a54281e305e267f9fce5e941e3dc9c709504a73869d8 |
| **I** | composição livre pelo princípio do ROTTEN | 8b4b11209d2813eb4e3c61cde008325428be0e5859f1ef33d21713fbb7714385 |

J não foi gerada. Nenhuma outra disposição testada foi genuinamente melhor (ver "Testes descartados").

## Leitura do ROTTEN (o que a F1 ainda não tinha)

Medido nas máscaras 8× do EN, em volta do centro do vórtice (66,4; 63,7):

| | R | O | T | T | E | N |
|---|---|---|---|---|---|---|
| altura (px) | 34,5 | 19,1 | **26,6** | 19,1 | 21,4 | 24,1 |
| traço p50 (px) | 5,75 | 3,25 | **5,59** | 3,26 | 3,34 | 4,0 |
| raio ao centro | 43,7 | 37,6 (dentro) | 50,0 (fora) | 45,2 | 39,4 (dentro) | 55,1 (fora) |

O que essas medidas mostram:
1. **Alternância de tamanho:** grande, pequeno, ALTO, pequeno, médio, médio-grande.
2. **O peso acompanha o tamanho:** as letras altas são pesadas, as pequenas são leves.
3. **A ondulação é radial:** as letras entram e saem do arco do vórtice. Não é uma escada diagonal.

**F1:**
- alturas 32,8 / 19,4 / 24,0 / 22,4 / 24,0. Depois do P a hierarquia é plana, e D e E têm a mesma altura;
- traço uniforme, 3,95–4,19;
- o O está inclinado 37,6°, bem mais que os outros, e parece "cair";
- o P–O é o par mais justo: 1,33 px. No pequeno, o P e o O se tocam (brancura no vão 147).

## As propostas

**H — conservadora.** Corrige só os pontos mensuráveis da F1.
- O 4° mais em pé (37,6° para 33,8°), com o traço mantido (4,0).
- O afastado do P: menor distância de 1,33 para 1,85.
- D 1,04×: quebra o empate D = E.
- E +0,25 px: ajusta a fase na grade do pequeno.
- R e a disposição são os da F1.

**I — ritmo do ROTTEN, com as letras da F1.**
- D vira a coluna da palavra, como o T1: 1,10×, alt. 26,4, traço 4,6.
- R menor e mais leve, como o T2: 0,96×, traço 3,8, base 53,5 em vez de 56,5, mais perto do centro do vórtice.
- E fecha a palavra: traço 4,25.
- O em pé (33,9°), mais leve (3,8) e afastado do P (1,86).
- **Hierarquia:** P > D > E > R ≈ O.
- **Raios:** 45,8 / 36,4 (dentro) / 47,0 (fora) / 45,2 / 52,0 (fora), alternando como no EN.

**O desenho das letras foi examinado e mantido.**
- O complemento autorizou mudar a anatomia, mas nenhuma troca testada melhorou.
- R da referência (em pé, perna reta): na composição I ele não aninha o E sob a perna, e o E sai da margem direita de 3,5 px.
- Família da referência inteira: já existe como G; o Mike preferiu a irregularidade da F.
- A mudança de anatomia que ficou é o **peso proporcional ao tamanho** (I) e a manutenção do peso do O depois da rotação (H).

**P (examinado; idêntico nas três).**
- Ele já coincide com o R do ROTTEN:

  | | P (F1) | R (EN) |
  |---|---|---|
  | topo | 7,25 | 7,38 |
  | esquerda | 52,75 | 54 |
  | altura | 32,75 | 34,5 |
  | base | 40 | 41,9 |

- Deslocamentos inteiros testados (tabela em `medidas.json` e na folha 7):
  - à esquerda: invade a personagem e perde a borda vermelha, o defeito da F;
  - à direita ou para baixo: fecha o P–O para 0,6–0,7 px;
  - para cima: abre o P–O, mas obriga a mover o pé e a fumaça do anexo 22 aprovados, e encosta a fumaça na borda.
- Escala: os mesmos problemas.
- O ganho possível (abrir o P–O) é obtido movendo o O, sem tocar no P.
- Nas três, o P fica com sobreposição 0 e folga de 0,88 px da personagem, e a borda vermelha é preservada.

## Avaliação crítica

| Critério | F1 | H | I |
|---|---|---|---|
| Fidelidade ao JP / identidade PODRE | ok | ok | ok |
| Parentesco com o ROTTEN | bom (POD na base, RE descendo) | igual | **o melhor**: alternância de tamanho, peso e raio |
| Hierarquia | P domina; depois plana (D = E) | D um pouco acima | **clara**: P > D > E > R ≈ O |
| O | inclinado 37,6°, "cai" | em pé | em pé, mais leve |
| P–O (menor) | 1,33 | 1,85 | 1,86 |
| Vãos (menor / médio) | 1,33/4,53 · 2,02/3,59 · 1,51/3,54 · 1,38/3,77 | 1,85/4,66 · 2,02/3,60 · 1,51/3,55 · 1,63/3,94 | 1,86/4,78 · 2,05/3,52 · 1,51/3,53 · 1,25/3,85 |
| Pequeno, brancura nos vãos P–O / O–D / D–R / R–E (mais alto = mais junto) | **147** / 112 / 108 / 127 | 100 / 121 / 143 / 143 | 116 / 104 / 130 / 127 |
| Pior vão no pequeno | 147 (P–O se tocam) | 143 | **130** |
| E até a borda direita | 5,12 | 3,62 | 4,12 |
| Exagero em relação ao ROTTEN | não | não | não: as proporções do I ficam dentro das do EN (D/P 0,81; T1/R 0,77) |
| Limpeza (brancos soltos / buracos 1 px / componentes < 6 px) | 0/0/0 | 0/0/0 | 0/0/0 |

**Recomendação: I.**
- É a única que muda de fato a leitura da palavra na direção do ROTTEN: alternância de tamanho e peso, e o D como coluna. Não fica
  mais estilizada que ele.
- Resolve os dois pontos concretos da F1: o O que "cai" e o P–O que se toca no pequeno.
- Tem o melhor pior caso no pequeno.

**H** é a alternativa se o Mike quiser manter a hierarquia da F1. Ela corrige só o O e o P–O, mas o D–R e o R–E do pequeno ficam
um pouco mais justos (143).

**F1 continua válida.** Nenhum defeito novo foi achado nela. As diferenças acima são de composição, não de erro.

**Pontos de atenção da I:**
- R menor: a contraforma vai de 16,3 para 14,4 px². Ela continua aberta a 128 e no pequeno simulado; conferir no PPSSPP.
- R–E com menor distância de 1,25 px. O E–N do ROTTEN tem 0,79.

## Validação (medidas.json de cada pasta)

- **Formato:** 128×128, 256 cores, transparente (255,255,255,0), **ciclo GIM 5 idêntico** nas três.
- **Controle:** a mesma fonte de letras e o mesmo compositor reproduzem a F1 byte a byte, conferido por assert. H e I são irmãs da F1:
  saem da mesma base do anexo 25, com uma única reamostragem de colocação por letra, sem render em cadeia.
- **Regiões protegidas:** personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 ficam **byte a byte iguais à F1**.
  Fora das regiões de letras, a imagem é idêntica à F1.
- **Fundo:** o vórtice, o brilho, o vermelho (239,0,0) e a iluminação não foram redesenhados. Onde uma letra saiu, aparece o fundo limpo
  já existente. Contorno vermelho e cabinhos de fumaça são do mesmo compositor e acompanham as letras.
- **Paleta:** erro médio 1,57 em H e I (F1 1,66).

## Testes descartados

| Teste | Motivo |
|---|---|
| D 1,12–1,14× com traço 4,7–4,8 | compete com o P como inicial |
| R 0,92× | contraforma de 11–13 px², fecha no pequeno |
| R da referência | não cabe com o D alto (ver acima) |
| H mexendo só no O, com D, R e E fixos | abrir o P–O fecha o O–D: brancura 160–182 no pequeno |
| J por outra disposição (fim em "caracol" como o E/N do ROTTEN) | em PODRE o E não pode ir para baixo do R sem atrapalhar a leitura |

## Arquivos

- `F1/`, `H/`, `I/`, um por candidata:
  - PNG;
  - `letras_8x.npz`, `mascaras_letras_8x.png`;
  - `px_alterados_vs_F1.png`, `mascara_regiao.png`;
  - `SIMULACAO_pequeno_64x48_nao_e_derivado.png`, `SIMULACAO_cutin_pegou_limpo_nao_e_derivado.png`;
  - `medidas.json`.
- `medidas.json` geral:
  - medidas do EN;
  - tabela de deslocamentos do P;
  - resumo das candidatas.
- Folhas `ORN149_PODRE_composicao_{1..7}_03dez.png`, também copiadas para `IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/`:

| Folha | Conteúdo |
|---|---|
| 1 | ícones 1× nos quatro fundos e 3× (JP, EN, C, F1, H, I) |
| 2 | lettering 6× e 12× |
| 3 | detalhes 24× |
| 4 | máscaras, mapas e P × personagem |
| 5 | pequeno simulado |
| 6 | cut-in simulado |
| 7 | tabela |

Reprodução, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` com `build/venv/bin/python`:
1. `podre_lettering_composicao_03dez.py`
2. `folha_podre_lettering_composicao_03dez.py`

Nenhum dos dois sobrescreve nada.

**Plano preservado:** se o Mike escolher H ou I, a candidata vira a nova matriz. Depois vêm os derivados com os mesmos métodos, uma nova
consolidação, a formalização (22NOV_ao) e o PPSSPP, cada passo com aprovação. Se a F1 for mantida, vale a consolidação
`../ORN149_definitivos_F1_03dez/` como está.
