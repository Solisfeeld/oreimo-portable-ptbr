# Pedido do Mike — 12/12/2026 (manhã): complemento do prompt de 12/12 (§5–§14) e continuidade da reta final

Texto integral, como recebido. Completa `PROMPT_MIKE_12DEZ_OTIMIZACAO_ROTAS_SAVESTATES.md` (que chegou cortado no §5).

---

OREIMO — COMPLEMENTO DO PROMPT DE 12/12 E CONTINUIDADE DA RETA FINAL

Você informou que meu prompt anterior chegou incompleto, interrompido na seção 5, em "Preservação das condições".

Estou reenviando integralmente as seções 5 a 14.

Antes disso, registro que os resultados apresentados foram muito satisfatórios:

- D1: 34/34 finais alcançados.
- D2: 30/30 finais alcançados.
- Todos os 64 finais alcançados em jogo normal.
- Metodologia de ramificação com saves legítimos validada.
- Recuperação após interrupção comprovada.
- Economia estimada de 20 minutos nos seis finais GIFG, sem considerar os travamentos.
- AG21 reproduzido na ISO de entrega e comportamento correto confirmado na EXP.
- Integridade das ISOs oficiais preservada.
- Cartões isolados preservados.
- Aproximadamente 22 GiB livres.

Não repita nenhuma dessas atividades já concluídas e comprovadas.

Como você conseguiu utilizar os saves legítimos do próprio jogo para recuperar partidas e explorar ramificações, não precisa insistir na implementação de save states do PPSSPP se isso exigir trabalho desproporcional ou introduzir riscos.

Aplique as instruções seguintes conforme o estado atualizado do projeto. As referências aos finais anteriormente pendentes fazem parte do prompt original e não constituem uma ordem para repetir partidas concluídas.

5. VALIDAR OS SAVE STATES ANTES DA ADOÇÃO GENERALIZADA

Antes de utilizar essa metodologia em larga escala, realize uma validação controlada.

Confirme:

- Compatibilidade com a versão atual do PPSSPP.
- Compatibilidade com a ISO utilizada.
- Preservação da cena e do bloco.
- Preservação das variáveis.
- Preservação dos Records.
- Preservação das condições de ramificação.
- Preservação dos indicadores de progresso.
- Continuidade correta dos diálogos.
- Continuidade correta das escolhas.
- Funcionamento após reiniciar o emulador.
- Ausência de inconsistências no cartão isolado.
- Funcionamento dos saves legítimos posteriores.
- Correspondência do percurso restaurado com o roteiro esperado.

Mantenha cada save state associado à versão da ISO, à versão do emulador, à configuração relevante e ao estado correspondente do cartão isolado.

Tenha especial cuidado com a restauração de save states anteriores a alterações posteriores no cartão.

Quando necessário, restaure conjuntamente o cartão correspondente, preservando antes qualquer progresso legítimo posterior.

Nunca sobrescreva ou perca o progresso acumulado ao explorar alternativas.

Separe os estados de exploração dos estados consolidados de progresso.

Não utilize save states entre ISOs diferentes ou versões incompatíveis do PPSSPP sem validação específica.

Se essa metodologia apresentar inconsistências, abandone-a naquele contexto e utilize os saves legítimos do jogo.

6. MELHORAR A RECUPERAÇÃO APÓS TRAVAMENTOS

Não quero continuar perdendo partidas inteiras por causa de travamentos aleatórios.

No s105, apenas as quatro tentativas malsucedidas do DSAO_0105E consumiram aproximadamente 1h05min46s de gameplay.

Parte considerável desse tempo poderia potencialmente ser preservada mediante checkpoints intermediários.

Estabeleça uma estratégia eficiente:

- Se uma partida travar, recupere o último checkpoint válido.
- Confirme que o estado restaurado corresponde ao roteiro.
- Continue sem repetir os trechos já preservados.
- Se a recuperação apresentar problemas, utilize um checkpoint anterior.
- Se houver falhas recorrentes, registre a rota como temporariamente bloqueada.
- Continue as outras rotas independentes.
- Retorne posteriormente à rota problemática com uma investigação direcionada.

Não deixe oito finais aguardando indefinidamente porque um único final está apresentando travamentos.

Evite ciclos improdutivos de tentativas idênticas.

Os limites de tentativas devem existir, mas o esgotamento do limite de uma rota não deve necessariamente encerrar todo o lote.

Adapte o lote para registrar a falha, preservar o estado íntegro e continuar os demais percursos, desde que não exista uma dependência que impeça essa continuidade.

7. INVESTIGAR OBJETIVAMENTE OS TRAVAMENTOS DO PPSSPP

Os travamentos em telas pretas de transição precisam ser investigados de maneira proporcional ao impacto que estão causando.

Não presuma automaticamente que sejam defeitos exclusivos do PPSSPP, nem defeitos da tradução.

Avalie, quando pertinente:

- Versão do PPSSPP.
- Logs do emulador.
- Transições de cenas.
- Renderizador gráfico.
- Execução em software, OpenGL ou Vulkan, quando disponíveis.
- Velocidade de execução.
- Temporização dos comandos.
- Frequência de capturas.
- Interferência do monitoramento.
- Execução manual versus automatizada.
- Consumo de memória e recursos.
- Comportamento da ISO JP nas mesmas condições.
- Diferenças entre as ISOs experimentais e de referência.

Altere uma variável relevante por vez, para permitir conclusões confiáveis.

Aproveite os resultados das investigações anteriores.

Mantenha o intervalo de cinco minutos das capturas periódicas durante esperas, caso continue sendo a configuração mais adequada.

Não transforme essa investigação em uma nova auditoria interminável.

O objetivo imediato é reduzir as interrupções e concluir os testes restantes.

8. NÃO REPETIR TRECHOS JÁ VALIDADOS SEM NECESSIDADE

Quando um trecho já tiver sido percorrido e validado na mesma versão da ISO, aproveite essa evidência.

Não é necessário repetir integralmente um prefixo compartilhado somente para alcançar uma ramificação diferente, desde que:

- O checkpoint tenha sido obtido legitimamente.
- O estado relevante seja equivalente.
- A continuidade seja comprovada.
- A ramificação seja efetivamente executada no jogo.
- O percurso corresponda ao roteiro.
- O final seja realmente alcançado.
- Nenhuma condição relevante seja ignorada.

Não confunda análise estática com execução real.

Continue exigindo gameplay normal para comprovar o funcionamento das rotas.

Diferencie nos registros:

- Percurso integral desde o início.
- Percurso iniciado de um save legítimo.
- Ramificação iniciada de um save state validado.
- Recuperação após travamento.
- Inspeção estática.
- Teste específico de regressão.

Não apresente uma ramificação parcialmente executada como uma nova partida integral desde o início.

9. MANTER A ECONOMIA MÁXIMA DE TOKENS

Continue utilizando a metodologia de scripts autônomos e resultados consolidados que já estabelecemos.

Prefira:

- Preparar scripts completos.
- Executar lotes independentes.
- Processar dados localmente.
- Aguardar notificações de conclusão.
- Registrar checkpoints incrementalmente.
- Produzir relatórios consolidados.
- Intervir somente diante de exceções relevantes.
- Consultar apenas as partes necessárias dos logs.
- Evitar leituras repetidas.
- Reutilizar ferramentas existentes.
- Preservar a capacidade de retomada.

Não consuma tokens supervisionando individualmente operações que podem ser executadas e verificadas por scripts.

Os resultados completos devem permanecer disponíveis localmente.

A economia de tokens não deve reduzir a profundidade das verificações necessárias.

10. CONTROLAR O ARMAZENAMENTO

Os save states adicionais não devem provocar um novo acúmulo descontrolado de arquivos.

Estabeleça uma política de retenção:

- Preserve os checkpoints importantes de ramificação.
- Mantenha os estados periódicos recentes necessários à recuperação.
- Preserve os estados associados a defeitos que precisam ser investigados.
- Elimine estados temporários comprovadamente inúteis após consolidar o progresso legítimo.
- Não acumule indefinidamente centenas de save states redundantes.
- Preserve os saves legítimos e seus históricos necessários.
- Monitore o espaço disponível.
- Interrompa os lotes com segurança caso o espaço fique insuficiente.

Continue também a limpeza de imagens, scripts, capturas, logs, temporários e demais materiais comprovadamente inúteis, conforme a autorização e os critérios estabelecidos no meu prompt anterior de 21 seções.

Não apague evidências únicas, arquivos protegidos ou materiais necessários às minhas aprovações.

11. CONCLUIR OS FINAIS RESTANTES

Atualize a lista real de finais pendentes considerando os avanços do s106.

Aproveite imediatamente os checkpoints existentes.

Organize os percursos restantes de forma a minimizar a repetição de trechos compartilhados.

Priorize a conclusão de todos os finais ainda não alcançados.

Para cada final, registre:

- Identificador.
- Origem do checkpoint.
- Roteiro esperado.
- Cenas efetivamente percorridas.
- Condições relevantes.
- Correspondência com a lógica do jogo.
- Cena de encerramento alcançada.
- Save legítimo produzido.
- Evidências necessárias.
- Eventuais falhas ou recuperações.

Após concluir, atualize a tabela dos finais e a matriz de cobertura.

Verifique se alcançar todos os finais também resultou na cobertura de todas as cenas e ramificações necessárias.

Não considere automaticamente que 100% dos finais significa 100% de todos os conteúdos do jogo.

12. CONTINUAR ATÉ O FECHAMENTO DOS DOIS DISCOS

Depois da exploração dos finais, prossiga com as pendências restantes, incluindo:

- AG21 na ISO de entrega do D1.
- AG22 e os problemas de altura das caixas de diálogo.
- Validação conclusiva do ramo C.
- Cobertura individual dos diálogos dos sete "_JDAI".
- Variantes de Manami.
- Cenas e ramificações eventualmente não cobertas.
- Records, CGs e demais conteúdos desbloqueáveis.
- Verificações funcionais restantes.
- Pendências gráficas.
- Pendências editoriais.
- Preparação das correções para minha aprovação.
- Consolidação das versões experimentais.
- Preparação das futuras ISOs definitivas.

