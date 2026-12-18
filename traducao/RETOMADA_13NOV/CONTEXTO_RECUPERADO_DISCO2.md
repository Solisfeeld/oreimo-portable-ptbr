# Disco 2 — contexto recuperado dos arquivos (13/11/2026)

Escrito para: você (Mike) e qualquer sessão futura que precise retomar o Disco 2 sem o histórico das conversas.
Tudo aqui foi reconstruído **lendo os arquivos do projeto**. Onde digo "confirmado nesta sessão", recalculei o hash ou
reexecutei a verificação; onde digo "documentado", só li o relatório da fase e não repeti o teste.

Base de tudo: `traducao/disco2/auditoria_pre_integracao/` (abaixo, `AP/`).

## 1. O que existe e onde

| Fase | Pasta | Relatório | O que fez |
|---|---|---|---|
| 07/11 | `AP/` (raiz), `execucao_07nov/` | `RELATORIO_GERAL.md`, `RELATORIO_PENDENCIAS_07NOV.md` | auditoria das 2.610 traduções externas; critério de escopo de leitura (§4 do RELATORIO_GERAL) |
| V4 | `INTEGRACAO_V4/`, `BUILD_TESTE_V4/`, `APROVACAO_EDITORIAL_V4/`, `REAVALIACAO_CRITICA_V4/`, `VALIDACAO_CLAUDE46_303/` | vários | 43 unidades integradas às cenas oficiais e ISO V4 |
| 7–8 | `TESTES_INSPECAO_V4/` (+ `FASE8_TESTES_CONTROLADOS/`) | `RELATORIO_FINAL_FASE7.md`, `RELATORIO_FASE8.md`, `DIAGNOSTICO_RECORDS.md` | descoberta do defeito dos Records; significado da contagem confirmado na ISO JP |
| 9 | `FASE9_PATCH_RECORD_EXPERIMENTAL/` | `RELATORIO_FINAL_FASE9.md` | patch experimental do construtor (`patch/oreimo_script_exp.py`, `records_1301.diff`) |
| 09/11 | `AUDITORIA_LINGUISTICA_09NOV/`, `RECUPERACAO_INTEGRIDADE_09NOV/`, `PATCH_RESTAURACAO_7_09NOV/`, `DECISOES_EDITORIAIS_09NOV/` | `5_RELATORIO.md`, `RELATORIO_INTEGRIDADE.md`, `RELATORIO_VALIDACAO.md`, `DECISOES_EDITORIAIS.md` | 7 traduções truncadas achadas e restauradas; cópia restaurada das 2.610 |
| 10 | `FASE10_TESTE_CONJUNTO/` | `RELATORIO_FINAL_FASE10.md` | patch dos Records + 7 restauradas + V4 numa ISO de teste |
| 10/11 | `DECISOES_CONSOLIDADAS_10NOV/` | `RELATORIO.md` | 56 decisões editoriais levantadas |
| 11 | `FASE11_ENSAIO_IMPORTACAO/` | `RELATORIO_FINAL_FASE11.md` | ensaio da importação das 2.567 restantes numa cópia; proposta de migração dos motivos |
| 12 | `FASE12_VALIDACAO_ISO_COMPLETA/` | `RELATORIO_FINAL_FASE12.md` | ISO completa de ensaio testada no PPSSPP (Records, réplicas, 20 falas longas) |
| 13 | `FASE13_REVISAO_EDITORIAL_AUTONOMA/` | `RELATORIO_FINAL.md` | 55/56 decisões, 1.628 unidades revisadas, 30 trocas, candidata editorial |
| 14 | `FASE14_RECURSOS_RESTANTES/` | `RELATORIO_FINAL.md` | balões, Álbum, títulos, imagens, Fluxograma na candidata de recursos |

Nenhuma pasta citada no seu pedido está faltando.

## 2. Descobertas técnicas reaproveitáveis

1. **Formato das cenas** (`FORMATOS.md`, `ferramentas/tradfile.py`): `@N` = índice do bloco no OBJ **japonês**; `PT:` só
   o texto; o construtor (`ferramentas/construir.py`, `build_scene`) quebra o PT em caixas de 3 linhas (480 u) e cria uma
   **caixa de continuação** (bloco 100 novo, `new_dialogue_block`) para cada caixa a mais, logo depois da fala.
2. **Remapeamento**: inserir blocos desloca índices. São remapeados: 702 (+6, salto), 1400 (+14/+18, janela de réplica)
   e 1301 (Record). A marca 0xFFFF do bloco de continuação **também existe em 403 blocos originais** do Disco 1, então
   alinhar JP × PT exige o nº de caixas de cada unidade (achado desta sessão ao escrever o verificador).
3. **Records (1301)**: u32 +6 = nº de opções; por opção k: +10+12k Record, +14+12k destino, +18+12k **contagem = nº de
   falas depois do 1301 em que o Record é aceito** (0 = não oferecida). Com o Record usado, o jogo mostra as falas da
   janela até a contagem e **só então** salta para o destino. Confirmado na ISO JP original (Fase 8, P1–P3, G1–G2).
   Os Records são concedidos por blocos **1300** (id em +10).
