# ORN149 PODRE — versões definitivas (aprovação visual do Mike, 03/12) — NÃO FORMALIZADO

Três PNGs canônicos, cópias byte a byte dos aprovados, protegidos com 0444:

| Arquivo | Origem aprovada |
|---|---|
| `ORN149_ornament.png` | `../podre_R_retoque_02dez/ORN149_ornament_R_retoque.png` (matriz) |
| `ORN149_main.png` | `../podre_pequeno_refino_02dez/ORN149_main_refino.png` (refino localizado) |
| `CUT_ORN149.png` | `../podre_pegou_limpo_02dez/CUT_ORN149.png` ("Pegou!" limpo) |

Hashes: `SHA256SUMS`, `MD5SUMS`. Conferência técnica: `conferencia_tecnica.json`, gerada por `scripts/conferir_ORN149_definitivos_03dez.py`,
só leitura.

| Arquivo / pasta | Conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | conferência, recorte da sombra nas bordas, inconsistência medida (§4) |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos para reuso nos demais Records (sem aplicação retroativa) |
| `PREPARACAO_FORMALIZACAO.md` | registros a atualizar (manifesto 22NOV_ao, A3, docs) e o teste no PPSSPP; nada executado |
| `camadas/` | camada limpa do Pegou (`camada_pegou.npz`, `pegou_isolado.png`); camadas polidas do Pegou (`camadas_polidas_149.npz`); máscaras e campos do lettering (R_retoque, P_haste, letras v1/primeira versão/E; contornos e fumaça) |
| `parametros/` | `composicao_pegou_limpo.json`, `pequeno_refino.json`, medidas da matriz, do cut-in e do pequeno |
| `scripts/` | 77 arquivos: os scripts da cadeia (fecho dos imports, incl. a conferência), a folha consolidada e a cópia de referência `REFERENCIA_ferramentas_disco2_imagens.py` |
| `referencias/jp`, `referencias/en` | ícone, pequeno e cut-in originais extraídos |
| `referencias/mike` | anexos e referências do Mike + os 3 arquivos do manifesto vigente (22NOV_an) |
| `folhas/` | todas as folhas do ORN149 de 02/12 + a consolidada `ORN149_PODRE_DEFINITIVO_03dez.png` |
| `historico/` | `ORN149_candidatas_e_rascunhos_01a03dez.tar`: cópia de todas as pastas podre_*, _RASCUNHO_podre_* e _HISTORICO_podre_* (os originais ficam no lugar); `INDICE_HISTORICO.tsv` com caminho e sha256 de cada arquivo |