Confirme quais dessas atividades já foram concluídas antes de executá-las.

Não repita trabalhos encerrados.

Continue todas as atividades independentes enquanto aguarda minhas aprovações.

13. REGISTRAR A EFICIÊNCIA OBTIDA

Quero verificar objetivamente se essa metodologia está funcionando.

Quando houver dados suficientes, compare:

- Tempo médio por final.
- Tempo perdido por travamentos.
- Quantidade de trechos repetidos.
- Taxa de recuperação bem-sucedida.
- Quantidade de partidas concluídas.
- Cobertura obtida.
- Estabilidade dos save states.
- Consumo de armazenamento.
- Economia de operações de supervisão.
- Economia de tokens, caso exista uma métrica disponível.

Não invente números de economia.

O objetivo é demonstrar maior eficiência mantendo exatamente o mesmo padrão de qualidade.

14. CONTINUIDADE PERMANENTE

Registre essa metodologia nos documentos permanentes do projeto, especialmente no CLAUDE.md e nos documentos de retomada.

Mantenha os resultados atualizados incrementalmente.

Uma futura compactação de contexto, interrupção, suspensão do notebook ou renovação do limite não deve provocar perda dessas instruções.

Todas as autorizações, restrições e aprovações anteriores permanecem válidas.

Não modifique minhas ISOs oficiais, não altere meus saves pessoais, não fabrique progresso, não promova candidatas automaticamente e não publique nada.

Quero acelerar a conclusão do Oreimo eliminando repetições desnecessárias, não eliminando verificações necessárias.

Não quero uma nova rodada extensa de planejamento. Faça as adaptações pontuais necessárias, valide-as e continue efetivamente o trabalho.

---

COMPLEMENTO DIANTE DOS RESULTADOS ATUAIS

Agora que os 64 finais foram alcançados e o AG21 foi reproduzido, quero que concentre os esforços nas pendências reais que ainda impedem a conclusão definitiva dos dois discos.

A. Finalizar os cenários extras

- Investigue e confira as 19 falas curtas restantes dos "_JDAI".
- Valide a segunda variante de Manami.
- Confirme a situação atual das 878 caixas de diálogo anteriormente catalogadas e atualize o denominador caso a segunda variante acrescente caixas distintas.
- Verifique o ramo C e as seis falas condicionais, caso ainda estejam pendentes.
- Não considere essas verificações dispensáveis simplesmente porque foram classificadas como opcionais.

B. Encerrar a cobertura funcional

Atualize a matriz completa dos dois discos.

Identifique precisamente o que ainda não foi validado em relação a cenas, ramificações, Records, CGs, Fluxograma, Extras, menus, animações, áudio e demais funcionalidades.

Aproveite todas as evidências existentes.

Não repita indiscriminadamente os 64 finais.

Realize somente os testes adicionais necessários para cobrir as lacunas reais.

C. Encerrar as pendências editoriais e gráficas

Preserve e apresente para minha avaliação os itens mencionados:

- "_JDAI_0001A"@169 — "Ninguém quem?".
- "Aperte" versus "Pressione um botão".
- "Comentários das CGs 2".
- "Disc 2" (3214).
- Kanji 人生相談室 presente no ícone.

Apresente o contexto JP, EN e PT quando aplicável, incluindo a função, a localização e a justificativa de cada possível alteração.

Não modifique esses itens sem minha aprovação quando a decisão depender de preferência editorial ou estética.

Continue também as demais pendências anteriores, especialmente AG22 e os recursos gráficos aguardando conferência.

D. Continuar a limpeza profunda

O relatório informa que a limpeza ainda está aberta.

Continue eliminando efetivamente imagens, scripts, arquivos intermediários, capturas, duplicatas e outros materiais comprovadamente inúteis, conforme a autorização anterior.

Preserve todos os elementos necessários à construção, auditoria, reprodução, retomada e aprovação do projeto.

Não transforme a limpeza em um processo interminável.

E. Preparar o fechamento definitivo

Quero um inventário consolidado das pendências reais, distinguindo:

- Trabalhos concluídos.
- Defeitos comprovados ainda não corrigidos.
- Correções experimentais aguardando aprovação.
- Verificações ainda necessárias.
- Decisões que dependem exclusivamente de mim.
- Atividades necessárias à construção definitiva.
- Testes finais de regressão.

Utilize o índice de pendências existente, sem criar documentação redundante.

Quero saber exatamente o que falta para considerar cada disco concluído.

Não reabra etapas encerradas sem justificativa técnica concreta.

Mantenha a economia de tokens, os scripts autônomos, os checkpoints intermediários, as notificações de conclusão e o processamento local consolidado.

Não sacrifique absolutamente nada da qualidade, precisão, cobertura, fidelidade ou rigor.

Salve integralmente este complemento em um arquivo permanente do projeto e registre suas diretrizes no CLAUDE.md para evitar perdas em futuras compactações.

Continue autonomamente todas as atividades que não dependam da minha aprovação.

Prossiga agora.
