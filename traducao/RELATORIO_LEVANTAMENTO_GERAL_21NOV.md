# Oreimo Portable PT-BR — auditoria de integridade CG301A–CG311A e levantamento geral (21/11/2026)

Somente leitura. Nada foi alterado: arquivos aprovados, cenas, ferramentas oficiais e ISOs. Nenhuma ISO foi criada.
As fontes de cada afirmação são os registros do projeto: `STATUS.md` (até 18/11), `PRE_INTEGRACAO_ATUALIZADA_17NOV/`,
`IMAGENS_FINAIS_AUDITORIA_17NOV/` (`MANIFESTO_IMAGENS_FINAIS_18NOV.tsv`, `DECISOES_IMAGENS.tsv`), `AUDITORIA_IMAGENS_JP_EN_PT_17NOV/`
e `disco2/PENDENCIAS.md`.
Não houve mudança nas cenas dos dois discos desde 17/11 (conferido pelas datas de modificação dos arquivos).

## 1. Integridade técnica — CG301A–CG311A

Detalhe por arquivo: `IMAGENS_FINAIS_AUDITORIA_17NOV/AUDITORIA_INTEGRIDADE_CG301A-CG311A_21nov.tsv`.

| Conferência | Resultado nos 11 |
|---|---|
| md5 e sha256 iguais aos do `REGISTRO_APROVACOES_CG30x.tsv` | 11/11 |
| Somente leitura | 11/11 |
| Dimensões 512×272, iguais às do JP | 11/11 |
| Transparência idêntica à do JP | 11/11 |
| Paleta ≤ 256 cores (P8) | 11/11 (36 no CG301A; 253–256 nos demais) |
| Ciclo PNG → GIM → PNG, no formato do próprio recurso no RES.DAT do D2 | 11/11 com 0 px de diferença |
| Recurso encontrado no RES.DAT (`image_event/CG3xxA.gim`) | 11/11 |
| Pixels alterados fora das faixas de texto, em relação ao JP | 0 nos 11 |

**Defeito técnico comprovado (não corrigido):** o manifesto de integração `MANIFESTO_IMAGENS_FINAIS_18NOV.tsv` está desatualizado.
* **Desatualizado:** para CG302A–CG305A e CG307A–CG311A, ele aponta para as candidatas antigas da Fase 14 (`candidatas/d2/*.gim.png`,
  com "Mudança de perspectiva"/"História alternativa").
* **Ausente:** não tem linha para a CG301A nem para a CG306A.

Se fosse usado como está, integraria as versões erradas. Ele precisa ser atualizado com as 11 aprovadas antes de qualquer integração.

## 2. Disco 1

| | Estado |
|---|---|
| **Concluído** | Tradução: 299/299 cenas, 18.852 unidades, 0 sem PT. Interface (envpsp), Histórico, quebras, imagens da 1ª etapa e vídeos GEB. Auditoria de fidelidade com cobertura total (14.749 verificadas). |
| **Aprovado e entregue** | `entrega/Oreimo_Disco1_PTBR.iso` (01/11, md5 53eab298…), somente leitura, intacta. |
| **Integrado** | Só o que está nessa ISO de 01/11. |
| **Pronto fora da entrega (candidatas)** | 11 correções de texto (7 de sentido + 4 "Initial start" → "Novo jogo") + 4 campos de Record, na candidata de 13/11 (md5 9158d9c2…; Record 53 validado no jogo). Também as imagens escolhidas depois de 01/11: "Pegou!" final nos 63 cut-ins, ICON0 "DADOS DE INSTALAÇÃO" (aprovado), letreiros de missão (provisórios), et_bg (aprovado visualmente, falta aprovação final), tt_cesa e PIC1 (candidatas) e o glifo Á da fonte (provisório). |
| **Precisa de correção** | Comprovado: as 7 falas com erro de sentido e os 4 "Initial start" (A1) e o patch dos Records (A2). Todos já corrigidos na candidata; nada novo a traduzir. |
| **Precisa de teste** | Uma nova ISO de teste com A1 + A2 + imagens, se você decidir por um Disco 1 v2. 929 unidades sugestivas com menor tiveram só verificação objetiva (conferência humana externa, opcional). |

## 3. Disco 2

