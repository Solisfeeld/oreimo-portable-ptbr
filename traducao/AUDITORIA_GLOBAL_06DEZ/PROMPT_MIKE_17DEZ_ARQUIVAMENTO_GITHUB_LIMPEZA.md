# Pedido do Mike — 17/12/2026, ≈ 23h00 (horário local): suspensão, arquivamento no GitHub e limpeza

Texto integral, extraído do histórico da sessão (mensagem de 2026-12-18T02:00:32Z):

> Decidi suspender por tempo indeterminado o projeto OREIMO. Não quero continuar a tradução, as auditorias ou as correções neste momento.
>
> Quero arquivar integralmente o projeto no GitHub e, depois de confirmar que tudo está preservado e recuperável, apagar todos os arquivos locais relacionados ao OREIMO do meu notebook, inclusive o PPSSPP.
>
> **1. Preservação integral do projeto**
>
> Utilize o repositório privado do GitHub existente ou, caso não exista, crie um repositório privado.
>
> Preserve tudo que for necessário para retomar o projeto futuramente, incluindo:
>
> - Traduções completas dos discos D1 e D2.
> - Scripts, ferramentas, dependências e procedimentos de construção.
> - Fontes, recursos gráficos e arquivos editáveis cuja preservação no repositório seja autorizada.
> - Versões aprovadas e respectivas evidências.
> - Manifestos, patches, índices de pendências e registros de decisões.
> - Auditorias completas, propostas linguísticas e resultados dos testes.
> - Capturas de tela, comparações, relatórios e materiais de conferência.
> - Saves, save states, configurações do PPSSPP e cartões de memória relacionados ao projeto.
> - Backups relevantes, históricos de alterações e versões anteriores.
> - Arquivos de documentação, CLAUDE.md, STATUS.md, RETOMADA.md e demais instruções.
> - Todos os prompts importantes e decisões já tomadas.
> - Arquivos não rastreados pelo Git, arquivos ignorados e materiais armazenados fora da pasta principal que sejam necessários à continuidade.
>
> **2. Pasta "Ore Imagens"**
>
> Localize também a pasta intitulada `Ore Imagens`, que contém as imagens dos problemas que identifiquei.
>
> Preserve integralmente esse material no repositório, mantendo os nomes, a organização e a qualidade original dos arquivos.
>
> Não deixe essa pasta de fora do commit e do push.
>
> **3. Estado atual e retomada futura**
>
> Crie um documento principal chamado `RETOMADA_COMPLETA_OREIMO.md`, que permita a outro assistente de IA continuar o projeto sem depender das conversas anteriores.
>
> Documente:
>
> - Histórico e objetivo do projeto.
> - Estrutura completa das pastas.
> - Estado atual de cada disco.
> - Tudo que foi aprovado, corrigido e testado.
> - Tudo que ainda está pendente.
> - Estado do T-5, T-8, G-12, G-13 e das auditorias linguísticas.
> - As 80 propostas linguísticas, as 60 propostas de pontuação e os demais itens ainda não decididos.
> - O último pedido enviado e se ele chegou a ser executado.
> - Regras editoriais, gráficas, tipográficas e técnicas.
> - Metodologias aprovadas.
> - Versões exatas dos programas e dependências.
> - Procedimento completo para reinstalar e configurar o PPSSPP.
> - Procedimento para restaurar o projeto, executar testes e reconstruir os dois discos.
> - Próximo passo recomendado quando o projeto for retomado.
>
> Não transforme propostas pendentes em aprovações. Preserve fielmente o estado em que o trabalho foi interrompido.
>
> **4. GitHub: commit e push**
>
> - Examine todos os arquivos rastreados, não rastreados e ignorados.
> - Identifique arquivos grandes e utilize Git LFS quando adequado, verificando os limites e o armazenamento disponíveis.
> - Preserve o histórico existente.
> - Não exponha senhas, tokens, chaves privadas ou credenciais.
> - Não publique arquivos comerciais ou protegidos cuja inclusão não seja autorizada. Preserve patches reproduzíveis, hashes, instruções e dados necessários à reconstrução a partir das cópias originais legítimas.
> - Se algum arquivo indispensável não puder ser preservado no GitHub, informe claramente o impedimento e interrompa a exclusão local.
> - Faça todos os commits necessários e o push efetivo para o GitHub.
> - Crie uma identificação clara do arquivamento, como a tag `OREIMO_ARQUIVAMENTO_COMPLETO`.
>
> **5. Verificação obrigatória antes de apagar qualquer arquivo**
>
> Esta é a etapa mais importante.
>
> Não considere o backup concluído apenas porque o Git informou que o push foi bem-sucedido.
>
> - Confirme os commits, branches e tags no repositório remoto.
> - Faça um clone novo diretamente do GitHub em uma pasta temporária independente.
> - Confirme que todos os objetos Git LFS foram efetivamente baixados, e não apenas seus ponteiros.
> - Compare os arquivos recuperados com os arquivos originais por SHA-256.
> - Confira se os materiais aprovados, os backups necessários, os saves e a pasta `Ore Imagens` estão presentes.
> - Verifique se a documentação permite reproduzir o ambiente e retomar o trabalho.
> - Gere um relatório de integridade e um inventário de eventuais arquivos excluídos do backup.
>
> Se houver qualquer arquivo indispensável ausente, erro de recuperação, limitação de armazenamento ou dúvida sobre a continuidade do projeto, **NÃO APAGUE NADA**.
>
> **6. Limpeza definitiva do notebook**
>
> Somente depois de concluir todas as verificações acima, apresente o relatório final e solicite minha confirmação explícita para a exclusão definitiva.
>
> Após essa confirmação:
>
> - Encerre todos os processos relacionados ao OREIMO.
> - Apague integralmente a pasta local do projeto.
> - Apague as cópias locais, backups, ISOs, arquivos temporários e materiais relacionados que já estejam devidamente preservados.
> - Apague a pasta `Ore Imagens` original, após confirmar sua recuperação pelo GitHub.
> - Remova o PPSSPP, incluindo as configurações, caches e saves específicos do OREIMO já preservados.
> - Apague a pasta temporária utilizada na verificação.
> - Não apague arquivos pessoais, outros jogos ou projetos não relacionados.
> - Informe quanto espaço foi liberado.
>
> **7. Entrega final**
>
> Apresente:
>
> - Link do repositório privado no GitHub.
> - Hash do último commit.
> - Tag de arquivamento.
> - Relatório de integridade do backup.
> - Instruções para recuperação futura.
> - Relação dos arquivos locais apagados.
> - Confirmação de que nenhum processo ficou rodando.
>
> Não continue nenhuma tarefa de tradução. O objetivo agora é exclusivamente preservar o projeto para uma eventual retomada futura e realizar a limpeza completa do notebook.
>
> Quero conseguir recuperar o projeto daqui a meses ou anos, mesmo sem nenhum dos arquivos atualmente existentes no computador.

