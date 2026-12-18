# ORN149 PODRE — pé do P inspirado no R de ROTTEN (03/12) — CANDIDATA, não formalizada

Base: `podre_fumaca_pe_P_anexo22_03dez/ORN149_ornament_anexo22.png` (sha256 bdb751b0…), a candidata mais recente.
Referência formal: R de ROTTEN no EN (`build/imagens/disco2/en/image_ornament__ORN149.gim.png`, haste x 54–59, y 30–40).
Script: `scripts/podre_pe_P_R_rotten_03dez.py`; folhas: `scripts/folha_podre_pe_P_R_rotten_03dez.py`.

## Resultado
`ORN149_ornament_pe_P_R.png` — sha256 cc4b286588e9b5316a419807751f163a076001c2c7c1530162a6e2ea0426751d.
128×128, P8 de 256 cores (0 novas), transparente (255,255,255,0) em 2948 px, ciclo GIM formato 5 idêntico.
8 px alterados (y 37–40, x 57–59); fora deles, idêntico à base byte a byte.

## O pé do R (medido na isolinha G = 128 do EN)
A haste afina até ≈57,4 (y 37) e abre num pé à direita: 57,75 (y 38) → 58,0 (y 39), com a base subindo para a direita
(40,25 em x 56 → 39,0 em x 58). É uma cunha lateral curta, de canto vivo embaixo.

## Adaptação ao P
* Mesma lógica: a cintura (≈57,25 em y 36) fica; dali a borda direita abre em curva côncava contínua até a ponta (58,42; 39,02),
  e a base sobe levemente até ela (39,36 → 39,2). A haste do P é mais larga (≈3,6 px contra ≈2,7 do R), então a abertura
  é proporcional: ≈ +1,0 px contra ≈ +0,6 no R.
* Borda direita antes → depois: y 37 57,50 → 57,50; y 38 57,62 → 57,88; y 38,5 57,50 → 58,12; y 39 57,38 → 58,25.
* Sem gota, bulbo, escorrido ou filete: a ponta fica dentro da altura da base.
* Polígono 8×, gaussiana σ 1/8 px, limiar 0,5. Só muda a máscara do P em y ≥ 36,4 e x ≥ 55,5; a emenda coincide com a curva anterior.
  Borda esquerda, base à esquerda, haste acima de y 36,4, bojo, contraforma e topo idênticos; letra não deslocada nem redimensionada.
* Contorno vermelho recalculado pelo mesmo compositor, aplicado só nos px em que a letra mudou + 1 px; nenhum px perde alfa
  (inclusive após a quantização: cor trocada pela mais próxima da paleta com alfa suficiente).

## Arquivos
`px_alterados_pe_P.png`, `mascara_regiao_pe_P.png`, `lettering_P_novo.png`, `P_8x_pe.png` (8×: azul entrou, vermelho saiu),
`mascaras.npz`, `medidas.json`, folhas `ORN149_PODRE_pe_P_R_{1_icones_12x,2_detalhes}_03dez.png` (cópias em `IF/folhas/`).

Derivados (pequeno, cut-in, A×B dos seis px) NÃO gerados — aguardam aprovação.
