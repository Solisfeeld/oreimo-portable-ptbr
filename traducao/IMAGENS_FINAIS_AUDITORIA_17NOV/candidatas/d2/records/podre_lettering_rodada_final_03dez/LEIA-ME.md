# ORN149 PODRE — rodada final de refinamento do lettering (03/12) — CANDIDATAS, nada aprovado

Só o ícone 128×128. Nada formalizado, nenhum derivado gerado (o pequeno aparece só como SIMULAÇÃO de leitura). O manifesto, a A3,
o ORN120, os demais Records, o D1, as ISOs e os builds ficaram intocados.

## Propostas

| | Disposição | Letras | sha256 |
|---|---|---|---|
| **A** | atual (anexo 25), cópia byte a byte | cc4b | 2ecd399ed1960ab53b56de93f871e48a8a917c50585c4d00fe9c545fd3c5857d |
| **B** | escada atual, vãos ópticos, R um pouco maior, E mais leve | cc4b com o peso corrigido | 8d5f4d0ff19a2042… |
| **C** | "POD" na base do P e "RE" descendo, como o ROT/TEN do ROTTEN e a 1ª versão | O, R, E corrigidas + **D novo da referência** | 414c0c37504ac11b… |
| **D** | ritmo autoral do ROTTEN: D alto (≈ T1), R pequeno quase em pé (≈ T2), E médio inclinado (≈ N) | O, D, R, E da referência | 4e3e79b726155814… |
| **E** (extra) | a mesma da C | O, D, R, E da referência | 7bc8ff6a955ec3cd… |

A **E** serve para comparar uma coisa de cada vez: entre C e E muda só a família de letras; entre E e D muda só a disposição.
**Em todas a P é a cc4b intacta.** Ela é a âncora da junção da cabeça, do pé e da fumaça do anexo 22, e já faz o papel do R do ROTTEN:
inicial grande, mais pesada e mais áspera.

## Análise das letras e o que mudou

Peso = espessura do traço nas cristas, em px do ícone (p10/p50). Contraforma = área em px².

| Letra | cc4b | Problema | Solução |
|---|---|---|---|
| O | 2,00/3,01, contraforma 68,6 | 30 % mais fina que D e E e com a maior contraforma do conjunto: parece de outra família (o que o Mike apontou) | **corrigida**: contraforma reduzida no próprio eixo e contorno +0,35 px → 2,75/4,12, contraforma 54, ênfase oblíqua (laterais grossas, alto e baixo finos) |
| D | 2,50/4,04, contraforma 43,5 (larg. 3,8) | bojo achatado, contraforma estreita, massa no pé | **substituída pela D da referência** (C, D, E) → 3,01/4,19, contraforma 68 (larg. 4,25): bojo contínuo, haste equilibrada, serifas discretas |
| R | 3,25/3,81, contraforma 12,6 (larg. 2,9) | um pouco leve; contraforma quase fecha no pequeno | corrigida (+0,25 px só por fora, contraforma 1,12×) → 4,0, contraforma 15,7; referência → 4,08, contraforma 20,7 |
| E | 2,00/4,25 | braços de 2 px e terminais em gota | corrigida (braços ≥ 2,5); referência → serifas limpas, braços finos (p10 1,5 — ver "pontos de atenção") |
| P | 3,75/4,75 | as irregularidades são de desenho (silhueta), não ruído | **intacta, de propósito** (ver abaixo) |

**P (complementos do Mike, 03/12: liberdade em todas as letras).**
- **Suavização testada:** σ 0,5 / 0,75 / 1,0 px, com o que fica a menos de 3 px das regiões protegidas mantido. A 1× a diferença é
  imperceptível: no máximo 10 px² de área.
- **Troca pela P da referência:** exigiria refazer o pé, a fumaça do anexo 22 e a junção da cabeça. São regiões protegidas, já
  aprovadas.
- **Papel no conjunto:** a P faz o do R do ROTTEN, a inicial mais pesada (traço 4,75 contra 4,0–4,3 das outras) e mais áspera. Esse
  contraste de peso é intencional e acompanha o EN (R 5,75 contra 3,3–4,0).

**Referência (anexo 26).** O ROTTEN é ele mesmo um serifado condensado desgastado: T e E têm serifas. A referência do Mike fala a
mesma língua.
- **Matéria-prima:** só a versão **limpa**. O desgaste da outra vira ruído a 128.
- **Preparação de cada letra:**
  - itálico e rotação próprios;
  - escala para a altura de cada papel;
  - deformação orgânica de baixa frequência (0,22 px), que dá a "mão" do ROTTEN sem ruído;
  - peso ajustado à família (≈ 4,0–4,3 px).
- Nenhuma fonte foi aplicada à palavra inteira. Todas as letras foram tratadas uma a uma e depois compostas.

**Espaçamento óptico.** O vão médio por linha, limitado a 5 px, tem como alvo 3,55 px: a média do ROTTEN. A menor distância tem
piso de 1,3 px; no ROTTEN ela vai de 0,79 a 2,02.
- **P–O fica em 4,3–4,5 em todas as propostas.** O espaço sob a barriga do P é aberto por natureza, como no par "PO" de qualquer
  tipografia. Fechar mais faria a O tocar a P.

## Avaliação crítica

