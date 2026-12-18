# Resultados dos Testes PPSSPP — V4 Disco 2

Data: 2026-11-08
ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`

---

## 1. Status Geral

| Status | Quantidade |
|---|---|
| Verificado no PPSSPP | **0** |
| Aprovado | **0** |
| Reprovado | **0** |
| Pendente de teste | **43** |

**Nenhum teste visual no PPSSPP foi executado ainda.**

---

## 2. Verificação Programática (OBJ na ISO)

Todas as 43 traduções foram confirmadas presentes no RES.DAT da ISO por extração e comparação de blocos OBJ:
- 42/43 no índice exato esperado
- 1/43 (#27 _GSEN_0006A @93) presente com offset +1 (texto correto, bloco @94 no OBJ)

Ver `VERIFICACAO_CONTEUDO_ISO.md` para detalhes.

---

## 3. Resultados por Entrada

| # | Cena | @idx | Classif. | OBJ ✓ | PPSSPP | Obs |
|---|---|---|---|---|---|---|
| 1 | _CKUR_0017B | 75 | APROVAR_V4 | ✓ | PENDENTE | |
| 2 | _CKUR_0017B | 88 | APROVAR_V4 | ✓ | PENDENTE | |
| 3 | _CKUR_0018A | 64 | APROVAR_V4 | ✓ | PENDENTE | |
| 4 | _CKUR_0018A | 65 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 5 | _CKUR_0018A | 70 | APROVAR_V4 | ✓ | PENDENTE | |
| 6 | _CKUR_0018A | 73 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 7 | _CKUR_0018A | 78 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 8 | _CKUR_0018A | 92 | APROVAR_V4 | ✓ | PENDENTE | |
| 9 | _CKUR_0018B | 73 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 10 | _CKUR_0018B | 80 | APROVAR_V4 | ✓ | PENDENTE | |
| 11 | _CKUR_0018B | 85 | APROVAR_V4 | ✓ | PENDENTE | marcador ＿ |
| 12 | _CKUR_0020T | 67 | APROVAR_V4 | ✓ | PENDENTE | |
| 13 | _DSAO_0031A | 70 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 14 | _FAYA_0002A | 121 | APROVAR_V4 | ✓ | PENDENTE | |
| 15 | _FAYA_0027A | 65 | APROVAR_V4 | ✓ | PENDENTE | |
| 16 | _FAYA_0027A | 75 | APROVAR_V4 | ✓ | PENDENTE | |
| 17 | _FAYA_0027A | 77 | APROVAR_V4 | ✓ | PENDENTE | |
| 18 | _FAYA_0027A | 81 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 19 | _FAYA_0027A | 83 | APROVAR_V4 | ✓ | PENDENTE | |
| 20 | _FAYA_0032A | 57 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 21 | _GSEN_0001T | 54 | APROVAR_V4 | ✓ | PENDENTE | |
| 22 | _GSEN_0002A | 51 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 23 | _GSEN_0003A | 55 | APROVAR_V4 | ✓ | PENDENTE | |
| 24 | _GSEN_0003A | 67 | RETRADUZIR | ✓ | PENDENTE | retradução |
| 25 | _GSEN_0003A | 69 | APROVAR_V4 | ✓ | PENDENTE | |
| 26 | _GSEN_0005T | 65 | APROVAR_V4 | ✓ | PENDENTE | |
| 27 | _GSEN_0006A | 93 | AJUSTAR_V4 | ✓* | PENDENTE | *offset +1 no OBJ |
| 28 | _GSEN_0009T | 163 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 29 | _GSEN_0013T | 124 | APROVAR_V4 | ✓ | PENDENTE | |
| 30 | _GSEN_0014G | 1 | APROVAR_V4 | ✓ | PENDENTE | |
| 31 | _GSEN_0022A | 28 | APROVAR_V4 | ✓ | PENDENTE | |
| 32 | _GSEN_0023A | 77 | APROVAR_V4 | ✓ | PENDENTE | |
| 33 | _GSEN_0025A | 156 | APROVAR_V4 | ✓ | PENDENTE | |
| 34 | _GSEN_0027E | 13 | APROVAR_V4 | ✓ | PENDENTE | |
| 35 | _GSEN_0027E | 15 | APROVAR_V4 | ✓ | PENDENTE | |
| 36 | _GSEN_0028A | 279 | APROVAR_V4 | ✓ | PENDENTE | |
| 37 | _GSEN_0028A | 280 | APROVAR_V4 | ✓ | PENDENTE | |
| 38 | _KIFK_0003A | 86 | AJUSTAR_V4 | ✓ | PENDENTE | |
| 39 | _KIFK_0007A | 120 | AJUSTAR_V4 | ✓ | PENDENTE | tag ｛150：｝ |
| 40 | _LTAM_0000A | 138 | APROVAR_V4 | ✓ | PENDENTE | |
| 41 | _LTAM_0000A | 164 | APROVAR_V4 | ✓ | PENDENTE | |
| 42 | _LTAM_0001A | 354 | APROVAR_V4 | ✓ | PENDENTE | |
| 43 | _LTAM_0003A | 1 | AJUSTAR_V4 | ✓ | PENDENTE | título |

---

## 4. Próximo Passo

Aguardando autorização do Mike para executar testes automáticos no PPSSPP e/ou testes visuais manuais.

---
---

# FASE 6 — Validação técnica (2026-11-08, sessão nova)

> Seção acrescentada; o conteúdo acima é o registro histórico anterior e foi mantido.
> Relatório completo: `RELATORIO_VALIDACAO_FASE6.md`. Guia para os testes manuais: `GUIA_TESTES_MANUAIS_V4.md`.

ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`. SHA-256 recalculado nesta sessão
`30f39ef4…8485d5`, igual ao `HASH_ISO_TESTE.tsv`; 1.499.793.408 bytes; ISO não modificada.

