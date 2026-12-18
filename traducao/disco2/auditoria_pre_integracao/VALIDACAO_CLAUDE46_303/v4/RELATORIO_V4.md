# Relatório V4 — Cópia final para testes

**Data:** 2026-11-08  
**Base:** V3 (37 correções) + 6 novas correções decididas pelo Mike  
**TRABALHO inalterado:** `4011e34b…86deb988` confirmado  
**Nenhum arquivo oficial modificado. Nenhuma tradução marcada APROVADA.**

---

## 1. Decisões incorporadas

### 5 dúvidas mantidas como estão (sem alteração)

| Cena | @idx | Motivo |
|---|---|---|
| _FAYA_0021B | 103 | "Safadas" mantido — エッチ é coloquial mesmo no registro educado de Ayase |
| _FAYA_0021B | 122 | "Sorrisinho" + "deixar" mantidos — ganho mínimo em trocar |
| _FAYA_0029A | 141 | "Tão quente" + "culpa é sua" mantidos — natural para a Ayase tsundere |
| _FAYA_0030A | 46 | Acréscimos mínimos mantidos — PT atual transmite o sentido correto |
| _KIFK_0030T | 104 | "M-meu..." mantido — gênero indeterminável em frase interrompida |

### 4 correções de dúvidas aplicadas

| # | Cena | @idx | JP | Antes | Depois | Verificação JP |
|---|---|---|---|---|---|---|
| 1 | _FAYA_0027A | 77 | `あっ、そこは……んぁ……` | Ah, aí **não**... nhnn... | Ah, aí... nhnn... | そこは = indicação incompleta; "não" é acréscimo não presente no JP. EN/ES sem negativa. ✓ |
| 2 | _FAYA_0032A | 57 | `…今日はもう帰ってこないんです` | …não voltam para casa. | …não voltam **mais** para casa. | もう omitido. もう帰ってこない = não voltam mais (reforça permanência). ✓ |
| 3 | _GSEN_0013T | 124 | `友達に体中触られたり女装させられたりする` | **deixa** os amigos tocarem…ou **o forçam** | acaba **tendo**…tocado…ou **sendo forçado** | 触られたり/女装させられたり = passivas. "Deixa" implica consentimento ausente no JP. ✓ |
| 4 | _GSEN_0028A | 280 | `でもまだ揉まねーよ？` | Mas não agora. | Mas **ainda** não, **tá**? | まだ ("ainda") e ？ (tom provocativo) restaurados. Contraste temporal com いずれ. ✓ |

### 2 ajustes de reticências aplicados

| # | Cena | @idx | JP (chars) | Antes | Depois | Convenção |
|---|---|---|---|---|---|---|
| 5 | _FAYA_0027A | 75 | `んっ…………` (4 chars) | nnh**...** | nnh**......** | ≥4 chars → 6 pontos. Seções laterais (…… = 2 chars) mantidas com 3 pontos. ✓ |
| 6 | _FAYA_0027A | 83 | `石だ……………………` (8 chars) | pedra**...** | pedra**......** | ≥4 chars → mínimo 6 pontos. Efeito de fading preservado. ✓ |

### 1 reticência preservada (correta)

| Cena | @idx | PT | Verificação |
|---|---|---|---|
| _FAYA_0027A | 82 | `Nnh, não, aí... faz cócegas...` | …… (2 chars) mid/end-of-speech → 3 pontos. Correto pela convenção do GLOSSÁRIO. |

### 1 citação mantida

| Cena | @idx | PT | Decisão |
|---|---|---|---|
| _KIFK_0021A | 70 | `Pensei: quero gostar mais dela.` | Mantido — discurso indireto livre, natural e imediato. |

---

## 2. Decisões pendentes

### 2a. Gênero de 店員 (`_FAYA_0028A @69 / @74`) — EM ABERTO

