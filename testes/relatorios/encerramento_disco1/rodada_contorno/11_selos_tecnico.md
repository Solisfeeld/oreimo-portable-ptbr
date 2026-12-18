# Selos GOOD♥ / BAD! / BOA♥ / RUIM!: conclusão técnica (31/10/2026)

Conclusão: **Texturas completas e formato aceito em teste artificial; recorte e posicionamento durante o uso normal ainda não verificados.**
Não há defeito de corte ou sobreposição demonstrado na ISO de entrega.

## O que foi medido

| medida | GOOD♥ JP | BOA♥ PT | BAD! JP | RUIM! PT |
|---|---|---|---|---|
| dimensões | 64×32 | 64×32 | 64×32 | 64×32 |
| formato | P4 (16 cores) | P8 (256) | P4 (16 cores) | P8 (256) |
| ordem de pixels | 1 (swizzled) | 1 | 1 | 1 |
| alfa > 0: x / y | 0–63 / 0–26 | 0–63 / 0–26 | 0–63 / 0–26 | 0–63 / 0–26 |
| alfa ≥ 128: x / y | 0–60 / 0–26 | 0–60 / 0–26 | 0–60 / 0–26 | 0–60 / 0–26 |
| pixels visíveis | 1.007 | 1.015 | 1.073 | 1.083 |
| pixels visíveis fora da área JP | — | 8 | — | 10 |

Coração e pincelada de BOA♥ em x ≥ 46: idênticos ao GOOD♥ (pixel a pixel). Os 8 e 10 pixels ficam dentro do mesmo retângulo.

## No motor (RAM gravada no bloco 16 da AKYO_0020T, ISO JP e ISO PT)

As 120 texturas de `image_main` ficam num vetor na ordem do pacote (sg_hint_bad = índice 104, sg_hint_good = 105, sg_systex = 114). Cada uma vira um objeto (vtable 0x08A84930).

| campo do objeto | hint_good JP | hint_good PT | hint_bad JP | hint_bad PT |
|---|---|---|---|---|
| tamanho | 64×32 | 64×32 | 64×32 | 64×32 |
| área útil | 64×32 | 64×32 | 64×32 | 64×32 |
| passo por linha (bytes) | 32 | 64 | 32 | 64 |
| formato | 4 | 5 | 4 | 5 |
| cores | 16 | 256 | 16 | 256 |

Mesma escala e mesma área: a única diferença é P4 × P8, que o motor usa em quase todas as outras texturas. sg_systex: 128×56 úteis em textura de 128×64, igual nos dois.

## O que continua sem resposta

* **Rotina de exibição: não identificada.** Nenhum objeto de tela guarda esses selos (nem sg_systex) no ponto medido; só `sg_window`, que está visível, aparece ligado a um objeto com coordenadas (x 0, y 184, 480×88). Portanto, as coordenadas e o recorte do uso normal não estão em nenhum dado que eu tenha conseguido ler.
* **Pontos de parada de leitura** nas entradas 104, 105 e 114 da tabela e nos 3 objetos, blocos 35 a 215 da AKYO_0020T, □ nas 3 janelas de réplica, opção de dicas desligada (v77b): **nenhuma leitura** pelo código do jogo; só o alocador de memória no fim da cena. O controle `sg_wait` confirmou que o método funciona (v77).
* JP × PT em uso normal: **sem evidência reproduzível**, porque a dica não aparece em nenhuma das duas ISOs nos testes (JP v50, PT v47/v48/v52).

## O que não vale como prova

Os testes no lugar do ícone ♪ (Histórico) e da etiqueta NOVO (Álbum) usam espaços feitos para texturas menores. O corte visto neles vem do teste. Não prova defeito nem ausência de defeito no uso real.

O teste em cut-in de 512 px (v75) prova só que as texturas abrem inteiras e que o motor aceita o formato.
