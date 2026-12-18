# Plano da ISO de teste descartável do D2 pós-A6 (item 5) — EXECUTADO em 07/12 (tarde), com autorização: ver `ISO_EXP_D2_07DEZ/LEIA-ME.md`

Pedido do Mike (06/12): planejar uma ISO de teste do D2 com a A6, as falas do tipo 104, as correções gráficas aprovadas e as Dicas
(depois da aprovação delas). "Ainda não execute o build." Este documento é só o plano; nenhuma ISO foi gerada.

## 1. O que a ISO conteria

| componente | origem | estado |
|---|---|---|
| texto das cenas (A6 + tudo o que já estava) | `traducao/disco2/cenas/*.txt` oficiais | importado em 06/12; OBJ em memória = F14 (269/269) |
| 18 falas do tipo 104 | idem, `_AKYO_0000A` | ST rev1; revisão do Mike pendente; validadas só em memória |
| envpsp (interface, Dicas, termos) | `traducao/disco2/sistema/envpsp.tsv` | = F14; **Dicas da proposta E4 só se o Mike aprovar** (então `revisao_E4/envpsp_D2_PROPOSTA.tsv` substitui o oficial, com backup) |
| Álbum | `traducao/disco2/sistema/album.tsv` | 58/71 (= F14) |
| recursos gráficos aprovados | manifesto `MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv` pela A3 (`--hud`) | 232 linhas entram, 5 fora (ORN120/ORN126 pendentes) — igual à ISO 22NOV_ap |
| ORN149 A27m4 | dentro do 22NOV_ap | preservada, sem intervenção |
| candidatas da etapa D (os_icon CAND3, P05/P10, P11, P08) | **não entram** | sem aprovação |

## 2. Procedimento proposto (cada passo só com a autorização específica)

1. Verificações prévias (só leitura): sha256 de `traducao/disco2/cenas`, `envpsp.tsv`, `album.tsv` contra `SHA256_DEPOIS_A6.txt` e
   o resultado do E2b; manifesto 293772fa…; md5 da entrega D1 (53eab298…); espaço livre (§3).
2. Build oficial, sem tocar em `build/saida` (que é do D1) nem em `entrega/`:
   ```
   python3 ferramentas/construir.py --disco 2 --base-jp --dir-saida build/saida_d2_posA6 \
       --saida build/iso_teste/Oreimo_D2_posA6_base.iso
   ```
   É o mesmo comando das Fases 10–14, agora com as ferramentas oficiais corrigidas para o tipo 104.
3. Sobreposição dos gráficos aprovados (A3 sem alteração, `PADRAO = "22NOV_ap"`):
   ```
   build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py --disco 2 --hud \
       --iso-base build/iso_teste/Oreimo_D2_posA6_base.iso --aplicar \
       --saida build/iso_teste/Oreimo_D2_teste_posA6_22NOV_ap.iso \
       --relatorio traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes/<data>_D2_ISO_teste_posA6_22NOV_ap
   ```
4. Validação (script novo, só leitura), entrada a entrada contra a ISO 22NOV_ap (md5 0bd94f1d…), que é F14 + A3:
   * OBJ das 269 cenas: só `_AKYO_0000A` pode diferir, e só nos 18 blocos do tipo 104 (comparação do conteúdo descompactado,
     porque o gzip pode mudar bytes sem mudar o conteúdo);
   * envpsp.dat: idêntico (ou, com as Dicas aprovadas, só os tokens da proposta);
   * texturas, áudio, EBOOT, PARAM.SFO, first.dat: idênticos à 22NOV_ap; relatório da A3 = 237/232/5/371/4;
   * `IF/scripts/verificar_recursos_finais_D2_04dez.py` com as refs do D2.
5. Teste no PPSSPP isolado (um por vez): `_AKYO_0000A` nos ramos do tipo 104 (checkpoints e roteiro das sessões s17/s18),
   Lista O.R.E. › Dicas (se aprovadas), e o roteiro do ORN149 (`PROCEDIMENTO_PPSSPP_ORN149.md` §2). O aspecto final só o Mike avalia.
6. Documentação imediata (checkpoint, STATUS, INDICE, REPASSE) e, com o resultado do Mike, manifesto 22NOV_aq se houver mudança.

## 3. Espaço necessário (GiB = 2^30 bytes; medido na auditoria de armazenamento de 06–07/12)

| item | tamanho |
|---|---|
| ISO base do `construir.py` (cópia da ISO JP + RES.DAT novo realocado no fim) | ≈ 1,40 GiB (F14: 1.499.793.408 bytes) |
| ISO final da A3 (RES.DAT cresce com as texturas) | ≈ 1,59 GiB (22NOV_ap: 1.705.205.760 bytes) |
| `--dir-saida` (RES.DAT, first.dat, envpsp.dat, relatório) | ≈ 0,19 GiB |
| pasta de recuperação da A3 | ≈ 0,01 GiB |
| relatórios, validação, capturas do PPSSPP | 0,05–0,35 GiB (uma gravação AVI do PPSSPP chega a 0,1–0,35 GiB) |
| **pico** (com a ISO base ainda presente) | **≈ 3,2–3,5 GiB** |
| margem recomendada (sistema, logs, PPSSPP) | ≥ 1,5 GiB |
| **total recomendado** | **≈ 5 GiB livres** |

**Atualização 07/12, 01h:** camadas 1 e 2 executadas com autorização; livre **20,95 GiB** — o espaço deixou de ser limitante (opções (a)/(b) abaixo ficam como histórico).

