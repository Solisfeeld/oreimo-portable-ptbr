# Protocolo de Orquestração Assíncrona (Antigravity ↔ Claude Code)

Fluxo de trabalho assíncrono via GitHub Actions usando `anthropics/claude-code-action@v1` autenticado exclusivamente com `CLAUDE_CODE_OAUTH_TOKEN` (assinatura Claude Pro, limite de 25 turnos por execução).

## Trava de controle e branch de trabalho

- **Workflow ativo na branch `main`:** `.github/workflows/claude.yml` vive na branch padrão (`main`), exigência do GitHub Actions para eventos `issue_comment` e da validação do App do Claude.
- **Canal de trabalho:** usar sempre uma **Pull Request aberta** apontando para `arquivo-completo` (ex.: `orquestracao/claude` → `arquivo-completo`). Em PR aberta, a action faz commit e `git push` diretamente na mesma branch da PR, sem criar branches paralelas.
- **Trava liga/desliga (`claude-ativo`):** o workflow só executa se a PR/Issue estiver com a label `claude-ativo`. Sem a label, nenhuma menção dispara a action.
- **Segurança:** o bloqueio padrão para bots permanece ativo (`allowed_bots` não configurado), pois os comentários de orquestração são postados pela conta pessoal `Misticoon`.

## Regras permanentes (Antigravity e `@claude`)

### 1. Parada obrigatória para parte gráfica e máquina local
Sempre que qualquer etapa, proposta ou achado envolver **parte gráfica/visual/UI** (imagens, texturas `.gim`, telas, menus, Records, títulos ou elementos de interface) **ou** exigir **máquina local** (ISOs, `RES.DAT`, conferência de OBJ em memória, build local ou PPSSPP):
- **parar imediatamente**;
- **não avançar nem aplicar nada automaticamente**;
- **avisar o mantenedor** detalhando o que precisa ser decidido ou executado localmente antes de continuar.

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

## Papel do Antigravity (revisor / orquestrador)

Quando o mantenedor pedir para avançar a rodada:

1. Ler o último commit, o diff correspondente e o último comentário da PR/Issue.
2. Avaliar o progresso em relação ao escopo da rodada anterior, às regras permanentes acima e às regras do projeto (`CLAUDE.md`, `STATUS.md`).
3. Postar um comentário começando com `@claude` contendo **uma única tarefa bem delimitada**:
   - objetivo específico da rodada (em leitura: sub-lote de ~300 a 400 falas, 3 a 5 cenas inteiras);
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
