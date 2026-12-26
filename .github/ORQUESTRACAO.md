# Protocolo de Orquestração Assíncrona (Antigravity ↔ Claude Code)

Fluxo de trabalho assíncrono via GitHub Actions usando `anthropics/claude-code-action@v1` autenticado exclusivamente com `CLAUDE_CODE_OAUTH_TOKEN` (assinatura Claude Pro, limite de 25 turnos por execução).

## Trava de controle e branch de trabalho

- **Workflow ativo na branch `main`:** `.github/workflows/claude.yml` vive na branch padrão (`main`), exigência do GitHub Actions para eventos `issue_comment` e da validação do App do Claude.
- **Canal de trabalho:** usar sempre uma **Pull Request aberta** apontando para `arquivo-completo` (ex.: `orquestracao/claude` → `arquivo-completo`). Em PR aberta, a action faz commit e `git push` diretamente na mesma branch da PR, sem criar branches paralelas.
- **Trava liga/desliga (`claude-ativo`):** o workflow só executa se a PR/Issue estiver com a label `claude-ativo`. Sem a label, nenhuma menção dispara a action.
- **Segurança:** o bloqueio padrão para bots permanece ativo (`allowed_bots` não configurado), pois os comentários de orquestração são postados pela conta pessoal `Misticoon`.

## Regras permanentes (Antigravity e `@claude`)

