# ORN149 PODRE — auditoria cromática do vermelho (03/12) + candidata EXPERIMENTAL do tom — aguarda o Mike

- Base: `../podre_E_posicao_03dez/ORN149_ornament_E_posicao.png`, sha256 9d5f15b5…. Intocada; é a matriz com o E aprovado.
- **Nada formalizado.** Os derivados (pequeno e cut-ins A/B) ficam para depois da decisão sobre o tom.

| Arquivo | Conteúdo |
|---|---|
| `auditoria_cromatica.json` | JP × EN × PT atual × PT corrigido, por região: alfa, pré-mult., cor reta, HSV, L*a*b*, ΔE76, fundos preto/branco/cinza, faixas de alfa, tons |
| `ORN149_PODRE_auditoria_cromatica_J_03dez.png` | folha: 1/3/6×, fundos, amostras RGBA/HSV, brilho, contorno/fumaça, vórtice, 12/24×, mapas de intensidade e alfa |
| `ORN149_ornament_vermelho.png` | candidata: só o tom do vermelho de fundo corrigido |
| `medidas_correcao.json` | validação da candidata |

Scripts (em `scripts/`): `auditoria_cromatica_ORN149_03dez.py` (só leitura) e `podre_cor_vermelho_03dez.py`.

## Resultado da auditoria

| Região | JP | EN | PT atual | ΔE76 PT atual × EN | ΔE76 corrigido × EN |
|---|---|---|---|---|---|
| vermelho opaco do fundo (moda) | 239,0,0 | 239,0,0 | 226,1,0 | 5,0 | 0,0 |
| traços do vórtice (cor reta mediana) | 239 | 241 | 227 | 5,3 | 0,75 (JP×EN 0,75) |
| extremidades | 242 | 243 | 227 | 6,1 | 1,5 |
| auréola da personagem | 251 | 245 | 226 | 7,2 | 2,3 (JP×EN 2,25) |
| iluminação junto à caveira / mão | — | — | — | 6,7 / 6,6 | 1,8 / 1,6 |
| cabinhos de fumaça | 253 | 244 | 228 | 6,1 | 1,9 (JP×EN 3,4) |
| borda vermelha das letras (opaca) | 254 | 249 | 246 | — | igual (VERM 243; diferença de mistura do antisserrilhado) |

- **Divergência comprovada:** o vermelho de fundo do PT é UMA cor reta, (226–228, 1, 0), em todas as faixas de alfa. É a mediana do
  vermelho sólido da arte limpa (227, 1, 0), usada como `cor` em `podre_vortice_acabamento_02dez.vortice`.
  - JP: 239 em todas as faixas. EN: 239–245. Os dois têm alguns tons 244/251.
  - O PT está cerca de 5% mais escuro (V 0,886 × 0,937). A matiz e a saturação são iguais (vermelho puro).
  - O PT é mais uniforme: 1 tom opaco, contra 3–5 tons nos originais.
- **Estrutura, não cor:** o brilho central do PT é mais opaco (alfa médio 237 × 186; vermelho forte 442 × 207 px). Os vãos entre os
  traços junto ao centro foram preenchidos nas rodadas aprovadas (diâmetro e formato do brilho). Não foi mexido.
- **Fora do escopo da correção** (vêm da arte limpa; personagem preservada):
  - O corpo da personagem está cerca de 10 níveis mais escuro em R, G e B (PT ≈ EN − 10; ΔE 6,2).
  - Os olhos e o sorriso estão mais claros (cor reta mediana 217 × 199; ΔE 8,9). É detalhe da arte em resolução maior; visualmente
    próximo do EN.
  - Fica documentado; uma correção só com o pedido do Mike.
- **JP × EN:** JP e EN diferem entre si na auréola (251 × 245) e na fumaça (253 × 244). A correção não força nenhum dos dois: usa 239,
  a moda dos dois.

## Candidata `ORN149_ornament_vermelho.png`
- sha256 9147d7e1d7d662c0ae812e703331cfcf637a202cbeae2c0c42d7f374d3620d00, md5 eea3cec2d0e37e13cb438ba47415de88, 20598 B.
- **Vermelho de fundo puro:** 6321 px, 73 entradas da paleta. Muda só a cor reta, para (239, 0, 0); o **alfa fica idêntico em todos
  os px**.
- **Misturas:** 116 px de mistura (contorno, fumaça e borda das letras sobre o vermelho de fundo) passam para a cor existente da paleta,
  com o mesmo alfa, mais próxima da mistura ideal.
- **Intocados:** personagem, caveira, letras, posição do E, contorno, fumaça e brilho (estrutura); nenhuma cor nova além de (239,0,0,α).
- 256 cores, transparente (255,255,255,0) com 3231 px (igual), ciclo GIM formato 5 idêntico.
- Contra a recomposição ideal (o mesmo pipeline com `cor` = 239): erro médio de 0,64, contra 2,56 sem a correção.