| Item | Detalhe |
|---|---|
| **JP** | 店員 / 店員さん — sem marcador de gênero |
| **EN** | @74: `as she retreated` — usa "she" |
| **Fala** | @56 ねぇ, @61 かい — inconclusivos para gênero |
| **PT atual** | "o vendedor" / "ele" |
| **Áudio JP** | Não foi possível verificar: os OBJs de FAYA_0028A não estão extraídos individualmente. Os voice IDs (10752–10755) estão no script mas o áudio está dentro do RES.DAT (205 MB). |
| **Coluna falante** | `Atendente (GÊNERO NÃO DETERMINADO)` |
| **Ação** | Preservada em aberto. O Mike pode conferir no jogo (PPSSPP, ISO JP, cena _FAYA_0028A, blocos @54–@73) ou extrair o áudio com ferramentas de OBJ. |

### 2b. Tratamento お姉ちゃん (`_DSAO_0019A @124`) — CORREÇÃO SEPARADA

Arquivo: `CORRECAO_SEPARADA_DSAO_0019A.tsv`

| Item | Detalhe |
|---|---|
| **Situação** | Fora do consolidado de 2610 linhas; já integrada no arquivo de cena (ST: rev1, 2026-11-04) |
| **PT atual** | `…tipo "eu amo a minha maninha①"` |
| **PT proposto** | `…tipo "eu amo a minha mana①"` |
| **Justificativa** | お姉ちゃん = irmã mais velha. "Maninha" pode conotar mais nova; "mana" é neutro. |
| **Ação** | NÃO aplicada à V4 nem à cena. Arquivo separado preparado para aplicação futura quando o Mike decidir. |

---

## 3. Validação técnica

| Métrica | Resultado |
|---|---|
| Total de linhas | 2.610 |
| Chaves únicas (cena + idx) | 2.610 |
| Duplicadas | 0 |
| pt-br vazios | 0 |
| Marcadores ｛N：｝ com problema | 0 |
| Coluna `codigos` alterada | 0 |
| Outras colunas alteradas | 0 |
| Alterações pt-br vs TRABALHO | **43** |
| Alterações V4 vs V3 | **6** |
| Hash TRABALHO_07NOV | `4011e34b…86deb988` — INALTERADO |
| V3 preservada | Não sobrescrita |

### Composição das 43 alterações

| Origem | Qtd |
|---|---:|
| V3 herdadas (erros linguísticos + melhorias) | 37 |
| Dúvidas resolvidas (negativa, もう, passiva, まだ) | 4 |
| Reticências ajustadas (convenção GLOSSÁRIO) | 2 |
| **Total** | **43** |

### Cenas afetadas (26)

| Cena | Alterações | Cena | Alterações |
|---|---:|---|---:|
| _CKUR_0017B | 2 | _GSEN_0005T | 1 |
| _CKUR_0018A | 6 | _GSEN_0006A | 1 |
| _CKUR_0018B | 3 | _GSEN_0009T | 1 |
| _CKUR_0020T | 1 | _GSEN_0013T | 1 |
| _DSAO_0031A | 1 | _GSEN_0014G | 1 |
| _FAYA_0002A | 1 | _GSEN_0022A | 1 |
| _FAYA_0027A | 5 | _GSEN_0023A | 1 |
| _FAYA_0032A | 1 | _GSEN_0025A | 1 |
| _GSEN_0001T | 1 | _GSEN_0027E | 2 |
| _GSEN_0002A | 1 | _GSEN_0028A | 2 |
| _GSEN_0003A | 3 | _KIFK_0003A | 1 |
| | | _KIFK_0007A | 1 |
| | | _LTAM_0000A | 2 |
| | | _LTAM_0001A | 1 |
| | | _LTAM_0003A | 1 |

---

## 4. Procedimento de teste no PPSSPP (Disco 2)

### Pré-requisitos

