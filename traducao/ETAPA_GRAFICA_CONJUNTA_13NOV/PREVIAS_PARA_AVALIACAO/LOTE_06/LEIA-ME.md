# Lote 6 — `bd_smenu.gim` dos dois discos (revisão) e Escolha / Usar / Usou

Propostas em cópia isolada. Nada integrado, nenhuma ISO oficial alterada, nenhuma imagem aprovada.

## `bd_smenu.gim` do Disco 1 (referência: o JP do Disco 1, sem arabescos)

| Arquivo | O que mostra |
|---|---|
| `A1_bd_smenu_D1_JP_atual_propostas.png` | JP, PT atual, PT atual + "???" do JP, proposta 1 e proposta 2 (4×) |
| `A2_bd_smenu_D1_interrogacao_zoom.png` | O "???" a 12× |
| `A3_bd_smenu_D1_tracos_zoom.png` | Kuroneko, Ayase e Index a 10×: espessura dos traços |
| `A4_bd_smenu_D1_resolucao_real.png` | Todas as versões a 1× e 2× |
| `A5_bd_smenu_D1_pixels_Ayase.png` | Os 4 pixels do "y" de Ayase, antes e depois (10×) |

- **"???"**: os pixels do JP, idênticos. A faixa japonesa não divide pixel com a faixa de cima nem com a de baixo.
- **Nomes, medições:**

  | | Altura | Haste vertical | Tinta total (7 nomes) |
  |---|---|---|---|
  | JP | 22–24 px | 3 px | 3.600 px |
  | PT atual (P052 Bold) | 16 px | 3 px | 2.850 px |
  | Proposta 1 (Mincho, maiúsculas 18 px) | 19–21 px | 3 px | 3.560 px |
  | Proposta 2 (Mincho, maiúsculas 17 px) | 19 px | 3 px | 3.220 px |

- **Fonte das propostas:** Noto Serif CJK JP Bold. É uma fonte Mincho; as letras latinas dela foram desenhadas para
  acompanhar os kanji dessa família. Mesma fonte, corpo e centralização nos sete nomes; cor de cada faixa amostrada do JP.
- **Proposta 1:** peso visual quase igual ao do JP (área de tinta 1 % menor). "Kuroneko" ocupa quase a faixa inteira,
  como "インデックス" no JP.
- **Proposta 2:** um pouco mais leve, com mais respiro nas laterais.
- **4 pixels de Ayase:** removidos nas três versões novas. Nas propostas nenhum pixel cruza a divisa das faixas.
- **Limite:** os kanji ocupam a altura toda da faixa; as minúsculas latinas não, então a faixa fica com mais vazio
  acima e abaixo. Não estiquei as letras.
- Não testado no PPSSPP (seleção de personagem do minijogo, fora do alcance dos roteiros).

## `bd_smenu.gim` do Disco 2 — A × B

| Arquivo | O que mostra |
|---|---|
| `B1_bd_smenu_D2_A_x_B_resolucao_real.png` | JP, A e B a 1× sobre o fundo da tela de seleção (`bd_sbg`) e a 3× |
| `B2_bd_smenu_D2_transparencia_diagnostico.png` | Em magenta, onde a área antes coberta pelos kanji ficou transparente |

- **Simulação:** a posição do submenu na tela não é conhecida; usei o centro da área branca do `bd_sbg`.
- **Comparação:**

  | | Altura | Haste | Centro (eixo 63,5) | Pixels transparentes em área nunca vista | Arabesco encostado neles |
  |---|---|---|---|---|---|
  | A (corpo 19) | 15–17 px | 3 px | 62,0–64,0 | 1.392 | 9 px |
  | B (corpo 21) | 17–19 px | 3 px | 63,5–64,5 | 1.255 | 10 px |

- **Transparência:** a área exposta fica acima e abaixo das letras, entre o brilho rosa e a borda da faixa; no jogo
  mostra o fundo. Nenhum arabesco aparece cortado: só 9–10 pixels encostam nessa área, e o desenho continua igual
  ao do JP.
- **"???" e ponto roxo ao lado de "Sena":** idênticos ao JP, preservados.
- **Arabescos e asas:** pixels do JP em cada faixa nas duas opções.

## Escolha / Usar / Usou (`os_icon.gim`, dois discos)

| Arquivo | O que mostra |
|---|---|
| `C1_os_icon_D1_JP_anterior_corrigido.png` | Disco 1: JP, PT anterior e corrigido, a 8× |
| `C2_os_icon_D2_JP_anterior_corrigido.png` | Disco 2: idem |
| `C3_os_icon_D2_PPSSPP.png` | Disco 2 no PPSSPP, antes × depois |

- **Diagnóstico:** no JP, "SELECT" e "SET?" são letras de pixel (6 e 7 linhas, traço de 1 px, 3 px de largura),
  brancas, cada uma com contorno colorido de 1 px e sombra de 1 px. Onde as letras ficam a 1 px umas das outras, os
  contornos se tocam e formam a plaquinha. No PT anterior, uma fonte vetorial condensada e suavizada foi espremida no
  mesmo espaço e virou uma massa clara.
- **Correção:** "ESCOLHA" e "USAR?" em glifos de pixel no traçado do JP (S, E, C, L e ? seguem o JP; O, H, A, U e R
  usam o mesmo traço), com contorno de 1 px na cor da plaquinha do JP de cada disco e sombra. As cores de cada disco
  são as do seu JP: Disco 1 com ESCOLHA verde e USAR? laranja; Disco 2 o inverso.
- **"USOU!!":** mantido como está. É a sua 4ª edição pixel a pixel (25/10), aprovada e validada no PPSSPP; o Disco 2
  usa o mesmo desenho, recolorido.
- **No jogo (Disco 2, C3):** as três situações foram vistas antes e depois. "USAR?" ficou claramente mais legível.
  "ESCOLHA" melhorou, mas continua pequeno: o jogo desenha o ícone com uma leve suavização que borra letras de 1 px.
  O Disco 1 usa o mesmo desenho e não foi testado no PPSSPP.
- **Traduções** conferidas, sem mudança: SELECT aparece quando há palavra-chave para escolher ("ESCOLHA"); SET? é a
  pergunta do sistema antes de aplicar com □ ("USAR?"); SET!! confirma a ação ("USOU!!").
