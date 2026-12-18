# CG301A — aprovação definitiva (21/11)

**APROVADA pelo Mike (21/11): `candidatas/_pt_CG30x/CG301A_pt_APROVADA_21nov.png`**
md5 `9f9582ca5360a0119667b723ca7816df` · sha256 `1e635e113c6344594bbb270b2295215d21d0414f3205d0509a54dcc507b20835`. É cópia exata da candidata `CG301A_pt_CANDIDATA_v2_vertical_21nov.png`. Somente leitura.
**Não integrada nas ISOs.** O CG301A não tem uso detectado no jogo (ver `CG301A_INVESTIGACAO_USO_21nov.md`).

## Texto

"⚠ História Alternativa": H e A maiúsculos, seguindo o padrão de "Another Story". O texto começa em x 89, como "Another".

## Glifos (`candidatas/_pt_CG30x/CG301A_glifos_aprovados/`)

| Letra | Origem |
|---|---|
| A, i, t, r, e, n | Cópia exata do inglês original (x 88–110, 328–334, 146–158, 193–206, 175–192, 111–128) |
| H | H1: extraído da referência PT + 3 quinas vivas |
| s | S2: extraído da referência PT + bicos 4/9 com pontas 3/9 + pixel solto removido |
| a | A2: extraído da referência PT + bico e fenda corrigidos |
| ó | V1: "o" inglês exato (x 129–145) + acento da referência deslocado −2 px |
| l, v | Extraídos da referência PT, sem edição |

## Espaçamento

* **Posições congeladas:** `espacamentos_APROVADOS_21nov_VA1.json`.
* **Pares aprovados:** t-ó 2 px, ó-r 3 px e v-a 1 px.
* **Mantidos como estão:** A-l e i-v (`decisoes_CG301A_21nov_pares_Al_iv.json`).

## Ajustes verticais

`deslocamentos_verticais_APROVADOS_21nov.json`: o t e o ó de "História" e o t, o e e o t de "nativa" sobem 1 px.
Esses ajustes ópticos são intencionais e não devem ser revertidos.

## Peso

Os glifos da referência têm hastes de ~6,0 px, contra 5,5 nos glifos ingleses. A diferença é conhecida e foi mantida por decisão.

## Reprodução exata

```
build/venv/bin/python scripts/cg301a_glifos_autenticos.py      # glifos ingleses
build/venv/bin/python scripts/cg301a_glifos_referencia.py      # extração da referência (contorno)
build/venv/bin/python scripts/cg301a_composicao_ref.py         # aplica os aprovados, as posições e os deslocamentos verticais
build/venv/bin/python scripts/cg301a_candidata_v2.py           # confere byte a byte com a variante aprovada
```

## Histórico

* Versões anteriores e alternativas: `candidatas/_HISTORICO_CG30x/CG301A_glifos/`.
* Registro de cada glifo, espaçamento e decisão: `CG301A_glifos_aprovados/REGISTRO_GLIFOS_CG301A.tsv`.
