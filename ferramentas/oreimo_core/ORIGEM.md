# Origem destes módulos

Copiados sem alteração (salvo indicação no próprio arquivo) de
`oreimo-es-main/gui-interface/src/oreimo_translator/core/` — projeto
"Oreimo Portable — Traducción al Español", autor Choviics / christ-gm.
Licença: CC BY-NC-SA 4.0 (ver `oreimo-es-main/LICENSE`).

Esses módulos, por sua vez, são portes de partes da toolchain
zapan/FastAsyncOreimoTranslateTool (derivada de IchinichiQ/ToradoraTranslateTool).

Por causa do "CompartirIgual" (ShareAlike), qualquer distribuição deste
projeto que inclua estes módulos (ou derivados) deve manter atribuição e a
mesma licença, e não pode ter fins comerciais.

| arquivo | função |
|---|---|
| gpda.py | leitura/escrita do contêiner GPDA (alinhamento 0x800) |
| obj_blocks.py | blocos do script .obj (blockLen recalculado) |
| seekmap.py | regenera o seekmap de RES.DAT dentro de first.dat |
| iso_grow.py | grava arquivos maiores na ISO sem remasterizar |
| fontmap.py | larguras dos glifos (FTT-NewRodin Pro DB) |
| text_wrap.py | quebra automática com ＿ (caixa de 570 px) |

## Alterações locais

- `gpda.py`: `build_gpda(..., pad_total=True)` arredonda o tamanho total de
  cada GPDA para 0x800, como nos discos originais (identidade byte a byte).
- `seekmap.py`: `regenerate` preserva o nome da raiz (`res.dat` no JP, `resource.dat` no EN).
- `seekmap.py`: `update_for` devolve o `first.dat` original quando o seekmap não muda.
- `vendor_gim/`, `scene_images.py`: decodificador/codificador GIM (usa Pillow), copiados sem alteração.
