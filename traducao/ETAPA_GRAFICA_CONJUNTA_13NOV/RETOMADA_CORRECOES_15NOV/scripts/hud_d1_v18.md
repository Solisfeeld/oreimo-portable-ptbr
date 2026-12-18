# v18 — contador azul: o mais perto possível de 1 px entre os algarismos (16/11)

* Pedido do Mike: exatamente 1 px visível entre cada par, em todas as combinações, com o desenho intacto.
* Impossível com o motor: as 3 células têm passo fixo e cada algarismo tem UMA imagem. Espaço entre a (início oₐ, largura
  wₐ) e b na célula seguinte = P + o_b − (oₐ + wₐ); para 1 px em todo par (inclusive a seguido de a) seria preciso
  wₐ = P − 1 para todo a — larguras visíveis do JP: 0/4/5/7 = 9, 2/6/8/9 = 8, 3 = 7, 1 = 4.
* Mais próximo (busca exaustiva das 24 192 combinações de deslocamento, passo 10, nenhum par a 0 px, peso nos 7 valores):
  `recursos/d1_bd_blno_v4.png` = glifos JP intactos, 1 −1 px e 2 +1 px na célula; envpsp.dat contador azul
  (423, 164, 10, 12, 10) → células 403/413/423. Vãos nos 2000 pares: 1 px 32 %, 2 px 44 %, 3–6 px 24 % (sempre com o 1 ou o 3).
* Passo confirmado no jogo pela H28 (v17, passo 11: células 402/413/424 exatamente como na simulação).