## Legenda

* `VERIFICADO_ESTRUTURALMENTE`: o RES.DAT foi extraído **da própria ISO V4** e cada bloco JP foi mapeado para o bloco V4
  por alinhamento estrutural (não pelo índice cru). Foram conferidos texto (= tradução final aprovada), locutor, largura de
  linha, número de linhas/caixas e todos os saltos/janelas da cena (702/1301/1400) contra o JP original. **Não é validação visual.**
* `BLOQUEADO`: a cena não pôde ser exibida no PPSSPP nesta sessão. Não existe checkpoint do Disco 2 com progresso
  de rota, e a ISO de inspeção (o meio que o projeto usa para abrir uma cena isolada) exige gerar outra ISO, o que precisa de
  autorização do Mike.
* "Acesso na cena" = condição dentro da própria cena para a fala aparecer (calculada pelo fluxo do OBJ; `fase6_evidencias/alcance43.tsv`).

## Execuções reais no PPSSPP nesta sessão

| Execução | ISO | O que cobriu | Resultado |
|---|---|---|---|
| `testes/visuais/fase6_v4integ_boot` | V4_INTEG (SHA conferido) | boot → abertura → título → Novo jogo → 30 caixas de `_AKYO_0000A` | Boot, título e menu em PT; 29/30 caixas confirmadas pelo oráculo; 1 PULADA legítima (b162, ramo do Record 1301@157); capturas revisadas: acentos certos, sem corte nem transbordamento. **Nenhuma das 43 entradas está no prólogo.** |

## Resumo

| Status visual | Quantidade |
|---|---|
| APROVADO_VISUALMENTE | **0** |
| REPROVADO_VISUALMENTE | **0** |
| NAO_TESTADO | **0** |
| BLOQUEADO | **43** |

| Status técnico | Quantidade |
|---|---|
| VERIFICADO_ESTRUTURALMENTE | **43** (texto, locutor e bloco certos; 0 problemas estruturais nas 26 cenas) |

## Resultado por entrada