- ISO original do Disco 2 EN (base para `construir.py`)
- ISO original do Disco 2 JP (fonte dos OBJ japoneses)
- Ambas já extraídas em `build/extraido/disco2_en/` e `build/extraido/disco2_jp/`
- `build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso` já existe (última ISO de teste do Disco 2)

### Etapas (NÃO executar sem autorização)

#### Etapa 1 — Integrar V4 nos arquivos de cena (cópia descartável)

```bash
# 1a. Criar cópia de trabalho das cenas (NÃO TOCAR NAS OFICIAIS)
cp -r traducao/disco2/cenas/ build/cenas_d2_v4_teste/

# 1b. Preparar TSV de importação a partir da V4 com linhas APROVADA
#     (as 43 linhas alteradas; as demais ficam AGUARDANDO)
python3 ferramentas/preparar_importacao_d2.py \
    --v4 traducao/disco2/auditoria_pre_integracao/VALIDACAO_CLAUDE46_303/v4/TRADUCOES_2610_COPIA_REVISADA_V4.tsv \
    --saida build/importacao_v4_teste/
# OU: gerar manualmente um TSV com cena, idx, jp, pt, estado=APROVADA

# 1c. Importar na cópia de cenas (--simular primeiro!)
OREIMO_CENAS_D2=build/cenas_d2_v4_teste \
    python3 ferramentas/humana_disco2.py importar build/importacao_v4_teste/IMPORTACAO.tsv --simular
# Se OK:
OREIMO_CENAS_D2=build/cenas_d2_v4_teste \
    python3 ferramentas/humana_disco2.py importar build/importacao_v4_teste/IMPORTACAO.tsv --sobrescrever
```

**Nota:** a variável `OREIMO_CENAS_D2` redireciona o importador para a cópia em vez dos arquivos oficiais. As 43 linhas precisam ter `estado=APROVADA` para que o importador as grave. A cópia em `build/cenas_d2_v4_teste/` é descartável.

#### Etapa 2 — Construir ISO de teste

```bash
# 2a. Construir com as cenas da cópia (apontar construir.py para a cópia)
#     O construir.py lê de traducao/disco2/cenas/ por padrão.
#     Para usar a cópia, seria necessário:
#       - symlink temporário, OU
#       - OREIMO_CENAS_D2=build/cenas_d2_v4_teste (se construir.py respeitar), OU
#       - construir apenas as 26 cenas afetadas com --cenas

python3 ferramentas/construir.py --disco 2 \
    --cenas _CKUR_0017B _CKUR_0018A _CKUR_0018B _CKUR_0020T _DSAO_0031A \
            _FAYA_0002A _FAYA_0027A _FAYA_0032A _GSEN_0001T _GSEN_0002A \
            _GSEN_0003A _GSEN_0005T _GSEN_0006A _GSEN_0009T _GSEN_0013T \
            _GSEN_0014G _GSEN_0022A _GSEN_0023A _GSEN_0025A _GSEN_0027E \
            _GSEN_0028A _KIFK_0003A _KIFK_0007A _LTAM_0000A _LTAM_0001A \
            _LTAM_0003A \
    --saida build/iso_teste/Oreimo_Disco2_PTBR_V4_TESTE.iso
```

**Alternativa mais simples (se `construir.py` não suporta `OREIMO_CENAS_D2`):**

```bash
# Backup + substituição temporária
mv traducao/disco2/cenas traducao/disco2/cenas_backup
cp -r build/cenas_d2_v4_teste traducao/disco2/cenas
python3 ferramentas/construir.py --disco 2 --saida build/iso_teste/Oreimo_Disco2_PTBR_V4_TESTE.iso
mv traducao/disco2/cenas traducao/disco2/cenas_lixo
mv traducao/disco2/cenas_backup traducao/disco2/cenas
rm -rf traducao/disco2/cenas_lixo
```

#### Etapa 3 — Testar no PPSSPP (isolado)

