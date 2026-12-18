# ORN149 PODRE — consolidação da matriz final F1 (03/12) — NÃO FORMALIZADO

- **Ícone:** F1, a matriz final **aprovada definitivamente pelo Mike em 03/12**. É uma cópia byte a byte, e o trabalho artístico
  está encerrado.
- **Pequeno e cut-in:** derivados CANDIDATOS, gerados da F1 com os métodos aprovados. Aguardam aprovação; nenhuma aprovação deles está
  registrada.
- **Consolidações anteriores intocadas:** `../ORN149_definitivos_03dez/` (matriz de 02/12) e `../ORN149_definitivos_anexo24_03dez/`
  (matriz do anexo 24). Esta as substitui, mas nada foi apagado.

| Arquivo | Estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` (128×128) | APROVADO (matriz final F1) | 0d41f6667dcd6e569ba210888bcfb08492ac3583f3311f800dfe633d8878a83a | e063d6939ba237588f2124bb437bb9de |
| `ORN149_main.png` (64×48) | candidato | b43d0b1c38a5dc722c5d465e96de577deb576dc7c14390616ef3c419e1939ea2 | 5b8ec1f5ee4662e4c939b08b2a11d8b7 |
| `CUT_ORN149.png` (128×128, opção A) | candidato, recomendado | ce085b813bdffec8c8416eb2fdbfaaabd883beba5e3885f4088f8b17bb6c743c | 9e457e95f17774ed164c9b5f5e64b4d7 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | d12203bcd831b09331f71e1fd1a78a994b9e233210c8ab49cf59642ff9612733 | cdfc246c0031697a75635594b4994cc0 |

Hashes de tudo: `SHA256SUMS`, `MD5SUMS`.

| Arquivo / pasta | Conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | conferência; medidas tipográficas definitivas; pequeno; os 6 px (A × B); auditoria final; evolução completa 01–03/12; limitações |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos para reuso: Pegou limpo, refino do pequeno, sequência de derivados e (novo) lettering com regiões protegidas e oclusão. Sem aplicação retroativa |
| `PREPARACAO_FORMALIZACAO.md` | manifesto 22NOV_ao, A3, testes 32/32 + 5, simulações (3 linhas / 4 entradas; D2 `--hud` 233), PPSSPP e o ponto de aquisição em `_GSEN_0011A` — **NÃO EXECUTADO** |
| `conferencia_tecnica.json` | saída de `scripts/conferir_ORN149_definitivos_F1_03dez.py` (`resumo_ok = true`) |
| `medidas.json` | letras da F1, vãos, P × personagem, regiões protegidas, pequeno, cut-in A/B, os 6 px, camada do Pegou, hashes |
| `camadas/` | `camada_pegou.npz` (3ea7cb81…, sem alteração), Pegou isolado A/B, `camadas_polidas_149.npz`, máscaras 8× da F1 (`F1_letras_8x.npz`, `F1_P_8x.npz`), máscara de oclusão, letras brancas e contorno, máscaras das rodadas (redesenho, P), pequeno base e linear (descartado) |
| `mapas/` | diferenças: pequeno novo × anterior, refino × base, cut A × anterior, B × A, ícone novo × anterior |
| `parametros/` | `parametros_composicao_F1.json` (cadeia da matriz, letras, ajuste da P, kerning, pequeno, cut-in, B), medidas e auditorias das rodadas de 03/12 (anexo 25, A–E, auditoria da C, C/F/G, F1) e `anexo24/` (parâmetros da cadeia anterior) |
| `scripts/` | 56 arquivos: fecho dos imports dos scripts da cadeia (derivados, folhas, conferência, consolidador, rodadas de lettering e a cadeia do anexo 24) + a cópia de referência `REFERENCIA_ferramentas_disco2_imagens.py`. Originais em `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` |
| `referencias/jp`, `referencias/en` | ícone, pequeno e cut-in originais extraídos |
| `referencias/mike` | anexos e referências do Mike, incluindo o anexo 25 e as três referências tipográficas do anexo 26, e os 3 arquivos do manifesto vigente (22NOV_an) |
| `folhas/` | `F1_deriv_1`–`8` desta consolidação, mais as folhas das rodadas posteriores ao anexo 24 (anexo 25, rodada final, auditoria da C, revisão total, F1). As anteriores estão em `../ORN149_definitivos_anexo24_03dez/folhas/` |
| `historico/` | `ORN149_candidatas_F1_03dez_e_consolidacao_anexo24.tar`: cópia das 7 pastas de 03/12 posteriores ao anexo 24 (incluindo os dois rascunhos) e da consolidação do anexo 24 inteira, que contém os tars anteriores. Os originais ficam no lugar. `INDICE_HISTORICO.tsv` traz o caminho e o sha256 de cada arquivo |

**Folhas desta consolidação:**

| Folha | Conteúdo |
|---|---|
| `F1_deriv_1` | JP × EN × PT: ícone, pequeno e cut-in a 1× e 3× nos quatro fundos |
| `F1_deriv_2` | ícone a 6× nos quatro fundos |
| `F1_deriv_3` | cut-in a 6× nos quatro fundos |
| `F1_deriv_4` | pequeno: anterior × base × linear (descartado) × novo; 6×, letras 12×/24×, mapas |
| `F1_deriv_5` | cut aprovado × anterior × A × B; Pegou a 12×; mapas |
| `F1_deriv_6a` | "Pegou!" isolado (A e B) |
| `F1_deriv_6b` | os 6 px a 24× |
| `F1_deriv_7` | detalhes JP × EN × PT: lettering, P × personagem, rosto, fumaça, pé do P, junções |
| `F1_deriv_8` | matriz do anexo 24 × F1: lettering, P × personagem com contornos das máscaras, mapa |

**Reprodução**, com `build/venv/bin/python` a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_derivados_F1_03dez.py`
2. `folha_podre_derivados_F1_03dez.py`
3. `consolidar_ORN149_F1_03dez.py`
4. `conferir_ORN149_definitivos_F1_03dez.py`
5. `consolidar_ORN149_F1_03dez.py --somas`

Nenhum deles sobrescreve pastas existentes.
