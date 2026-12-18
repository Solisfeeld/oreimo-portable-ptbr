# D1 CG201A: candidata única PT (22/11)

**Não aprovada e não promovida.** Nenhuma ISO foi tocada. A CG302A V1 e as CG301A–CG312A foram só lidas (md5 da V1 conferido: c216d5ce).

- Script: `scripts/cg201a_d1_pt.py`
- Medidas: `candidatas/_CG201A_D1/candidata.json`
- Folhas: `folhas/CG201A_D1_candidata_1_geral_1x_4x.png`, `_2_8x_12x.png`, `_3_glifos_24x.png`, `_4_mapa_e_bordas.png`

| Arquivo | md5 |
|---|---|
| `candidatas/_CG201A_D1/CG201A_D1_pt_candidata_22nov.png` | 3579feee… |
| `candidatas/_CG201A_D1/CG201A_D1_fundo_limpo.png` | 93ff2ccd… |

## 1. Tipografia: reaproveitada, nada redesenhado

**Fontes:**
- **Letras:** as camadas de branco de `candidatas/_testes_CG30x/CG302A_pt_manual_glifos.npz`, as mesmas da aprovação, incluindo o A de "Another" e o P de "Perspective".
- **Posições:** as de `CG302A_maiusculas_V1.json`, campo "letras/depois", com 20 letras na faixa superior e 19 na inferior.

**Preservado da V1:**
- kerning e espaço entre palavras;
- P-e 1 e A-l 1;
- "a" final em x 249 e "H" inicial em x 321;
- a mesma linha de base de cada faixa.

**Prova de que são as camadas aprovadas:** recompus a V1 com elas, sobre o fundo limpo aprovado e com o K do arquivo. Deu 40 px diferentes, todos dentro das letras e com 1 a 5 níveis.
- A causa é a ordem de quantização: a V1 foi desenhada em etapas, e cada etapa escolheu a cor mais próxima na paleta da versão anterior.
- O desenho e a posição das letras são os mesmos.

## 2. Fundo limpo do D1

- **Método:** o mesmo dos fundos das CG30x (`cg30x_fundos_todos.reconstruir`), com as pegadas do texto inglês medidas no próprio D1.
- **Pegadas:** 1.721 px na faixa superior e 1.114 na inferior, todos classificados "exatos", porque as faixas do D1 são uniformes em cada linha. Nenhum ficou "modelo" ou "incerto".
- **Cores:** 0 cores novas e 0 cores do laranja do D2.
- **Fora da pegada:** 0 px alterados. O degradê verde, as pontas diagonais, o logotipo e a transparência são os do JP.
- **Conferência do método:** aplicado à CG302A JP, ele reproduz o fundo limpo aprovado da CG302A com 0 px de diferença.

## 3. Sombra: os coeficientes, explicados

Geometria reaproveitada: (+1, +1).

| Valor | O que é |
|---|---|
| 0,465 | primeira estimativa global da família, no cabeçalho de `cg30x_pt.py` (20/11). Foi **substituída** |
| 0,502 / 0,500 | K da CG302A (sup./inf.) na tabela por arquivo (`cg30x_variantes_espacamento.K`), medido com `k_imagem` (1 − C/B no pixel abaixo e à direita de um branco puro, sobre o fundo limpo, mediana dos núcleos ≥ 0,2). **É o K com que a V1 aprovada foi desenhada.** Refazendo a medida agora: 0,502 / 0,500 |
| 0,394 / 0,386 | o "s" da rodada anterior, feito com outro estimador, simplificado (B = mediana da linha, seleção pela cobertura estimada). Não equivale a K. **Descartado** |
| **0,501 / 0,496** | **K do D1**, medido com o mesmo `k_imagem` na CG201A JP sobre o fundo limpo do D1. **É o K usado na candidata** |

A sombra do D1 tem praticamente a mesma intensidade da do D2: 0,001 de diferença na faixa superior e 0,004 na inferior. O tom vem do verde do próprio D1.

## 4. Conferências

| Item | Resultado |
|---|---|
| Dimensões | 512×272 |
| Transparência | idêntica ao JP |
| Paleta | 240 cores, **todas da paleta da CG201A JP** (0 fora dela) |
| Pixels alterados | 2.705, só em x 88–472, y 217–247 (a mesma caixa da V1 sobre o JP do D2) |
| Alterações fora do texto PT e da pegada do texto EN | 0 |
| Resíduo do inglês | 0 px. Na pegada do texto inglês, o que não é letra PT é exatamente o fundo limpo |
| Bordas diagonais | 0 px alterados. As diferenças nas janelas das bordas são do "a" final (x 252–257) e do "H" (x 321–325) |
| P de "Perspectiva" | idêntico ao do JP: a mesma letra no mesmo lugar, com o mesmo alinhamento à direita |
| Quantização | máximo 9,6 níveis, média 1,0, p99 4,5 (a V1 teve 11,2 / 9,0) |
| Integridade dos glifos | cobertura do branco extraída da candidata × da V1: correlação 0,9995 nas duas faixas, 0 px com diferença > 0,2 |
| PNG → GIM (formato 5, o do JP) → PNG | 0 px |

## 5. Os 8 destinos da CG201A (nenhum substituído)

Todos têm o mesmo GIM JP (md5 86a4a226…):

1. `image_event/CG201A.gim` (global)
2. `script/GIFG_0000A/002image_event/CG201A.gim`
3. `script/HKYM_0000E/002image_event/CG201A.gim`
4. `script/IYAN_0000E/002image_event/CG201A.gim`
5. `script/JROC_0000E/002image_event/CG201A.gim`
6. `script/KIFK_0000A/002image_event/CG201A.gim`
7. `script/LAKA_0000/002image_event/CG201A.gim`
8. `script/MGIM_0000/002image_event/CG201A.gim`

A ferramenta A3 troca as 8 ocorrências pela chave "CG201A.gim" (global + cópias), mas isso ainda não está no manifesto.

## 6. Conferência de exibição da CG301A e da CG306A (só diagnóstico)

Índices globais no D2: CG301A = 448, CG306A = 453.

- **Posição 6 de TODOS os tipos de bloco** (212, 213 e demais), nas 269 cenas: **0** ocorrências das duas.
- **Qualquer outra posição** dos blocos sem texto: **0**.
- **Cópias em pastas de cena:** nenhuma; só a entrada global. Logo, não há mecanismo de índice local a conferir.
- **Álbum:** índices 0–446; 448 e 453 não aparecem (21/11).
- **Controle:** as outras nove são encontradas pelo mesmo procedimento:
  - CG302A 1×; CG303A 13×; CG304A 3× no bloco 213 + 1× no 702; CG305A 1×; CG307A 1×; CG308A 1×; CG309A 1×; CG310A 5×; CG311A 1×;
  - a CG312A, 8×.

**Conclusão:** a investigação de 21/11 está confirmada. Ela varria a posição 6 de todos os tipos de bloco, portanto incluía o 212. **CG301A e CG306A não têm referência de exibição.** O erro de 22/11 sobre a CG201A foi só da auditoria do D1.
