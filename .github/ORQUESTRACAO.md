# Protocolo de Orquestração Assíncrona (Antigravity ↔ Claude Code)

Fluxo de trabalho assíncrono via GitHub Actions usando `anthropics/claude-code-action@v1` autenticado exclusivamente com `CLAUDE_CODE_OAUTH_TOKEN` (assinatura Claude Pro, limite de 20 turnos por execução).

## Trava de controle e branch de trabalho

- **Workflow ativo na branch `main`:** `.github/workflows/claude.yml` vive na branch padrão (`main`), exigência do GitHub Actions para eventos `issue_comment` e da validação do App do Claude.
- **Canal de trabalho:** usar sempre uma **Pull Request aberta** apontando para `arquivo-completo` (ex.: `orquestracao/claude` → `arquivo-completo`). Em PR aberta, a action faz commit e `git push` diretamente na mesma branch da PR, sem criar branches paralelas.
- **Trava liga/desliga (`claude-ativo`):** o workflow só executa se a PR/Issue estiver com a label `claude-ativo`. Sem a label, nenhuma menção dispara a action.
- **Segurança:** o bloqueio padrão para bots permanece ativo (`allowed_bots` não configurado), pois os comentários de orquestração são postados pela conta pessoal `Misticoon`.

## Papel do Antigravity (revisor / orquestrador)

Quando o mantenedor pedir para avançar a rodada:

1. Ler o último commit, o diff correspondente e o último comentário da PR/Issue.
2. Avaliar o progresso em relação ao escopo da rodada anterior e às regras do projeto (`CLAUDE.md`, `STATUS.md`).
3. Postar um comentário começando com `@claude` contendo **uma única tarefa bem delimitada**:
   - objetivo específico da rodada;
   - arquivos-alvo permitidos;
   - critérios de aceite objetivos;
   - pedido explícito para encerrar com commit, `git push` na mesma branch e resumo curto.

## Papel do `@claude` (executor)

Ao ser acionado em uma PR/Issue com a label `claude-ativo`:

1. Executar **apenas** o escopo pedido no último comentário, sem expandir a tarefa nem criar branches paralelas.
2. Rodar apenas as verificações rápidas pertinentes ao que foi alterado.
3. Fazer commit claro e `git push` na **mesma branch** da PR.
4. Responder no comentário com um resumo objetivo contendo:
   - **Commit:** hash do commit enviado;
   - **Arquivos alterados:** lista curta;
   - **Verificações:** o que foi rodado e o que passou (ou falhou);
   - **Bloqueios:** impedimentos ou decisões pendentes (se houver).

## Intervenção humana

- Qualquer comentário do mantenedor (`Misticoon`) tem **prioridade total** sobre instruções anteriores.
- Se o mantenedor remover a label `claude-ativo`, o fluxo fica **pausado** imediatamente até que a label seja adicionada novamente.
