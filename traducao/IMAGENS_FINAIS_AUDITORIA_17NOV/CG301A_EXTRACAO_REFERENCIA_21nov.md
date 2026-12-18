# CG301A — extração de glifos (inglês original + imagem de referência PT) — 21/11

Só estudo. Nada promovido; CG302A–CG311A intactas; os estudos anteriores foram preservados (arquivos novos com nomes próprios).

* Folha: `folhas/CG301A_extracao_glifos_referencia.png`
* Prévia 1×: `candidatas/_testes_CG30x/cg301a_glifos/previa_ref_Historia_Alternativa.png`
* Scripts:
  * `cg301a_referencia_escala.py`: medição da referência.
  * `cg301a_glifos_referencia.py`: extração.
  * `cg301a_composicao_ref.py`: composição e validação.
  * `folha_cg301a_extracao.py`: folha.

## A imagem de referência (medida)

* `2.webp` (= `1.webp`, mesmo md5): 2000×181, WebP com perda, 12 190 cores.
* Escala ≈ 4,144 (32 linhas da faixa verde = 132,6 px). **Não é inteira.**
* **As bordas são desfocadas:** formam uma rampa de ~5 px (≈ 1,2 px da textura), com halo de nitidez.
* **Ícone e faixas foram redesenhados:** cantos arredondados, pingo redondo, outra proporção da linha branca.
  * Consequência: a referência é um **redesenho em alta resolução**, não a ampliação de uma textura.
  * Por isso **não existe** cópia pixel a pixel exata dos glifos dela.
* **A métrica vertical coincide com a do original**, alinhando pela faixa verde:

  | Medida | Referência | Original |
  |---|---|---|
  | Linha de base | 138,98 | 139,0 |
  | Altura-x | 122,9 | 123 |
  | Maiúsculas | 117,55 | 117/118 |

* **Diferenças em relação ao original:**
  * hastes de ≈ 6,0 px, contra 5,5 (fonte ~9 % mais pesada);
  * pingo do "i" 2 linhas mais alto.

## Método

1. **Inglês original (A, i, t, r, e, n):** recortes exatos da textura, com vizinhos limpos. Os 6 foram conferidos byte a byte
   contra a textura.
   * "r" de "Another": o de "route" tem antisserrilhado do "o".
   * "t" de "Another", com a ponta da barra em x 146.
2. **Referência PT (H, s, ó, a, l, v):** extração em três passos.
   * Cada letra é isolada por componentes conectados. A máscara é dilatada 6 px e não inclui as vizinhas.
   * A borda é tomada onde a rampa cruza 0,5 (posição da borda desenhada).
   * O contorno é integrado por área na grade da textura. A fase horizontal escolhida é a mais nítida.
   * O modo "direta", com o desfoque herdado, fica só para comparação.
3. **Ajustes manuais:** nenhum (0 px editados).
4. **Letras repetidas:** cada uma usa um único glifo. Na referência, a ocorrência escolhida é a mais próxima da média
   (a = 1ª, i = 2ª, t = 1ª, r = 1ª).
5. **Kerning:** em cada par, o vão de núcleo cujo vão efetivo fica mais perto do par inglês análogo. O espaço vem do "r␣S".
   O texto começa em x 89.

## Validação

As letras comuns (A, i, t, r, e, n) foram extraídas da referência e comparadas às originais:
* IoU do núcleo de 0,82 a 0,88 (o "i" fica em 0,66, por causa do pingo);
* 5 a 10 % mais tinta na referência;
* hastes de 6 contra 5.

Conclusão: o método recupera a geometria. As fontes são parecidas, mas não iguais.

## Prévia

"⚠ História Alternativa": x 89–367, 279 px (o EN tem 338; o texto da referência ≈ 281).
* 4 271 px alterados, todos no texto.
* Ícone, faixas e resto da textura intactos.
* Só as cores da faixa original.

## Falhas restantes

1. **Peso:** H, s, ó, a, l e v (da referência) têm hastes de 6 px; i, t, r, e, n e A (do inglês) têm 5. A diferença aparece a 12×
   e é discreta a 1×.
   * Caminhos possíveis (decisão do Mike):
     * (a) aceitar;
     * (b) afinar 1 coluna das hastes desses 6 glifos à mão (ajuste localizado e documentado);
     * (c) usar também o A/i/t/r/e/n da referência, o que contraria a prioridade 1.
2. **"s" pesado:** as aberturas são quase fechadas. É o desenho da própria referência.
3. **Vão "is":** a referência usa vãos mais justos em is/st/at/te (≈ 1–2 px); a prévia segue os pares ingleses (2–3 px).
4. **Vértice do "v":** na referência, o "v" e o "a" se encostam (vão 0). Na prévia ficou 2 px (efetivo 5,59 × "ry" 5,68).
