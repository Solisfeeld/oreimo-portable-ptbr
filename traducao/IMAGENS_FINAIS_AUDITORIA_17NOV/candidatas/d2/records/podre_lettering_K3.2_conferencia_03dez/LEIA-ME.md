# ORN149 "PODRE" — conferência final da K3.2 (03/12/2026, SÓ LEITURA)

Nenhuma candidata foi alterada (K3.2 sha256 ae50a9f4…, K3.1.1 60d389d9…, conferidos no início do script). Nada formalizado.
A J continua vigente. PPSSPP não testado.

Folhas `ORN149_PODRE_K3.2_conferencia_*_03dez.png` (cópias em `IF/folhas/`):
1 ícone · 2 pequeno · 3 cut-in (JP × EN × J × K3.1.1 × K3.2; 1×, 2×, 3× e 6×) · 4 hierarquia P × D · 5 espaçamentos no ícone 24× ·
6/6b vãos no pequeno, perfil completo · 7 correções dos canais px a px (K3.1.1 e K3.2).

## D–R no pequeno (pergunta do Mike)

A métrica antiga ("brancura no vão") lê **um único ponto**: o meio do menor segmento entre as letras. `perfis.json` mede o vão inteiro.
Na tabela, "profundidade" é o quanto o vão escurece em relação às letras; "largura" é a extensão do escurecimento no pequeno, a meia profundidade.

| K3.2 (px do pequeno) | P–O | O–D | D–R | R–E |
|---|---|---|---|---|
| distância geométrica | 0,70 | 0,74 | 0,71 | 0,63 |
| largura do vão (meia profundidade) | 1,05 | 0,84 | 0,92 | 0,96 |
| ponto médio (métrica antiga) | 106,5 | 132,8 | 78,1 | 137,7 |
| profundidade | 101 | 105 | 129 | 75 |

**Leitura.** No pequeno, o D–R **não é mais largo** que os outros vãos: tem a mesma distância geométrica (0,71 px) e a mesma largura
visual (~0,9 px). Ele é só **mais escuro**, porque nessa posição o vão cai alinhado com uma coluna de pixels da grade 64×48 e sai como
1 px vermelho limpo. Nos outros pares, o vão cai entre duas colunas e se mistura com as letras. Isso é efeito da fase da grade, não do
espaçamento.

Comparação com as outras versões:
- J aprovada: larguras 0,84–0,96.
- K3.1.1: 0,82–1,09.
- ROTTEN original: 0,82–1,06.

A 1×, 2× e 3× (folha 2), PODRE se lê com ritmo uniforme. A 12× o D–R aparece como uma coluna escura nítida, sem abertura maior que a dos outros pares.
**Conclusão:** não há desequilíbrio visual perceptível. A diferença que a métrica apontou é de contraste do vão, não de espaçamento;
nenhuma alteração foi feita por causa dela.

Reprodução: `IF/scripts/folha_podre_K3_2_conferencia_03dez.py` (cópia em `.py.txt`; exige a pasta ausente).
