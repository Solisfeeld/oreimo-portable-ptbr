# ORN149 PODRE — consolidação da matriz do anexo 24 (03/12) — NÃO FORMALIZADO

- **Ícone:** matriz aprovada pelo Mike em 03/12, cópia byte a byte.
- **Pequeno e cut-in:** derivados CANDIDATOS, que aguardam aprovação. Nenhuma aprovação deles está registrada.
- **Consolidação anterior:** `../ORN149_definitivos_03dez/` (matriz de 02/12) fica intocada. Ela é substituída por esta, mas não foi
  apagada.

| Arquivo | Estado | sha256 |
|---|---|---|
| `ORN149_ornament.png` (128×128) | APROVADO (matriz do anexo 24) | 96185d67667e882da57a85cd8c041ebc6205175ad8c8ed95505d2218430b3b83 |
| `ORN149_main.png` (64×48) | candidato | f03c208e23624e5172f4205fedc67b304194dd2cced2df253d047b453a107c9b |
| `CUT_ORN149.png` (128×128, opção A) | candidato, recomendado | 9a49fae1a66faf8efec3857244bdc40bf74568d79e7082710cf16fb838784573 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | b1a8beeaa7e5177c0e1cb8cfc5ed0dce2496b29bd8c03634c0d60115e69439ed |

Hashes de tudo: `SHA256SUMS`, `MD5SUMS`.

| Arquivo / pasta | Conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | conferência; medidas definitivas das letras; pequeno; A × B; auditoria visual; histórico da matriz |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos para reuso nos demais Records, sem aplicação retroativa |
| `PREPARACAO_FORMALIZACAO.md` | manifesto 22NOV_ao, A3, testes, simulações e PPSSPP — **NÃO EXECUTADO** |
| `conferencia_tecnica.json` | saída de `scripts/conferir_ORN149_definitivos_anexo24_03dez.py` (`resumo_ok = true`) |
| `medidas.json` | letras, espaçamentos, vãos do pequeno, cut-in A/B, os 6 px, hashes |
| `camadas/` | `camada_pegou.npz` (3ea7cb81…, sem alteração), Pegou isolado A/B, `camadas_polidas_149.npz`, máscaras 8× e campos do anexo 24, pequeno base e linear (descartado) |
| `mapas/` | diferenças: pequeno novo × anterior, refino × base, cut A × anterior, B × A, ícone novo × anterior |
| `parametros/` | `parametros_composicao_anexo24.json` (cadeia da matriz, transformação, pequeno, cut-in, B), medidas de cada candidata de 03/12, `composicao_pegou_limpo.json`, `pequeno_refino.json` |
| `scripts/` | 59 arquivos: fecho dos imports dos scripts da cadeia de 02–03/12, a conferência, as folhas, este consolidador e a cópia de referência `REFERENCIA_ferramentas_disco2_imagens.py`. Originais em `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` |
| `referencias/jp`, `referencias/en` | ícone, pequeno e cut-in originais extraídos |
| `referencias/mike` | anexos e referências do Mike, incluindo os anexos 20–24 de 03/12, e os 3 arquivos do manifesto vigente (22NOV_an) |
| `folhas/` | F1–F7 desta consolidação + as folhas das candidatas de 03/12. As de 02/12 estão em `../ORN149_definitivos_03dez/folhas/` |
| `historico/` | `ORN149_candidatas_03dez_e_consolidacao_anterior.tar`: cópia das 11 pastas de 03/12 e da consolidação anterior inteira, que contém o tar de 01–02/12. Os originais ficam no lugar. `INDICE_HISTORICO.tsv` traz o caminho e o sha256 de cada arquivo |

**Folhas:**

| Folha | Conteúdo |
|---|---|
| F1 | JP × EN × PT, 1× e 3×, nos quatro fundos |
| F2 | ícone 6× |
| F3 | cut-in 6× |
| F4 | pequeno anterior × base × linear × novo, 6×/12×/24× e mapas |
| F5 | cut aprovado × anterior × A × B, Pegou 12× e mapas |
| F6a | "Pegou!" isolado |
| F6b | os 6 px a 24× |
| F7 | lettering 12×/24×, personagem, fumaça, pé do P e junção |

Reprodução, com `build/venv/bin/python` a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_derivados_anexo24_03dez.py`
2. `folha_podre_derivados_anexo24_03dez.py`
3. `consolidar_ORN149_anexo24_03dez.py`
4. `conferir_ORN149_definitivos_anexo24_03dez.py`
5. `consolidar_ORN149_anexo24_03dez.py --somas`

Nenhum deles sobrescreve pastas existentes.
