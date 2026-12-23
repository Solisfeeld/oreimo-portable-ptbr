# Pedidos do Mike — 22/12/2026 (texto integral)

## A. "RETOMADA DO PROJETO OREIMO PORTABLE PT-BR — MODO NUVEM (22/12/2026)"

Sou o responsável pelo projeto (Solisfeeld). Vamos retomar a localização PT-BR de Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai (PSP, 2 discos) a partir do último estado REAL do repositório https://github.com/Solisfeeld/oreimo-portable-ptbr, sem reiniciar etapas já concluídas.

IMPORTANTE: o antigo pedido de arquivamento/exclusão local NÃO vale mais como ordem de apagar nada. Agora o objetivo é retomar e concluir o projeto.

### 1. MODO DE OPERAÇÃO: NUVEM COMO PADRÃO + PROTOCOLO AUTOMÁTICO NUVEM -> LOCAL -> NUVEM
- Todo o trabalho que não exigir ISOs originais, build de ISO ou PPSSPP deve ser feito AQUI NA NUVEM.
- Você está autorizado a usar a potência máxima de tokens e raciocínio para fazer análises completas, bem fundamentadas e sem superficialidade.
- GIT / COMMITS LIBERADOS (a partir do término da Fase Zero): você está autorizado a commitar e fazer push seguindo Conventional Commits (ex.: docs:, fix:, feat:, refactor:, test:, chore:).
  - O repositório tem 3 branches e esta sessão aponta para `arquivo-completo`. ANTES de qualquer edição ou commit, inspecione todas as branches (`git branch -a`), tags, últimos commits (`git log --all --oneline -20`) e status de privacidade/releases (se acessível) para confirmar em qual branch está o estado mais recente e evitar conflitos ou perda de trabalho.
  - Nunca torne o repositório público, nunca publique GitHub Pages e nunca suba ISOs comerciais, ROMs, RES.DAT ou credenciais.

- PROTOCOLO AUTOMÁTICO DE TRANSIÇÃO PARA A MÁQUINA LOCAL:
  Sempre que uma tarefa exigir estritamente o ambiente local (ex.: ISOs originais JP/EN, geração de ISO consolidada/teste, execução do PPSSPP em software 1x / OpenGL 2x, capturas reais ou saves locais), NÃO tente improvisar nem fingir execução na nuvem. Avise imediatamente e execute este fechamento padrão:
  1. Confirme que nenhum processo Python continua rodando em segundo plano.
  2. Faça commit e push na branch de trabalho (Conventional Commits) com tudo o que já estiver pronto e validado na nuvem.
  3. Entregue um bloco único e objetivo contendo:
     - os comandos `git` exatos para eu atualizar meu repositório local na mesma branch e commit;
     - um mini-prompt curto e autocontido para rodar na máquina local (com caminhos exatos, hashes esperados e limites de timeout para qualquer script Python);
     - a lista exata de arquivos/evidências que o ambiente local deverá commitar e enviar no push de volta para retomarmos imediatamente aqui na nuvem.

### 2. CONTROLE RIGOROSO DE EXECUÇÕES PYTHON (REGRA CRÍTICA)
- Em uma sessão anterior, um script Python ficou rodando despercebidamente e gastou metade do tempo/orçamento à toa depois de já ter feito o que precisava.
- NUNCA deixe código Python rodando em segundo plano sem supervisão ou sem condição de parada imediata.
- Regras obrigatórias para qualquer execução Python:
  1. Execute de forma síncrona e controlada, sempre com timeout curto/explicitado e prints objetivos de início, progresso e término.
  2. Encerre imediatamente assim que o resultado for produzido; não use loops de espera sem limite nem watchers.
  3. Antes de finalizar qualquer turno, commitar ou disparar outro comando, confirme que não restou nenhum processo Python ocioso ou preso em execução.
  4. Evite rodar suítes pesadas ou varreduras inteiras sem necessidade comprovada; prefira validações rápidas, determinísticas e focadas no que mudou.