| Critério | A | B | C | D | E |
|---|---|---|---|---|---|
| Fidelidade ao JP (identidade, "podre") | ok | ok | ok | ok | ok |
| Compatibilidade com o EN | média: escada monótona | média | **boa**: ROT/TEN | **boa**: ritmo de tamanhos | **boa** |
| Identidade PODRE / coerência da família | O destoa | boa | boa, mas D mais limpa que O/R/E | **muito boa** | **muito boa** |
| Elegância | média | média | boa | boa | **a melhor** |
| Criatividade | — | baixa | média | **a maior** | média |
| Equilíbrio | E pesa no fim | melhor | bom | bom; D alto domina um pouco | **bom** |
| Ondulação e ritmo | escada reta | escada | onda ROTTEN | **onda + alternância** | onda ROTTEN |
| Espaçamento óptico | irregular (4,7/3,5/3,9/4,1) | 4,5/3,6/3,6/4,0 | 4,4/3,6/3,5/3,8 | 4,4/3,5/3,8/4,1 | 4,3/3,5/3,6/3,9 |
| Leitura a 128 | boa | boa | boa | **muito boa** | **muito boa** |
| Leitura no pequeno (simulação) | boa | boa | boa | boa (E fino) | boa (E fino) |
| Limpeza (sem halo, resíduo ou pixel solto) | ok | ok | ok | ok | ok |
| Integração com o fundo | ok | ok | ok | ok | ok |
| Cor (239,0,0) | ok | ok | ok | ok | ok |

**Recomendação: E.**
- É a disposição mais próxima da estrutura do ROTTEN: três letras na base do P, depois a descida.
- As quatro letras novas são de uma família só, coerente com a P.
- Tem o melhor equilíbrio entre elegância e leitura sem ser a mais elaborada.

**D** é a alternativa, se o Mike quiser mais contraste de tamanhos (D alto, R pequeno).
**C** é o caminho conservador: só a D é trocada.
**B** corrige o peso, mas mantém a escada monótona.

**Pontos de atenção**
- Os braços da E da referência ficam em 1,5 px (p10). O ROTTEN fica em 1,95. A 128 eles leem bem. No pequeno a E continua legível
  (folha 6), mas é o primeiro ponto a conferir no PPSSPP.
- A E fica a 3,6–4,1 px da borda direita nas propostas C, D e E. Na A eram 6,9; o N do ROTTEN fica a ≈ 1,4. O recorte do pequeno vai
  até x 128.

## Validação (medidas.json de cada pasta)

- Todas as propostas:
  - 128×128, 256 cores (≤ 256);
  - transparente = (255,255,255,0);
  - **ciclo GIM 5 idêntico**.
- **Fora da região alterada: byte a byte igual à A.** A região exclui a personagem, a caveira, a cópia EN, a junção, o pé do P e a
  fumaça do anexo 22, e todas essas ficaram **intactas**.
- **Fundo, vórtice e brilho:** nada foi redesenhado. Onde uma letra saiu, aparece o fundo limpo já existente. Na A, o raio 36 do
  vórtice tem 1510 px de vermelho forte; nas outras ele vai a 1521–1556, porque os contornos das letras ficaram mais perto do centro.
  O brilho em si não mudou.
- **Vermelho (239,0,0):** a cor ficou igual. O número de pixels cai 90–108 porque as letras novas cobrem um pouco mais de fundo.
- **Limitação de paleta:**
  - 247–248 cores da base ficaram fixas e 8–9 vagas foram usadas;
  - erro médio 1,6–1,7 nos níveis 0–255;
  - 71–116 pixels opacos foram trocados pela cor opaca mais próxima, para não abrir alfa.
- **Pixels alterados a mais de 6 px das letras:** 22–33 por proposta. São só a fumaça vermelha translúcida que acompanha as letras
  no alto, sobre a área transparente, e é por isso que o número de transparentes muda entre 2899 e 2923.

## Arquivos

- `A/`…`E/`, uma pasta por proposta:
  - `ORN149_ornament_X.png`;
  - `letras_8x.npz`;
  - `lettering_letras_brancas.png`, `contorno_fumaca.png`;
  - `px_alterados_vs_A.png`, `mascara_regiao.png`;
  - `SIMULACAO_pequeno_64x48_nao_e_derivado.png`;
  - `medidas.json`.
- `letras_redesenho_8x.npz`: as máscaras cc4b, cc4b corrigidas e da referência adaptada.
- `medidas.json`:
  - parâmetros;
  - anatomia (cc4b, corrigida, referência, EN);
  - medidas do ROTTEN;
  - todas as propostas.
- Folhas 1–8: ícones (1×/3× nos quatro fundos, com JP, EN e versões anteriores), 6×, 12×, 24×, camadas e mapas, pequeno, tabela,
  anatomia. Também copiadas para `IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/`.
- Referências do Mike copiadas para `referencias_mike/ORN149_ref_tipografica_{limpa,desgastada,desenho}_anexo26_03dez.*`.
- Iterações internas, não apresentadas e guardadas sem apagar nada:
  - `../_RASCUNHO_podre_lettering_rodada_final_03dez_iteracao1_letras_cc4b/`;
  - `../_RASCUNHO_podre_lettering_rodada_final_03dez_iteracao2_redesenho_cc4b/`.

Reprodução, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` com `build/venv/bin/python`:
1. `podre_lettering_rodada_final_03dez.py`
2. `folha_podre_lettering_rodada_final_03dez.py`

Nenhum dos dois sobrescreve nada.

**Plano posterior preservado:** pequeno, Pegou limpo, os 6 px, documentação, formalização e PPSSPP. Ele só roda depois que o Mike
escolher.
