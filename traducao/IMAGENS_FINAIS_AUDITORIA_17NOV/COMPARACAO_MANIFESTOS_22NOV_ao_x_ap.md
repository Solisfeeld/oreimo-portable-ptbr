# Comparação completa dos manifestos 22NOV_ao × 22NOV_ap (04/12)

- ao: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv` sha256 fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d (intocado)
- ap: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv` sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b
- 578 linhas nos dois (cabeçalho igual, 12 colunas); **linhas alteradas: [482, 550, 551]** — só as 3 do ORN149 autorizadas; as outras 575 linhas são idênticas byte a byte.
- 18 células alteradas (detalhe em `COMPARACAO_MANIFESTOS_22NOV_ao_x_ap.tsv`). Inalterados nas 3 linhas: disco, recurso, grupo, original_jp, destino_integracao.
- Linhas com texto pendente da A3 (coluna aprovacao_visual), por disco: ao {'2': 5} → ap {'2': 5}.

| linha | recurso | destino | md5 ao | md5 ap | colunas alteradas |
|---|---|---|---|---|---|
| 482 | CUT_ORN149.gim | RES.DAT: todas as entradas 'CUT_ORN149.gim' (global + cópias por cena), codificadas no formato da textura JP (P8) — sobreposição pós-build, como iso_teste_texturas.py | ea513fb4… | 6673d48b… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, observacao |
| 550 | image_ornament/ORN149.gim | RES.DAT: todas as entradas 'image_ornament/ORN149.gim', codificadas no formato da textura JP (P8) | 8582ff11… | cf1c4e66… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, observacao |
| 551 | image_main/ORN149.gim | RES.DAT: todas as entradas 'image_main/ORN149.gim', codificadas no formato da textura JP (P8) | f033d371… | eaed456c… | candidata_escolhida, caminho_completo, md5, sha256, aprovacao_visual, observacao |

Arquivos novos conferidos no disco (md5 e sha256) e caminho relativo = caminho absoluto. Gerado por `scripts/comparar_manifestos_22nov_ao_ap.py` (somente leitura dos manifestos).

```json
{
 "ao": "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv",
 "sha256_ao": "fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d",
 "ap": "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv",
 "sha256_ap": "293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b",
 "linhas": 578,
 "linhas_alteradas": [
  482,
  550,
  551
 ],
 "celulas_alteradas": 18,
 "verificacao": {
  "482": {
   "recurso": "CUT_ORN149.gim",
   "destino": "RES.DAT: todas as entradas 'CUT_ORN149.gim' (global + cópias por cena), codificadas no formato da textura JP (P8) — sobreposição pós-build, como iso_teste_texturas.py",
   "md5_ao": "ea513fb45f0d530cb6281b604c6bfa51",
   "md5_ap": "6673d48b1ed5edb743ca553751499d0f",
   "colunas_alteradas": [
    "candidata_escolhida",
    "caminho_completo",
    "md5",
    "sha256",
    "aprovacao_visual",
    "observacao"
   ]
  },
  "550": {
   "recurso": "image_ornament/ORN149.gim",
   "destino": "RES.DAT: todas as entradas 'image_ornament/ORN149.gim', codificadas no formato da textura JP (P8)",
   "md5_ao": "8582ff1100e9c6888ec4dfb19e163815",
   "md5_ap": "cf1c4e668e03bc4a5ce8369c4915a6d1",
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
   "md5_ao": "f033d37106bf91d52a93c9bdf23d1ef1",
   "md5_ap": "eaed456c47452b35974f5909804d2f78",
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
  "ao": {
   "2": 5
  },
  "ap": {
   "2": 5
  }
 },
 "ok": true
}
```