## Complemento do Mike durante a execução (17/12, ≈ 23h05)

> O repositório já existe: https://github.com/Solisfeeld/oreimo-portable-ptbr.git

## Respostas do Mike às 4 perguntas (17/12, ≈ 23h10)

O Claude informou que o repositório é PÚBLICO (API do GitHub: `private: false`, GitHub Pages ativo) e perguntou:

1. Onde arquivar → **"Tornar o atual privado"** (o oreimo-portable-ptbr passa a privado; arquivo num ramo separado; o site do GitHub Pages provavelmente sai do ar).
2. Evidências volumosas (≈ 23,6 GiB) → **"Anexos de release (Recomendado)"**: núcleo no repositório + evidências em pacotes .tar sem perda (< 2 GiB cada) como anexos de uma release privada; gh baixado numa pasta do usuário, sem sudo, e login autorizado pelo Mike no navegador.
3. ISOs originais e geradas, arquivos extraídos (conteúdo comercial, não vão ao GitHub) → **"Pode apagar as cópias. Não vou guardar nada! Se eu precisar das versões estrangeiras para continuar, deixa tudo documentado!"**
4. Arquivos de cena (PT + JP/EN), capturas e comparações num repositório PRIVADO → **"Sim, no privado (Recomendado)"**.

## Complemento do Mike (17/12, ≈ 23h10) — texto integral