| | Estado |
|---|---|
| **Concluído** | Na candidata F14: 18.496/18.496 unidades com PT. Interface, Records Sim/Não, "Pegou!" (56 cut-ins), vídeos (nada a legendar), áudio e sincronia idênticos. Imagens da etapa gráfica (≈505 no manifesto, 505/505 codificam sem perda). CG301A–CG311A aprovadas hoje. |
| **Aprovado** | Imagens: 353 com a aprovação geral de 17/11, 110 cut-ins "Pegou!", ícones 102/103/149/120 e as 11 CG30x. Texto: nenhuma unidade tem aprovação formal sua (estado técnico "revisada e integrada" do Claude). |
| **Integrado** | **Nada.** O projeto oficial ainda não tem as Fases 7–14 (≈2.560 unidades + 232 títulos) e não existe entrega do Disco 2. As ISOs em `entrega/` são de teste (04–08/11). |
| **Precisa de correção / decisão** | Ver §4 (A5, A6, A7, A8, A2, A3) e as imagens que aguardam avaliação. |
| **Precisa de teste** | Build de teste do D2 com o texto integrado. Cerca de 474 imagens nunca vistas no jogo (nos dois discos, conforme a matriz de 17/11). Transferência de saves com bônus (depende de um save avançado seu). |

## 4. Pendências por categoria

Legenda: **[C]** comprovado · **[S]** suspeita · **[V]** validação ainda não feita · **[D]** depende só de decisão sua.

**Tradução textual**
* [D] **A6 — D2:** critério para importar as 2.567 traduções externas, que são as reservadas por conteúdo, para dentro do projeto oficial. Sem isso, o D2 oficial fica com ≈2.560 falas em JP. **Impeditivo.**
* [D] **A7 — D2:** `_FAYA_0014A @32`, "Eu sou uma garota séria......" (recomendado) × "levando a sério".
* [D] **22 itens reservados por conteúdo (D2):** 13 títulos do Álbum e 9 balões. Hoje ficam em JP por decisão; para traduzir, precisam de revisão humana especializada.
* Já decidido, falta integrar: D2 `_DSAO_0003T @100` ("Era só vir como Bajeena, ué.").

**Revisão linguística**
* [V] **D2:** 982 unidades sem revisão semântica humana, mais 2.290 externas só com veredito de IA.
* [V] **D1:** 929 unidades sugestivas com menor tiveram só verificação objetiva.
* Essas revisões não impedem a entrega, se você aceitar o critério; o risco é de qualidade.
* [S] **D2:** 18 falas da rota Sena marcadas "REFORMULAR?" (excedem 1 linha, sem corte de conteúdo). Melhoria.
* [V] **D2:** 12 locutores ainda marcados "conferir" quanto ao gênero (de 04/11; podem já ter sido resolvidos na F14).

**Imagens e texturas**
* [C] **Manifesto de integração desatualizado** para CG301A–CG311A (§1). É trabalho técnico meu, depois da sua autorização.
* [D] **Aguardam avaliação ou conferência (D2):**
  * Records 123/124/146 (cópia do EN) e seus ícones pequenos;
  * Record 126 (posição);
  * Record 155 (GOLPE ESPECIAL);
  * ícones pequenos derivados de 120/123/124/126/146/155 (conferir);
  * CG201C (lettering "Gya—");
  * KIFK_0028TD (contorno);
  * et_bg2 (tipografia aprovada; falta a aprovação final);
  * fl_info2 (correção do halo);
  * bd_thelp01 (ajuda do minijogo: só diagnóstico; decisão pendente).
* [D] **Dois discos:** tt_cesa (D1 e D2), PIC1 (D1 e D2) e et_bg do D1 (aprovação final).
* [D] **A10:** confirmar as 9 provisórias (4 letreiros de missão do D2, 4 do D1 e o glifo Á).
* Total aproximado: **≈25–30 recursos** dependem de uma avaliação visual sua. Alguns podem já ter sido decididos em conversa sem registro; o registro marca como "aguarda" apenas os listados.

**Fontes e caracteres**
* [D] Glifo Á da `FONTE.PGF`: deslocamento de 2 px, provisório (A10).
* [C, contornado] O glifo "=" não existe na fonte; as falas afetadas foram reformuladas (verificar.py 0).

**Menus e interface**
* Sem pendência textual registrada. O menu do título do D2 (sg_title_select v6) está escolhido, mas sem teste completo em ISO integrada [V].

**Problemas de renderização**
* Nenhum comprovado em aberto.
* [V] Histórico e Fluxograma do D2 com os ajustes de layout: sem teste no Disco 2.
* [V] O Fluxograma do D2 tem 1 nó novo que depende da decisão A8.

