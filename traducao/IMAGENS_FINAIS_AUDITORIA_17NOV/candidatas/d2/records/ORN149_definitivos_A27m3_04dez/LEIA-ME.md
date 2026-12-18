# ORN149 PODRE — consolidação da A27m3 (04/12) — A27m2 + 5 px de canal corrigidos; CANDIDATA; NADA FORMALIZADO

**Estado.**
- **A27m3** = a A27m2, aprovada artisticamente pelo Mike em 04/12, com **exatamente 5 px** de canal vermelho corrigidos. A correção é a opção
  B autorizada pelo Mike, pelo critério da K3.2 e pela régua do ROTTEN original. Não houve nenhuma alteração artística.
- **A27m3, pequeno 64×48 e cut-in 128×128:** CANDIDATOS. Aguardam a **aprovação final do Mike**; nenhuma aprovação está registrada.
- **Cut-in:** A (camada limpa do "Pegou!") é a candidata principal; B fica em `alternativa_B/`, só como alternativa experimental.
- **A27m2** (`../ORN149_definitivos_A27m2_04dez/`), **K3.2** e **J:** preservadas e intocadas.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com a J (fbe8a97b…), e a A3 continua com `PADRAO = "22NOV_ao"`. ISOs, builds,
  outros Records e o D1 estão intocados. **PPSSPP:** não testado.
- **Auditoria:** as mesmas 20 verificações da A27m2, **20/20**, mais as da correção, **9/9**. 0 defeitos concretos.

| arquivo | estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` | matriz A27m3 CANDIDATA | 84d36b9ca4f5590c2b1ca51006a4f4401eb1bc419bc54bb02f19eeafee91cf90 | 871a5a95e091a44653685500787c518a |
| `ORN149_main.png` | derivado CANDIDATO | 48324bca3b1669b33954178ae9e244310cf9a872df0e7b7bbe3099ed26566991 | 5bbe0aee9d0e78a39611ff0e05883b94 |
| `CUT_ORN149.png` | derivado CANDIDATO (A, principal) | 881069bf7bbd2904bd00975f36258e4d662212bf7cd8e3168d7bc45d603b3c60 | 80d7905ca887d24e0d7463d2bba1d70b |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental | d20faf1a3868092752f31eee6548737e2118177708fb138ff8718c151ce91724 | 5e1a4da69435fd60f8e70a9ccf879ea0 |

## Os 5 px

| px | canal | A27m2 (RGBA) | A27m3 (RGBA) |
|---|---|---|---|
| (38, 98) | D–R, furo | 239,0,0,11 | 242,4,5,252 |
| (37, 98) | D–R | 239,0,0,111 | 244,0,1,255 |
| (25, 72) | P–O | 242,0,0,109 | 239,0,0,228 |
| (28, 69) | P–O | 239,0,0,111 | 239,1,0,243 |
| (32, 84) | O–D | 241,1,1,162 | 243,4,4,255 |

Origem, critério e vizinhos px a px: `RELATORIO_TECNICO.md` §2.1.

**Observação (não alterada):** o (39,98), α 112, logo abaixo do furo, ficou isolado quando os dois px de cima foram fechados. Pela régua ele
não é defeito (canal de 3,13 px, mínimo 104). Na J era 228. Está fora dos 5 autorizados e aguarda a decisão do Mike (folha `m3_5`).

## Documentos

| documento | conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | arquivos, auditoria (20/20 + 9/9), os 5 px (§2.1), medidas, derivados, folhas, evolução completa J → A27m3 (§8) |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos reutilizáveis; §6.11 = correção pontual de canais numa matriz aprovada |
| `PREPARACAO_FORMALIZACAO.md` | plano (não executado) da troca das 3 linhas do ORN149 no manifesto; substitui os da A27m2 e da K3.2 |
| `PROCEDIMENTO_PPSSPP_ORN149.md` | teste no jogo (preparado, não realizado) |
| `conferencia_tecnica.json` | auditoria completa (`scripts/conferir_ORN149_definitivos_A27m3_04dez.py`) |
| `preparacao_formalizacao/prevalidacao_tecnica.json` | métricas do `VALIDACAO_TECNICA.tsv`, só leitura |

## Pastas

| pasta | conteúdo |
|---|---|
| `alternativa_B/` | cut-in B |
| `camadas/` | Pegou isolado (A, B), base do pequeno, linear descartada. Também: todas as camadas da consolidação A27m2 (prefixo `A27m2cons_` onde o nome colidiria) e `rodadas_04dez/A27m3/` (matriz da rodada, simulações, mapa dos px) |
| `mapas/` | mapas de diferença dos derivados |
| `parametros/` | `medidas_matriz_A27m3.json`, `medidas_derivados_A27m3.json` e `parametros_composicao_A27m3.json` (cadeia completa e correção px a px). Também: `A27m2cons/`, com todos os parâmetros da consolidação A27m2, inclusive a auditoria que encontrou o defeito |
| `referencias/` | JP, EN, capturas pintadas pelo Mike; `A27m2_aprovada_artisticamente/` (matriz e derivados da A27m2) |
| `folhas/` | `ORN149_PODRE_A27m3_m3_1`…`_10`; `nativos/` = PNGs individuais em 1× (A27m3 e A27m2) |
| `historico/` | `ORN149_A27m3_e_consolidacao_A27m2.tar` (rodada A27m3, derivados A27m3 e a consolidação A27m2 inteira, menos o tar dela, que fica no lugar) e `INDICE_HISTORICO.tsv` (sha256 de cada arquivo) |
| `scripts/` | cópias dos scripts usados |
| `preparacao_formalizacao/` | pré-validação |

Somas de verificação: `SHA256SUMS` e `MD5SUMS` (`LC_ALL=C sha256sum -c --quiet SHA256SUMS`). Arquivos em 0444.

## Reproduzir

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_lettering_J_A27m3_04dez.py` (exige `podre_lettering_J_A27m3_04dez/` ausente; `OREIMO_SAIDA=<pasta>` para ensaio);
2. `podre_derivados_A27m3_04dez.py`;
3. `consolidar_ORN149_A27m3_04dez.py` (etapa 1);
4. `conferir_ORN149_definitivos_A27m3_04dez.py`;
5. `folha_ORN149_definitivos_A27m3_04dez.py`;
6. `prevalidacao_ORN149_A27m3_04dez.py`;
7. `consolidar_ORN149_A27m3_04dez.py --scripts`, depois `--somas`.

## Pendente (cada passo com autorização própria do Mike)

1. Aprovação final da A27m3, do pequeno e do cut-in (A ou B), e decisão sobre o (39,98).
2. Formalização: troca das 3 linhas do ORN149 no manifesto (22NOV_ap), A3, testes e simulações.
3. ISO de teste do D2 e teste no PPSSPP pelo Mike.
