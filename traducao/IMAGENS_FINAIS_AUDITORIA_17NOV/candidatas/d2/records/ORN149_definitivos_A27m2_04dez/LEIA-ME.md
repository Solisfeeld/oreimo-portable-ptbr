# ORN149 PODRE — consolidação da matriz A27m2 (04/12) — matriz APROVADA; derivados CANDIDATOS; NADA FORMALIZADO

**Estado.**
- **Matriz A27m2:** aprovada definitivamente pelo Mike em 04/12 como matriz artística final do ORN149, no lugar da J e da K3.2. O
  trabalho artístico do ORN149 está encerrado.
- **Pequeno 64×48 e cut-in 128×128:** derivados pelos métodos aprovados, idênticos às simulações da rodada A27m2. São CANDIDATOS e
  **aguardam aprovação do Mike** (nenhuma aprovação deles registrada).
- **Cut-in:** A (camada limpa do "Pegou!" sem alteração) é a candidata principal. B fica em `alternativa_B/`, só como alternativa
  experimental documentada.
- **K3.2** (`../ORN149_definitivos_K3.2_03dez/`): preservada como versão aprovada anteriormente e superada artisticamente. Não entra no
  manifesto.
- **Nada formalizado.** O manifesto vigente continua o 22NOV_ao, com a J (sha256 fbe8a97b…), e a A3 continua com `PADRAO = "22NOV_ao"`.
  ISOs, builds, outros Records e o D1 estão intocados.
- **PPSSPP:** não testado.
- **Auditoria técnica:** 19 de 20 verificações ok. **1 defeito concreto:** furo e descontinuidades nos canais vermelhos entre letras,
  vindos do render da A27. Ele foi apresentado ao Mike **sem alterar a matriz** (`RELATORIO_TECNICO.md` §2.1, folha `def_9`).