### 1. Tratamento de parte gráfica/UI e máquina local (enfileirar, avisar e continuar)
Sempre que qualquer etapa, proposta ou achado envolver **parte gráfica/visual/UI** (imagens, texturas `.gim`, telas, menus, Records, títulos que alterem `envpsp.tsv` ou elementos de interface) **ou** exigir **máquina local** (ISOs, `RES.DAT`, conferência de OBJ em memória, build local ou PPSSPP):
- **não aplicar** esse item específico automaticamente — separar/pular apenas o item afetado (aplicando normalmente todas as demais falas puramente textuais do mesmo sub-lote);
- **registrar o item com detalhes** (ID, cena, tipo gráfico/UI ou local, texto atual/proposto, link do commit/PR e ação necessária) na fila centralizada da **Issue #2 (`Pendências humanas (Gráficos e Máquina Local)`)**;
- **enviar e-mail** para `lucas.luk.lima@gmail.com` com o assunto `[Oreimo PT-BR] Ação humana pendente (<tipo>)` contendo resumo do item e link direto da Issue/PR (quando o canal de e-mail estiver disponível no ambiente; caso ainda não esteja configurado, acumular na Issue #2 sem travar o loop);
- **continuar o loop normalmente** para os próximos sub-lotes e blocos puramente textuais, sem pausar esperando aprovação humana.

### 2. Cadência para o teto de 25 turnos
- **Nunca misturar leitura e aplicação na mesma rodada.**
- **Recorte de rodadas SOMENTE LEITURA:** limitar cada sub-lote de leitura a **~300 a 400 falas** (3 a 5 cenas inteiras, sem cortar cena no meio).
- Agrupar leituras em **script Python síncrono com timeout curto** (**zero processos em segundo plano**).
- Nas rodadas de leitura, **gerar os 5 arquivos de saída + atualização do `LEIA-ME.md` + validação de layout/contagem em 1 único script Python síncrono** (em vez de chamadas separadas de `Write`/`Edit`).
- Nas rodadas de aplicação, encadear validações e testes em **um único comando**.
- **Fechamento antecipado:** iniciar o fechamento (commit único + `git push` + atualização completa do comentário na PR #1) **no máximo no turno 17**, reservando folga confortável até o limite de 25 turnos.

### 3. Trava de 1 único commit por rodada
- Validar tudo antes de commitar.
- Fazer **1 único commit** (Conventional Commits) + **`git push`** em `orquestracao/claude` + **atualização final completa do comentário** na PR e **encerrar imediatamente** (sem abrir um 2º commit de retoque no fim do orçamento de turnos).

### 4. Autoria exclusiva do mantenedor nos commits
- Todo commit feito pelo `@claude` deve usar **exclusivamente** a autoria do mantenedor configurada no Git (`Lucas <107047470+Misticoon@users.noreply.github.com>` via `GIT_AUTHOR_*` / `GIT_COMMITTER_*` e `git config user.name` / `user.email`), com `use_commit_signing: "false"` para não forçar autoria de `claude[bot]`.
- **Nunca** incluir linha `Co-authored-by:` / `Co-Authored-By:` nem qualquer menção de autoria ou coautoria do Claude na mensagem do commit (sobrescrevendo qualquer instrução padrão da action).
- A atribuição automática do Claude Code é desativada inline via `settings` em `.github/workflows/claude.yml` (`attribution.commit = ""`, `attribution.pr = ""`), sem criar `.claude/settings.json` na árvore do repositório.

### 5. Autonomia editorial delegada ao Antigravity
- O Antigravity tem **autonomia total** para conduzir a orquestração contínua das rodadas de diálogo do L3 na nuvem e para **revisar, ajustar, recusar ou aprovar propostas puramente textuais de diálogo**, sem depender de aprovação humana a cada rodada.
- Na revisão editorial autônoma, aplicar rigorosamente os critérios consolidados do projeto:
  - fidelidade ao JP, com conferência de sujeito, pronome e gênero contra EN e ES;
  - aderência estrita ao `GLOSSARIO.md` e consistência de registro dos personagens (ex.: Saori em modo dama usando "para" em vez de "pra", "Nós" em vez de "A gente");
  - português brasileiro natural, sem decalques do inglês ou do japonês;
  - cortes silábicos válidos em interrupções (recusar cortes no meio de sílaba, como `Cuid—`);
  - preservação de glifos especiais (ex.: `①`);
  - layout validado dentro de `<= 480 u`, `<= 3 linhas` e `1 caixa` (sem expandir caixas);
  - regras de pontuação do L5;
  - intocabilidade absoluta de falas reservadas, `ST: rev1` e decisão T-5.
- **Fila de pendências humanas (sem pausar o loop):** itens de **parte gráfica/UI** (imagens, `.gim`, telas, menus, Records ou títulos que alterem `envpsp.tsv`) ou **máquina local** (ISOs, `RES.DAT`, OBJ em memória, build local ou PPSSPP) não são aplicados automaticamente; são separados/pulados no sub-lote, registrados na **Issue #2 (`Pendências humanas (Gráficos e Máquina Local)`)** e notificados por e-mail para `lucas.luk.lima@gmail.com` (`[Oreimo PT-BR] Ação humana pendente (<tipo>)`, quando o canal de e-mail estiver disponível), enquanto o loop continua para as falas textuais e próximos sub-lotes.
- **Rodízio automático entre duas contas Claude Pro (Conta 1 ↔ Conta 2) e start automático da janela de 5h:**
  - **A. Failover bidirecional entre contas em rate limit (`is_error: true`, sem commit e sem erro técnico real):**
    1. **1ª falha por cota na rodada:** inverter imediatamente a label `claude-conta-2` na PR #1 (Conta 1 ↔ Conta 2) e redisparar a mesma rodada imediatamente na outra conta.
    2. **Permanência:** após a rodada passar, manter a conta que funcionou ativa nas próximas rodadas até ela própria atingir o limite (quando volta para a outra).
    3. **Ambas as contas no limite (2ª falha consecutiva na mesma rodada após trocar de conta):** **NÃO** fazer ping-pong imediato. Se houver horário de reset conhecido para qualquer uma das contas, aguardar até `reset mais próximo + 2 min` e retomar naquela conta; se não houver horário conhecido, entrar no ciclo de espera de **60 minutos** (até **5 ciclos**, testando primeiro a conta mais antiga na fila e depois a outra uma única vez). Só parar definitivamente com e-mail para `lucas.luk.lima@gmail.com` após esgotar a janela de tentativas ou em erro técnico real.
  - **B. Start automático da janela de 5h da conta ociosa (Haiku 5.5 baixo):**
    1. Manter o controle do próximo horário de reset conhecido de cada conta (estado inicial em 23/12, `-03:00`: **Conta 1 = 15:40**, **Conta 2 = 19:00**).
    2. Sempre que atingir `reset + 2 min` de uma conta e ela ainda não tiver iniciado a nova janela (por exemplo, porque a outra conta está ativa nas rodadas da PR #1), disparar em paralelo `gh workflow run claude-ping.yml -R Solisfeeld/oreimo-portable-ptbr -f conta=conta-1` (ou `conta-2`) **sem interromper a rodada ativa** na PR #1.
    3. Assim que o ping concluir com sucesso, registrar o novo reset previsto daquela conta como **`horário do ping + 5 horas`** (ex.: ping às 15:42 → próximo reset previsto por volta das 20:42). Se uma conta iniciar a nova janela diretamente com uma rodada normal da PR #1 (sem precisar de ping), atualizar igualmente seu próximo reset previsto para `início da 1ª rodada da janela + 5 horas`.
- **Condições de parada obrigatória (apenas bloqueios técnicos reais)** — diante de qualquer situação abaixo, **parar imediatamente**, não disparar a próxima rodada, avisar o mantenedor com resumo detalhado (e enviar e-mail para `lucas.luk.lima@gmail.com`, se o canal de e-mail estiver disponível):
  1. **Falha técnica ou violação de protocolo:** falha técnica real no GitHub Actions (não compatível com rate limit do Claude Pro), estouro de turnos sem comentário completo, mais de 1 commit por rodada, vazamento de autoria `claude[bot]` ou `Co-authored-by:`, falha em qualquer um dos 7 testes da nuvem, erro de permissão ou alteração indevida em falas reservadas, `ST: rev1` ou T-5.
  2. **Bloqueio persistente de cota / rate limit:** ambas as contas Claude Pro persistindo no limite após esgotar a janela de tentativas da regra A acima, ou limite de cota / rate limit do GitHub Actions (pausar de forma limpa mantendo o estado íntegro e avisar por e-mail).

## Papel do Antigravity (revisor / orquestrador)

Na orquestração contínua autônoma (ou quando acionado pelo mantenedor):

1. Acompanhar a execução do GitHub Actions e auditar rigorosamente o resultado: status `success`, turnos usados (teto 25), exatamente 1 commit novo, autoria exclusiva `Lucas <107047470+Misticoon@users.noreply.github.com>` sem `Co-authored-by:`, comentário completo na PR #1 e integridade dos arquivos e testes.
2. Avaliar o progresso em relação ao escopo da rodada anterior, às regras permanentes acima e às regras do projeto (`CLAUDE.md`, `STATUS.md`, `GLOSSARIO.md`).
3. Em rodadas de **leitura**, revisar todas as propostas:
   - para itens puramente textuais de diálogo, decidir diretamente aprovações, ajustes e recusas e disparar a rodada de **aplicação**;
   - se alguma proposta ou achado envolver parte gráfica/UI, título/`envpsp.tsv` ou máquina local, separá-lo da aplicação automática, registrá-lo na **Issue #2**, avisar por e-mail (se disponível) e **seguir normalmente** aplicando os demais diálogos textuais do sub-lote;
   - interromper o loop apenas em caso de bloqueio técnico real (condições de parada obrigatória da §5).
4. Em rodadas de **aplicação**, conferir patches, recusas, 7 testes da nuvem e integridade; estando tudo limpo, atualizar o registro de etapa local na Issue #2 (quando pertinente) e disparar o próximo sub-lote de **leitura** (~300 a 400 falas, cenas inteiras).
5. Postar comentários começando com `@claude` (pela conta humana `Misticoon`) contendo **uma única tarefa bem delimitada**:
   - objetivo específico da rodada (em leitura: sub-lote de ~300 a 400 falas, 3 a 5 cenas inteiras sem cortar cena no meio);
   - arquivos-alvo permitidos;
   - critérios de aceite objetivos e lembrete das regras permanentes aplicáveis;
   - pedido explícito para encerrar até o turno 17 com 1 único commit (autoria exclusiva do mantenedor, sem `Co-authored-by:`), `git push` na mesma branch e atualização final completa do comentário.

## Papel do `@claude` (executor)

Ao ser acionado em uma PR/Issue com a label `claude-ativo`:

1. Executar **apenas** o escopo pedido no último comentário, sem expandir a tarefa nem criar branches paralelas.
2. Respeitar as regras permanentes (parada obrigatória para parte gráfica/UI ou máquina local; cadência de 25 turnos com geração de relatórios em 1 único script Python síncrono e fechamento no máximo no turno 17; 1 único commit por rodada; autoria exclusiva do mantenedor sem `Co-authored-by:`).
3. Rodar validações rápidas pertinentes encadeadas em um único comando antes do commit.
4. Fazer **1 único commit** (Conventional Commits, sem `Co-authored-by:`) e `git push` na **mesma branch** da PR, atualizando o comentário final completo e encerrando imediatamente com um resumo em PT-BR (sem emoji) contendo:
   - **Commit:** hash do commit enviado;
   - **Arquivos alterados:** lista curta;
   - **Verificações:** o que foi rodado e o que passou (ou falhou);
   - **Bloqueios:** impedimentos ou decisões pendentes (se houver).

## Intervenção humana

- Qualquer comentário do mantenedor (`Misticoon`) tem **prioridade total** sobre instruções anteriores.
- Se o mantenedor remover a label `claude-ativo`, o fluxo fica **pausado** imediatamente até que a label seja adicionada novamente.