```bash
ISO=$(realpath build/iso_teste/Oreimo_Disco2_PTBR_V4_TESTE.iso)

# 3a. Teste automatizado das 26 cenas afetadas (oráculo de caixas)
ferramentas/ppsspp/rodar_ppsspp.sh "$ISO" \
    ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/v4_d2 \
    --iso "$ISO" \
    --cenas _CKUR_0018A _FAYA_0027A _GSEN_0028A \
    --novo-jogo

# 3b. Folha de contato visual (para revisão humana)
python3 ferramentas/ppsspp/folha_contato.py testes/visuais/v4_d2/caixas 4

# 3c. Inspeção individual de cena (se necessário)
python3 ferramentas/construir.py --disco 2 \
    --inspecao _FAYA_0027A \
    --dir-saida build/saida_inspecao \
    --saida build/iso_teste/Oreimo_D2_inspecao_FAYA0027A.iso
ferramentas/ppsspp/rodar_ppsspp.sh build/iso_teste/Oreimo_D2_inspecao_FAYA0027A.iso \
    ferramentas/ppsspp/cenarios/teste_cena.py \
    testes/visuais/v4_inspecao \
    --cenas _AKYO_0000A --novo-jogo
```

#### Etapa 4 — Verificar resultados

```bash
python3 ferramentas/verificar.py                    # verificação geral
python3 ferramentas/auditar_caixas.py               # largura / caixas
python3 testes/teste_quebra.py                       # teste de quebra automática
```

### Segurança

| Risco | Mitigação |
|---|---|
| Sobrescrever cenas oficiais | Usar cópia em `build/cenas_d2_v4_teste/` com `OREIMO_CENAS_D2` |
| Sobrescrever ISO do Disco 2 | ISO de teste em `build/iso_teste/` com nome distinto (`V4_TESTE`) |
| ISO anterior perdida | `Oreimo_Disco2_PTBR_TESTE_04.iso` preservada (nome diferente) |
| PPSSPP altera config pessoal | Lançador `rodar_ppsspp.sh` redireciona XDG_* e aborta (código 99) se detectar alteração |
| Disco cheio | 72 GB livres; ISO ocupa ~1,4 GB; apagar ISOs de teste antigas se necessário |

---

## 5. Arquivos entregues (v4/)

| Arquivo | Conteúdo |
|---|---|
| `TRADUCOES_2610_COPIA_REVISADA_V4.tsv` | Cópia com 43 correções (37 V3 + 6 novas) |
| `DIFERENCAS_V4_VS_TRABALHO.tsv` | 43 diferenças com JP, PT anterior, PT novo, justificativa e origem |
| `DIFERENCAS_V4_VS_V3.tsv` | 6 diferenças entre V3 e V4 |
| `CORRECAO_SEPARADA_DSAO_0019A.tsv` | Proposta de "maninha"→"mana" (fora do consolidado) |
| `RELATORIO_V4.md` | Este relatório |

---

## 6. Resumo

**A V4 está tecnicamente pronta para testes.** 43 alterações verificadas contra o JP, 0 erros técnicos, todos os marcadores preservados, TRABALHO intacto.

### Decisões ainda pendentes

| # | Item | Status |
|---|---|---|
| 1 | Gênero de 店員 (_FAYA_0028A) | EM ABERTO — depende de conferência de áudio |
| 2 | "Maninha" → "mana" (_DSAO_0019A @124) | PREPARADA — correção separada, fora do consolidado |
| 3 | 4 dúvidas restantes (@103, @122, @141, @46) | MANTIDAS — o Mike pode revisitar se quiser |
| 4 | _KIFK_0030T @104 ("m-meu...") | MANTIDA — ambiguidade irresolvível |

### Para prosseguir

1. Mike autoriza a integração de teste (etapas 1–4 acima)
2. Verificação visual das 26 cenas no PPSSPP
3. Decisão sobre 店員 (áudio) e "mana" (cena separada)
4. Se tudo OK → V4 se torna a base para a entrega final do Disco 2