### 3. EDIÇÕES GRÁFICAS: INSPEÇÃO VISUAL DURANTE O PROCESSO
- Lembre-se de que as edições gráficas podem ser observadas visualmente no andar do próprio processo (gerando PNGs comparativos 1:1 e ampliados nearest-neighbor 6x/12x/24x, mapas de pixels alterados e inspeção direta das imagens produzidas).
- Use isso a nosso favor sempre que mexer em qualquer imagem: inspecione visualmente o resultado durante o processo antes de dar o item como pronto ou me apresentar, evitando defeitos óbvios e ciclos infinitos de microvariantes.
- Preserve rigorosamente originais, dimensões, coordenadas, paleta (P8/P4), canal alfa, transparência, contornos, proporções e artes já aprovadas. Não redesenhe nem reabra recursos encerrados sem defeito concreto e autorização.

### 4. MARCOS CONHECIDOS (ATÉ 17/12) — CONFERIR NO REPO, NÃO REFAZER
Confronte estes pontos com o estado real do repositório (o repositório atual prevalece sobre este resumo):
- D1 entrega promovida em 14/12 (MD5 prefixo 1ea0b2ba, E5 84, AG21, v6, --hud): intocável; novas mudanças só entram em futuro build aprovado.
- D2 ISO EXP de 07/12 (MD5 prefixo 0f8c3adc); manifesto referência 22NOV_ap e reserva 22NOV_aq (conferir se houve revisão posterior).
- A6 aplicada oficialmente (2.567 unidades em rev1), 43 ST regularizadas, extrator tipo 104 corrigido (18 falas em _AKYO_0000A, ramos A/B/C).
- T-1 a T-5 aprovados, aplicados e protegidos:
  - Regra definitiva T-5: TODOS os diálogos dos dois discos em escala 100%, mesma fonte e tamanho normal, sem ampliações/reduções/graduações; limite 480 unidades, máx. 3 linhas por caixa; exceção de quebra mantida em _KIFK_0015A@108 (486 u sem quebra); teste permanente `testes/teste_dialogos_escala_100.py`. Não mexer em menus, Dicas, fontes ou interfaces por causa dessa regra.
- T-8 Dicas O.R.E. v4 (17/12): aprovado/protegido (44 aprovadas da v3 + 14 refinamentos da v4, 5 títulos longos D1 em 2 linhas, patch EBOOT D1 localizado). Não regredir para v3.
- G-12 (AG20 pausa minijogo) e G-13 (et_icon2 Cenários Extras / cartaz CG312A): continuam ADIADOS até nova ordem.
- Último lote apresentado antes da pausa: auditoria linguística etapa 2 (17/12) — 80 propostas (`PROPOSTAS_v2`), 60 propostas de pontuação final, normas de travessão/reticências/níveis escolares, T-6 (18 falas tipo 104) e plano L0–L7. Nenhuma dessas propostas devia ter sido aplicada sem aprovação explícita.

Regras permanentes que seguem valendo:
- Responda sempre em PT-BR, sem emoji, direto ao ponto.
- Japonês é fonte definitiva (EN > ES > HB são auxiliares). Não inventar sujeito/pronome/gênero/tom; não fazer substituições globais cegas; não promover ST rev1 para ok sem aprovação humana real.
- Diferencie claramente: "aprovado editorialmente", "aplicado ao fonte", "protegido", "na reserva do manifesto", "integrado à ISO", "validado no PPSSPP" e "entregue". Nunca declare 100% sem evidência real.
- Preserve testes históricos intactos; nunca enfraqueça um teste de regressão para passar.

### 5. TAREFA IMEDIATA DESTE PRIMEIRO TURNO (FASE ZERO — SOMENTE LEITURA)
Nesta primeira resposta, NÃO altere arquivos oficiais, NÃO faça commit/push ainda e NÃO gere ISO. Faça apenas o diagnóstico real em leitura:

