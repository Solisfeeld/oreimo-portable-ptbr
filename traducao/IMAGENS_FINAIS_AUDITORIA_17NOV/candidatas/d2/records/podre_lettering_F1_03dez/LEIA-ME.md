# ORN149 PODRE — conferência final da F e a F1 (03/12) — CANDIDATA, nada aprovado

A F é a escolha artística do Mike. A conferência encontrou **um defeito concreto**, e a **F1** é a F com essa única correção.
Nada mais mudou: O, D, R, E, disposição, efeitos e paleta são os da F.

| | sha256 |
|---|---|
| F (`../podre_lettering_revisao_total_03dez/F/`) | 40ff51e68d95dea96ddacdcb450567b2232d417b813e6c3502a8272c19e9c9a8 |
| **F1** (`ORN149_ornament_F1.png`) | 0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a (md5 e063d6939ba237588f2124bb437bb9de) |

## O defeito: a P atrás da cabeça

- **Como a personagem entra:** ela é a cópia do EN, protegida e desenhada por cima das letras.
- **O que a fusão da P considerou:** a fumaça do anexo 22, o pé, a cópia EN e a junção, mas **não** a silhueta da personagem.
- **Efeito:** em y 33–38 a haste nova entrava **3,1 px²** na silhueta. Ali a P ficava escondida atrás da cabeça, o branco encostava
  direto no escuro e **a borda vermelha entre a cabeça e a P sumia**. Na C havia 0,88 px de folga e a borda aparecia.
- **Correção (F1):** a personagem entrou nas zonas de continuidade da fusão. A menos de 1,6 px dela vale o contorno antigo da
  haste, que é reto e tem folga de 0,88 px; até 3,0 px há uma transição; daí em diante vale a P nova da F, sem mudança.
- **Resultado:**
  - sobreposição 0;
  - folga 0,88 px, igual à C;
  - borda vermelha de volta (folhas 1b e 2);
  - **34 px** de diferença entre F e F1, todos na haste junto da cabeça.
- **A G tem a mesma P e o mesmo defeito.** Fica registrado aqui; a G não foi escolhida e não foi refeita.

## Conferência pedida

| Item | Resultado |
|---|---|
| P × cabeça e borda vermelha | F: defeito acima. **F1: folga 0,88, borda preservada** |
| Silhueta, auréola e fumaça da personagem | 4585/4585 px iguais à C. Os 137 px que diferem do EN original são correções aprovadas antes (vermelho corrigido), idênticas na C |
| P × fumaça do anexo 22 | região byte a byte; sem emenda visível a 24× (folha 2) |
| Os 4 px do anel da fumaça | todos do vermelho (239,0,0) translúcido; só o alfa muda: 44→69, 66→44, 57→91, 178→131. A fumaça gerada acompanha o contorno novo do bojo. Os vizinhos têm a mesma ordem de alfa, então não há buraco nem emenda. A 24× é imperceptível |
| Haste e pé | haste contínua, pé idêntico ao aprovado (região do pé byte a byte) |
| Espaçamento P–O | 1,33 / 4,53. É o espaço sob a barriga do P, o mesmo par aberto da C (4,39) e da G (4,44). Fechar mais faria O e P se tocarem; **mantido** |
| Espessuras e anatomias | P 4,78 (inicial pesada, como o R do EN); O 3,95 · D 4,19 · R 4,03 · E 4,14, uma faixa de 0,24 px |
| Ondulação e tamanhos | bases 40,0 / 41,0 / 42,5 / 56,5 / 64,0 (ROT/TEN); alturas 32,8 / 19,4 / 24,0 / 22,4 / 24,0 |
| Brancos | 0 soltos, 0 buracos de 1 px, 0 componentes < 6 px |
| Contorno vermelho e cabinhos de fumaça | contínuos, sem halo duplo (mesmo compositor da F) |
| Leitura a 128 e no pequeno (simulação) | boa (folhas 3 e 4a) |
| Fundo e refinamentos anteriores | personagem, caveira, cópia EN, junção, pé e fumaça do anexo 22 byte a byte; fora da região das letras, idêntico à matriz |

**Comparação com a G.** O que a G tem de melhor é a unidade da família: O, R e E mais limpos. Mas isso troca justamente a
irregularidade que levou à escolha da F. Nenhuma característica da G foi incorporada.

**Pontos que ficaram como estão:**
- o par P–O, explicado na tabela;
- o pixel de alfa parcial (34,81) entre O e D: é a fresta do vórtice no fundo limpo, igual à da C;
- o branco com alfa 238 em (26,79): invisível.

## Validação (medidas.json)

- 128×128, 256 cores, transparente (255,255,255,0).
- **Ciclo GIM formato 5 idêntico.**
- Regiões protegidas **intactas**: personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22.
- **Paleta:** 234 cores fixas + 22 vagas usadas, erro médio 1,66.
- **Brilho:** contagem do vermelho forte no raio 36 = matriz 1510 · C 1556 · F1 1556. O brilho em si não muda.
- **Vermelho (239,0,0):** a cor não muda; a contagem varia só pela área coberta (C 6100 · F1 6128).

## Arquivos

- `ORN149_ornament_F1.png`
- `letras_8x.npz`
- `P_8x.npz`: P cc4b, P da F, P da F1 e a personagem a 8×.
- `lettering_letras_brancas.png`, `contorno_fumaca.png`
- `mascara_oclusao_regioes_protegidas.png`
- `px_alterados_vs_C.png`, `px_alterados_vs_F.png`, `mascara_regiao.png`
- `SIMULACAO_pequeno_64x48_nao_e_derivado.png`
- `medidas.json`, `auditoria_defeitos.json`
- Folhas, também copiadas para `IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/`:

| Folha | Conteúdo |
|---|---|
| 1a | P × personagem a 12×: JP, EN, C, F, F1, G |
| 1b | contornos das máscaras, máscara de oclusão, mapas × C e F1 × F |
| 2 | haste, pé e fumaça a 24×; os 4 px |
| 3 | ícones nos quatro fundos |
| 4a | pequeno |
| 4b | validação |

Reprodução, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` com `build/venv/bin/python`:
1. `podre_lettering_F1_03dez.py`
2. `folha_podre_lettering_F1_03dez.py`

Nenhum dos dois sobrescreve nada. A F e todas as versões anteriores ficam intactas.

**Plano posterior preservado:** derivados, Pegou limpo, os 6 px da sombra, documentação, formalização e PPSSPP. Ele só roda depois da
aprovação do Mike.
