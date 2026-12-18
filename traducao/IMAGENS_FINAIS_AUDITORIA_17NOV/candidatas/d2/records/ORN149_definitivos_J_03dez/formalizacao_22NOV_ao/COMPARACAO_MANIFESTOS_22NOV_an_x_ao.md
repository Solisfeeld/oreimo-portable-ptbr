# Comparação completa dos manifestos 22NOV_an × 22NOV_ao (03/12)

- an: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv` sha256 6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019 (intocado)
- ao: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv` sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d
- 578 linhas nos dois (cabeçalho igual, 12 colunas); **linhas alteradas: [482, 550, 551]** — só as 3 do ORN149 autorizadas; as outras 575 linhas são idênticas byte a byte.
- 19 células alteradas (detalhe em `COMPARACAO_MANIFESTOS_22NOV_an_x_ao.tsv`). Inalterados nas 3 linhas: disco, recurso, grupo, original_jp, destino_integracao.
- Linhas com texto pendente da A3 (coluna aprovacao_visual), por disco: an {'2': 7} → ao {'2': 5}.

| linha | recurso | destino | md5 an | md5 ao | colunas alteradas |
|---|---|---|---|---|---|
| 482 | CUT_ORN149.gim | RES.DAT: todas as entradas 'CUT_ORN149.gim' (global + cópias por cena), codificadas no formato da textura JP (P8) — sobreposição pós-build, como iso_teste_texturas.py | f1cc52eb… | ea513fb4… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, ppsspp, observacao |
| 550 | image_ornament/ORN149.gim | RES.DAT: todas as entradas 'image_ornament/ORN149.gim', codificadas no formato da textura JP (P8) | 7ec0669a… | 8582ff11… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, observacao |
| 551 | image_main/ORN149.gim | RES.DAT: todas as entradas 'image_main/ORN149.gim', codificadas no formato da textura JP (P8) | 2e7e3e0d… | f033d371… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, observacao |

Arquivos novos conferidos no disco (md5 e sha256) e caminho relativo = caminho absoluto. Gerado por `scripts/comparar_manifestos_22nov_an_ao.py` (somente leitura dos manifestos).

```json
{
 "an": "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv",
 "sha256_an": "6767f39faba9bad011cccd50a5554ece5f187c6210dabc8602f6e0d749015019",
 "ao": "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv",
 "sha256_ao": "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d",
 "linhas": 578,
 "linhas_alteradas": [
  482,
  550,
  551
 ],
 "celulas_alteradas": 19,
 "verificacao": {
  "482": {
   "recurso": "CUT_ORN149.gim",
   "destino": "RES.DAT: todas as entradas 'CUT_ORN149.gim' (global + cópias por cena), codificadas no formato da textura JP (P8) — sobreposição pós-build, como iso_teste_texturas.py",
   "md5_an": "f1cc52eb59366a8d19b701592e61ecd9",
   "md5_ao": "ea513fb45f0d530cb6281b604c6bfa51",
   "colunas_alteradas": [
    "candidata_escolhida",
    "caminho_completo",
    "md5",
    "sha256",
    "aprovacao_visual",
    "ppsspp",
    "observacao"
   ]
  },
  "550": {
   "recurso": "image_ornament/ORN149.gim",
   "destino": "RES.DAT: todas as entradas 'image_ornament/ORN149.gim', codificadas no formato da textura JP (P8)",
   "md5_an": "7ec0669aecad7cb8510014d017d5a32a",
   "md5_ao": "8582ff1100e9c6888ec4dfb19e163815",
   "colunas_alteradas": [
    "candidata_escolhida",
    "caminho_completo",
    "md5",
    "sha256",
    "aprovacao_visual",
    "observacao"
   ]
  },
  "551": {
   "recurso": "image_main/ORN149.gim",
   "destino": "RES.DAT: todas as entradas 'image_main/ORN149.gim', codificadas no formato da textura JP (P8)",
   "md5_an": "2e7e3e0de013105e82721b238d296839",
   "md5_ao": "f033d37106bf91d52a93c9bdf23d1ef1",
   "colunas_alteradas": [
    "candidata_escolhida",
    "caminho_completo",
    "md5",
    "sha256",
    "aprovacao_visual",
    "observacao"
   ]
  }
 },
 "pendentes_texto_A3": {
  "an": {
   "2": 7
  },
  "ao": {
   "2": 5
  }
 },
 "ok": true
}
```
