# ORN149 PODRE — consolidação da A27m4 (04/12) — A27m3 + px (39,98) do canal D–R; CANDIDATA; NADA FORMALIZADO

**Estado.**
- **A27m4** = a A27m3 com **exatamente 1 px** corrigido, o (39,98), no canal vermelho entre o D e o R (autorização do Mike, 04/12).
  - A A27m3 é a A27m2, aprovada artisticamente pelo Mike em 04/12, com 5 px de canal corrigidos (opção B).
  - A27m4 × A27m2 = exatamente 6 px. Não houve nenhuma alteração artística.
- **A27m4, pequeno 64×48 e cut-in 128×128:** CANDIDATOS. Aguardam a **aprovação final do Mike**; nenhuma aprovação está registrada.
- **Cut-in:** A (camada limpa do "Pegou!") é a candidata principal; B fica em `alternativa_B/`, só como alternativa experimental.
- **A27m3** (`../ORN149_definitivos_A27m3_04dez/`), **A27m2**, **K3.2** e **J:** preservadas e intocadas.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com a J (fbe8a97b…), e a A3 continua com `PADRAO = "22NOV_ao"`. ISOs, builds,
  outros Records e o D1 estão intocados. **PPSSPP:** não testado.
- **Auditoria:** as mesmas 20 verificações, **20/20**, mais as 9 da correção adaptadas à A27m4, **9/9**. 0 defeitos concretos.

| arquivo | estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` | matriz A27m4 CANDIDATA | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 |
| `ORN149_main.png` | derivado CANDIDATO | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 |
| `CUT_ORN149.png` | derivado CANDIDATO (A, principal) | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental | 1e4f1582c187a04d1377693621f290d8a4755680a7fad738c5b5fa8e913b4d94 | 9e59e6dc7cd3eb6009ca4e94def73685 |

## O px (39,98)

| | RGBA |
|---|---|
| A27m2 e A27m3 | 241,0,0,112 |
| **A27m4** | **239,0,0,246** |

- Mesmo critério dos 5 px da A27m3: média dos 6 vizinhos de contorno vermelho (α 245,2), levada à cor já existente mais próxima.
- Fica entre o vizinho da esquerda (238, gradação natural do canal) e o núcleo (252 acima, 255 abaixo). No ROTTEN, os canais da mesma
  largura têm mediana α 247.
- Alternativas avaliadas e descartadas: α 228 (J; afundaria abaixo do vizinho 238) e α 255 (núcleo duro, sem gradação).
- Detalhe: `RELATORIO_TECNICO.md` §2.1; folha `m4_4`.

## Documentos

| documento | conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | arquivos, auditoria (20/20 + 9/9), o (39,98) (§2.1), os 6 px × A27m2 (§2.2), medidas, derivados, folhas, evolução J → A27m4 (§8) |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos reutilizáveis; §6.12 = px de canal isolado que não é defeito pela régua |
| `PREPARACAO_FORMALIZACAO.md` | plano (não executado) da troca das 3 linhas do ORN149 no manifesto; substitui os da A27m3, da A27m2 e da K3.2 |
| `PROCEDIMENTO_PPSSPP_ORN149.md` | teste no jogo (preparado, não realizado) |
| `conferencia_tecnica.json` | auditoria completa (`scripts/conferir_ORN149_definitivos_A27m4_04dez.py`) |
| `preparacao_formalizacao/prevalidacao_tecnica.json` | métricas do `VALIDACAO_TECNICA.tsv`, só leitura |

## Pastas

| pasta | conteúdo |
|---|---|
| `alternativa_B/` | cut-in B |
| `camadas/` | Pegou isolado (A, B), base do pequeno, linear descartada. Também: todas as camadas da consolidação A27m3 (prefixo `A27m3cons_` onde o nome colidiria) e `rodadas_04dez/A27m4/` (matriz da rodada, simulações, mapas dos px) |
| `mapas/` | mapas de diferença dos derivados |
| `parametros/` | `medidas_matriz_A27m4.json`, `medidas_derivados_A27m4.json` e `parametros_composicao_A27m4.json` (cadeia completa, correção da A27m3 e do (39,98)). Também: `A27m3cons/`, com todos os parâmetros da consolidação A27m3 (inclui `A27m2cons/`) e a auditoria da A27m3 |
| `referencias/` | JP, EN, capturas pintadas pelo Mike; `A27m3_base/` e `A27m2_aprovada_artisticamente/` (matriz e derivados) |
| `folhas/` | `ORN149_PODRE_A27m4_m4_1`…`_10`; `nativos/` = PNGs individuais em 1× (A27m4 e A27m3) |
| `historico/` | `ORN149_A27m4_e_consolidacao_A27m3.tar` (rodada A27m4, derivados A27m4 e a consolidação A27m3 inteira, menos o tar dela, que fica no lugar) e `INDICE_HISTORICO.tsv` (sha256 de cada arquivo) |
| `scripts/` | cópias dos scripts usados |
| `preparacao_formalizacao/` | pré-validação |

Somas de verificação: `SHA256SUMS` e `MD5SUMS` (`LC_ALL=C sha256sum -c --quiet SHA256SUMS`). Arquivos em 0444.

## Reproduzir

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_lettering_J_A27m4_04dez.py` (exige `podre_lettering_J_A27m4_04dez/` ausente; `OREIMO_SAIDA=<pasta>` para ensaio);
2. `podre_derivados_A27m4_04dez.py`;
3. `consolidar_ORN149_A27m4_04dez.py` (etapa 1);
4. `conferir_ORN149_definitivos_A27m4_04dez.py`;
5. `folha_ORN149_definitivos_A27m4_04dez.py`;
6. `prevalidacao_ORN149_A27m4_04dez.py`;
7. `consolidar_ORN149_A27m4_04dez.py --scripts`, depois `--somas`.

## Pendente (cada passo com autorização própria do Mike)

1. Aprovação final da A27m4, do pequeno e do cut-in (A ou B).
2. Formalização: troca das 3 linhas do ORN149 no manifesto (22NOV_ap), A3, testes e simulações.
3. ISO de teste do D2 e teste no PPSSPP pelo Mike.
