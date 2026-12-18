# Patch EXPERIMENTAL — envpsp.dat: área de desenho do número de vidas (quebra-blocos)

Só para ISOs de TESTE (scripts/iso_teste_envpsp.py). Não aplicado em nenhum arquivo oficial nem no construtor.

Registro das vidas (int32 LE: x, y, largura, altura): `452,176,16,20` → `452,176,24,20`. Só a largura muda (4 bytes).
O registro seguinte (`422,164,10,12,10`, contador azul) NÃO muda. Localização por padrão de 36 bytes (vidas + azul), 1 ocorrência.

| arquivo | tamanho | md5 | offset do registro | bytes antes | bytes depois |
|---|---|---|---|---|---|
| JP D1 (build/extraido/disco1_jp/envpsp.dat) | 104164 | e8481eac53cc… | 0xf4ff | `c4 01 00 00 b0 00 00 00 10 00 00 00 14 00 00 00` | `c4 01 00 00 b0 00 00 00 18 00 00 00 14 00 00 00` |
| JP D2 (build/extraido/disco2_jp/envpsp.dat) | 104146 | dc3f29c8459e… | 0x101ed | `c4 01 00 00 b0 00 00 00 10 00 00 00 14 00 00 00` | `c4 01 00 00 b0 00 00 00 18 00 00 00 14 00 00 00` |
| PT D1 entrega (ISO 53eab298…, só leitura) | 175876 | 4ce28b24297e… | 0x1a03d | `c4 01 00 00 b0 00 00 00 10 00 00 00 14 00 00 00` | `c4 01 00 00 b0 00 00 00 18 00 00 00 14 00 00 00` |
| PT D2 F14 (candidata, só leitura) | 171536 | 2f487354fad1… | 0x1b5ef | `c4 01 00 00 b0 00 00 00 10 00 00 00 14 00 00 00` | `c4 01 00 00 b0 00 00 00 18 00 00 00 14 00 00 00` |

Código que lê a tabela: rotina em 0x089D76xx (Disco 2), no boot — `jal z_un_089ce944` (próximo valor do envpsp) +
`jal z_un_089cc3f0` + `sw v0, -0x5EFC(0x08AA0000)` (largura das vidas → 0x08A9A104). A tabela é a mesma nos dois discos.

Reversão: gravar de volta `c4 01 00 00 b0 00 00 00 10 00 00 00 14 00 00 00` no mesmo offset.
Textura correspondente: `recursos/d1_bd_zano_v13.png` (32×120; a v10 de 16×120 continua válida com o registro original).
