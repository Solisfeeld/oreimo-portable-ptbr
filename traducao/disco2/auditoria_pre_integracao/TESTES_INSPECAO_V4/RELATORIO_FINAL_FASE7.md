# Relatório final — Fase 7 (inspeção visual V4 e diagnóstico do construtor), Disco 2

Data: 2026-11-09 · Autorização: ISOs temporárias de inspeção e investigação não destrutiva do construtor.
**Nada foi integrado, corrigido ou construído para entrega.** O patch do construtor está só proposto.

## 1. Respostas

| # | Pergunta | Resposta |
|---|---|---|
| 1 | Entradas verificadas visualmente | **37 de 43** |
| 2 | Aprovadas | **37**: 1–12, 14–23, 26–32, 34, 36–38, 40–43 (todas por **ISO de inspeção**; nenhuma na ISO V4 jogada desde o início) |
| 3 | Reprovadas | **0** |
| 4 | Pendentes | **6**: #13, #24, #25, #33 (Record de cena anterior: em jogo novo a janela não abre) · #35, #39 (variável) |
| 5 | Cenas com todas as entradas testadas | 21 de 26: `_CKUR_0017B`, `_CKUR_0018A`, `_CKUR_0018B`, `_CKUR_0020T`, `_FAYA_0002A`, `_FAYA_0027A`, `_FAYA_0032A`, `_GSEN_0001T`, `_GSEN_0002A`, `_GSEN_0005T`, `_GSEN_0006A`, `_GSEN_0009T`, `_GSEN_0013T`, `_GSEN_0014G`, `_GSEN_0022A`, `_GSEN_0023A`, `_GSEN_0028A`, `_KIFK_0003A`, `_LTAM_0000A`, `_LTAM_0001A`, `_LTAM_0003A`. Incompletas: `_GSEN_0003A` (#24, #25), `_GSEN_0027E` (#35), `_KIFK_0007A` (#39); sem nenhuma vista: `_DSAO_0031A` (#13), `_GSEN_0025A` (#33) |
| 6 | Precisam de gameplay manual | #13, #24, #25, #33, #35, #39 (+ confirmar #34, #36, #37 na rota real) · `CENAS_PENDENTES.md` |
| 7 | Defeito confirmado? | **Sim.** Nos dados emitidos dos dois discos (mapa exato + gabarito EN) e **no jogo, no Disco 2**: com o Record 54 no 1301 JP@184 de `_GSEN_0024A`, a V4 vai 188 → 288 e pula o ramo que a JP mostra (187 → 250 「俺は心を落ち着け…」). Disco 1: só nos dados |
| 8 | Afetados | Destino errado hoje: Disco 1 `BKIR_0107A`@217 opção 2 · Disco 2 `_GSEN_0024A`@184 opção 2 (+ contagem 5×6 em @90 opção 2, **sem efeito visível** no jogo). Potencialmente afetáveis (1301 de 2 opções): Disco 1, 28 blocos em 18 cenas; Disco 2, 23 blocos em 8 cenas (`DIAGNOSTICO_RECORDS.md` §2) |
| 9 | Correção proposta | Em `oreimo_script.build_obj`, remapear **todas** as n opções do 1301 (`range_fields`) + verificadores e testes R1–R4 nos dois discos (`PROPOSTA_CORRECAO_CONSTRUTOR.md`). Simulação: muda só `BKIR_0107A` e `_GSEN_0024A`; 0 índices inconsistentes. **Não aplicada** |
| 10 | Arquivos oficiais e protegidos intactos | **Sim** (§3) |

## 2. Problemas por tipo (a aprovação visual não prova que o construtor está correto)

| Tipo | Situação |
|---|---|
| Tradução | Nenhum problema nas 37 vistas |
| Renderização | Nenhum (3 capturas parciais por digitação foram refeitas e estão completas) |
| Associação linha↔bloco | Nenhum: #27 confirmada em V4@94 com as vizinhas certas. As 43 conferem com o mapa exato (43/43) |
| Fluxo de Record | Defeito do construtor (opção ≥2 do 1301 não remapeada), **reproduzido no jogo** fora das 43 |
| Limitação da inspeção | Só-OBJ: travamento (JIT) nas cenas T e em `_CKUR_0018B`, ausente na pasta inteira, logo artefato. Toda execução é jogo novo (sem Records nem variáveis de cenas anteriores). Nenhuma execução prova o caminho até a cena |

## 3. Conferências finais (2026-11-09, após todos os testes)

| Item | Resultado |
|---|---|
| ISO V4 `Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` | 1.499.793.408 bytes, SHA-256 30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5 (= Fase 6) |
| Entrega do Disco 1 | md5 53eab2987b900657fc51d702f92518aa (inalterada) |
| 26 arquivos de cena + 3 protegidos (consolidado, pendentes, reservadas) | 29/29 iguais ao `sha256_depois` de `INTEGRACAO_V4/HASHES.tsv` |
| ISOs temporárias | 49 geradas, 49 apagadas (`evidencias_execucao/registro_isos_temporarias.tsv`); nenhuma `Oreimo_D2_f7_*` em `build/iso_teste/`. As 13 ISOs que já existiam continuam lá, sem alteração |
| Construtor, ferramentas, `oreimo_script.py`, `construir.py` | Não alterados. Ferramentas novas só em `testes/inspecao_v4_f7/` (cópia adaptada, sem mudar originais) |
| SAVEDATA isolado | 12/12 iguais à linha de base **após restauração**: o jogo gravou o Disco 2 no cartão isolado durante `_DSAO_0031A` (lote 4); o estado alterado foi guardado em `build/checkpoints/SAVEDATA_alterado_lote4_DSAO0031A_20261109_0236/` e o backup pré-Fase 7 foi restaurado (`RELATORIO_TESTES_VISUAIS.md` §5). Config pessoal do PPSSPP: não usada (lançador isolado, rc=0 em todas) |

## 4. Correção de registro da Fase 6 (sem apagar o histórico)

O alinhador heurístico da Fase 6 (`BUILD_TESTE_V4/fase6_evidencias/scripts/analise_offset.py`, `analisar()`) confunde
narração com msg_id FFFF com caixa de continuação. Ele divergiu do mapa exato em `_GSEN_0004A`, `0008A`, `0016A`, `0018A` e
`0024A` (continuações reais de `_GSEN_0024A`: V4@151 e @255). A Fase 7 refez a checagem com o mapa exato
(`evidencias_records/scripts/mapa_exato.py`: `build_scene` em memória, aceito só se o OBJ for byte a byte o da ISO). As 43
continuam 43/43, e a conclusão da #27 (V4@94) se mantém. Os documentos da Fase 6 não foram reescritos; esta nota é o registro.

## 5. Entregáveis (`TESTES_INSPECAO_V4/`)

* `RELATORIO_TESTES_VISUAIS.md`: meios, resultado, problemas por tipo, incidente do save.
* `RESULTADOS_43_ENTRADAS.tsv`: status visual e de navegação **separados**, meio (só-OBJ × pasta inteira), execução, captura.
* `CENAS_PENDENTES.md`: instruções manuais (6 entradas + testes do defeito nos dois discos).
* `DIAGNOSTICO_RECORDS.md`: rotina, causa, casos, comprovado × hipótese, reprodução no jogo (§5).
* `PROPOSTA_CORRECAO_CONSTRUTOR.md`: diff proposto, decisão da contagem, testes R1–R4, efeito por disco.
* `capturas/<CENA>/`: captura decisiva de cada entrada (`nNN_V4bBBB_{obj|pasta}_…png`) + folhas de contato das execuções usadas.
* `evidencias_records/`: TSVs, varreduras, gabarito EN, simulação, `jogo_GSEN_0024A/` (trilhas V4/JP e capturas).
* `evidencias_execucao/`: registro das ISOs temporárias, logs e planos dos lotes, relatórios por execução, conferências
  "TEXTO IDÊNTICO À V4", erros do emulador por execução, roteiros usados, `savedata_antes.sha`.
* `scripts/montar_resultados.py`: gera o TSV e copia as capturas.

## 6. Decisões que aguardam o Mike

1. Aplicar a correção do construtor (opção A recomendada, ou B) e com que testes de aceitação.
2. Gerar nova ISO de teste do Disco 2 com a correção (só `_GSEN_0024A` muda).
3. Disco 1: testar `BKIR_0107A` no jogo (`CENAS_PENDENTES.md` §4) e decidir se a entrega deve ser refeita.
4. Teste manual das 6 entradas pendentes.