| # | Cena | @idx JP | Classif. | Status técnico | Status visual | Método | Evidência | Problemas | Observações (acesso na cena) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | _CKUR_0017B | 75 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@75, 3 linha(s), larg. máx. 408) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 2 | _CKUR_0017B | 88 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@88, 2 linha(s), larg. máx. 429) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 3 | _CKUR_0018A | 64 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@64, 2 linha(s), larg. máx. 341) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 4 | _CKUR_0018A | 65 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@65, 1 linha(s), larg. máx. 223) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 5 | _CKUR_0018A | 70 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@70, 1 linha(s), larg. máx. 171) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 6 | _CKUR_0018A | 73 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@73, 3 linha(s), larg. máx. 444) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 7 | _CKUR_0018A | 78 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@78, 3 linha(s), larg. máx. 467) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 8 | _CKUR_0018A | 92 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@92, 1 linha(s), larg. máx. 461) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 9 | _CKUR_0018B | 73 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@73, 1 linha(s), larg. máx. 223) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 10 | _CKUR_0018B | 80 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@80, 1 linha(s), larg. máx. 171) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 11 | _CKUR_0018B | 85 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@85, 3 linha(s), larg. máx. 469) | fase6_evidencias/verif43.tsv | nenhum estrutural | Record(□) id20@77 |
| 12 | _CKUR_0020T | 67 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kuroneko, V4@67, 1 linha(s), larg. máx. 432) | fase6_evidencias/verif43.tsv | nenhum estrutural | réplica(□)@59 |
| 13 | _DSAO_0031A | 70 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kaori, V4@70, 1 linha(s), larg. máx. 479) | fase6_evidencias/verif43.tsv | nenhum estrutural | Record(□) id21@16; locutor real = Kaori (香織), não narração como dizia o plano |
| 14 | _FAYA_0002A | 121 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Saori, V4@121, 2 linha(s), larg. máx. 357) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 15 | _FAYA_0027A | 65 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Ayase, V4@65, 2 linha(s), larg. máx. 443) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 16 | _FAYA_0027A | 75 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Ayase, V4@75, 1 linha(s), larg. máx. 188) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 17 | _FAYA_0027A | 77 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Ayase, V4@77, 1 linha(s), larg. máx. 148) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 18 | _FAYA_0027A | 81 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@81, 2 linha(s), larg. máx. 387) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 19 | _FAYA_0027A | 83 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@83, 2 linha(s), larg. máx. 379) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 20 | _FAYA_0032A | 57 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Ayase, V4@57, 2 linha(s), larg. máx. 441) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 21 | _GSEN_0001T | 54 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@54, 2 linha(s), larg. máx. 402) | fase6_evidencias/verif43.tsv | nenhum estrutural | réplica(□)@43 |
| 22 | _GSEN_0002A | 51 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@51, 3 linha(s), larg. máx. 414) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 23 | _GSEN_0003A | 55 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@55, 3 linha(s), larg. máx. 361) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 24 | _GSEN_0003A | 67 | RETRADUZIR | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@67, 3 linha(s), larg. máx. 480) | fase6_evidencias/verif43.tsv | nenhum estrutural | Record(□) id47@62; largura 480 = no limite, sem exceder |
| 25 | _GSEN_0003A | 69 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@69, 1 linha(s), larg. máx. 456) | fase6_evidencias/verif43.tsv | nenhum estrutural | Record(□) id47@62 |
| 26 | _GSEN_0005T | 65 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@65, 2 linha(s), larg. máx. 441) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 27 | _GSEN_0006A | 93 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@94 (desloc. +1), 3 linha(s), larg. máx. 467) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão; deslocamento vem da continuação JP@49 (pré-existente); associação correta |
| 28 | _GSEN_0009T | 163 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@163, 3 linha(s), larg. máx. 466) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 29 | _GSEN_0013T | 124 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@124, 2 linha(s), larg. máx. 460) | fase6_evidencias/verif43.tsv | nenhum estrutural | réplica(□)@115 |
| 30 | _GSEN_0014G | 1 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@1, título (bloco 700)) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 31 | _GSEN_0022A | 28 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@28, 2 linha(s), larg. máx. 446) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 32 | _GSEN_0023A | 77 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Sena, V4@77, 2 linha(s), larg. máx. 381) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 33 | _GSEN_0025A | 156 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Akagi, V4@156, 2 linha(s), larg. máx. 413) | fase6_evidencias/verif43.tsv | nenhum estrutural | NÃO ALCANÇADO pelo modelo |
| 34 | _GSEN_0027E | 13 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@13, 2 linha(s), larg. máx. 373) | fase6_evidencias/verif43.tsv | nenhum estrutural | condição var15@11 (pula @12); mutuamente exclusiva com #35 |
| 35 | _GSEN_0027E | 15 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@15, 1 linha(s), larg. máx. 321) | fase6_evidencias/verif43.tsv | nenhum estrutural | condição var15@11 (executa @12); mutuamente exclusiva com #34 |
| 36 | _GSEN_0028A | 279 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kyousuke, V4@279, 1 linha(s), larg. máx. 187) | fase6_evidencias/verif43.tsv | nenhum estrutural | condição var111@184 (executa @185) |
| 37 | _GSEN_0028A | 280 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@280, 2 linha(s), larg. máx. 373) | fase6_evidencias/verif43.tsv | nenhum estrutural | condição var111@184 (executa @185) |
| 38 | _KIFK_0003A | 86 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kanako, V4@86, 3 linha(s), larg. máx. 469) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 39 | _KIFK_0007A | 120 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kanata, V4@120, 1 linha(s), larg. máx. 248) | fase6_evidencias/verif43.tsv | nenhum estrutural | condição var123@17 (executa @18); condição var122@44 (pula @45) |
| 40 | _LTAM_0000A | 138 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor Kirino, V4@138, 1 linha(s), larg. máx. 372) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 41 | _LTAM_0000A | 164 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@164, 2 linha(s), larg. máx. 468) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 42 | _LTAM_0001A | 354 | APROVAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@354, 2 linha(s), larg. máx. 259) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |
| 43 | _LTAM_0003A | 1 | AJUSTAR_V4 | VERIFICADO_ESTRUTURALMENTE | BLOQUEADO | OBJ da ISO V4 (texto, locutor —, V4@1, título (bloco 700)) | fase6_evidencias/verif43.tsv | nenhum estrutural | caminho padrão |

## Observações transversais

* **#27 (offset +1)**: investigado. O JP@93 está em V4@94 porque o JP@49 (fala de Kyousuke) foi dividido em 2 caixas (V4@49 +
  continuação V4@50). Isso **não** vem do @92, como dizia `VERIFICACAO_CONTEUDO_ISO.md` §4. A cena não tem saltos nem janelas,
  o texto de V4@93/94/95 corresponde a JP@92/93/94 e a divisão já existia antes da V4. Associação correta (detalhe no relatório §2).
* **Fora das 43, defeito técnico achado na ISO V4**: `_GSEN_0024A`, 2ª opção do 1301@184 (Record 54) aponta para o bloco
  errado (o ramo seria pulado). Ver relatório §9. Não afeta nenhuma das 43 entradas.
* **#34 e #35** são alternativas exclusivas (`_GSEN_0027E` @11, variável 15): numa mesma partida só uma delas aparece.