1. Estado do Git: liste as 3 branches, o último commit de cada uma, tags, divergências entre branches e confirme em qual branch devemos trabalhar e commitar na nuvem (confirmando se `arquivo-completo` é mesmo a mais atual).
2. Leitura real da documentação vigente: leia `CLAUDE.md`, `STATUS.md`, `FORMATOS.md`, `GLOSSARIO.md`, eventual documento de arquivamento/retomada e os índices mais recentes em `traducao/AUDITORIA_GLOBAL_06DEZ/` e `traducao/PREPARACAO_FINAL_21NOV/`. Diga exatamente quais caminhos leu e se houve qualquer avanço posterior a 17/12.
3. Inventário Nuvem vs. Local:
   - O que está 100% disponível aqui na nuvem (cenas D1/D2, envpsp, scripts, manifestos, pacotes protegidos, auditoria linguística etapa 2, imagens de trabalho, `Ore Imagens`).
   - O que ficou fora do Git (insumos JP/EN, anexos de release, PPSSPP, ISOs) e exigirá acionar o protocolo local no futuro.
4. Verificações rápidas sem ISO (com timeout curto e encerramento imediato): rode apenas testes leves que funcionem sem ISO (ex.: `teste_dialogos_escala_100.py`, `teste_estado_d2_pos_A6.py`, `teste_t8_dicas_aprovado.py`, `verificar.py` — somente os que existirem e forem seguros sem ISO) e reporte o resultado exato.
5. Tabela consolidada do estado real de cada item (G-1 a G-13, T-1 a T-11, E-1, E-2 e L0–L7), separando: encerrado / protegido aguardando build consolidado / aguarda minha decisão / adiado / exige etapa local.
6. Próxima pauta pronta para decisão (L0): se confirmar que paramos na auditoria linguística etapa 2 (17/12), confirme os caminhos exatos das 80 propostas (`PROPOSTAS_v2`), 60 pontuação final, normas e T-6, e proponha a melhor divisão em lotes curtos para começarmos imediatamente após a minha resposta.

## B. Resposta ao diagnóstico da Fase Zero

Pergunta feita ao Mike: "Posso aplicar os lotes 1 e 2 (120 falas já aprovadas) aos arquivos de cena, com commit e push em `arquivo-completo`?"

Resposta do Mike: "Aplicar lotes 1 e 2"

## C. Resposta aos lotes 1 e 2 aplicados

Pergunta feita ao Mike: "Preparo o lote 3?" Resposta do Mike: "Preparar lote 3"

## D. Aprovação do lote 3

Pergunta feita ao Mike: "Aprova o lote 3 e autoriza aplicar as 24 alterações às cenas, com commit e push em `arquivo-completo`?" (26 falas de `AUDITORIA_LINGUISTICA_17DEZ/lote3_22dez/CONFERENCIA_LOTE3.md`)

Resposta do Mike: "Aprovar lote 3"

## E. Resposta depois do lote 3 aplicado

Pergunta feita ao Mike: "Começo o L2 pelo primeiro bloco?" (leitura JP × PT das 1.901 falas do D2 sem revisão documentada, em 4 blocos) Resposta do Mike: "Começar L2"

## F. Bloco 1 do L2: conferência no chat e leitura do bloco 2

Pergunta feita ao Mike: "Aprova as 37 propostas do bloco 1 do L2 e autoriza aplicá-las às cenas, com commit e push em `arquivo-completo`?" Resposta do Mike (integral):

> Não aplique o bloco 1 ainda. Antes de aprovar, quero fazer duas coisas neste mesmo turno:
>
> 1. Completar a conferência do bloco 1 aqui no chat (para eu não precisar aprovar nada sem ver):
>    - Mostre o JP e o motivo curto das propostas médias 05, 06, 07 e 13 (que mudam tempo verbal ou nuance).
>    - Liste as 20 propostas leves do bloco 1 em uma tabela curta (nº | cena | atual | proposta). As demais médias (01–04, 08–12 e 14–17) já estão pré-aprovadas, salvo se algo conflitar com o resto.
>
> 2. Já ler o bloco 2 do L2 (sem aplicar nada às cenas ainda):
>    - Mantenha a regra de não cortar cena no meio.
>    - Traga TODAS as propostas do bloco 2 diretamente aqui no chat (médias e leves em tabelas curtas), incluindo o JP sempre que houver mudança de sentido, tempo verbal ou nuance.
>    - Assim aprovo e aplico os blocos juntos em um lote só, economizando commits e turnos.
>
> Lembrete: execuções Python síncronas com timeout curto e nenhum processo ativo no fim do turno.