4. **Defeito do construtor oficial** (`ferramentas/oreimo_script.py`, ainda não corrigido): remapeia só a opção 1 e
   recalcula a contagem a partir do **destino**. Efeito: destino errado na 2ª opção e contagem errada quando há
   continuação dentro da janela ou logo depois do destino.
5. **Patch experimental** (Fase 9): remapeia todas as opções e reconta a contagem em falas (originais + continuações);
   preserva contagem 0, Records repetidos e janelas sobrepostas (as 5 exceções "soma" do Disco 1). Usado nas raízes
   isoladas das Fases 10–14 e na candidata do Disco 1. **Não aplicado ao construtor oficial.**
6. **Truncamento**: 7 traduções da V4 entraram na ISO sem o começo (o texto foi tirado de uma tabela com "…" de
   resumo). Restauradas na cópia (`PATCH_RESTAURACAO_7_09NOV/`); regra anti-truncamento usada desde então.
7. **ISO de inspeção de pasta inteira** (Disco 2): a cena testada vai no lugar do prólogo com a pasta toda; o jogo troca
   de cena sozinho (703), o que permite jogar cadeias reais e obter Records de verdade.
8. **Teste no PPSSPP**: perfil descartável por fase (`build/ppsspp_fNN`), SAVEDATA descartável restaurado antes de cada
   execução, trava `flock` (um teste por vez), oráculo do bloco em execução (Disco 2: 0x08B0B1E8; Disco 1: 0x08B0D1E8),
   medição métrica das caixas quando o conteúdo é reservado.
9. **Construção sobre a base JP** (`construir.py --base-jp`): nada da ISO inglesa entra; o que não tem PT fica em **japonês**.

## 3. Estado das traduções (confirmado nesta sessão, contando os arquivos)

| Conjunto | Cenas | Unidades | Com PT | Hash do conjunto (sha256 parcial, nomes+conteúdo) |
|---|---:|---:|---:|---|
| Cenas oficiais `traducao/disco2/cenas` | 269 | 18.986 | **16.419** (16.376 + 43 da V4) | `bbbdddc247e8412a` |
| Candidata editorial F13 = raiz F13 = raiz F14 | 269 | 18.986 | **18.986** | `6adfab7f356aaff7` (as três idênticas) |
| Raiz F11 (ensaio de importação) | 269 | 18.986 | 18.986 | `e40fff6296ddc7da` |

Tabelas (sha256 do arquivo, 16 primeiros dígitos):

| Arquivo | Linhas | sha256 |
|---|---:|---|
| `RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv` | 2.610 | `e993ec59e247bbe3` (= o registrado na Fase 11) |
| `FASE13…/CANDIDATA_EDITORIAL/CONSOLIDADO_CANDIDATO_2610.tsv` | 2.610 | `2cb09c360a0e34a9` |
| `FASE11…/IMPORTACAO_SEGURA_2567.tsv` | 2.567 | `86da9bd2c7d5ac03` |
| `RECUPERACAO_INTEGRIDADE_09NOV/TRUNCAMENTOS_CONFIRMADOS.tsv` | 7 | `94f136b790c0990b` |
| `INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv` | 43 | `ce598f5ccd060cbe` |
| `FASE13…/REVISAO_INDIVIDUAL.tsv` | 1.628 | `c2eb2b0ea1ee21f6` |
| `FASE13…/DECISOES_56_RESOLVIDAS.tsv` | 56 | `95eba8bd4bad45fa` |
| `FASE13…/ALTERACOES_EDITORIAIS.tsv` | 33 (30 trocas + 3 envpsp) | `ea0dd55478ec2692` |

Procedência das 2.567 importadas na candidata (coluna `origem_traducao`): 2.094 de outra instância do Claude, 281 do
Codex, 192 externas (pasta `AS 232 FALAS`). **Nenhuma tem aprovação humana registrada.**

Bate com os números históricos do seu pedido: 269 cenas; 2.610 consolidadas; 43 na V4; 7 restauradas; 1.628 revisadas
individualmente na Fase 13 (1.616 sem divergência, 7 correções, 5 notas); 982 sem revisão semântica (665 fora do escopo
pelo conteúdo, 260 reservadas, 43 da V4, 14 de 07/11).

## 4. ISOs do Disco 2 (hashes recalculados nesta sessão)

| ISO | sha256 | Confere com o relatório? |
|---|---|---|
| JP original Disco 2 | `fbb0d374ef58…` | — (base) |
| V4 protegida `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` | `30f39ef4b5c2…` | sim |
| F10 `build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso` | `d7de8c5346be…` | sim |
| F11 `build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso` | `89d5c7fe5e9a…` | sim |
| F13 `build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso` | `a25a8bbaa6b5…` | sim |
| **F14** `build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso` | **`d731d2ebc596…`** (1.499.793.408 bytes) | **sim, com a evidência**; o texto do relatório tem um erro de digitação |

