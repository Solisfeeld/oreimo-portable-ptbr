# ISO de teste do D2 com o manifesto 22NOV_ap (ORN149 A27m4) — gerada e validada em 04/12 — PPSSPP NÃO REALIZADO

Autorização do Mike (04/12): gerar a ISO de teste do D2 com o manifesto vigente 22NOV_ap completo (`--hud`) sobre a F14, para testar o
ORN149 no contexto completo da tradução do D2.

## 1. ISO

| | |
|---|---|
| caminho | `/home/mike/Documentos/Oreimo/build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` |
| tamanho | 1.705.205.760 bytes (832.620 setores × 2048 = tamanho do arquivo) |
| md5 | 0bd94f1dc7af0ccd9188523ae30e639b |
| sha256 | a7e03d510409fdec897e9a9704b532838e0d377d053e38e3aeb6a396310a02f7 |
| serial | NPJH-50569 (igual à F14) |
| recuperação | `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap_recuperacao/` (entradas substituídas; `--restaurar` da A3) |
| base | F14 `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`, md5 363bddc769817c5024432f439ce62971, sha256 d731d2ebc596a42094e9e91ebbb49bb0c12e918332fc5a54ccd25378d8c11f26 — **conferida antes e depois: inalterada** |

Comando (A3 sem alteração, `PADRAO = "22NOV_ap"`):
```
build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud \
  --iso-base build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso --aplicar \
  --saida build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso \
  --relatorio traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes/04dez_D2_ISO_teste_ORN149_22NOV_ap
```

A ISO é 205 MB maior que a F14: o `iso_grow` da A3 realoca no fim do volume os arquivos que crescem (RES.DAT); o volume foi conferido.

## 2. Validação — esperado × obtido

Pastas e arquivos em `traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes/`.

| verificação | esperado | obtido | evidência |
|---|---|---|---|
| Relatório da A3 (modo aplicação) | 237 / 232 / 5 / 371 / 4, sem divergências | **237 linhas, 232 entram, 5 fora, 371 RES.DAT, 4 first.dat, 0 já iguais, divergências [], OK**; releitura de cada entrada ok | `04dez_D2_ISO_teste_ORN149_22NOV_ap/` + `.log` |
| Igual à simulação do 22NOV_ap | mesmas entradas e sha256 | **igual** (375 entradas, mesmos sha256_depois) | validação E3 |
| E1 identidade e hashes | tamanho = volume; serial igual; F14 intacta | **OK** | `04dez_validacao_ISO_D2_22NOV_ap_v2.md/.json` |
| E2 árvore ISO9660 | só os arquivos que a A3 declara | **OK**: 32 entradas; 8 arquivos diferentes da F14 = os 8 declarados (RES.DAT, first.dat, envpsp.dat, FONTE.PGF, ICON0 ×2, PIC1 ×2 — linhas aprovadas) | v2 E2 |
| E3 RES.DAT + first.dat entrada a entrada | só as 375 do relatório | **OK**: 5.308 folhas nos dois; 376 diferentes = 375 do relatório (sha256 conferido em cada) + `seekmap/res.map.gz`, que a A3 regenera por projeto — conferido de forma independente: coerente com o RES.DAT novo | v2 E3 |
| E4 ORN149 nos 3 formatos | = PNGs aprovados | **OK**: `image_ornament/ORN149.gim`, `image_main/ORN149.gim`, `image_cutin/CUT_ORN149.gim` e `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim` decodificados = A27m4 com **0 px visíveis diferentes**; GIM formato 5, dimensões = JP; as 2 cópias do cut-in idênticas; diferentes da F14 | v2 E4 |
| E5 todas as texturas | decodificam; dimensões/formato = JP | **OK**: 13.803 GIM decodificam; diferenças de dimensão/formato = as 2 já existentes na F14 (sg_hint_bad/good, P4→P8 documentado) + `bd_zano.gim` 16×120 → 32×120, exceção do HUD (`DIMENSAO_EXCECOES` da A3; linha 367 aprovada 17/11) | v2 E5 |
| E6 envpsp.dat | só o patch do HUD | **OK**: mesmo tamanho, 2 bytes diferentes (os 2 int32 do HUD, `--hud`) | v2 E6 |
| Cenas | nenhum OBJ alterado | **OK**: 0 `.obj` entre as folhas alteradas; só `.gim`/`.gim.gz` (355 + 16) | `04dez_complemento_validacao_ISO_D2_22NOV_ap.json` |
| `verificar_recursos_finais.py` original | — | **não aplicável ao D2**: tem as ISOs JP/EN e o manifesto do **Disco 1** fixos no código; na ISO do D2 compara com o disco errado e quebra em `OIP_ED.pmf` (só existe no D1). Registrado sem alterar o script | `04dez_verificar_recursos_finais_ORIGINAL_D1refs_ISO_22NOV_ap.log` |
| `verificar_recursos_finais.py` com refs do D2 (wrapper, F14 × ISO) | mesmas falhas na F14 e na ISO, salvo o esperado | **igual nas duas**: G1, G2, A1 (5 AWB idênticos ao JP e ao EN), A3 OIP_OP OK; A2 falha nas duas (a contagem 713 HCA é do D1; o D2 tem 475) e as duas quebram em `OIP_ED.pmf`. Diferenças: G3 = só o bd_zano (explicado); G4 925 → 930 = +5 linhas aprovadas que a F14 não tinha (bd_blno, bd_zano, CG301A, ORN199, sg_title_disc) | `04dez_verificar_recursos_finais_D2refs_{F14,ISO_22NOV_ap}.log`; script `IF/scripts/verificar_recursos_finais_D2_04dez.py` |

A primeira rodada da validação (v1, `04dez_validacao_ISO_D2_22NOV_ap.md/.json`, script `IF/scripts/validar_iso_D2_ORN149_22nov_ap_v1.py`)
marcou E3 e E5 como DIVERGE por causa do seekmap e do bd_zano; os dois foram investigados, são comportamento previsto da A3 e a v2 os
confere explicitamente. Nada foi alterado na ISO, na A3, no manifesto ou nos PNGs.

**Conclusão técnica:** a ISO está apta para o teste visual do Mike no PPSSPP. Isto não é aprovação: o aspecto no jogo só o Mike avalia.

## 3. Não alterado

F14, manifesto 22NOV_ap, A3, PNGs da A27m4, ORN120/ORN126/outros Records (além das linhas já aprovadas que a F14 não tinha), D1,
`entrega/`, demais ISOs de `build/iso_teste/` (nenhuma apagada ou sobrescrita).

## 4. Teste no PPSSPP

Roteiro completo: `PROCEDIMENTO_PPSSPP_ORN149.md` §2. **Não realizado.** O resultado do Mike vai para a coluna `ppsspp` das linhas
482/550/551 num manifesto novo (22NOV_aq), só quando houver resultado.
