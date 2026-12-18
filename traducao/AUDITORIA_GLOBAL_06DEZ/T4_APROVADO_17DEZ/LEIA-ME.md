# T-4 — aviso 3214 (D1) / 3254 (D2): "no Disc 2" e "Bônus de conexão de dados" — APROVADO (alternativa B) e ENCERRADO (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_T4_APROVACAO_B_T5.md`. Apresentação: `AG/T4_DISC2_BONUS_17DEZ/LEIA-ME.md`.

| | Texto (D1 3214 = D2 3254) |
|---|---|
| Antes | Ao ver uma CG de evento, aperte □ para reproduzir.＿※Fazendo a "Conexão de dados" com o Disc 2_neste estado, o "Bônus de Integração" é liberado. |
| Depois | Ao ver uma CG de evento, aperte □ para reproduzir.＿※Neste estado, fazendo a "Conexão de dados" no Disc 2,_o "Bônus de conexão de dados" é liberado. |

- **O que muda:** só as linhas 2–3. A quebra `_` fica no mesmo ponto do JP (depois de すると), e o 『データ連動特典』 passa a ter o mesmo
  nome nos 14 tokens.
- **O que não muda:** a 1ª linha (botão □) e "Disc 2", confirmados pelo Mike.
- **Aplicação nos `envpsp.tsv` oficiais**, só 1 linha por disco (pt + NT); backups em `PF/_HISTORICO/T4_ENVPSP_D1_D2_17DEZ/`:
  - D1: sha256 dc29433d (estado depois do T-3) → 656d4d89;
  - D2: 40a2af42 (estado depois do T-3) → c3df9080.
- **Registros:** `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv` e `traducao/disco2/APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`.
- **Verificações** (`RESULTADO_T4_APLICACAO.json`):
  - envpsp.dat montado em memória como no construtor: mesma estrutura (D1 6.302, D2 6.237 tokens), e só 3214/3254 diferem.
  - O estado anterior, com o HUD, difere da entrega do D1 só em 3213/3215/4545 (T-3/T-2) e da EXP do D2 só em 3253 (T-3).
- **Compatibilidade:**
  - T-2: preservado.
  - T-3: 3213/3253 preservados.
  - T-8: 3214/3254 ficam fora das Dicas; a integração simulada reproduz a v4 e mantém T-2/T-3/T-4.
  - As larguras estimadas pela captura s97 (318 e 241 px) cabem na faixa de 480 px.
- **Build consolidado:** o D2 entra no build consolidado; o D1 só num build novo do D1 (a entrega 1ea0b2ba não muda). Nenhuma ISO foi
  construída. Conferência visual na ISO de teste consolidada.