**Achado:** `FASE14…/RELATORIO_FINAL.md` §6.1 cita "SHA-256 `a23657c5…a7e3`", mas a evidência da própria fase
(`evidencias/verificacao_iso_f14.json`) e o manifesto da auditoria do Disco 1 de 10/11 registram `d731d2eb…`, que é o
hash atual da ISO. O valor do relatório não aparece em nenhum outro arquivo. Conclusão: erro de transcrição no texto do
relatório; a ISO não mudou. Corrigir o relatório histórico não foi feito (ele é protegido); fica registrado aqui.

Outras ISOs do Disco 2 em `build/iso_teste/`: `TESTE_04`, `V4_TESTE`, `CANDIDATA_TESTE`, `D2_cand_insp_CKUR0018A`
(inspeção de 08/11, já registrada na Fase 14 como sobra). As quatro raízes F10/F11/F13/F14 têm **cada uma uma cópia
física de 1,4 GB da ISO JP do Disco 2** (inodes distintos, mesmo hash). Não apaguei nada; ver pendências de espaço.

## 5. Integridade

* Manifesto da Fase 14: 13.929/13.929 intactos em 10/11 (`FASE14…/hashes/conferencia.txt`).
* Manifesto da auditoria do Disco 1 de 10/11: 18.819 arquivos (inclui o da F14 e mais).
* Manifesto desta sessão: `RETOMADA_13NOV/hashes/antes.sha256` (gerado no início, antes de qualquer gravação) e
  `depois.sha256` + `conferencia.txt` no fim (ver `RELATORIO_FINAL_RETOMADA.md`).
* Motivos de reserva: `humana/pendentes.tsv` e `FASE11…/PROPOSTA_MIGRACAO/` presentes; nenhum `exportar` foi executado.

## 6. Documentado, não reexecutado nesta sessão

Testes no PPSSPP das Fases 8, 10, 12, 13 e 14; ensaio de importação; suíte de regressão das fases; validação métrica
das 20 falas e das linhas com escala. Os resultados estão nos relatórios e nas pastas `evidencias/`. Não havia motivo
para repetir: os hashes das ISOs e das tabelas batem com o que os relatórios declaram (salvo o erro de digitação acima).

## 7. Pendências abertas do Disco 2 (nenhuma resolvida nesta sessão)

* **Integração oficial**: nada das Fases 9–14 foi aplicado ao projeto oficial. Ordem proposta (F13 §9, F14 §9):
  migração dos 2.610 motivos → patch dos Records no construtor → patch das 7 falas → trocas editoriais → importação das
  2.567 → `sincronizar_envpsp` → álbum → balões/imagens → build e testes. Cada passo depende de autorização sua.
* **982 unidades sem revisão semântica** (665 + 260 + 43 + 14) e **nenhuma aprovação humana**.
* **G4**: 4 pares de variantes reservados + 1 novo (`_KIFK_0022A` @48 × @108).
* **`_KIFK_0022A` @98** (K12): não alcançada no jogo (ramo do Record 45, cadeia de ~15 cenas).
* **Ramos não alcançados**: `_GSEN_0013T` 702@145 (variável 12), `_GSEN_0009T` 702@216 (ramo indistinguível),
  #35 `_GSEN_0027E` @15 (variável 15), #13 e #39.
* **Padronizações globais** adiadas: reticências (G1), travessões (G2), "hihi" → "Fufu" (13 unidades), "pro maninho" (#31).
* **Recursos ainda em japonês** (`FASE14…/PERMANECE_EM_JAPONES.tsv`, 35 linhas): 9 balões, 13 títulos do Álbum,
  8 imagens/grupos (CG312A, CG226B, os01–07, bd_smenu, et_icon/et_icon2, bd_gbg/bd_sbg, CG301A/306A não exibidas),
  1 string do Fluxograma (`彼方のマンション。`), 4 metadados do envpsp.
* **Visuais a investigar na etapa de imagens**: "AKAGI SOFREU 100 DE DANO!" com o `100` desalinhado (causa não
  investigada); acento de "Álbum" parecendo inclinado (glifo da fonte, segundo a F14; não investigado); títulos do Álbum
  não vistos no jogo (save descartável sem CG liberada); 69 balões, 6 cartões e `fl_info2` só conferidos na ISO.
* **Leitura humana** das capturas de conteúdo reservado (20 falas com caixa nova, `_FAYA_0006G` @73, `_GSEN_0003A` @72).
* **Bloqueio conhecido**: rodar `humana_disco2.py exportar` no projeto real desfaria edições manuais em `pendentes.tsv`
  (STATUS 07/11). Não executar antes da migração.

## 8. O que levei para o Disco 1

O patch dos Records (já presente na candidata de 10/11), o significado da contagem, o bloco 1300 que concede Records,
o perfil descartável com SAVEDATA restaurado a cada execução, o roteiro de cadeia (`percorrer_f13.py`, adaptado ao
oráculo do Disco 1 e ao ícone verde 「ESCOLHA」 do Disco 1), a troca condicionada de texto, o critério de escopo de
leitura e o formato de registro por unidade.
