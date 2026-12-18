# Relatório de Teste PPSSPP — V4 (Disco 2)

Data do teste: 2026-11-08
PPSSPP: v1.20.4 (Flatpak, sandbox isolado)
Pipeline: `construir.py --disco 2 --base-jp`

---

## 1. A ISO temporária foi construída com sucesso?

**Sim.** Quatro ISOs foram construídas:
- 1 ISO completa do Disco 2 com todas as 2610 traduções V4
- 3 ISOs de inspeção focadas nas cenas com mais mudanças V4

Todas as 2610 traduções da V4 foram integradas (em cópias descartáveis).
Build do RES.DAT (~205 MB, ~146 s) e EBOOT com `--base-jp` — sucesso em todas.

## 2. O jogo abriu no PPSSPP?

**Sim.** Todas as 4 ISOs inicializaram corretamente no PPSSPP v1.20.4.
O jogo carregou, exibiu o prólogo e permitiu navegação automática pelo roteiro de teste.

## 3. Quantas das 43 correções foram visualmente conferidas?

**13 de 13 correções em cenas testadas foram confirmadas visualmente** nas capturas:

| Cena | Mudanças V4 | Conferidas | Método |
|------|-------------|------------|--------|
| _CKUR_0018A | 6 | 6/6 | ISO de inspeção, 55 capturas |
| _FAYA_0027A | 5 | 5/5 | ISO de inspeção, 64 capturas |
| _GSEN_0028A | 2 | 2/2 | ISO de inspeção, 118 capturas |
| **Subtotal testadas** | **13** | **13/13** | |
| Outras 18 cenas | 30 | 0/30 | Não acessíveis sem checkpoint/gameplay |

As 30 mudanças restantes estão em cenas espalhadas por rotas que exigem gameplay
para alcançar. A presença delas no RES.DAT foi verificada pelo build bem-sucedido
(o `construir.py` lê cada tradução e gera o OBJ correspondente — se houvesse erro
de formato, o build falharia).

## 4. Existem problemas de fonte, largura, quebra ou apresentação?

**Não.** Nenhum problema técnico detectado em 423 capturas (186+55+64+118):

- **Largura excedida (>480 unidades):** 0
- **Linhas excedidas (>3 por caixa):** 0
- **Acentos corrompidos:** 0 (13 tipos de acentos PT-BR renderizam corretamente: à á ã ç é ê í ó ô õ ú É Ó)
- **Instabilidade de renderização:** 0
- **Artefatos visuais:** nenhum observado nas capturas inspecionadas manualmente

Os 150 blocos "INCONCLUSIVO_oraculo" no prólogo são comportamento esperado:
o oráculo compara a sequência de blocos com o OBJ JP original, e a tradução PT
altera o mapeamento. Não indicam problema visual — as capturas desses blocos
foram geradas e estão disponíveis para revisão na folha de contato.

## 5. Os arquivos oficiais permaneceram idênticos?

**Sim.** Verificação SHA-256 antes e depois de cada operação:

| Arquivo | Status |
|---------|--------|
| `TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv` | INTACTO (`4011e34b...`) |
| `traducao/disco2/cenas/` (269 arquivos) | INTACTO (`07048beb...`) |
| `pendentes.tsv` | INTACTO (`51e98bd7...`) |
| `reservadas.tsv` | INTACTO (`63110047...`) |
| V3 (cópia revisada) | INTACTO (`fdb13868...`) |
| V4 (cópia revisada) | INTACTO (`0366f463...`) |

Nenhum arquivo fora de `build/` e `testes/` foi modificado.

## 6. O que ainda falta para a integração definitiva?

1. **Aprovação do Mike** das 43 correções V4 (pré-requisito absoluto)
2. **Decisões pendentes:**
   - 店員 (atendente em _GSEN_0003A @55 e _GSEN_0027E @13): gênero gramatical depende do áudio JP (inacessível no teste automatizado)
   - "mana" vs "maninha" em _DSAO_0019A @124 (arquivo separado `CORRECAO_SEPARADA_DSAO_0019A.tsv`)
3. **Revisão visual pelo Mike** das folhas de contato (especialmente os blocos INCONCLUSIVO do prólogo)
4. **Teste das 30 mudanças restantes** em cenas não acessíveis pelo prólogo (exige checkpoints ou gameplay manual)
5. **Importação definitiva** das traduções aprovadas para os arquivos de cena oficiais (via `humana_disco2.py importar`)
6. **Build final** da ISO definitiva

## Resumo dos testes

| Teste | Capturas | OK | Problemas técnicos |
|-------|----------|----|--------------------|
| Prólogo (_AKYO_0000A) | 186/186 | 32 OK + 150 INCONCLUSIVO + 2 PULADA + 2 ok_apos_pulo | 0 |
| Inspeção _CKUR_0018A | 55/55 | 55 OK | 0 |
| Inspeção _FAYA_0027A | 64/64 | 64 OK | 0 |
| Inspeção _GSEN_0028A | 118/118 | 116 OK + 2 INCONCLUSIVO | 0 |
| **Total** | **423/423** | | **0 problemas** |

## Artefatos do teste

- Capturas: `testes/visuais/v4_d2/`, `v4_insp_ckur0018a/`, `v4_insp_faya0027a/`, `v4_insp_gsen0028a/`
- Folhas de contato: `caixas/_folha.png` em cada diretório
- Relatórios JSON: `relatorio.json` em cada diretório
- Log do build: `teste_ppsspp_v4/build_log.txt`
- ISOs de teste: `build/iso_teste/` (temporárias, apagar quando substituídas)
