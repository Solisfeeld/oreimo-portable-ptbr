# Testes visuais das 43 entradas V4 — Disco 2 (Fase 7, Etapa A)

Período: 2026-11-08 20:30 → 2026-11-09 03:53 · PPSSPP isolado (`ferramentas/ppsspp/rodar_ppsspp.sh`, sandbox, sem rede, cartão de
memória do projeto) · ISO de referência: `build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso` (SHA-256 30f39ef4…, inalterada).
Resultado por entrada: `RESULTADOS_43_ENTRADAS.tsv` · capturas: `capturas/<CENA>/` · execuções: `evidencias_execucao/`.

## 1. Resultado

| | Entradas |
|---|---|
| **APROVADO_VISUALMENTE** | **37**: 1–12, 14–23, 26–32, 34, 36–38, 40–43 |
| REPROVADO_VISUALMENTE | **0** |
| NAO_TESTADO (pendente de gameplay) | **6**: #13, #24, #25, #33 (Record de cena anterior) · #35, #39 (variável) |

Nas 37 aprovadas foram conferidos, na captura: texto igual ao da V4, personagem (nome na caixa, ou sem nome quando o JP é
narração), quebras de linha (inclusive os ＿ forçados), nada cortado ou saindo da caixa, acentos, pontuação e ausência de trava.
Nenhuma divergência foi encontrada.

Atenção especial:
| # | Pedido | Resultado |
|---|---|---|
| 11 | ＿ | Aprovada: 3 linhas, quebras nos ＿ ("…ombro dela. / O calor que vinha da palma da mão era tanto que eu / quase perdia os sentidos."). Alcançada **com o Record 20 dado no jogo** |
| 24 | "com meu irmão" | **Não testada**: precisa do Record 47 (obtido em `_GSEN_0000A`) |
| 27 | associação | Aprovada: V4@94 mostra o texto da #27; as vizinhas V4@93 e @95 são as falas certas. O +1 é a continuação inserida antes (Fase 6) |
| 39 | `｛150：Viva os lolicons!!!｝` | **Não testada**: no jogo novo, a condição var122@44 desvia a cena antes de @120 |
| 43 | título "Viva os lolicons!" | Aprovada no cabeçalho do Histórico (△) |

## 2. Meios usados (o que cada evidência prova)

| Meio | Execuções | Prova | Não prova |
|---|---|---|---|
| **Inspeção só-OBJ** (`construir.py --inspecao`: só o OBJ da cena no lugar do prólogo) | 25 ISOs, lotes 1–2 | Que o texto da V4 é desenhado corretamente (o OBJ conferido é idêntico ao da V4) | Fluxo da cena com os recursos dela (vozes, cut-ins, ícones de Record): roda com os do prólogo |
| **Inspeção de pasta inteira** (`testes/inspecao_v4_f7/ferramentas/iso_inspecao_pasta_d2.py --de v4`: a pasta inteira da cena no lugar do prólogo; só RES.DAT e first.dat diferem da V4, e EBOOT, envpsp e FONTE.PGF são conferidos iguais) | 23 ISOs V4 + 1 JP de controle, lotes 3–5 | O mesmo, com os recursos reais da cena, e o fluxo **dentro** da cena (Record obtido na própria cena, réplica) | O caminho até a cena; o estado de variáveis e de Records vindo de cenas anteriores (cada execução é um **jogo novo**) |
| Histórico (△) | 2 ISOs só-OBJ | Título (bloco 700) da cena | Título na tela de capítulo |

**Nenhuma entrada foi testada na ISO V4 normal jogada desde o início.** Em todas, a evidência é de ISO de inspeção; a coluna
`meio` do TSV indica qual. Todas as ISOs de inspeção passaram pela conferência "TEXTO IDÊNTICO À V4" antes do teste
(`conferir_inspecao.py`) e foram apagadas em seguida (`evidencias_execucao/registro_isos_temporarias.tsv`: 49 ISOs, todas
apagadas). Também foi apagada a ISO de validação da ferramenta de pasta inteira (`_CKUR_0018B`, conferência idêntica), gerada antes dos lotes e que não consta do registro.

## 3. Navegação (separada do resultado visual)