> Confirmo as opções que selecionei. Complemente o procedimento de arquivamento com as seguintes instruções:
> 1. Repositório privado
>
> * Torne o repositório `Solisfeeld/oreimo-portable-ptbr` privado antes de enviar os arquivos.
> * Estou ciente de que o site do GitHub Pages poderá sair do ar.
> * Preserve também todos os arquivos, configurações e procedimentos necessários para restaurar o site futuramente.
> * Confirme que nenhum arquivo novo do arquivamento ficará publicamente acessível.
>
> 2. Arquivos volumosos
>
> * Utilize anexos de releases privadas para guardar os arquivos volumosos cuja preservação seja autorizada.
> * Organize os arquivos compactados por categorias, respeitando os limites do GitHub.
> * Crie inventários, hashes SHA-256 e um script que permita baixar, verificar e restaurar automaticamente todos os pacotes.
> * Inclua integralmente a pasta `Ore Imagens`.
> * Não gere cobranças adicionais sem minha autorização.
>
> 3. ISOs originais e reconstrução
> Confirmo que não quero guardar localmente nenhuma ISO.
> Antes da exclusão, documente detalhadamente as quatro ISOs originais:
>
> * Nome completo.
> * Idioma.
> * Região, identificação e versão do jogo.
> * Tamanho exato.
> * MD5 e SHA-256.
> * Qual ISO serve de base para cada disco e processo de tradução.
> * Procedimento para verificar a compatibilidade de uma cópia legítima obtida futuramente.
>
> Preserve os scripts, patches, configurações e procedimentos necessários para reproduzir a última versão aprovada dos dois discos a partir dessas ISOs.
> Garanta que nenhum trabalho autoral da tradução seja perdido por depender de arquivos extraídos ou ISOs que serão apagados. Caso exista essa dependência, resolva-a antes da exclusão.
> 4. Autorização excepcional de arquivamento
> Autorizo a alteração da regra permanente nº 5 exclusivamente para este arquivamento privado dos materiais cuja preservação seja permitida. Não publique conteúdo comercial sem autorização.
> Preserve as traduções autorais, os índices e os dados de reconstrução mesmo quando os recursos originais precisarem ser obtidos novamente.
> 5. Verificação final
> Não basta confirmar o commit e o push.
> Baixe novamente todos os arquivos do GitHub, incluindo os anexos das releases e os objetos LFS, e comprove a integridade do material recuperado.
> Confirme que nenhuma etapa futura dependerá de arquivos exclusivos do notebook, exceto as ISOs originais cuja exclusão autorizei conscientemente.
> Preserve todas as instruções anteriores sobre a documentação, a retomada futura e a limpeza completa.
> Não continue a tradução. Não deixe pendências de arquivamento. Apresente o relatório final e aguarde minha confirmação para apagar os arquivos locais.
> Quero que, futuramente, seja suficiente recuperar o repositório, baixar os respectivos anexos, disponibilizar as ISOs originais compatíveis e retomar o projeto exatamente de onde parei.

## Mensagens seguintes do Mike (texto integral)

- 17/12, ≈ 23h50: "pronto" (login do gh aprovado em 18/12, 00h07, conta Misticoon; repositório tornado PRIVADO às 00h08, conferido: API/página/Pages = 404 sem login).
- 18/12, ≈ 00h08: "Feito. além disso, autorizo usar o token" (o token de `Solisfeeld Development.txt` NÃO foi lido nem usado: o login do gh bastou).
- 18/12, ≈ 00h15: "Eu retiro as travas, faça o que tem que fazer e termine" — limite diário de horário suspenso para esta tarefa de arquivamento.
