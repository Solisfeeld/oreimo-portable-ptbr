# ORN149 PODRE — auditoria final da proposta C (03/12)

**Comparação:** JP × EN × B × C × E. Script: `scripts/auditoria_podre_C_03dez.py`. Números: `auditoria.json`.

**Folhas:**

| Folha | Conteúdo |
|---|---|
| 1 | comparação a 8× (preto e xadrez) e a 1× |
| 2 | pares O–D, D–R, R–E e E–borda a 16× |
| 3 | pequeno 64×48, simulação |

**Escolha artística:** a C é a escolha do Mike. Este documento **não** registra a aprovação dela.

## Conclusão

**Nenhum defeito concreto. A C fica integralmente como está e a candidata F não foi gerada.**

## Itens conferidos

| Item | C | Comparação | Veredito |
|---|---|---|---|
| Espessura das 5 letras (traço p50, px) | P 4,75 · O 3,95 · D 4,19 · R 4,03 · E 4,14 | EN: R 5,75 e as demais 3,25–4,0 | coerente: P é a inicial pesada, como o R do EN; as outras numa faixa de 0,24 px |
| Massa branca | 1088 px | EN 1077, B 1075, E 1096 | equivalente ao EN |
| Contraforma ÷ área da letra | O 0,30 · D 0,32 · P 0,15 | — | O e D da mesma família |
| D novo | alt. 24, larg. 19,6, inclinação 25°, contraforma 68 px² | — | bojo contínuo, haste equilibrada, serifas discretas; o mais legível dos D testados |
| O com P e D | P–O 1,33 / 4,39 · O–D 2,02 / 3,59 | — | O–D no alvo. P–O é o espaço natural sob a barriga do P, o mesmo em B e E |
| R | inclinação 15° (a mais em pé), perna curva | — | dá variedade sem sair da família; contraforma 16,3 px² aberta a 128 |
| E | alt. 24, inclinação 23°, traço 4,14, borda direita 4,0 px | B 4,9 · E 4,1 · ROTTEN N ≈ 1,4 | posição e peso corretos; braços ≥ 2,5 px (mais robustos que os da E da referência) |
| Ondulação | bases P 39,9 · O 41,0 · D 42,5 · R 56,5 · E 64,0 | ROT 41,9 / 41,3 / 41,0, TEN 49,6 / 64,4 / 61,9 | mesma estrutura do ROTTEN: três letras na base, depois a descida |
| Tamanhos | alturas 32,6 / 19,4 / 24,0 / 22,4 / 24,0 | — | alternados. D e E têm a mesma altura, mas larguras, inclinações e bases diferentes (no EN, O e T2 também empatam em 19,1) |
| Vãos | 4,39 · 3,59 · 3,54 · 3,77 | alvo 3,55; EN 2,36–3,74 | R–E +0,2 px, dentro do ROTTEN; sem ganho real em mexer |
| Leitura a 128 e a 64×48 | — | — | legível nos quatro fundos e na simulação do pequeno |
| Nitidez e antisserrilhado | — | — | sem borrão nem degrau grosseiro (folha 2) |
| Contorno vermelho e cabinhos de fumaça | — | — | contínuos, proporcionais, sem halo duplo |
| Manchas, borrões, pixels soltos, resíduos | 0 brancos soltos, 0 buracos de 1 px, 0 componentes < 6 px | — | ok |

**Alfa parcial cercado de opacos.**
- 16 pontos são brancos com alfa ≥ 242 no miolo das letras: invisíveis.
- 2 pontos ficam no vão O–D: (34,82) com alfa 112 e (36,81) com alfa 197. São o vão do próprio vórtice: o fundo limpo ali tem alfa
  14 e 121. A matriz A e a E têm o mesmo tipo de fresta entre as letras (folha 2), e no EN aparecem as mesmas frestas escuras do
  vórtice entre o T e o E. Não é falha de composição.

**Validação.**
- 128×128, 256 cores, transparente (255,255,255,0).
- GIM formato 5 com ciclo idêntico.
- Personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 byte a byte iguais.
- Fora da região alterada, idêntica à matriz.
- Brilho central e vermelho (239,0,0): ver o LEIA-ME da rodada.

**Melhorias avaliadas e rejeitadas:**
- trocar o R ou o E pelos da referência (proposta E). A C ficaria igual à E, e a escolha do Mike foi justamente pelo equilíbrio da C;
- fechar R–E em 0,2 px: abaixo do perceptível;
- clarear a P: sem efeito a 1× (testado na rodada).

**Candidata para escolha definitiva:** `C/ORN149_ornament_C.png`
- sha256 414c0c37504ac11b95e79a808cd73e3a17fe3f853fc9e25735f2c6a13460a960.
