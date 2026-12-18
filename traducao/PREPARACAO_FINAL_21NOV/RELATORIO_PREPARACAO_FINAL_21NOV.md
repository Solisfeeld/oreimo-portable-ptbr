# Preparação final dos dois discos (21/11/2026)

Nesta etapa só houve backup, conferência e planejamento.
* **Nada integrado:** nenhuma tradução importada, nenhum patch A1–A10 executado.
* **Nenhuma ISO criada ou alterada.**
* **Nenhuma imagem aprovada alterada e nada apagado.**

Arquivos desta pasta:
* `IMAGENS_PENDENTES_21NOV.tsv`: lista definitiva das imagens pendentes, com índice das folhas comparativas.
* `PLANO_TESTES_21NOV.tsv`: plano de validação.
* Este relatório.

## 1. Backups (C-0)

`backups/C0_21nov/` (somente leitura, ≈1,1 GB):

| Pacote | Arquivos | Conferência de restauração |
|---|---|---|
| `traducao.tar.gz` (as duas traduções, `humana/` com os motivos das 2.610, registros, manifestos, aprovadas) | 18.962 | 0 falhas de sha256 |
| `ferramentas.tar.gz` | 319 | 0 |
| `testes_scripts.tar.gz` (scripts, roteiros e tabelas de teste; sem as capturas) | 2.177 | 0 |
| `documentos_raiz.tar.gz` (STATUS, FORMATOS, GLOSSARIO, CLAUDE.md) | 4 | 0 |
| `F14_candidata_texto.tar.gz` (raiz da F14: traducao, ferramentas, testes) | 4.097 | 0 |
| `D1_candidata_retomada_texto.tar.gz` (raiz da candidata D1 de 13/11) | 2.961 | 0 |

Também foi feito:
* **Hashes:** `PACOTES.sha256` foi conferido e está OK.
* **ISOs:** `ISOS.sha256` traz o sha256 de 33 ISOs. Elas não foram copiadas (são 1,4 GB cada) e todas continuam no lugar. Conferem:
  * entrega D1 `7cfecbde…`;
  * F14 `d731d2eb…`;
  * candidata D1 `af328a36…` (md5 9158d9c2…).
* **Verificador completo** (`verificar_pre_integracao.py --completo`):
  * imagens 506, textos, motivos 2.610/2.610, entrega D1 e os 21.740 protegidos estão OK;
  * as únicas divergências são 5 ferramentas que mudaram com autorização depois de 13/11:
    * `fluxograma.py`, `humana_disco2.py`, `oreimo_script.py` e `verificar_recursos_finais.py` são **idênticas aos hashes de 17/11** (`CORRECOES_MECANISMOS_17NOV/HASHES_ARQUIVOS_DEPOIS.txt`);
    * `construir.py` mudou em 18/11 (`--first-png`/`--raiz-iso`, desligadas por padrão).
* **Nova linha de base:** os hashes atuais das ferramentas ficam em `backups/C0_21nov/ferramentas.arquivos.sha256`.

## 2. Manifesto atualizado das CG301A–CG311A

* **Novo manifesto:** `IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_21NOV.tsv`, com 546 linhas, somente leitura.
* **Mudanças em relação ao de 18/11:**
  * 9 linhas trocadas (CG302A–CG305A e CG307A–CG311A, que apontavam para as candidatas antigas da Fase 14);
  * 2 linhas acrescentadas (CG301A e CG306A, marcadas "sem referência de exibição");
  * nenhuma outra linha mudou (conferido).
* **Histórico:** o de 18/11 ficou intacto, com cópia protegida em `candidatas/_HISTORICO_CG30x/`.
* **Conferência individual:** `VALIDACAO_CG30x_MANIFESTO_21NOV.tsv`, com 11/11 OK em todos os itens:
  * caminho do original JP e entrada no RES.DAT, uma por arquivo (`image_event/CG3xxA.gim`, sem cópias por cena);
  * PT aprovada e somente leitura, com md5 e sha256;
  * formato GIM 5 (P8) igual ao do JP;
  * 512×272, até 256 cores e alfa idêntico ao JP;
  * ciclo PNG → GIM → PNG com 0 px de diferença.
* Script: `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/manifesto_cg30x_21nov.py`. As onze imagens não foram tocadas.

## 3. As oito decisões técnicas