**Compilação e integração** (todas reversíveis, conferidas por hash)
* [D] **A5:** copiar o arquivo de motivos das 2.610 reservas (proteção) antes de qualquer passo no D2. **Impeditivo no D2.**
* [D] **A2:** patch dos Records no construtor oficial (necessário para o Record 53 do D1 e para os Records do D2). **Impeditivo.**
* [D] **A3:** ferramenta de sobreposição pós-build (imagens + envpsp + FONTE.PGF). **Impeditivo** para levar as imagens às ISOs.
* [D] **A8:** mecanismo do Fluxograma (sobrepor `map_lote01.dat`, recomendado).
* [D] **A1:** quais das 11 correções entram no Disco 1.
* Técnico: depois das decisões, atualizar o manifesto (CG30x), montar a cadeia F11 → F14 no oficial e fazer o build de teste dos dois discos.

**Testes no PPSSPP**
* [V] **D2:** build de teste integrado e matriz `MATRIZ_TESTES.tsv`. Hoje 23 imagens foram vistas no jogo, 6 só por simulação e ≈474 apenas como textura.
* [V] Amostragem de cenas do D2 com o texto final. O verificador de posição do D2 é parcial: o oráculo não funciona depois do bloco 39, e o `sondar_texto.py` serve de alternativa.
* [V] Transferência de saves D1 → D2 com bônus (depende de um save avançado seu).
* [V] Teste manual seu de áudio, sincronia e animações.

**Documentação e entrega final**
* [D] **A4:** entrega. A do D1 v2 sai com outro nome; a de 01/11 nunca é sobrescrita. A do D2 ainda não existe.
* `STATUS.md` está sem os registros de 19–21/11: CG30x, et_bg, tt_cesa, ICON0 e Records 102/103. Esses registros estão só em `IMAGENS_FINAIS_AUDITORIA_17NOV/`.
* Publicação: só com nova autorização (CLAUDE.md, regra 5).

**Recursos sem referência de exibição detectada no jogo**
* D2: **CG301A** e **CG306A**. Nenhum bloco de cena os usa, e eles não estão no Álbum. Estão traduzidos e aprovados; integrá-los é inofensivo.
* Mantidos em JP de propósito (não são pendência): 12 ícones de Record do D2, ícones ORN01–64 do D1, logotipo do minijogo, marca-d'água, cartões "???" e kaomoji.

## 5. Resposta objetiva

1. **O que realmente falta.** A tradução textual está feita nos dois discos: no D2, dentro da candidata F14. Falta o seguinte:
   * suas **decisões** A1, A2, A3, A5, A6, A7, A8 e A10;
   * a **avaliação visual** de ≈25–30 imagens;
   * a **integração** do D2 no projeto oficial;
   * a **atualização do manifesto** de imagens;
   * os **builds de teste** dos dois discos e os **testes no PPSSPP**;
   * a **entrega**.
2. **Quantidades.**
   * D2, texto a integrar: ≈2.560 unidades + 232 títulos (a tradução já existe).
   * Revisão humana opcional: 982 unidades (D2) + 929 (D1).
   * Reservados por conteúdo: 22.
   * Imagens aguardando decisão: ≈25–30.
   * Imagens nunca vistas no jogo: ≈474.
   * Decisões técnicas: 8 (A1–A8, A10).
3. **O que impede uma entrega definitiva.**
   * **D2:** A5, A6, A2, A3 e o manifesto atualizado; build de teste e conferência no PPSSPP; e as imagens ainda "aguarda", que entram aprovadas ou voltam para JP/EN por decisão.
   * **D1 v2 (opcional, porque o D1 já foi entregue):** A1, A2 e A3, mais um build de teste.
4. **Melhorias opcionais.**
   * Revisão humana das 982 + 929 unidades.
   * As 18 "REFORMULAR?" da rota Sena.
   * Tradução especializada dos 22 reservados.
   * Integrar CG301A e CG306A (não exibidas).
   * Teste do bônus por transferência de saves.
   * Liberar espaço: hoje há 17 GB livres; `build/grafica` ocupa 13 GB e é reprodutível.
5. **Próxima etapa recomendada.** Responder em bloco às autorizações A5, A6, A7, A2, A3, A8, A10 e A1 (recomendações no
   `PRE_INTEGRACAO_ATUALIZADA_17NOV/RELATORIO_ATUALIZADO.md`) e fazer uma rodada curta de avaliação visual das ≈25–30 imagens
   pendentes. Depois disso, eu atualizo o manifesto e monto os builds de **teste** (D2 primeiro). A sequência começa por
   C-0: backup e verificador.
