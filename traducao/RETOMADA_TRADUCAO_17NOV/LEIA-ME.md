# Retomada da tradução — 17/11/2026

Pedido do Mike: encerrar os refinamentos gráficos e retomar o que ainda falta TRADUZIR nos dois discos.
Nada oficial foi alterado aqui: ISOs (JP, EN, entrega D1 md5 53eab298…), cenas e sistema oficiais, construtores,
`fluxograma.py`, SAVEDATA, candidatas F10–F14 e candidatas da etapa gráfica.

## Levantamento (conferido nos dados, não nas contagens antigas)

* **Disco 1**: 0 unidades de cena sem PT (18.522/18.522, todas ST ok); 0 strings do envpsp sem PT; nenhum gráfico com JP
  não tratado. O que segue em JP é decisão (ícones ORN, logotipo, kaomoji). Correções conhecidas estão só na candidata
  `D1_candidata_retomada.iso` (11 textos + 4 Records), aguardando integração.
* **Disco 2 (candidata F14, `build/fase14/raiz`)**: 0 unidades de cena sem PT (18.496/18.496); 0 strings do envpsp sem PT;
  gráficos: todos com candidata ou preservados. Restava **1 string traduzível**: o nó 「彼方のマンション。」 do Fluxograma
  (resolvido no lote 01). Ficam **22 itens reservados por critério de conteúdo** (13 títulos do Álbum + 9 balões ligados a
  cenas sugestivas/românticas com personagens menores) para revisão humana especializada.
* O projeto **oficial** do Disco 2 ainda não tem as Fases 7–14 integradas (2.560 unidades e 232 títulos só nas candidatas):
  isso é integração (decisão do Mike), não tradução por fazer.
* Tabela completa: `INVENTARIO_PENDENCIAS_TRADUCAO.tsv`.

## Lote 01 — Fluxograma do Disco 2 (`lote01_fluxograma_d2/`)

* 「彼方のマンション。」 → **"O apartamento da Kanata."** — rótulo do nó de `_DSAO_0020A` (Kaori, Kanata e Kirara, adultas; a
  única cena de diálogo sem título próprio no Fluxograma); マンション → "apartamento" como nas cenas (_KIFK_0005A, _DSAO_0015A,
  _DSAO_0018A; D1 DSAO_0067A); 彼方 → Kanata (nomes.tsv).
* `gerar_mapdat_lote01.py` → `map_lote01.dat` (md5 6353fa57…): o `map.dat` da F14 (`map_F14.dat`, b3b39d41…) com SÓ essa
  string trocada; 117 strings, 0 em japonês; largura 233 u (limite 621 do cabeçalho); fora da string, byte a byte igual.
* `fluxograma_extra.tsv`: a tabela jp → pt para a integração (o `fluxograma.tabela()` oficial só lê cenas e envpsp; ler este
  arquivo exige mudar a ferramenta — só com autorização).
* PPSSPP: não testado — o Fluxograma só mostra títulos de cenas vistas; com o save descartável `_DSAO_0020A` não aparece
  (mesma limitação dos títulos do Álbum na F14).