**Correção importante ao relatório de 17/11:** três das decisões **já foram executadas em 17/11** (depois daquele relatório), dentro da sua autorização para corrigir os mecanismos (`CORRECOES_MECANISMOS_17NOV/RELATORIO.md`):
* **A2:** patch dos Records;
* **A5:** arquivo de motivos;
* **A8:** o `fluxograma.py` já lê o arquivo extra.

Restam de fato **A1, A3, A6, A7 e A10**, além de um detalhe da A8.

### A1 — as 11 correções de texto do Disco 1
1. **Problema:** a entrega de 01/11 tem 7 erros de sentido e 4 "Initial start" no lugar de "Novo jogo" (`RETOMADA_13NOV/CORRECOES_DISCO1.tsv`, com os 4 Records junto). Os 7 erros de sentido são:
   * "Tem." → "Não." (inverte o sentido);
   * "pra se masturbar" para 自己満;
   * "esquisita" → "sinistra";
   * "que tal?" → "onde já se viu?";
   * "o casalzinho" → "olha só vocês dois";
   * "desejo oculto" → "verdade íntima";
   * passiva de AKYO_0145A @750.
2. **Estado:** corrigidas só na candidata de 13/11 (`D1_candidata_retomada.iso`, md5 9158d9c2…). O oficial e a entrega não mudaram.
3. **Opções:** (1) todas; (2) só parte; (3) nenhuma.
4. **Recomendação:** (1).
5. **Arquivos modificados:** 11 arquivos de `traducao/disco1/cenas/`, só as linhas `PT:` das unidades listadas, copiadas da raiz da candidata.
6. **Riscos:**
   * (1) mínimo, porque o build tem de sair byte a byte igual à candidata;
   * (2) exige novo build e novo teste das cenas;
   * (3) o D1 v2 manteria os erros.
7. **Reversível:** sim (backup C-0 e hash por arquivo).
8. **Teste anterior:** sim.
   * A candidata de 13/11 foi construída com 0 divergências de estrutura.
   * No PPSSPP, o Record 53 foi validado e 3 correções foram vistas; outras 4 estão em ramos não alcançados.
9. **Obrigatória:** não para o D2; sim para um D1 v2 com as correções.

### A2 — patch dos Records (bloco 1301)
1. **Problema:** só a 1ª opção da janela de Record era remapeada. As demais apontavam para blocos errados quando o construtor inseria caixas de continuação (D1: BKIR_0107A, CKUR_0178A, EMAN_0015A, EMAN_0041A; D2: vários).
2. **Estado:** **já aplicada no oficial em 17/11** (com autorização).
   * `ferramentas/oreimo_script.py` tem o mesmo código da candidata (só o comentário inicial difere).
   * `verificar_recursos_finais.py` C1 confere todas as opções.
   * Versão anterior guardada em `CORRECOES_MECANISMOS_17NOV/versoes_anteriores/`.
3. **Opções:** manter (nada a decidir).
4. **Recomendação:** manter.
5. **Arquivos modificados:** nenhum a mais. Quando a A1 entrar, a linha de base M1 do verificador muda.
6. **Riscos:** as falhas preexistentes `teste_humana_disco2` 27/29 e `teste_auditoria_d2` (3) estão documentadas desde a F10 e não vêm do patch.
7. **Reversível:** sim.
8. **Teste anterior:** roundtrip 35/35 e quebra 73.916/73.916. C1 está OK na candidata D1. O patch está presente nas ISOs F10–F14.
9. **Obrigatória:** sim nos dois discos, e já está feita.

### A3 — mecanismo de integração das imagens e dos patches binários
1. **Problema:** o construtor só lê as imagens que ele mesmo gera. As escolhidas do manifesto (546 linhas), o `envpsp.dat` do HUD e a `FONTE.PGF` precisam entrar por outro caminho.
2. **Estado:** existe parte do mecanismo.
   * `construir.py --first-png` (texturas dentro do `first.dat`, ex. tt_cesa) e `--raiz-iso` (ICON0/PIC1) existem desde 18/11 e estão desligados por padrão; `teste_first_raiz` dá 36/36.
   * Falta a ferramenta de sobreposição do RES.DAT.
3. **Opções:**
   * (1) **ferramenta nova e versionada** de sobreposição pós-build: lê o manifesto e codifica cada imagem no formato JP da entrada; generaliza `iso_teste_texturas.py` e `iso_teste_envpsp.py`;
   * (2) mudar o `construir.py` para ler o manifesto.
