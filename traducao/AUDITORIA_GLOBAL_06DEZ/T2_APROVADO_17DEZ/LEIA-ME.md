# T-2 — "Pressione um botão" nos tokens 3215 e 4545 do D1 — APROVADO (alternativa A) e ENCERRADO (17/12/2026) — SOMENTE LEITURA

Aprovação: `AG/PROMPT_MIKE_17DEZ_T2_APROVACAO_A_T3.md` (texto integral). Apresentação: `AG/T2_APERTE_PRESSIONE_17DEZ/LEIA-ME.md`.

| Token (D1) | JP | Antes | Depois | Contexto |
|---|---|---|---|---|
| 3215 | ボタンを押してください | Aperte um botão. | **Pressione um botão** | depois do aviso de CGs completas (3213/3214) |
| 4545 | ボタンを押してください | Aperte um botão. | **Pressione um botão** | dados de instalação (4540–4547) |

- As outras 12 ocorrências (D1 14, 4667, 4710, 4728, 4741; D2 14, 3255, 4596, 4718, 4761, 4779, 4792) e as instruções com botão
  específico (por exemplo, 3214 "aperte □…") **não foram tocadas**.
- **Aplicado** no `traducao/disco1/sistema/envpsp.tsv` oficial, só as 2 linhas (pt + NT):
  - sha256 antes 8b699f83… → depois 35d2a554…;
  - backup em `PF/_HISTORICO/T2_ENVPSP_D1_17DEZ/envpsp.tsv`;
  - registro de aprovação humana: `traducao/disco1/APROVACOES_EDITORIAIS_D1.tsv` (novo).
- **Verificações** (`RESULTADO_T2_APLICACAO.json`):
  - envpsp.dat montado em memória como no construtor (com o `envpsp_numeros.tsv`): mesmos 6.302 tokens, e só 3215/4545 mudam.
  - Com o patch do HUD do quebra-blocos (`--hud` da A3; o padrão continua encontrado exatamente 1 vez), o resultado difere do envpsp da
    **entrega do D1 só nesses 2 tokens**.
  - Sem o patch, o TSV oficial difere da entrega só nos números 3133/3135, que são justamente os do HUD.
- **T-8, sem conflito:**
  - 3215/4545 estão fora dos 151 tokens das Dicas do D1 (285 nos dois discos).
  - A integração do T-8 (`t8_integrar_build_17dez.py`, troca token a token), simulada sobre o TSV novo, reproduz a v4 aprovada nas Dicas e
    mantém "Pressione um botão" nos 2 tokens.
  - O TSV completo guardado no `T8_APROVADO_V4_17DEZ/` é só referência e não deve ser copiado inteiro por cima do oficial.
- **Build consolidado:** a alteração está no TSV oficial e entra sozinha **num build novo do D1** (autorizado pelo Mike). A entrega atual
  (1ea0b2ba) não muda. Conferência no PPSSPP só na ISO de teste consolidada do D1, se houver.
- Nenhuma ISO foi construída.

Conteúdo: `LINHAS_APROVADAS_envpsp_D1.tsv`, `APROVACOES_EDITORIAIS_D1.tsv`, `RESULTADO_T2_APLICACAO.json`, `t2_aplicar_17dez.py`, `SHA256SUMS.txt`.
