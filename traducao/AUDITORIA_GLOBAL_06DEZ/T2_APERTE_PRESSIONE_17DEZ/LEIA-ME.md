# T-2 — "Aperte um botão." × "Pressione um botão" (D1) — apresentação para decisão (17/12/2026)

Pedido: `AG/PROMPT_MIKE_17DEZ_T1_APROVACAO_D_T2.md`. Origem: `AG/CONFERENCIA_MIKE_12DEZ_EDITORIAL/LEIA-ME.md` §2.
**Estado: aguardando a escolha do Mike.** Nada foi alterado. Os textos abaixo foram lidos nos `envpsp.tsv` oficiais dos dois discos em 17/12.

## O texto

- **JP:** 「ボタンを押してください」 ("aperte/pressione um botão, por favor"), sem ponto final.
- **EN:** "Button to continue."
- É o aviso que espera um botão depois de uma mensagem do sistema.
- O mesmo JP aparece em **14 tokens** (7 por disco). O PT está assim:

| Disco | Token | Mensagem anterior (contexto) | PT vigente |
|---|---|---|---|
| D1 | 14 | 12/13: falha ao carregar da mídia / dados de instalação inválidos → carrega só do UMD | Pressione um botão |
| D1 | **3215** | 3213/3214: "Você completou as CGs de evento: 'Comentários das CGs 2' foi liberado…" (visto no jogo em 11/12) | **Aperte um botão.** |
| D1 | **4545** | 4540–4547: dados de instalação ("Usar dados de instalação" ligado etc.) | **Aperte um botão.** |
| D1 | 4667 | gerenciamento de dados | Pressione um botão |
| D1 | 4710 | 4705–4709: Conexão de dados / transferência de save | Pressione um botão |
| D1 | 4728 | dados salvos | Pressione um botão |
| D1 | 4741 | 4738–4740: erros / "Leitura dos dados salvos concluída." | Pressione um botão |
| D2 | 14, 3255, 4596, 4718, 4761, 4779, 4792 | os mesmos contextos (o 3255 é o mesmo aviso de CGs completas do 3215 do D1) | Pressione um botão |

- **A diferença está só no D1:** 2 de 7 tokens usam outro verbo e têm ponto final; o JP não tem ponto. No D2 os 7 já são uniformes.
- O mesmo aviso de CGs completas aparece no D1 como "Aperte um botão." e no D2 como "Pressione um botão". Quem joga os dois discos vê a
  diferença.

## Alternativas

| Opção | O que muda | Leitura |
|---|---|---|
| **A** (recomendada) | D1 3215 e 4545 → **"Pressione um botão"** (sem ponto) | 2 tokens; os 14 ficam iguais nos dois discos; nada muda no D2 |
| B | os outros 12 → "Aperte um botão" (sem ponto) | 12 tokens, inclusive os 7 do D2, que hoje estão uniformes; mesmo efeito final, custo e risco maiores |
| C | manter | o D1 continua inconsistente |

- "Aperte" e "Pressione" são igualmente fiéis a 「押してください」. A recomendação da A vem só da coerência (12 de 14 já usam
  "Pressione") e do JP sem ponto.
- O verbo "aperte" continua nas instruções com botão específico (por exemplo, 3214 "aperte □ para reproduzir"). Isso é outro tipo de frase
  e fica como está.
- **Aplicação (só depois da sua escolha):**
  - A e C não tocam no D2.
  - A A muda 2 tokens no `traducao/disco1/sistema/envpsp.tsv` oficial, com backup e NT. Entra **só num build novo do D1**; a entrega
    atual (1ea0b2ba) não muda.
  - A integração do T-8 não conflita: ela troca só os 285 tokens das Dicas, um a um, e 3215/4545 estão fora desse conjunto.
  - Conferência no PPSSPP: na ISO de teste consolidada do D1, se houver build do D1.