4. **Recomendação:** (1).
5. **Arquivos modificados:**
   * (1) só arquivos novos, um script em `ferramentas/` e o teste dele;
   * (2) `construir.py`.
6. **Riscos:**
   * (1) mais um passo no build (mitigado por hash entrada a entrada e por recusar gravar fora de `build/iso_teste/`);
   * (2) mexe no construtor do D1 entregue e exige provar de novo a reprodutibilidade.
7. **Reversível:** sim.
8. **Teste anterior:** sim.
   * Ensaio de 17/11: 505/505 texturas codificadas com 0 px de diferença.
   * `iso_teste_texturas.py` já foi usado nas ISOs de teste gráficas (`build/grafica/T_img_d1_lote1`, `T_img_d2_lote1`).
9. **Obrigatória:** sim. Sem isso, nenhuma imagem aprovada entra nas ISOs.
10. **Atualização (21/11, autorizada):** a ferramenta foi feita **isolada**, em `ferramenta_a3/sobrepor_manifesto.py`, com o `LEIA-ME.md` e os testes.
    * Testes: `testes_a3.py` dá 15/15 (9 negativos de linha de comando, 4 com manifesto alterado e 2 positivos).
    * Modo padrão: simulação.
    * Nenhuma ISO foi gravada, a ferramenta **não foi aplicada** e o construtor não mudou.
    * **D2 sobre a F14: OK.** Entram 179 linhas aprovadas, 181 chaves, 308 entradas do RES.DAT, mais o first.dat (seekmap) e o HUD.
    * **D1 sobre a entrega: para só no ICON0**, porque o destino está divergente. Entram 325 linhas, 327 chaves e 677 entradas.
    * Com os pendentes incluídos (só conferência técnica), todos passam, exceto o **PIC1**, que tem destino duplo.
    * A ferramenta expôs 5 decisões técnicas, acrescentadas a `IMAGENS_PENDENTES_21NOV.tsv` (detalhes no LEIA-ME).

### A5 — proteção dos motivos das 2.610 reservas
1. **Problema:** comandos do `humana_disco2.py` apagavam os motivos das reservas.
2. **Estado:** **já aplicada em 17/11** (estratégia B).
   * `traducao/disco2/humana/motivos_reservas_2610.tsv` (sha256 51cd63de…, igual ao preparado) está instalado.
   * A ferramenta lê esse arquivo com uma guarda de integridade (aborta se um motivo mudar ou sumir).
   * O `reservadas.tsv` está intacto.
3. **Opções:** nada a decidir.
4. **Recomendação:** manter.
5. **Arquivos modificados:** nenhum a mais.
6. **Riscos:** nenhum novo.
7. **Reversível:** sim.
8. **Teste anterior:** T1–T7 de 17/11 e o verificador desta etapa (motivos 2.610/2.610).
9. **Obrigatória:** sim, e já está feita.

### A6 — importação das traduções externas do Disco 2 (atenção especial)

**O que são as 2.567.**
* **Origem:** são **exatamente** as unidades que reservei por critério de conteúdo e não traduzi:
  * romance ou intimidade com personagem menor de idade, inclusive colegas do ensino médio;
  * romance entre familiares;
  * conteúdo sugestivo com menores.

  Conferido chave a chave: as 2.567 estão todas em `reservadas.tsv`. As outras 43 reservas já estão no oficial (entraram na V4).
* **Quem traduziu:** todas foram traduzidas fora deste fluxo, por IA.
  * 2.094 por outra instância do Claude;
  * 281 pelo Codex;
  * 192 externas (pasta `AS 232 FALAS`, notebook do Kaggle e planilha "REVISADA", de autoria e método não documentados).
* **Aprovação:** **nenhuma tem aprovação humana registrada.**
* **Tipos:** 1.894 falas, 641 narrações e 32 títulos, em 138 cenas.
* **Situação:** todas estão traduzidas e incluídas na candidata F14.

**Estado de revisão das 2.567** (`FASE11…/IMPORTACAO_SEGURA_2567.tsv` + `FASE13…/REVISAO_INDIVIDUAL.tsv`):

