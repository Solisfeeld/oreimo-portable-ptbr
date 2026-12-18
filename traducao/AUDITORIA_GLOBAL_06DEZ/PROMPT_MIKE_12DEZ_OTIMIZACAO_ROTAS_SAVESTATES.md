# Pedido do Mike — 12/12/2026 (madrugada), texto integral como recebido

> Observação: a mensagem chegou **interrompida no meio da seção 5** (termina em "Preservação das condições"). As seções 6 em diante,
> se existirem, não foram recebidas. O que segue é o texto exato recebido.

OREIMO — OTIMIZAÇÃO DA VALIDAÇÃO DAS ROTAS SEM QUALQUER PERDA DE QUALIDADE
Quero que continue o excelente trabalho que está realizando, mas precisamos melhorar a eficiência da exploração das rotas e da recuperação das partidas após travamentos.
Já temos os guias japoneses, a lógica interna dos jogos, os roteiros validados, os checkpoints, os registros das partidas e as ferramentas de automação.
Precisamos aproveitar melhor todos esses recursos.
Não autorizo qualquer redução na qualidade, precisão, cobertura, fidelidade ou rigor dos testes. Nem mesmo 0,001%. Quero eliminar trabalho redundante, não trabalho necessário.
Todas as instruções anteriores sobre economia de tokens, limpeza de arquivos inúteis, preservação do projeto e qualidade integral permanecem válidas.
1. PRESERVAR E APROVEITAR O LOTE ATUAL
O último relatório informa:

* D2: 30/30 cenas de encerramento alcançadas.
* D1: 23/34 na tabela consolidada, mais dois finais concluídos no s105, totalizando provisoriamente 25/34.
* Lote s106 em execução.
* Nove finais restantes do D1.
* DSAO_0105E apresentou quatro travamentos consecutivos no s105.
* Espaço livre de aproximadamente 24 GiB.

Confirme o estado atual, pois o lote pode ter avançado desde esse relatório.
Não interrompa uma partida que esteja progredindo normalmente.
Aplique as novas estratégias no próximo ponto seguro, aproveitando integralmente os resultados já obtidos.
Não repita finais concluídos e validados sem uma justificativa técnica concreta.
2. UTILIZAR OS GUIAS PARA OTIMIZAR OS PERCURSOS
Os guias disponíveis não devem servir apenas para identificar as escolhas necessárias para alcançar cada final.
Utilize-os também para determinar:

* Os caminhos mais curtos.
* Os trechos compartilhados entre rotas.
* Os pontos ideais de salvamento.
* As condições necessárias para cada ramificação.
* Os Records exigidos.
* Os estados das variáveis relevantes.
* As condições de desbloqueio.
* A ordem mais eficiente de exploração.
* Os checkpoints existentes que podem ser reutilizados.

Priorize os guias já armazenados em `traducao/AUDITORIA_GLOBAL_06DEZ/GUIAS_09DEZ/`.
Complemente com outras fontes somente quando necessário.
Cruze todas as informações com a lógica interna do jogo, os blocos OBJ e os roteiros existentes.
Não confie cegamente nos guias quando houver divergências com o comportamento real do jogo.
3. ORGANIZAR AS ROTAS COMO UMA ÁRVORE DE RAMIFICAÇÕES
Em vez de tratar cada final como uma partida completamente independente, identifique os prefixos compartilhados entre os roteiros restantes.
Analise especialmente os seis finais GIFG, caso ainda estejam pendentes.
Determine se eles compartilham caminhos, escolhas, condições ou estados que permitam aproveitar um mesmo checkpoint.
A estratégia desejada é:

1. Percorrer normalmente o trecho compartilhado.
2. Criar um checkpoint imediatamente antes da ramificação.
3. Explorar uma alternativa até o final.
4. Restaurar o checkpoint correspondente.
5. Explorar a alternativa seguinte.
6. Repetir até validar todas as ramificações.

Não presuma que duas partidas sejam equivalentes simplesmente porque chegaram à mesma cena.
Verifique também os estados relevantes, incluindo variáveis, Records, escolhas anteriores, condições sistêmicas e conteúdos desbloqueados.
Quando os estados forem diferentes, preserve essa distinção e execute os testes necessários.
Utilize a infraestrutura existente. Não desenvolva um novo sistema gigantesco se os scripts atuais puderem ser adaptados facilmente.
4. AUTORIZAÇÃO EXPRESSA PARA SAVE STATES AUXILIARES
Autorizo o uso controlado de save states do PPSSPP exclusivamente como mecanismo auxiliar de recuperação e exploração de ramificações legítimas.
Essa autorização não permite fabricar progresso, modificar variáveis, manipular flags, desbloquear artificialmente conteúdos ou alterar os requisitos originais do jogo.
Os save states devem ser produzidos durante partidas executadas normalmente.
Quero três níveis de preservação:
A. Saves legítimos do próprio jogo
Continuam sendo a referência permanente do progresso.
Devem ser preservados nos checkpoints oficiais do projeto.
B. Save states antes de ramificações
Podem ser utilizados para explorar escolhas diferentes sem repetir todos os trechos compartilhados.
C. Save states periódicos de recuperação
Podem ser utilizados para recuperar partidas interrompidas por travamentos, evitando perder 10, 20, 30 ou 40 minutos de execução.
Determine uma frequência adequada, considerando estabilidade, armazenamento e desempenho.
Avalie intervalos de alguns minutos e pontos naturais de transição, evitando criar save states desnecessariamente durante operações instáveis.
Não introduza uma frequência de salvamento que aumente os travamentos.
5. VALIDAR OS SAVE STATES ANTES DA ADOÇÃO GENERALIZADA
Antes de utilizar essa metodologia em larga escala, realize uma validação controlada.
Confirme:

* Compatibilidade com a versão atual do PPSSPP.
* Compatibilidade com a ISO utilizada.
* Preservação da cena e do bloco.
* Preservação das variáveis.
* Preservação dos Records.
* Preservação das condições