## G. Aprovação dos blocos 1 e 2 do L2 e leitura do bloco final

Pergunta feita ao Mike: "Aprova as 50 propostas dos blocos 1 e 2 do L2, incluindo a linha 5137 do `envpsp.tsv` do Disco 2, e autoriza aplicá-las num lote só, com commit e push em `arquivo-completo`?" Resposta do Mike (integral):

> Pode aprovar e aplicar os blocos 1 e 2 (incluindo a linha 5137 do envpsp.tsv do Disco 2), com apenas um ajuste na proposta 41 (_BKIR_0014A@214):
>
> - Propostas 01 a 40 e 42 a 50: aprovadas exatamente como apresentadas.
> - Proposta 41 (_BKIR_0014A@214): confira como a Ayase trata o Kyousuke no restante da cena _BKIR_0014A e no glossário. Ela normalmente usa "Onii-san", não "o senhor". Se ela não usa "o senhor" nessa cena, ajuste para "Se o Onii-san não tem laço de sangue com a Kirino — acaba assim mesmo, não é?" (ou o tratamento que ela já usa ali) e aplique junto.
>
> Depois de aplicar, rodar os testes da nuvem e fazer commit + push em arquivo-completo, já leia neste mesmo turno o bloco final do L2 (as 512 falas restantes, de _BKIR_0019A a _BKIR_0025A + as 39 soltas), sem aplicar nada desse bloco final antes da minha aprovação.
>
> No retorno do bloco final do L2:
> - Traga TODAS as propostas diretamente no chat (médias e leves), com JP, atual, proposta e motivo curto.
> - Inclua um resumo consolidado de todo o L2 (total de falas lidas, propostas por gravidade, falas separadas para revisão humana e tempo total) para eu decidir como vamos conduzir L3, L4 e L5.
>
> Lembrete: execuções Python síncronas com timeout curto e nenhum processo ativo no fim do turno.

---

## H. Pedido do Mike depois da entrega do bloco final do L2 (22/12/2026, texto integral)

> Aprovar e iniciar L5

(Resposta à pergunta: "Aprova as 18 propostas do bloco final do L2 e autoriza aplicá-las às cenas, com commit e push em `arquivo-completo`?")

---

## I. Pedido do Mike depois do levantamento do L5 (22/12/2026, texto integral)

> Aplicar os três lotes

(Resposta à pergunta: "Autoriza aplicar os lotes A, B e C do L5 às cenas (3.421 falas do Disco 2 e 59 do Disco 1), com commit e push em `arquivo-completo`?")

## J. "Lote D, 4 títulos e levantamento das 176 falas do D1" (22/12/2026, texto integral)

Pode aprovar e aplicar o lote D (11 falas) e os 4 títulos do Disco 2 (nas cenas e no envpsp.tsv), com commit e push em arquivo-completo:

1. No lote D, confira apenas se o travessão duplo ("——") em _GSEN_0024A@53 e _KIFK_0009A@12 corresponde ao JP/norma ou se deve virar um único "—"; aplique a forma correta junto com o resto do lote D e atualize o teste permanente.
2. Pode deixar _GSEN_0022A@52 pré-aprovada para entrar na etapa local (voltar de 2 caixas para 1, como no JP).
3. Ainda neste mesmo turno, levante as 176 falas do Disco 1 com "......" fora do glossário (sem aplicar nada ainda): traga a contagem por tipo (inequívocas com 「……」 curto vs. revisão uma a uma vs. reservadas) e uma amostra aqui no chat para eu aprovar e fechar o L5 completo nos dois discos antes da etapa local e do L3.