| Grupo | Unidades | O que significa |
|---|---|---|
| Revisadas individualmente JP×PT na F13 (pelo Claude) | **1.628** | 1.616 sem divergência, 7 corrigidas, 5 com nota |
| Sem revisão semântica: conteúdo sugestivo com menor | **665** | só verificação objetiva: códigos, tamanho, truncamento, locutor |
| Reservadas para revisão humana especializada | **260** | nenhuma revisão; precisam de revisor humano |
| Com correção aguardando sua decisão (07/11) | **14** | revisão documentada; a decisão de 07/11 ficou pendente |
| **Total** | **2.567** | |

Com as 43 da V4 (também sem revisão semântica), dá o total de "982 sem revisão semântica" (665 + 260 + 43 + 14).

**Mecanismo.**
* **Comando:** `humana_disco2.py importar`, que grava só unidades com o PT vazio, nunca usa `--sobrescrever`, recusa JP alterado, códigos faltando e trechos truncados, e confere motivos e chaves antes e depois.
* **Marcação:** o importador só aceita linhas `APROVADA`, então cada linha recebe a marcação "importação autorizada — **não é revisão editorial**", mantendo identificados os grupos acima.
* **Arquivos modificados:** as linhas `PT:` de 2.567 unidades em 138 arquivos de `traducao/disco2/cenas/`, mais o registro da importação.
* **Reversível:** sim (backup C-0 e hash por cena).
* **Teste anterior:** sim.
  * Ensaio da F11: 2.567/2.567 sem erro.
  * T5 de 17/11 sobre as cenas oficiais: 0 erros. 2.555 ficam iguais à F14; as 12 restantes são as trocas editoriais da F13, aplicadas no passo seguinte.
  * A ISO F14, que contém tudo, foi construída e testada no PPSSPP (F13/F14).

**Opções.**
* **(a) Importar as 2.567:** o D2 fica completo, 18.986/18.986, igual à F14.
  * Risco: 939 falas entram sem revisão humana (665 + 260 + 14), embora identificadas.
* **(b) Importar só as 1.628 revisadas** (+ as 3 de revisão documentada entre elas): 939 falas ficam em **japonês** no jogo, espalhadas pelas rotas.
  * Risco: experiência quebrada nas cenas românticas.
* **(c) Importar as 1.628 e as 665, sem as 260 e as 14:** 274 falas ficam em japonês até haver revisão humana e uma decisão sua.
* **(d) Não importar:** 2.567 falas em japonês e entrega incompleta.

**Recomendação.** Tecnicamente, (a) é a única que produz o disco completo, e o mecanismo está provado. Porém, pelo critério de conteúdo que adotei, **não faço revisão semântica dessas falas**. Por isso a escolha entre (a), (b) e (c) é uma decisão editorial sua: aceitar ou não publicar as traduções de IA dessas cenas sem revisão humana. A opção (c) é o meio-termo: só as 260 que a própria auditoria marcou para revisão especializada (e as 14 pendentes) ficam de fora.

**Obrigatória:** sim, uma das opções precisa ser escolhida para haver entrega do D2. Só (a) entrega o disco 100 % em PT.

### A7 — `_FAYA_0014A @32` (JP 「わたしは、真面目なんですから……」)
1. **Problema:** em 07/11 registrou-se dúvida de sentido entre caráter (真面目 = séria/direita) e atitude.
2. **Estado:** a F14 tem "Eu sou uma garota séria......". A unidade faz parte das 2.567, então só entra pela A6.
3. **Opções:** (1) "Eu sou uma garota séria......"; (2) "Eu estou levando isto a sério......".
4. **Recomendação:** (1), a registrada em 17/11.
5. **Arquivos modificados:** uma linha `PT:` em `_FAYA_0014A.txt`, via importação.
6. **Riscos:** nenhum técnico.
7. **Reversível:** sim.
8. **Teste anterior:** está na F14.
9. **Obrigatória:** só se a unidade for importada.

### A8 — Fluxograma do Disco 2 (nó 「彼方のマンション。」)
1. **Problema:** o rótulo do nó não existe em cena nem no envpsp, por isso ficava em JP.
2. **Estado:** **o `fluxograma.py` oficial já lê `traducao/disco2/sistema/fluxograma_extra.tsv` desde 17/11.** Falta só colocar esse arquivo, que já está pronto: 1 linha, "O apartamento da Kanata.", em `RETOMADA_TRADUCAO_17NOV/lote01_fluxograma_d2/`.
3. **Opções:**
   * (1) copiar o arquivo para `traducao/disco2/sistema/`;
   * (2) sobrepor o `map_lote01.dat` pela ferramenta da A3.