| status_navegacao | Entradas | Significado |
|---|---|---|
| ALCANCADO_CAMINHO_PADRAO | 30 | ○ sem escolhas |
| ALCANCADO_RECORD_REAL | 1 (#11) | Record 20 obtido na cena (@66) e dado com □ na janela de 1 opção do 1301@77: o oráculo foi 81 → 83 → 84 → 85 (sem o Record, 81 → 702 → 114) |
| ALCANCADO_REPLICA_REAL | 3 (#12, #21, #29) | □ na Conversa a Dois: o oráculo entrou no ramo COM (0020T 62→65→67; 0001T 45→48…54; 0013T 117→120…124) |
| ALCANCADO_ESTADO_JOGO_NOVO | 3 (#34, #36, #37) | Dependem de variável; apareceram com o valor de jogo novo, sem prova de que a rota real tenha esse valor |
| PENDENTE_GAMEPLAY_RECORD | 4 (#13, #24, #25, #33) | Num jogo novo **a janela de Record não abre** (sem ícone "ESCOLHA") quando o Record vem de cena anterior |
| PENDENTE_GAMEPLAY_VARIAVEL | 2 (#35, #39) | O valor de jogo novo leva ao outro ramo |

Records e réplicas foram dados **pelos controles do jogo** (←/→ e □ com a janela na tela). Nada foi escrito na memória do
emulador. A hipótese de que a janela só abre com o Record no inventário vem de 7 casos coerentes: abriu para 20, 52, 53 e 54
obtidos na própria cena; não abriu para 21, 47 e 54 vindos de cenas anteriores. É **hipótese**, não regra confirmada do motor.

## 4. Problemas observados, separados por tipo

| Tipo | Observação | Afeta as 43? |
|---|---|---|
| Tradução | Nenhum problema nas 37 vistas | — |
| Renderização | Nenhum nas 37. As capturas de #4, #16 e #40 da inspeção só-OBJ saíram com o texto ainda sendo digitado (pausa após "..." tomada como fim). Refeitas e completas | Não |
| Associação linha↔bloco | Nenhuma: os blocos vistos têm o texto esperado e as vizinhas conferem (#27 incluída) | — |
| Fluxo de Record | **Defeito do construtor reproduzido no jogo** em `_GSEN_0024A` (fora das 43; `DIAGNOSTICO_RECORDS.md` §5) | Não diretamente. #33 está na cena seguinte (`_GSEN_0025A`), e o 1301@57 dela está correto |
| Limitação da inspeção | Na só-OBJ, as cenas T e `_CKUR_0018B` travavam ("Jump to invalid address", PC 09fadffc, 15–20 por execução). Na pasta inteira, **0** ocorrências nas mesmas cenas. Conclusão: artefato da inspeção só-OBJ (recursos do prólogo), **não** defeito da V4. "Bad memory access" aparece em quase todas as execuções, **inclusive no controle JP original** (30 por execução), logo não vem da tradução (`evidencias_execucao/erros_emulador.tsv`) | Não |
| Limitação da automação | `teste_cena.py` aperta START para pular o vídeo de abertura; na ISO de pasta inteira isso abre o menu Sistema (a execução ficou na tela "Salvar? Sim/Não" com o cursor em "Não"; nada foi salvo). Nas cenas T (modo auto) a fala troca antes de a tela estabilizar. Resolvido com o roteiro `percorrer_f7.py` (captura o último quadro de cada fala) | Não |
| Fora do escopo (anterior à V4) | Unidades sem PT no Disco 2 saem em japonês e estouram a largura (101 alertas de largura do `teste_cena`, **todos** em texto japonês; o "REPROVADO" dos relatórios por cena vem disso) · balão de réplica 「見てない」 em japonês · nome do Record 54 em inglês ("DEFENDER") · 200 títulos de cena do envpsp sem PT (`sincronizar_envpsp.py` não foi rodado para eles) | Não |

## 5. Incidente: save do cartão isolado

Durante o lote 4, na execução de `_DSAO_0031A` (quiz em laço por 25 min, com ○ automático), o próprio jogo gravou às 02:36:44
os arquivos do Disco 2 no cartão de memória **isolado** do projeto (`build/ppsspp/config/ppsspp/PSP/SAVEDATA/NPJH50569`:
PARAM.SFO, SAVE0.DAT, SAVE1.DAT e SYSTEM.DAT). O cartão pessoal do PPSSPP não foi tocado (o lançador aborta se a configuração
pessoal mudar, e todas as execuções terminaram com rc=0). Correção feita:
1. o estado alterado foi copiado para `build/checkpoints/SAVEDATA_alterado_lote4_DSAO0031A_20261109_0236/`;
2. os 4 arquivos foram restaurados do backup feito antes da Fase 7 (`build/checkpoints/SAVEDATA_backup_fase7_20261108_2030/`);
3. os 12 arquivos conferem com `savedata_antes.sha`.

Efeito nos resultados: nenhum nas capturas. As execuções posteriores (resto do lote 4 e o lote 5) começam por "Novo jogo",
mas o SYSTEM.DAT alterado (dados de sistema) estava presente nelas. Para evitar repetição: limitar o tempo das cenas em laço e
conferir o hash do SAVEDATA depois de **cada** execução, não só no fim.

## 6. Reprodução

`testes/inspecao_v4_f7/`: `rodar_lote.sh` (só-OBJ, lotes 1–2), `rodar_lote_pasta.sh` (lote 3), `rodar_lote_pasta_v2.sh`
(lotes 4–5, com `SUF=`), roteiros `teste_cena_replica.py`, `teste_cena_f7.py`, `historico_titulo.py`, `record_oraculo.py`,
`percorrer_f7.py`, planos `plano_lote*.tsv`. Cópias em `evidencias_execucao/roteiros/`.
`scripts/montar_resultados.py` gera o TSV e copia as capturas decisivas. A **decisão visual** de cada entrada foi tomada
olhando a captura; o script só a registra.