Lembrete: execuções Python síncronas com timeout curto e nenhum processo ativo no fim do turno.

## K. "Aplicar E, F e G; levantar o travessão duplo" (23/12/2026, texto integral)

Pode aprovar e aplicar os lotes E (113), F (6) e G (19) às cenas do Disco 1, atualizar o teste permanente para cobrir também as reticências do Disco 1, rodar os testes da nuvem e fazer commit e push em arquivo-completo — com apenas uma conferência antes de gravar o lote G:

1. No lote G, confirme que nenhuma das 7 falas é continuação de frase da caixa anterior (caso em que "..." no início está correto e deve ser mantido). Se houver alguma assim, deixe de fora e liste no retorno; aplique o restante normalmente.
2. Ainda neste mesmo turno, faça o levantamento e a leitura uma a uma das ~198 falas com travessão duplo ("——") nos dois discos (sem aplicar nada delas ainda):
   - Separe: inequívocas (JP com travessão comum 「──」/「――」 -> "—"), casos em que "——" ou prolongamento se justifica, e falas reservadas (fora do escopo).
   - Confira também se alguma troca mexe em quebra de linha ou número de caixas.
   - Traga aqui no chat a tabela de contagens, uma amostra por categoria e todos os casos de borda/dúvida para eu fechar o L5 de vez no próximo turno.

Lembrete: execuções Python síncronas com timeout curto e nenhum processo ativo no fim do turno.

## L. "Aplicar lotes H e I" (23/12/2026, texto integral)

Aplicar lotes H e I

(Resposta à pergunta: "Autoriza aplicar o lote H (186 falas) e as 17 trocas do lote I nos dois discos, mantendo as 56 de traço longo, com commit e push em `arquivo-completo`?")

## M. "Começar o L3 na nuvem" (23/12/2026, texto integral)

Pode começar o L3 na nuvem (somente leitura e propostas, sem aplicar nada às cenas ainda). Antes de ler o primeiro bloco, siga este padrão para todo o L3:

1. Mapa do L3: comece mostrando uma tabela curta com a divisão das 15.338 falas por rota do Disco 2 (quantas falas e quantos blocos por rota), para acompanharmos o avanço com clareza.
2. Tamanho dos blocos: trabalhe por rota inteira (para rotas menores) ou em blocos de ~1.000 a 1.500 falas sem cortar cena no meio.
3. Critério de conferência: além da naturalidade contra o JP, cumpra a conferência de sujeito, pronome e gênero contra EN e ES em todas as falas (para pegar trocas de sujeito como a grave do L2). Preserve integralmente as falas reservadas fora de escopo e não altere a pontuação já padronizada pelo L5 sem motivo claro.
4. Apresentação aqui no chat: traga TODAS as propostas do bloco diretamente na resposta (graves, médias e leves em tabelas curtas), com JP, atual, proposta e motivo objetivo — sem esconder propostas leves só em arquivo. Sinalize também qualquer título que afete o envpsp.tsv.
5. Já entregue o mapa das rotas e a leitura completa do bloco 1 neste mesmo turno.

Lembrete: execuções Python síncronas com timeout curto e nenhum processo ativo no fim do turno.

## N. "Aprovar e ler bloco 2" (23/12/2026, texto integral)

Aprovar e ler bloco 2

(Resposta à pergunta: "Aprova as 43 propostas do bloco 1 (com os 2 títulos no `envpsp.tsv` do Disco 2), para eu aplicar ao fonte, testar, enviar e seguir para a leitura do bloco 2 (Kuroneko, 1.254 falas)?")

## O. "Aprovar só bloco 2" (23/12/2026, texto integral)

Aprovar só bloco 2

(Resposta à pergunta: "Aprova as 27 propostas do bloco 2 (com o título também no `envpsp.tsv` do Disco 2), para eu aplicar ao fonte, testar, enviar e seguir para a leitura do bloco 3 (Saori, 1.117 falas)?" A leitura do bloco 3 não foi autorizada nesta resposta.)
