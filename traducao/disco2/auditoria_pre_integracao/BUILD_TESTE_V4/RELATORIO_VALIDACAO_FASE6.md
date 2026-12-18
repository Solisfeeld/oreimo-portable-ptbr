# Relatório de Validação — Fase 6 — ISO de teste V4 do Disco 2

Data: 2026-11-08 (sessão nova do Claude Code; contexto recuperado só dos arquivos do projeto)
ISO: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso`
Escopo: só validação. Nenhuma tradução, cena, arquivo protegido, consolidado ou ISO foi modificado e nenhuma ISO foi gerada.

Evidências reproduzíveis: `fase6_evidencias/` (TSVs, saídas e scripts somente leitura usados nesta sessão).

---

## 1. Integridade da ISO

| Verificação | Registro anterior | Medido nesta sessão | Resultado |
|---|---|---|---|
| Existe no caminho | — | sim | ✓ |
| Tamanho | 1.499.793.408 | 1.499.793.408 | ✓ |
| SHA-256 | `30f39ef4b5c2662c02e1f8760ad24b8db7a284c6b028b7e690b419e0758485d5` | idem (`fase6_evidencias/sha256_iso_v4.txt`) | ✓ |
| mtime | build de 08/11 | 2026-11-08 19:37:59 | coerente com o relatório de build |
| Conteúdo × relatórios | 43/43 presentes | 43/43 presentes, texto = tradução final aprovada | ✓ (com uma correção, §2) |

A ISO **não foi modificada** desde a geração: o hash bate antes e depois de todos os testes. O PPSSPP lê a ISO só para leitura.

## 2. Investigação do offset +1 (#27, `_GSEN_0006A @93`)

| Pergunta | Resposta (com evidência) |
|---|---|
| 1. Índice esperado | JP@93 (narração 「この間は足がもつれて…」), conforme o arquivo de cena e a tabela aprovada. |
| 2. Índice encontrado | V4@94. O OBJ V4 tem 148 blocos; o JP, 147. |
| 3. Relação com blocos/eventos | O construtor insere **caixas de continuação** (bloco 100, id 0xFFFF) quando uma fala não cabe em 3 linhas. Aqui, a fala de Kyousuke JP@49 (「仲は悪いしケンカばかり…」) virou V4@49 + V4@50. Todos os blocos depois dela andam +1. Alinhamento completo JP→V4 em `fase6_evidencias/estrutura_GSEN_0006A_0024A.txt` e `mapa_GSEN_0006A_b47-52.txt`. **Correção:** `VERIFICACAO_CONTEUDO_ISO.md` §4 atribuía o bloco extra ao @92; a origem real é o @49 (o @92 cabe numa caixa). |
| 4. Já existia antes da V4? | **Sim.** O @49 tem o mesmo PT no backup pré-integração (`INTEGRACAO_V4/backups/_GSEN_0006A.txt`, "revisada e integrada 2026-11-04"). As ISOs `Oreimo_Disco2_PTBR_V4_TESTE.iso` e `…_CANDIDATA_TESTE.iso` já tinham 148 blocos com a continuação em V4@50. A integração V4 só preencheu o @93. |
| 5. O evento correto referencia o bloco correto? | A cena **não tem nenhum salto ou janela** (702/1301/1400: 0) nem bloco condicional (tipo 1). O motor executa os blocos em sequência. Todos os blocos não textuais são byte a byte iguais ao JP, na mesma ordem, e nenhum deles guarda índice de bloco. |
| 6. A tradução pode aparecer na fala errada? | **Não.** V4@93 = tradução de JP@92 ("Mesmo assim… 'flags'…"), V4@94 = JP@93 (#27), V4@95 = JP@94 ("E, ainda por cima…"). Os blocos de controle em volta (402 antes, sequência depois) são os mesmos do JP. |
| 7. Impacto nas falas vizinhas | Nenhum: as falas anteriores e posteriores estão na mesma ordem do JP. Efeito conhecido (o mesmo do Disco 1): a caixa de continuação V4@50 não tem id de voz, então a voz de JP@49 toca na primeira caixa. Áudio = teste do Mike. |
| 8. A análise estrutural basta? | Para a **associação** texto↔evento, sim: a ordem é linear e foi comprovada bloco a bloco. Para **validação visual** (quebra de linha, aparência), não: a cena precisa ser exibida no PPSSPP (pendente, §5). |

Conclusão: o deslocamento +1 é efeito esperado e **inofensivo** da caixa de continuação de JP@49, que é anterior à V4. A #27 está associada ao evento correto. Status: `VERIFICADO_ESTRUTURALMENTE`; visual pendente.

## 3. Verificação estrutural das 43 entradas (todas)

Script `fase6_evidencias/scripts/verif43.py` → `verif43.tsv`. RES.DAT lido **da ISO V4** e o JP lido da ISO japonesa original, ambos só para leitura.

| Item | Resultado |
|---|---|
| Texto no bloco mapeado = `traducao_final_proposta` (normalizado `＿`→espaço) | **43/43** |
| Locutor (JP → nome PT via `nomes.tsv`) correto | **43/43** |
| Entrada inteira em 1 caixa (sem continuação) | 43/43 |
| Largura máxima de linha ≤ 480 | 43/43 (maior: #24 = 480, exatamente no limite) |
| Problemas estruturais (saltos/janelas mal remapeados, bytes de controle diferentes) nas 26 cenas | **0** |
| Deslocamento de índice | 42 com 0; #27 com +1 (§2) |
| Cenas das 43 com continuações | 5 (`_GSEN_0006A`, `_GSEN_0009T`, `_GSEN_0022A`, `_GSEN_0023A`, `_GSEN_0027E`); em todas, saltos e janelas conferem |

Entradas críticas (conteúdo no OBJ da ISO):
* **#11** `_CKUR_0018B @85`: `…ombro dela.＿O calor…`. O `＿` forçado está no lugar certo, seguido de uma quebra automática (3 linhas). Na cena, a fala só aparece **depois do Record id 20** (janela 1301@77).
* **#24** `_GSEN_0003A @67`: "…o que você costuma＿fazer com meu irmão? As paredes lá de casa são＿bem finas, sabia?", 3 linhas, largura 480. Só aparece **depois do Record id 47** (1301@62); o mesmo vale para a #25.
* **#27**: ver §2.
* **#39** `_KIFK_0007A @120`: `｛150：Viva os lolicons!!!｝`, com tag intacta e largura (já escalada) 248. Depende de variáveis do jogo (@17 var 123, @44 var 122).
* **#43** `_LTAM_0003A @1`: bloco 700 = `Viva os lolicons!`.

Observação documental: `PLANO_TESTES_PPSSPP_43.md` dá a #13 (`_DSAO_0031A @70`) como "narração", mas o bloco é **fala de Kaori** (香織), com o locutor certo na ISO.

## 4. Recursos do PPSSPP encontrados

| Recurso | Situação |
|---|---|
| PPSSPP | flatpak `org.ppsspp.PPSSPP` (PPSSPPSDL), executável; usado via `ferramentas/ppsspp/rodar_ppsspp.sh` (sem janela, sem som, rede isolada, config/saves em `build/ppsspp/`; trava contra a config pessoal) |
| Automação | `cenarios/teste_cena.py` (oráculo de bloco + capturas; `--records`, `--checkpoint`, `--parar-apos`), `folha_contato.py`, `gravar_cena.py`, `conexao_dados.py` e outros |
| Oráculo do Disco 2 | 0x08B0B1E8 (confirmou 29/30 no prólogo nesta sessão) |
| Checkpoints | `build/checkpoints/`: só do **Disco 1** (AKYO_0000A_*, AKYO_0010A_*) e backups de SAVEDATA. **Nenhum save do Disco 2 com progresso de rota.** |
| Savestates | `PPSSPP_STATE/` isolado vazio |
| ISO de inspeção | Mecanismo existe (`construir.py --inspecao CENA` põe a cena no lugar de `_AKYO_0000A`), mas **gera outra ISO**, o que é proibido nesta fase sem autorização. ISOs de inspeção existentes (`Oreimo_D2_cand_insp_CKUR0018A.iso`, 08/11 15:48) foram feitas antes da V4_INTEG e **não servem de evidência**. |
| Testes anteriores | `testes/visuais/v4_d2`, `v4_insp_ckur0018a`, `v4_insp_faya0027a`, `v4_insp_gsen0028a` (08/11, 02:30–03:10) usaram ISOs anteriores à V4_INTEG (19:37) → não valem como evidência da V4. |
| Navegação por cena sem gerar ISO | Não existe ferramenta que salte para uma cena pela RAM. O menu de depuração `_AASTARTPOINT` existe no OBJ, mas não é acessível no jogo normal. |

## 5. Execuções realizadas

| Execução | Comando | Resultado |
|---|---|---|
| `testes/visuais/fase6_v4integ_boot` (268 s) | `rodar_ppsspp.sh <V4_INTEG> teste_cena.py --iso <V4_INTEG> --cenas _AKYO_0000A --novo-jogo --parar-apos 30` | Inicialização OK; abertura, título (menu em PT: Conexão de dados, Novo jogo, Continuar, Extras, Opções, Instalar) e Novo jogo; 29 caixas confirmadas pelo oráculo, 1 PULADA legítima (b162 = ramo do Record 1301@157; a mesma do teste anterior). Folha de contato `caixas/_folha.png` revisada: fonte, acentos e 「」 corretos, sem corte nem transbordamento. A b013 foi capturada no meio da digitação (limitação conhecida do detector). Sem travamento. |

Antes do teste, o cartão isolado foi copiado para `build/checkpoints/SAVEDATA_backup_fase6_v4_20261108_2013` (pasta nova). Depois do teste, os hashes dos 12 arquivos do cartão são idênticos: nada foi sobrescrito.

**Nenhuma das 43 entradas está no prólogo.** Por isso este teste valida a ISO (boot, interface, renderização), não as entradas.

## 6–8. Contagens

| Status visual | Entradas |
|---|---|
| APROVADO_VISUALMENTE | **0/43** |
| REPROVADO_VISUALMENTE | **0/43** |
| NAO_TESTADO | **0/43** |
| BLOQUEADO | **43/43**: sem save do Disco 2 nessas rotas e sem autorização para ISO de inspeção |
| VERIFICADO_ESTRUTURALMENTE (técnico) | **43/43** |

Detalhe por entrada: `RESULTADOS_TESTES_PPSSPP.md` (seção FASE 6).

## 9. Problemas técnicos encontrados

### 9.1 ⚠ Janela de Record (bloco 1301) com 2 opções: a 2ª opção não é remapeada (fora das 43; pré-existente)

* **Formato observado:** o 1301 do Disco 2 tem `u32 +6 = nº de opções` e, para cada opção k, `+10+12k` = id do Record, `+14+12k` = bloco de destino e `+18+12k` = terceiro campo. Há 23 blocos 1301 com 2 opções no Disco 2 (e 28 no Disco 1). `oreimo_script.RANGE_FIELDS = {1301: (14, 18)}` só trata a **1ª opção**. Na 2ª, o destino (+26) não é corrigido quando uma continuação é inserida antes dele.
* **Caso na ISO V4:** `_GSEN_0024A`, 1301 JP@184 → V4@185. A opção 1 (Record 53) foi corrigida (189 → 190). A **opção 2 (Record 54) continua em 250**, mas por causa da continuação V4@152 deveria ser 251. V4@250 é o salto 702 → 288. Ou seja, ao usar o Record 54 nesse ponto, o jogo **pularia o ramo inteiro** que começa em JP@250 「俺は心を落ち着け、赤城の攻撃を待つことにした。」 ("Acalmei a cabeça e resolvi esperar o ataque do Akagi.") e iria direto ao bloco 288. Evidência: `fase6_evidencias/varredura_1301_disco2_V4.txt` e `estrutura_GSEN_0006A_0024A.txt`.
* **Origem:** já presente em `V4_TESTE` e `CANDIDATA_TESTE` (a mesma ordem de bytes). Vem da continuação de JP@151, traduzida antes da V4. **Não afeta nenhuma das 43 entradas** (`_GSEN_0024A` não está entre elas, e as 26 cenas das 43 têm 0 problemas).
* **Terceiro campo da opção (+18+12k):** o construtor o trata como "quantidade de blocos". Mas, nos blocos com 2 opções, as duas opções sempre têm o mesmo valor (5/5, 3/3), o que sugere outra coisa (prazo, talvez). No `_GSEN_0024A` 1301@90, opção 2, a continuação V4@152 cai logo depois da faixa [147,152) e o valor ficou 5. Se o campo for uma contagem, o esperado seria 6, mas como a continuação está no limite da faixa, isso é inconclusivo. Não foi confirmado.
* **Disco 1 (só registro, regra 4):** a mesma falha existe na entrega `entrega/Oreimo_Disco1_PTBR.iso` (md5 53eab298… inalterado) em `BKIR_0107A` 1301@217, opção 2: o destino é 465 e deveria ser 466. A entrega@465 é o 703 (troca de cena). Com esse Record, o jogo trocaria de cena sem passar pelo ramo do Record (entrega@466 = bloco 601, seguido de entrega@467: Kyousuke「Então esse é o sentimento verdadeiro desse tal... "novo eu" de agora?」). Nada foi alterado.
* **Validação no jogo:** não feita. A semântica de "opção 2 → destino em +26" é deduzida dos dados (os destinos caem exatamente no início de ramos que terminam em 702 para o mesmo ponto de retorno da opção 1, nos dois discos), não de teste. Recomendo confirmar no PPSSPP antes de corrigir.
* **Correção possível (não aplicada; aguarda autorização):** remapear em `build_obj` o destino de todas as opções do 1301 e só depois reconstruir a ISO de teste. Isso muda o construtor e a ISO, então fica fora desta fase.

### 9.2 Bloco tipo 1 (condicional) — verificado: sem risco

O tipo 1 testa uma variável (var, operador, valor) e decide se executa o bloco seguinte (702 em 130 casos, 302 em 54, 703 em 11). Ele **não guarda índice de bloco**: no Disco 1, o patch inglês, que inseriu blocos em 21 cenas com tipo 1, não alterou nenhum (o único diferente fica em BKIR_0125A, cena reestruturada pelo EN). No Disco 2, os 6 blocos tipo 1 em cenas com continuação estão idênticos ao JP. O tipo 1500 (parâmetros de exibição) também não guarda índice e está idêntico ao JP.

### 9.3 Outros

* Unidades sem PT continuam em japonês na ISO (ex.: `_GSEN_0006A @83 @95 @105`, reservadas para tradução externa). É conhecido e não faz parte das 43, mas uma cena testada para as 43 vai mostrar caixas em JP.
* Correções em documentos anteriores, registradas aqui sem apagá-los: origem do offset (§2) e locutor da #13 (§3).

## 10. Testes que exigem intervenção do Mike

1. **Decisão:** autorizar ISOs de inspeção (uma por cena, apagadas depois do teste) para exibir as 26 cenas pela automação, ou fazer os testes jogando (guia). Detalhes, ordem e custo em `GUIA_TESTES_MANUAIS_V4.md`.
2. Entradas que dependem de **Record**, réplica ou variável (#11, #12, #13, #21, #24, #25, #29, #33, #34/#35, #36, #37, #39): a automação não escolhe o Record certo. Mesmo com ISO de inspeção, podem precisar de jogo manual.
3. Áudio/voz da continuação V4@50 de `_GSEN_0006A` (voz de JP@49 só na 1ª caixa).
4. Decidir sobre o defeito 9.1 (Disco 2: corrigir o construtor + nova ISO de teste; Disco 1: só registro, a entrega fica intocada até decisão sua).

Pendências editoriais externas (店員 em `_FAYA_0028A`; "maninha"/"mana" em `_DSAO_0019A @124`): não tocadas.

## 11. Conferência final

| Item | Resultado |
|---|---|
| ISO V4 inalterada | ✓ SHA-256 idêntico |
| 26 arquivos de cena = hash pós-integração (`HASHES.tsv`) | ✓ 26/26 |
| Protegidos (consolidado `TRABALHO_07NOV`, `pendentes.tsv`, `reservadas.tsv`) | ✓ hashes iguais |
| Disco 1 entrega | ✓ md5 53eab2987b900657fc51d702f92518aa |
| Originais (ISOs, CSVs, scripts, zips da raiz) | ✓ não tocados (só leitura) |
| Cartão isolado do PPSSPP | ✓ idêntico ao backup feito antes do teste |
| Testes visuais declarados | só `fase6_v4integ_boot` (real); nenhuma das 43 vista no jogo |
| ISO finalizada? | **Não.** 43/43 sem validação visual + defeito 9.1 aberto |
