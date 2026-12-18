# ORN149 PODRE — pé do P + lado esquerdo do original (anexo 21, 03/12)

Candidata do ícone principal. **Não aprovada, não formalizada.** Derivados (pequeno, cut-in, A × B dos seis px) só depois da aprovação.

* Base: `podre_vermelho_03dez/ORN149_ornament_vermelho.png` (sha256 9147d7e1…).
* Retoque: `referencias_mike/ORN149_ref_P_pe_e_lado_esquerdo_anexo21_03dez.png`.
* Script: `scripts/podre_lado_esquerdo_pe_P_03dez.py`. Folhas: `scripts/folha_podre_lado_esquerdo_03dez.py`.
* Candidata: `ORN149_ornament_lado_esquerdo.png`: 128×128, 256 cores, transparente único (255,255,255,0), ciclo GIM formato 5 idêntico.

## Pé do P
* Polígono medido na borda do retoque, em 8×, com a mesma técnica da perna do R.
* Só a zona y ≥ 36, x 52,5–59,5 muda. O resto do P e as letras O, D, R, E ficam idênticos.
* Base plana em y 39,19 (anexo 39,06; antes 39,44 com ponta afinada).
* Largura em y 38,5: 53,56–57,94 (anexo 53,69–57,94; antes 53,81–56,94).
* IoU com o anexo: 0,857 → 0,956.
* Contorno vermelho e fumaça recalculados pelo compositor da matriz, com o vermelho 239.
* 16 px alterados (erro de quantização ≤ 3).

## Lado esquerdo
* Original usado: **EN**.
  * Na área copiada, JP e EN são quase iguais: diferença pré-mult. média de 1,05 na personagem.
  * Só 184 px diferem mais de 20, quase todos junto ao 腐 do JP (braço, mão, x ≥ 55) e na auréola.
  * O 腐 cobre a região do P e da mão; o ROTTEN do EN fica afastado da personagem.
* Cópia direta dos px RGBA, sem reamostrar, filtrar ou ajustar cor: 7217 px.
  * 5110 saem idênticos ao EN.
  * 2107 mudam só pela paleta: máx. 10 pré-mult., média 0,31, α até 7.
* A costura acompanha a linha azul (x ≈ 47–52) por programação dinâmica, passando onde EN e PT já coincidem.
* **Desvio consciente — mão copiada do EN:** a personagem inteira (corpo, braço e **mão**) vem do EN.
  * A personagem do PT (arte limpa) é ~20–25 % mais escura que a original, inclusive braço e mão.
  * Qualquer corte dentro da personagem (tronco ou pulso) deixaria um degrau de 20–30 níveis.
* Ficam do PT:
  * a caveira;
  * as letras, o contorno e a fumaça;
  * o encaixe do P na cabeça (cabeça do PT a ≤ 4 px do P);
  * a vizinhança do ROTTEN (< 4,5 px), para não trazer resíduo.
* Junção: 152 px numa faixa de 3 px do lado PT, só fora da personagem, com mistura 75/50/25 % do EN.
  * Onde ficam: o fim dos traços do vórtice sob o braço e a auréola sobre a cabeça.

## Paleta
* 366 cores exatas seriam necessárias. Fusão gulosa de menor custo:
  * a personagem copiada pesa 3;
  * as cores das letras, do contorno, da fumaça e da caveira do PT nunca são removidas.
* Diferenças por categoria:
  * cópia: 2107 px (máx. 10);
  * pé: 16 px (≤ 3, quantização);
  * junção: 152 px (≤ 5 do alvo);
  * PT que fica: 289 px de vórtice e fundo (máx. 9,6, média 0,07). Letras, contorno, fumaça e caveira: 0.

## Folhas
* K: JP, EN, PT antes do vermelho, PT vermelho, retoque e nova; 1× e 3× em xadrez, preto, branco e cinza.
* L: as seis versões a 6×.
* M: personagem e fumaça a 12× e 24×, pé do P a 24×, zooms da junção.
* N: mapas de categorias, máscara de cópia, diferenças e P em 8×.
* N2: cor da personagem antes e depois.

Números completos em `medidas.json`. Máscaras em `mascaras.npz`.
