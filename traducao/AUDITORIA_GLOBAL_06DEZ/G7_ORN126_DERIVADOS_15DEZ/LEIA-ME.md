# G-7, complemento — derivados do ORN126 (D2) com o recuo do JP (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_G7_COMPLEMENTO_DERIVADOS.md`. **Estado: ✅ APROVADOS pelo Mike em 15/12, 22h28** (`AG/PROMPT_MIKE_15DEZ_G7_APROVACAO_DERIVADOS.md`); G-7 definitivamente
encerrado. Na reserva do 22NOV_aq, as linhas 547 e 459 passaram para estes arquivos (hashes completos em `RESERVA_22NOV_aq.tsv`). Nenhuma ISO. O ícone aprovado (md5 b54684ea)
não foi tocado: é só a matriz.

## Como cada derivado acompanha o ícone (comportamento do JP)
* **Pequeno** (`image_main/ORN126.gim`, 64×48): no JP é a redução do ícone de 128 para 48×48 (o resto da largura é transparente).
  O algoritmo de 18/11 (`IF/scripts/records_pequenos.py`) é o mesmo: com o ícone anterior (x 17) ele reproduz o pequeno vigente
  (md5 ace03604) pixel a pixel. Com o ícone aprovado, 156 px mudam, todos da paleta do pequeno JP (0 cor nova).
* **Cut-in** (`CUT_ORN126.gim`): no JP o cut-in leva o texto do ícone na mesma posição (início medido igual: 32,55 nos dois; recuo
  8,7 no ícone e 8,9 no cut-in). O ícone mudou só nas linhas 31–66 (768 px) e o "Pegou!" de 30/11 ocupa as linhas 73–127, sem
  sobreposição. O cut-in novo é o de 30/11 com esses 768 px trocados pelos do ícone aprovado:
  - "Pegou!" e todo o resto idênticos ao de 30/11, byte a byte;
  - paleta pelo método de 02/12 (254 cores fixas + 2 vagas): 642 px idênticos ao ícone, os demais com erro ≤ 2 níveis (médio 0,18);
  - o de 30/11 diferia do ícone anterior nesses px em até 2 níveis, o mesmo erro de paleta;
  - recuo medido no cut-in novo: 8,7 px.
* **E5 no cut-in:** só a técnica A cabe (paleta cheia; a B não tem entrada livre). Alfa 0 → branco, a cor dos transparentes do JP
  (100 %). Visíveis e alfa idênticos; codificador da A3 idêntico.

## Franjas (simulação OpenGL 2×, a do E5; pior fundo)
| | escura | clara | ΔL mín / máx |
|---|---|---|---|
| cut-in JP | 0 | 736 | −1,7 / 31,0 |
| cut-in EN | 934 | 0 | −23,7 / 10,9 |
| cut-in PT 30/11 (x 17, sem E5) | 1.303 | 0 | −39,2 / 1,0 |
| cut-in PT novo, sem E5 | 1.299 | 0 | — |
| **cut-in PT novo + E5 A** | **0** | **771** | −15,0 / 31,1 |
| pequeno JP / PT anterior / PT novo | 0 / 0 / 0 | 0 / 0 / 0 | −2,8 / 14,8 (os três) |

A franja clara do cut-in novo é do mesmo tipo e intensidade da do JP (máx 31,1 × 31,0), com 35 px a mais (771 × 736).

## Arquivos (somente leitura)
* `derivados/ORN126_main_G7_recuo_JP.png`: md5 d3e8f95caf716bf1304f2490bf4637e7, sha256 6e3c2d43f20fea0461e6c1f40b921ec43ded859a6108ca020a2a30c47c74922e.
* `derivados/CUT_ORN126_G7_recuo_JP_E5A.png`: md5 a055e53e3d638e5e7064887479900fad, sha256 fb738e496ad1105d2d0b6ae93c0fb7c7fa8331ce29594e2d65ecfba87d622b85.
* `folhas/G7_ORN126_pequeno_JP_EN_anterior_atualizado.png` e `folhas/G7_CUT_ORN126_JP_EN_anterior_atualizado.png`: JP × EN × PT anterior ×
  PT atualizado; 1:1 sobre cinza e xadrez; ×6 / ×4 sem suavização; simulação 2× sobre cinza, preto, vermelho e branco; franjas no rodapé.
* `medidas_derivados_G7.json`, `geracao.log`. Scripts: `AG/scripts/g7_derivados_orn126_15dez.py` e `AG/scripts/g7_folhas_derivados_15dez.py`.

## Pendente
* Só a conferência no PPSSPP na ISO de teste consolidada (ícone, pequeno e cut-in "Pegou!" do ORN126; franjas em OpenGL 2×).