| arquivo | estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` | matriz A27m2 APROVADA (cópia byte a byte) | cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca | af4c623f9fef0055314d02c35f377d48 |
| `ORN149_main.png` | derivado CANDIDATO | 0a6eb7405e11c754a7f8e13cdbc488e8d9502277c84e87a296987b52a1d06785 | 547aef705a8816974e738659ace3f34f |
| `CUT_ORN149.png` | derivado CANDIDATO (A, principal) | d3702c0beb4c61491338b819c25847182431e3a79c269d55cfa9c7ecc976fd04 | 72e1a97b2b308a6f539980f3c6936b22 |
| `alternativa_B/CUT_ORN149.png` | alternativa experimental | e1a7daaacc111af5b5e066f4d01ba9d78d1bbe35d657ae0a566475d54d0eddf2 | 92c04329f3c23f9f6b2478cb85177268 |

## Documentos

| documento | conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | arquivos, auditoria, o defeito dos canais (§2.1), medidas, pequeno, cut-in, folhas e a **evolução completa J → K3.2 → A27m2** (§8) |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos reutilizáveis; o **§6** traz os das rodadas de 04/12 |
| `PREPARACAO_FORMALIZACAO.md` | plano (não executado) da troca das 3 linhas do ORN149 no manifesto, A3, testes, regressões e simulações esperados |
| `PROCEDIMENTO_PPSSPP_ORN149.md` | onde o ORN149 aparece e o que o Mike deve conferir (preparado, não realizado) |
| `conferencia_tecnica.json` | auditoria técnica completa (`scripts/conferir_ORN149_definitivos_A27m2_04dez.py`) |
| `preparacao_formalizacao/prevalidacao_tecnica.json` | métricas do `VALIDACAO_TECNICA.tsv`, medidas só por leitura |

## Pastas

| pasta | conteúdo |
|---|---|
| `alternativa_B/` | cut-in B |
| `camadas/` | camada limpa do Pegou e Pegou isolado (A, B), base do pequeno e linear integral descartada. Também: camadas da consolidação K3.2 (máscaras F1…K3.2; prefixo `K3.2cons_` onde o nome colidiria) e `rodadas_04dez/<rodada>/` (máscaras 8×, ícones, áreas de correção, referências registradas) |
| `mapas/` | mapas de diferença dos derivados (× J, refino × base, B × A) |
| `parametros/` | `medidas_matriz_A27m2.json`, `medidas_derivados_A27m2.json`, `parametros_composicao_A27m2.json` (cadeia de retoques, posição, pequeno, cut-in); `rodadas_04dez/` (medidas de cada rodada); `K3.2/` (parâmetros da consolidação anterior) |
| `referencias/` | JP e EN dos 3 formatos; `mike/` com as 3 capturas pintadas pelo Mike em 04/12 (anexo 27, branco do P, topo do D e base do O) |
| `folhas/` | `ORN149_PODRE_A27m2_def_1`…`_11` (apresentação final) e `rodadas_04dez/` (folhas de cada rodada) |
| `historico/` | `ORN149_rodadas_04dez_e_consolidacao_K3.2.tar` (rodadas de 04/12 completas e consolidação K3.2) + `INDICE_HISTORICO.tsv` (sha256 de cada arquivo) |
| `scripts/` | cópias dos scripts usados (rodadas de 04/12, derivados, auditoria, folhas, pré-validação, consolidação) |
| `preparacao_formalizacao/` | pré-validação |

Somas de verificação: `SHA256SUMS` e `MD5SUMS` (conferir com `LC_ALL=C sha256sum -c --quiet SHA256SUMS`). Arquivos em 0444.

## Folhas de apresentação (`folhas/`, cópias em `IF/folhas/`)

| folha | conteúdo |
|---|---|
| `def_1` | JP × EN × J × K3.2 × A27m2, os 3 formatos a 1× (4 fundos) e 3× |
| `def_2`, `def_3` | ícone e cut-in a 6× nos quatro fundos (preto, branco, cinza, xadrez) |
| `def_4` | pequeno: JP × EN × J × K3.2 × base × A27m2, 1×/6×/12×/24× e mapas |
| `def_5`, `def_6` | cut-ins A × B (com cut aprovado, J e K3.2) e os 6 px de sombra a 24× |
| `def_7` | detalhes: junção P–cabeça, pé do P, O e D, fundo e fumaça acima do P, caveira |
| `def_8` | posição da caveira e das letras (J × A27m2 sobrepostas) e espaçamento |
| `def_9` | **canais vermelhos: o defeito concreto** |
| `def_10` | mapas de diferença |
| `def_11` | tabela de validação técnica |

## Reproduzir

Com `build/venv/bin/python`, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_derivados_A27m2_04dez.py` (exige `podre_derivados_A27m2_04dez/` ausente);
2. `consolidar_ORN149_A27m2_04dez.py` (etapa 1; exige esta pasta ausente);
3. `conferir_ORN149_definitivos_A27m2_04dez.py`;
4. `folha_ORN149_definitivos_A27m2_04dez.py`;
5. `prevalidacao_ORN149_A27m2_04dez.py`;
6. `consolidar_ORN149_A27m2_04dez.py --scripts`, depois `--somas`.

As rodadas de 04/12 têm cada uma o próprio script (ver o LEIA-ME de cada pasta `../podre_lettering_J_*_04dez/`).

## Pendente (cada passo com autorização própria do Mike)

1. Decisão sobre o defeito dos canais (aceitar ou corrigir; correção = matriz nova e nova aprovação).
2. Aprovação visual do pequeno e do cut-in (A ou B).
3. Formalização: troca das 3 linhas do ORN149 no manifesto (22NOV_ap), A3, testes e simulações (`PREPARACAO_FORMALIZACAO.md`).
4. ISO de teste do D2 e teste no PPSSPP pelo Mike (`PROCEDIMENTO_PPSSPP_ORN149.md`).
