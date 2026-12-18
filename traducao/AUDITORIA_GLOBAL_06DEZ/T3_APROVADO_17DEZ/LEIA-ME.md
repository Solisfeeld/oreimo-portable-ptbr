# T-3 — "Comentários de CG 2" (D1 3213 e D2 3253) — APROVADO (alternativa A) e ENCERRADO (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_T3_APROVACAO_A_T4.md`. Apresentação: `AG/T3_COMENTARIOS_CG2_17DEZ/LEIA-ME.md`.

O nome 『ＣＧコメンタリーその２』 agora é **"Comentários de CG 2"** nas 6 ocorrências dos dois discos.

| Disco | Token | Antes | Depois |
|---|---|---|---|
| D1 | 3213 | Você completou as CGs de evento:_"Comentários **das CGs** 2" foi liberado. | Você completou as CGs de evento:_"Comentários **de CG** 2" foi liberado. |
| D2 | 3253 | (idem) | (idem) |

- **Preservadas:** as outras 4 ocorrências (D1 4714/4716, D2 4765/4767) já estavam corretas e não foram tocadas.
- **Aplicação nos `envpsp.tsv` oficiais**, só 1 linha por disco (pt + NT); backups em `PF/_HISTORICO/T3_ENVPSP_D1_D2_17DEZ/`:
  - D1: sha256 35d2a554 (estado depois do T-2) → dc29433d;
  - D2: cbe52fdf → 40a2af42.
- **Registros:**
  - D1: `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv` (T-2 + T-3).
  - D2: `traducao/disco2/APROVACOES_EDITORIAIS_D2_INTERFACE.tsv`, que é novo.
  - O `APROVACOES_EDITORIAIS_D2.tsv` é só dos arquivos de cena. O `teste_estado_d2_pos_A6.py` usa esse registro, e por isso ele não
    foi misturado.
- **Verificações** (`RESULTADO_T3_APLICACAO.json`):
  - envpsp.dat montado em memória como no construtor (D1 com fallback EN; D2 `--base-jp`; com o `envpsp_numeros.tsv`): mesma estrutura
    (D1 6.302, D2 6.237 tokens), e só o token alterado difere.
  - O estado anterior, com o patch do HUD, é igual ao envpsp da entrega do D1 (salvo os tokens 3215/4545 do T-2) e igual ao da EXP do D2
    de 07/12 (0 diferenças).
- **Sem conflito:**
  - T-2: o D1 3215/4545 continua "Pressione um botão".
  - T-8: 3213/3253 ficam fora das Dicas. A integração token a token, simulada, reproduz a v4 aprovada e preserva o T-2 e o T-3.
  - Outras aprovações: nenhuma outra aprovação toca o envpsp. O T-1 está em arquivo de cena; G-1…G-11 são texturas.
- **Build consolidado:** o D2 entra no build consolidado; o D1 só num build novo do D1 (a entrega 1ea0b2ba não muda). Nenhuma ISO foi
  construída. Conferência visual na ISO de teste consolidada.