4. **Recomendação:** (1), porque não depende da A3.
5. **Arquivos modificados:** 1 arquivo novo.
6. **Riscos:** nenhum.
7. **Reversível:** sim (basta remover o arquivo).
8. **Teste anterior:** sim. Com o arquivo, o `map.dat` gerado é igual ao `map_lote01.dat` (md5 6353fa57…); sem ele, é igual ao da F14 byte a byte.
9. **Obrigatória:** para o Fluxograma 100 % em PT (sem ela, fica 1 nó em JP).

### A10 — confirmar as 9 candidatas provisórias
1. **Problema:** 9 recursos feitos pelas suas orientações de 15/11 não têm escolha explícita registrada:
   * letreiros de missão do D2 na v5 (4);
   * letreiros de missão do D1 na v1 (4);
   * acento do Á deslocado 2 px.
2. **Estado:** estão no manifesto, com as alternativas guardadas:
   * D2: v3, v4 e v2;
   * D1: o PT da entrega;
   * Á: deslocamento de 3 px.
3. **Opções:** confirmar, ou apontar a alternativa de algum.
4. **Recomendação:** confirmar.
5. **Arquivos modificados:** nenhum (só o estado no manifesto).
6. **Riscos:** nenhum técnico.
7. **Reversível:** sim.
8. **Teste anterior:** o Á foi visto no jogo. D2 mstart e mlost (v5) foram vistos; mclear e mcomp não foram alcançados. O D1 não é testável pelos roteiros.
9. **Obrigatória:** sim, para esses 9 entrarem como estão.

## 4. Imagens pendentes (lista definitiva)

`IMAGENS_PENDENTES_21NOV.tsv`: **19 itens (40 arquivos)**. Para cada um traz JP, EN, PT, problema, correções feitas, decisão que falta, tipo, se aparece no jogo e as folhas comparativas existentes.

Conferi a aprovação de cada item nos registros (`DECISOES_IMAGENS.tsv` e o manifesto) e **tirei os já aprovados**:
* ICON0 do D1 e os Records 102, 103, 120 e 149 (ícone 128);
* fl_info2 (o texto);
* CG312A, "Pegou!" e LOVE;
* as 11 CG30x.

| Tipo | Itens |
|---|---|
| Só aprovação visual | ORN123, ORN124, ORN146, ORN155 (ícone + pequeno + cut-in); ORN120 pequeno; CG201C; KIFK_0028TD; fl_info2 (correção do halo); tt_cesa (troca "equipe" de 20/11); PIC1 |
| Decisão + aprovação | ORN126 (recuo); bd_thelp01 D1/D2 (PT atual × versão corrigida de 20/11) |
| Só formalizar | et_bg D1 e et_bg2 D2 (aprovados visualmente em 20/11, falta a aprovação final); pequenos de 102/103/149 (provavelmente já cobertos pela aprovação de 18/11) |
| A10 | letreiros de missão D1/D2 e glifo Á |

**Acréscimos de 21/11 (depois da folha de formalização e da A3):** 5 linhas novas no TSV, que agora tem 24 linhas.
* D2 et_bg, a versão de 17/11 com o lettering EN.
* CUT_ORN102, 103, 120 e 149: o texto do manifesto diz "derivado".
* bd_thelp01: está sem linha no manifesto.
* ICON0: o destino do manifesto está divergente.
* PIC1: o arquivo existe em dois lugares na ISO.

**Nenhum** precisa de reconstrução. Todos têm candidata pronta e, exceto KIFK_0028TD (que só tem JP/EN/PT soltos e a folha de avaliação geral), todos têm folha comparativa.

## 5. Disco 1 v2 (planejamento; sem build)

* **Base:** o projeto oficial, que já tem o patch dos Records, mais:
  * as correções da A1;
  * as imagens do D1 aprovadas no manifesto de 21/11, entre elas os 63 cut-ins "Pegou!" final, os balões, carimbos e minijogo escolhidos, o ICON0 aprovado, e o et_bg, tt_cesa, PIC1, bd_thelp01, os letreiros e o Á conforme as decisões acima;
  * o `envpsp.dat` do HUD e a `FONTE.PGF`.
