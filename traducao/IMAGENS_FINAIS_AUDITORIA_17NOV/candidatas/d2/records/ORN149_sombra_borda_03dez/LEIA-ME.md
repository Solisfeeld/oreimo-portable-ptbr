# ORN149 — correção dos 6 px de sombra do "Pegou!" (03/12) — CANDIDATA NÃO RECOMENDADA, aguarda decisão do Mike

`../ORN149_definitivos_03dez/` está intocada. Nada formalizado. Manifesto 22NOV_an, A3, ORN120, D1, ISOs e builds intocados.

## O que foi feito
- `scripts/podre_sombra_borda_03dez.py`: camada do Pegou com só os 6 px no alfa 58/110/110/58/19/19 (cinza reto preservado).
  Cut-in recomposto; quantização local na paleta atual, sem cor nova.
- `scripts/conferir_ORN149_sombra_borda_03dez.py`: `conferencia_tecnica.json` (resumo_ok = true).
- `scripts/folha_ORN149_sombra_borda_03dez.py`: `folhas/ORN149_sombra_borda_evidencia_03dez.png`.
- Os scripts ficam em `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`.
- Ícone e pequeno: cópias byte a byte (7bb141d7… / 6a9c9398…).
- CUT_ORN149.png: sha256 d17e8a06cea771109b83202534fbc782d000c3a35e92cbfb5af0edc91af70845, md5 d98060e1663f2e5f277dfdc7accf734e,
  21902 B, 256 cores, 2458 transparentes (221,0,0,0), ciclo GIM formato 5 idêntico.
- Mudaram 4 px no cut: (127,57) e (127,67) de 76 para 50; (119,125) e (117,126) de 127 para 111. Nenhum outro px mudou.
- (127,68) e (87,127) ficam em 25. A paleta só tem 13 ou 25, e 13 quebraria a queda monotônica da coluna 127.
- O 19, o 58 e o 110 exatos exigiriam fundir 2 a 3 cores. Isso mudaria cerca de 28 a 30 px cada no contorno vermelho da matriz
  (±4 de alfa). Não foi aplicado (`medidas.json` → `opcao_consenso_exato`).

## Por que NÃO recomendo
O "consenso" do RELATORIO_TECNICO §4 foi estimado pelo **mínimo** de alfa entre os 56 cut-ins. Revendo só os cut-ins em que o ícone
de fundo é vazio nesses px (43 a 48, onde o alfa é a sombra pura do Pegou):

| px (y,x) | camada limpa | mediana com fundo vazio | cut aprovado do ORN149 | "consenso" (subgrupo) |
|---|---|---|---|---|
| (127,57) | 80,7 | 79,0 (n=43) | 86 | 58 (12 cortes) |
| (119,125) | 126,5 | 124,5 (n=48) | 126 | 110 (14) |
| (117,126) | 125,4 | 124,0 (n=47) | 126 | 110 (14) |
| (127,67) | 68,5 | 65,0 (n=44) | 69 | 58 (12) |
| (127,68) | 31,0 | 26,0 (n=44) | 25 | 19 (4) |
| (87,127) | 29,5 | 25,0 (n=46) | 25 | 19 (4) |

- O 58/110 vem de um subgrupo fixo de 12 Records: ORN110, 111, 113, 114, 122, 126, 138, 139, 145, 147, 148 e 150 (+125 e 128 em
  dois px). Não é o padrão do lettering aprovado.
- Em toda a faixa de borda (1243 px com ≥ 5 cortes de fundo vazio), a camada limpa difere da mediana em média 0,67 (máx. 10,4).
- Com a correção, a diferença para o cut aprovado do próprio ORN149, onde o fundo antigo era vazio, **piora**: borda inferior
  de 8,3 para 28,0, direita de 10,5 para 16,0.
- Conclusão: a "inconsistência" do §4 é artefato do estimador por mínimo. O definitivo consolidado já corresponde à maioria dos cut-ins
  aprovados. Os demais documentos (RELATORIO, METODO, PREPARACAO) não foram reescritos aqui enquanto o Mike não decidir.