Espaço livre medido (antes): **4,40 GiB** (4.721.848.320 bytes, 07/12 00h). O build cabe, mas sem a margem recomendada. Opções, todas
dependentes de autorização:
(a) executar antes as camadas 1 e 2 do plano de espaço (`ESPACO_06DEZ/PLANO_OTIMIZACAO_ESPACO.md`): 18,2 GiB, sem perder conteúdo único;
(b) apagar a ISO base assim que a A3 e a validação terminarem (o passo 2 a reproduz).
A ISO 22NOV_ap continua necessária enquanto o teste do ORN149 nela não for feito. A exceção é o Mike decidir testar o ORN149 na ISO nova,
que tem o mesmo manifesto. A entrega do D1 não é tocada em nenhum passo.

## 4. Dependências antes de executar

* autorização específica do Mike para o build (passos 2–3);
* decisão sobre as Dicas (E4): com ou sem a proposta;
* espaço (§3): RESOLVIDO em 07/12 (20,95 GiB livres);
* nenhuma outra mudança nos arquivos oficiais entre a verificação do passo 1 e o build.

## 5. Pacote único de candidatas para a mesma ISO de teste (07/12; nada aplicado)
Pedido do Mike (07/12): concentrar as alterações aprovadas numa única construção de teste, sem várias ISOs quase iguais. Cada linha
entra **só se o Mike aprovar**. Sem aprovação, a ISO fica com o conteúdo do §1. Tudo o que é gráfico entra por um manifesto novo
(22NOV_aq) pela A3, sem tocar no 22NOV_ap. O texto entra pelos arquivos oficiais, com backup.

| decisão | conteúdo | arquivos prontos | evidência até agora | o que conferir no jogo |
|---|---|---|---|---|
| D-E5a | P10: os_icon com sangramento (B) | `E5_TRANSPARENCIAS_07DEZ/candidatas/D2__image_main__os_icon.gim__CANDIDATA_B.png`, ou a CAND3 escolhida já corrigida em `E5_…/lettering_CAND3_com_correcao/` | defeito visto no jogo (s16); correção só simulada | USOU!! na janela 946 (parede clara), OpenGL 2× |
| D-L1…L4 | lettering ESCOLHER/USAR? (CAND3 N1/N2/N4) | `P03_P02_lettering_os_icon/candidatas_v21_06dez/` (+ versões corrigidas acima) | folhas | ESCOLHER/USAR? na aplicação do Record |
| D-E5b | P05: NOVO com transparentes vermelhos (A), linha nova só do D2 | `E5_…/candidatas/D2__image_main__sg_new.gim__CANDIDATA_A.png` (= candidata da etapa D, md5 4e5875c8) | compatível no jogo (s13); correção só simulada | NOVO na Lista O.R.E., OpenGL 2× |
| D-E5c | franjas simuladas (AG16): 46 cut-ins "Pegou!" (lote de 30/11, transparentes 71,112,76), bd_pmenu (B), CUT_PCUT03 (B), ORN100/101 (A), ORN146 (B), et_icon/et_icon2 (A) — lista em `E5_…/ACOES_E5.tsv` (D2, CORRIGIR) | `E5_…/candidatas/` | só simulação; nenhum pixel visível muda. Sugestão: aprovar o lote inteiro ou conferir antes uma amostra no jogo (CUT_ORN113, 126, 147; bd_pmenu; et_icon) | minijogo, Extras, cut-in "Pegou!" de vários Records, fim da Conversa a Dois |
| D-E5d | ORN118 LOVE (A), contra a escolha "EN original, sem alteração" | `E5_…/candidatas/` | simulação; parte do resíduo vem da arte do EN | Record LOVE |
| D-P11 | sg_auto_skip v2 (indicadores de modo, base +1/−1/+1) | `P11_modo_pular/sg_auto_skip_CANDIDATA_P11_v2_texto_dy+1-1+1.png` (sem franja: conferido no E5) | medida | modo Auto/Pular, OpenGL 2× e software 1× |
| D-P08 | faixa do Histórico do D2 no padrão do D1 | `P08_faixa_historico/PROPOSTA_P08_envpsp_D2.tsv` | captura | Histórico, "Trocar exibição" |
| D-AG06 | Dicas: 13 mudanças de redação + 1 quebra manual | `AG06_dicas_sobre_icone/revisao_E4/envpsp_D2_PROPOSTA.tsv` | simulação com a PGF calibrada | Dicas citadas na tabela do E4 |
| D-DEP | 2 linhas de depuração do `_AASTARTPOINT` | `CONFERENCIA_TEXTUAL_06DEZ/` | — | não exibidas no jogo normal |
| (já oficial) | A6 + 18 falas do tipo 104 | arquivos de cena oficiais | em memória | ramo do tipo 104 (`_AKYO_0000A`), percurso s17/s18 |

**Não entram nesta ISO:**
- E6 C (sg_start com remap de paleta): a ordem dos índices não sobrevive à A3. Antes, só um experimento na RAM
  (`P01_P06_borda_inferior/E6_07dez/LEIA-ME.md`).
- Sim/Não do EBOOT (P04/E3): é mudança no executável, decisão à parte.
- ORN120 e ORN126: continuam fora até a formalização.
- D1: nada. A entrega fica intocada, e as candidatas do D1 vão para o plano do E13.

**Ordem sugerida, depois das escolhas:** montar o 22NOV_aq (22NOV_ap + as linhas aprovadas) → testes da A3 (32/32 + 5 regressões) →
build do §2 → validação E1–E6 contra a 22NOV_ap (só mudam os recursos escolhidos) → PPSSPP em software 1× e OpenGL 2× pelo roteiro
da coluna "o que conferir no jogo".