* **Build:** em `build/iso_teste/`. Com as 11 correções aceitas, o texto tem de reproduzir a candidata de 13/11 byte a byte.
* **Entrega (A4):** com **nome próprio**, por exemplo `entrega/Oreimo_Disco1_PTBR_v2.iso`. Terá sha256, `DIFERENCAS_D1_v2.md` (lista de cada unidade e textura que difere da v1) e uma linha no STATUS.
* **ISO de 01/11:** `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298…) continua intacta e somente leitura. O construtor já recusa gravar em `entrega/`.

## 6. Disco 2 — unidades (contadas hoje nos arquivos de cena)

| | Unidades |
|---|---|
| Total no JP | 18.986 |
| Com PT na candidata F14 | 18.986 |
| Com PT no projeto oficial | **16.419** = 16.376 traduzidas e revisadas pelo Claude (estado técnico rev1, "revisada e integrada"; **não** é aprovação sua) + 43 externas (V4) |
| Traduzidas mas **não integradas** (as 2.567 da A6) | **2.567** em 138 cenas (1.894 falas, 641 narrações, 32 títulos) |
| PT diferente entre F14 e oficial | 24 (7 falas truncadas restauradas na F10 + trocas editoriais da F13) |
| Revisadas individualmente entre as externas | 1.628 (F13) |
| Sem revisão semântica | 982 (665 sugestivas + 260 especializada + 43 V4 + 14 pendentes) |
| Reservadas (por conteúdo) | 2.610 = as 2.567 + as 43 da V4 |
| Com aprovação humana registrada | **0** |
| Fora das cenas | 232 títulos de cena (envpsp/bloco 700) só na F14; Álbum 58/71 (13 reservados em JP); balões 82/91 (9 reservados em JP); Fluxograma: 1 nó (A8) |
| Fala `_DSAO_0003T @100` "Era só vir como Bajeena, ué." | decidida por você (14/11), entra no passo D2-5 |

## 7. Testes

`PLANO_TESTES_21NOV.tsv`, com 8 grupos. Hoje 23 imagens foram vistas no jogo e ≈474 foram vistas só na textura.
* **Telas diretas:** cerca de 20 por disco, numa execução por disco. PIC1 e ICON0 entram junto, pela tela de informações do PPSSPP.
* **Cenas específicas:** uma **ISO de inspeção por cena** (`--inspecao`, a cena vira a 1ª do jogo) cobre de uma vez os balões, as CGs e o Record obtido naquela cena.
  * São ≈60 cenas no D1 (242 balões) e ≈35 no D2 (81 balões + CGs).
  * Com amostragem (uma cena por rota + todas as de texto novo), cai para ≈25.
* **Saves avançados:** Lista O.R.E., Álbum, Fluxograma, Cenários extras, os01–07, et_icon2 e o bônus da transferência, com um save ou checkpoint por tela.
* **Minijogo:**
  * D2: alcançável pelos roteiros;
  * D1: não alcançável; teste manual seu, ou substituição de textura numa tela alcançável.
* **Sem referência de exibição:** CG301A, CG306A, s2_t001–007 (×2 discos), e CG200A/CG300A e sg_page (inconclusivo). Ficam só com a verificação por ferramenta, já feita.
* **Testes manuais seus:** áudio, sincronia e animações.

## 8. Ordem recomendada

1. **Suas respostas:** A6 (a, b ou c), A7, A10, A1, A3 (ferramenta) e a cópia da A8, mais a rodada de avaliação das 19 imagens (`IMAGENS_PENDENTES_21NOV.tsv`).
2. **Ferramenta de sobreposição (A3),** com teste próprio. Não muda o construtor.
3. **Disco 2, texto:**
   * D2-3 (as 7 restaurações);
   * D2-4 (importação conforme a A6);
   * D2-5 (trocas da F13 e @100; @32 conforme a A7);
   * D2-6/7 (envpsp e Álbum);
   * A8 (arquivo extra);
   * conferência com a F14.
4. **Disco 2, build de teste** e comparação com a F14. Depois, as imagens por sobreposição (manifesto de 21/11).
5. **Disco 2, testes:** grupos 1–6 do plano. Em seguida, sua conferência e a A4 (`entrega/Oreimo_Disco2_PTBR.iso`).
6. **Disco 1 v2:** A1 + build de teste (igual à candidata de 13/11) + imagens. Depois os testes e a A4, com nome próprio.

**Espaço:** há 16 GB livres. Cada build de teste ocupa cerca de 1,5 GB, e não apago nada sem a sua autorização.
